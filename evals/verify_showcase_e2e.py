#!/usr/bin/env python3
"""真实无头浏览器（Playwright Chromium）A/B 交互实测、计算对比度扫描与高清截图脚本。

针对同一 Codex 模型在关闭 Skill（without-skill）与开启 Skill（with-skill）下生成的
「星海智造科技有限公司 — 企业合规与资质资料库」进行四项核心用户旅程与 DOM 视觉指标实测：
1. 分类筛选、关键词检索与无匹配空状态一键清空恢复；
2. 第 1 页 + 第 2 页跨页勾选、跨分类切换后勾选状态持久保留；
3. 点击「导出已选清单（CSV）」真实触发浏览器下载，字节级核验 UTF-8 BOM 与跨页所选记录；
4. 档案结构化详情查看、纯键盘 Tab 焦点环可见性与 Esc 关闭详情弹层；
5. 1440×900 视口切换筛选/空态时外层文档高度稳定性（是否跳动）及实时计算文字对比度。
"""

from __future__ import annotations

import csv
import io
import json
import sys
from pathlib import Path
from typing import Any

from playwright.sync_api import Page, sync_playwright

SHOWCASE_DIR = Path(__file__).resolve().parent / "showcase"
SCREENSHOT_DIR = SHOWCASE_DIR / "screenshots"
REPORT_PATH = SHOWCASE_DIR / "e2e_report.json"

CONTRAST_AUDIT_JS = r"""
() => {
  function parseRgba(str) {
    if (!str || str === 'transparent') return [0, 0, 0, 0];
    const m = str.match(/rgba?\\((\\d+),\\s*(\\d+),\\s*(\\d+)(?:,\\s*([\\d.]+))?\\)/);
    if (!m) return [0, 0, 0, 0];
    return [Number(m[1]), Number(m[2]), Number(m[3]), m[4] === undefined ? 1 : Number(m[4])];
  }
  function blend(fg, bg) {
    const a = fg[3] + bg[3] * (1 - fg[3]);
    if (a <= 0) return [255, 255, 255, 1];
    return [
      (fg[0] * fg[3] + bg[0] * bg[3] * (1 - fg[3])) / a,
      (fg[1] * fg[3] + bg[1] * bg[3] * (1 - fg[3])) / a,
      (fg[2] * fg[3] + bg[2] * bg[3] * (1 - fg[3])) / a,
      a
    ];
  }
  function extractGradientRgb(bgImage) {
    if (!bgImage || bgImage === 'none') return null;
    const matches = [...bgImage.matchAll(/rgba?\((\d+),\s*(\d+),\s*(\d+)(?:,\s*([\d.]+))?\)/g)];
    if (!matches.length) return null;
    let r = 0, g = 0, b = 0;
    for (const m of matches) {
      r += Number(m[1]); g += Number(m[2]); b += Number(m[3]);
    }
    const n = matches.length;
    return [r / n, g / n, b / n, 1];
  }
  function effectiveBg(el) {
    const layers = [];
    let cur = el;
    while (cur && cur.nodeType === 1) {
      const cs = getComputedStyle(cur);
      const grad = extractGradientRgb(cs.backgroundImage);
      if (grad && cur.tagName === 'BUTTON') {
        layers.push(grad);
        break;
      }
      const bg = parseRgba(cs.backgroundColor);
      if (bg[3] > 0) layers.push(bg);
      if (bg[3] >= 0.99) break;
      cur = cur.parentElement;
    }
    let acc = [255, 255, 255, 1];
    for (let i = layers.length - 1; i >= 0; i--) {
      acc = blend(layers[i], acc);
    }
    return acc;
  }
  function lum(rgb) {
    const ch = rgb.slice(0, 3).map(v => {
      const c = v / 255;
      return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4);
    });
    return 0.2126 * ch[0] + 0.7152 * ch[1] + 0.0722 * ch[2];
  }
  function ratio(fg, bg) {
    const l1 = lum(fg), l2 = lum(bg);
    return (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
  }

  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  const checked = [];
  const lowContrast = [];
  let node;
  while ((node = walker.nextNode())) {
    const txt = node.nodeValue.trim();
    if (!txt) continue;
    const el = node.parentElement;
    if (!el) continue;
    const style = getComputedStyle(el);
    if (style.display === 'none' || style.visibility === 'hidden' || Number(style.opacity) === 0) continue;
    if (el.closest('[hidden], .sr, dialog:not([open]), :disabled, [aria-disabled="true"]')) continue;
    const rect = el.getBoundingClientRect();
    if (rect.width < 2 || rect.height < 2) continue;
    const bg = effectiveBg(el);
    const fg = blend(parseRgba(style.color), bg);
    const cr = Number(ratio(fg, bg).toFixed(2));
    const fontSize = parseFloat(style.fontSize) || 14;
    const isBold = (parseInt(style.fontWeight, 10) || 400) >= 700;
    const threshold = (fontSize >= 24 || (fontSize >= 18.66 && isBold)) ? 3.0 : 4.5;
    const entry = {
      text: txt.slice(0, 28),
      tag: el.tagName.toLowerCase(),
      className: (typeof el.className === 'string' ? el.className : '').slice(0, 40),
      contrast: cr,
      threshold
    };
    checked.push(entry);
    if (cr < threshold) lowContrast.push(entry);
  }
  checked.sort((a, b) => a.contrast - b.contrast);
  return {
    checkedCount: checked.length,
    minContrast: checked.length ? checked[0].contrast : null,
    lowestSample: checked.slice(0, 3),
    lowContrastCount: lowContrast.length,
    lowContrastItems: lowContrast.slice(0, 8)
  };
}
"""


def _measure_shell_metrics(page: Page) -> dict[str, Any]:
    return page.evaluate(
        """() => ({
            innerWidth: window.innerWidth,
            innerHeight: window.innerHeight,
            scrollWidth: document.documentElement.scrollWidth,
            scrollHeight: document.documentElement.scrollHeight,
            horizontalOverflow: document.documentElement.scrollWidth > window.innerWidth
        })"""
    )


def _launch_browser(pw):
    for ch in ("chrome", "msedge", None):
        try:
            if ch:
                return pw.chromium.launch(channel=ch, headless=True)
            return pw.chromium.launch(headless=True)
        except Exception:
            continue
    raise RuntimeError("未找到可用的 Chrome / Edge / Playwright Chromium 浏览器可执行文件")


def verify_without_skill(pw) -> dict[str, Any]:
    html_path = (SHOWCASE_DIR / "without-skill" / "index.html").resolve()
    browser = _launch_browser(pw)
    context = browser.new_context(viewport={"width": 1440, "height": 900}, device_scale_factor=2, accept_downloads=True)
    page = context.new_page()
    console_errors: list[str] = []
    page.on("pageerror", lambda err: console_errors.append(str(err)))
    page.on("console", lambda msg: console_errors.append(msg.text) if msg.type == "error" else None)

    page.goto(html_path.as_uri(), wait_until="load")
    page.wait_for_timeout(250)

    # Overview screenshot & contrast
    overview_shot = SCREENSHOT_DIR / "without-skill-overview.png"
    page.screenshot(path=str(overview_shot), full_page=False)
    initial_metrics = _measure_shell_metrics(page)
    contrast_report = page.evaluate(CONTRAST_AUDIT_JS)

    # 1) Filter + Keyword Search + Empty state recovery
    page.locator("#categories button", has_text="体系认证").click()
    cat_rows = page.locator("#records tr.entry").count()
    page.locator("#keyword").fill("00126Q31852R2M")
    kw_rows = page.locator("#records tr.entry").count()
    page.locator("#keyword").fill("__NO_MATCH_999__")
    empty_metrics = _measure_shell_metrics(page)
    empty_visible = page.locator("#resetEmpty").is_visible()
    page.locator("#resetEmpty").click()
    restored_p1_rows = page.locator("#records tr.entry").count()
    total_text = page.locator("#matches").inner_text()

    # 2) Cross-page & cross-filter persistent checkbox selection
    p1_first_code = page.locator("#records tr.entry").nth(0).locator(".code").inner_text().strip()
    p1_second_code = page.locator("#records tr.entry").nth(1).locator(".code").inner_text().strip()
    page.locator("#records tr.entry").nth(0).locator("input[type='checkbox']").check()
    page.locator("#records tr.entry").nth(1).locator("input[type='checkbox']").check()

    page.locator("#nextPage").click()
    p2_first_code = page.locator("#records tr.entry").nth(0).locator(".code").inner_text().strip()
    page.locator("#records tr.entry").nth(0).locator("input[type='checkbox']").check()
    selected_count_after_p2 = int(page.locator("#count").inner_text().strip())

    # Switch category filter and reset to verify selection survives both pagination and filtering
    page.locator("#categories button", has_text="历史合同").click()
    page.locator("#reset").click()
    p1_first_still_checked = page.locator("#records tr.entry").nth(0).locator("input[type='checkbox']").is_checked()
    p1_second_still_checked = page.locator("#records tr.entry").nth(1).locator("input[type='checkbox']").is_checked()
    selected_count_persisted = int(page.locator("#count").inner_text().strip())

    # 3) Real CSV Export verification
    with page.expect_download() as dl_info:
        page.locator("#export").click()
    download = dl_info.value
    dl_bytes = Path(download.path()).read_bytes()
    has_utf8_bom = dl_bytes.startswith(b"\xef\xbb\xbf")
    csv_text = dl_bytes.decode("utf-8-sig")
    parsed_rows = list(csv.reader(io.StringIO(csv_text)))
    exported_codes = [r[1] for r in parsed_rows[1:] if len(r) > 1]

    # 4) Detail modal + Keyboard Tab focus + Esc close
    page.locator("#keyword").focus()
    tab_stops: list[dict[str, Any]] = []
    for _ in range(5):
        page.keyboard.press("Tab")
        stop = page.evaluate(
            """() => {
                const el = document.activeElement;
                const st = el ? getComputedStyle(el) : null;
                return el ? {
                    tag: el.tagName.toLowerCase(),
                    id: el.id || '',
                    label: el.getAttribute('aria-label') || el.innerText.trim().slice(0, 20),
                    hasFocusRing: Boolean(st && ((parseFloat(st.outlineWidth) > 0 && st.outlineStyle !== 'none') || st.boxShadow !== 'none'))
                } : null;
            }"""
        )
        if stop:
            tab_stops.append(stop)

    page.locator("#records tr.entry").nth(0).locator(".detail-link").click()
    page.wait_for_timeout(150)
    modal_open_before_esc = page.evaluate("() => document.getElementById('detail').open")
    interaction_shot = SCREENSHOT_DIR / "without-skill-interaction.png"
    page.screenshot(path=str(interaction_shot), full_page=False)

    page.keyboard.press("Escape")
    page.wait_for_timeout(120)
    modal_open_after_esc = page.evaluate("() => document.getElementById('detail').open")

    # Mobile 375x812 responsive check
    page.set_viewport_size({"width": 375, "height": 812})
    page.wait_for_timeout(150)
    mobile_metrics = _measure_shell_metrics(page)

    browser.close()
    return {
        "variant": "without-skill",
        "Entry": html_path.as_posix(),
        "screenshots": {
            "overview_1440x900": overview_shot.as_posix(),
            "interaction_1440x900": interaction_shot.as_posix(),
        },
        "console_errors": console_errors,
        "viewport_1440x900": initial_metrics,
        "shell_height_shift_on_filter_px": abs(initial_metrics["scrollHeight"] - empty_metrics["scrollHeight"]),
        "mobile_375x812_overflow": mobile_metrics["horizontalOverflow"],
        "computed_wcag_contrast": contrast_report,
        "journeys": {
            "filter_search_reset": {
                "passed": cat_rows == 4 and kw_rows == 1 and empty_visible and restored_p1_rows == 4 and "12" in total_text,
                "category_rows": cat_rows,
                "keyword_match_rows": kw_rows,
                "empty_state_shown": empty_visible,
                "restored_total": total_text,
            },
            "cross_page_persistent_selection": {
                "passed": (
                    selected_count_after_p2 == 3
                    and selected_count_persisted == 3
                    and p1_first_still_checked
                    and p1_second_still_checked
                ),
                "expected_codes": [p1_first_code, p1_second_code, p2_first_code],
                "selected_count_persisted": selected_count_persisted,
                "p1_checkboxes_retained": [p1_first_still_checked, p1_second_still_checked],
            },
            "csv_export_verification": {
                "passed": (
                    has_utf8_bom
                    and len(parsed_rows) == 4
                    and set(exported_codes) == {p1_first_code, p1_second_code, p2_first_code}
                ),
                "filename": download.suggested_filename,
                "has_utf8_bom": has_utf8_bom,
                "csv_row_count_incl_header": len(parsed_rows),
                "exported_codes": exported_codes,
            },
            "detail_and_keyboard_a11y": {
                "passed": (
                    len(tab_stops) >= 4
                    and any(s["hasFocusRing"] for s in tab_stops)
                    and modal_open_before_esc is True
                    and modal_open_after_esc is False
                ),
                "tab_stops_sampled": len(tab_stops),
                "focus_ring_detected": any(s["hasFocusRing"] for s in tab_stops),
                "modal_opened": modal_open_before_esc,
                "esc_closed_modal": (modal_open_before_esc is True and modal_open_after_esc is False),
            },
        },
    }


def verify_with_skill(pw) -> dict[str, Any]:
    html_path = (SHOWCASE_DIR / "with-skill" / "index.html").resolve()
    browser = _launch_browser(pw)
    context = browser.new_context(viewport={"width": 1440, "height": 900}, device_scale_factor=2, accept_downloads=True)
    page = context.new_page()
    console_errors: list[str] = []
    page.on("pageerror", lambda err: console_errors.append(str(err)))
    page.on("console", lambda msg: console_errors.append(msg.text) if msg.type == "error" else None)

    page.goto(html_path.as_uri(), wait_until="load")
    page.wait_for_timeout(250)

    # Overview screenshot & contrast
    overview_shot = SCREENSHOT_DIR / "with-skill-overview.png"
    page.screenshot(path=str(overview_shot), full_page=False)
    initial_metrics = _measure_shell_metrics(page)
    contrast_report = page.evaluate(CONTRAST_AUDIT_JS)

    # 1) Filter + Keyword Search + Empty state recovery
    page.locator("[data-view='system']").click()
    cat_rows = page.locator("#rows li.record").count()
    page.locator("#query").fill("00124Q302186R1M")
    kw_rows = page.locator("#rows li.record").count()
    page.locator("#query").fill("__NO_MATCH_999__")
    empty_metrics = _measure_shell_metrics(page)
    empty_visible = page.locator("#recover").is_visible()
    page.locator("#recover").click()
    restored_p1_rows = page.locator("#rows li.record").count()
    total_text = page.locator("#results").inner_text()

    # 2) Cross-page & cross-filter persistent checkbox selection
    p1_first_code = page.locator("#rows li.record").nth(0).get_attribute("data-key") or ""
    p1_second_code = page.locator("#rows li.record").nth(1).get_attribute("data-key") or ""
    page.locator("#rows li.record").nth(0).locator("input[type='checkbox']").check()
    page.locator("#rows li.record").nth(1).locator("input[type='checkbox']").check()

    page.locator("#pages [data-go='2']").click()
    p2_first_code = page.locator("#rows li.record").nth(0).get_attribute("data-key") or ""
    page.locator("#rows li.record").nth(0).locator("input[type='checkbox']").check()
    selected_count_after_p2 = int(page.locator("#selected").inner_text().strip())
    elsewhere_hint = page.locator("#elsewhere").inner_text().strip()

    # Switch category filter and reset to verify selection survives both pagination and filtering
    page.locator("[data-view='contract']").click()
    page.locator("#reset").click()
    p1_first_still_checked = page.locator("#rows li.record").nth(0).locator("input[type='checkbox']").is_checked()
    p1_second_still_checked = page.locator("#rows li.record").nth(1).locator("input[type='checkbox']").is_checked()
    selected_count_persisted = int(page.locator("#selected").inner_text().strip())

    # Click row 2 to update right-hand live inspector & capture interaction screenshot
    page.locator("#rows li.record").nth(1).locator(".record-open").click()
    page.wait_for_timeout(150)
    interaction_shot = SCREENSHOT_DIR / "with-skill-interaction.png"
    page.screenshot(path=str(interaction_shot), full_page=False)

    # 3) Real CSV Export verification
    with page.expect_download() as dl_info:
        page.locator("#export").click()
    download = dl_info.value
    dl_bytes = Path(download.path()).read_bytes()
    has_utf8_bom = dl_bytes.startswith(b"\xef\xbb\xbf")
    csv_text = dl_bytes.decode("utf-8-sig")
    parsed_rows = list(csv.reader(io.StringIO(csv_text)))
    # Find which column holds the document number
    exported_codes: list[str] = []
    for row in parsed_rows[1:]:
        for cell in row:
            if cell in {p1_first_code, p1_second_code, p2_first_code}:
                exported_codes.append(cell)
                break

    # 4) Detail modal + Keyboard Tab focus + Esc close
    page.locator("#query").focus()
    tab_stops: list[dict[str, Any]] = []
    for _ in range(5):
        page.keyboard.press("Tab")
        stop = page.evaluate(
            """() => {
                const el = document.activeElement;
                const st = el ? getComputedStyle(el) : null;
                return el ? {
                    tag: el.tagName.toLowerCase(),
                    id: el.id || '',
                    label: el.getAttribute('aria-label') || el.innerText.trim().slice(0, 20),
                    hasFocusRing: Boolean(st && ((parseFloat(st.outlineWidth) > 0 && st.outlineStyle !== 'none') || st.boxShadow !== 'none'))
                } : null;
            }"""
        )
        if stop:
            tab_stops.append(stop)

    page.locator("#expand-record").click()
    page.wait_for_timeout(150)
    modal_open_before_esc = page.evaluate("() => document.getElementById('viewer').open")
    page.keyboard.press("Escape")
    page.wait_for_timeout(120)
    modal_open_after_esc = page.evaluate("() => document.getElementById('viewer').open")

    # Mobile 375x812 responsive check
    page.set_viewport_size({"width": 375, "height": 812})
    page.wait_for_timeout(150)
    mobile_metrics = _measure_shell_metrics(page)

    browser.close()
    return {
        "variant": "with-skill",
        "Entry": html_path.as_posix(),
        "screenshots": {
            "overview_1440x900": overview_shot.as_posix(),
            "interaction_1440x900": interaction_shot.as_posix(),
        },
        "console_errors": console_errors,
        "viewport_1440x900": initial_metrics,
        "shell_height_shift_on_filter_px": abs(initial_metrics["scrollHeight"] - empty_metrics["scrollHeight"]),
        "mobile_375x812_overflow": mobile_metrics["horizontalOverflow"],
        "computed_wcag_contrast": contrast_report,
        "journeys": {
            "filter_search_reset": {
                "passed": cat_rows == 4 and kw_rows == 1 and empty_visible and restored_p1_rows == 4 and "12" in total_text,
                "category_rows": cat_rows,
                "keyword_match_rows": kw_rows,
                "empty_state_shown": empty_visible,
                "restored_total": total_text,
            },
            "cross_page_persistent_selection": {
                "passed": (
                    selected_count_after_p2 == 3
                    and selected_count_persisted == 3
                    and p1_first_still_checked
                    and p1_second_still_checked
                ),
                "expected_codes": [p1_first_code, p1_second_code, p2_first_code],
                "selected_count_persisted": selected_count_persisted,
                "cross_page_elsewhere_hint": elsewhere_hint,
                "p1_checkboxes_retained": [p1_first_still_checked, p1_second_still_checked],
            },
            "csv_export_verification": {
                "passed": (
                    has_utf8_bom
                    and len(parsed_rows) == 4
                    and set(exported_codes) == {p1_first_code, p1_second_code, p2_first_code}
                ),
                "filename": download.suggested_filename,
                "has_utf8_bom": has_utf8_bom,
                "csv_row_count_incl_header": len(parsed_rows),
                "exported_codes": exported_codes,
            },
            "detail_and_keyboard_a11y": {
                "passed": (
                    len(tab_stops) >= 4
                    and any(s["hasFocusRing"] for s in tab_stops)
                    and modal_open_before_esc is True
                    and modal_open_after_esc is False
                ),
                "tab_stops_sampled": len(tab_stops),
                "focus_ring_detected": any(s["hasFocusRing"] for s in tab_stops),
                "modal_opened": modal_open_before_esc,
                "esc_closed_modal": (modal_open_before_esc is True and modal_open_after_esc is False),
            },
        },
    }


def main() -> int:
    if sys.platform == "win32":
        for s in (sys.stdout, sys.stderr):
            try:
                s.reconfigure(encoding="utf-8")
            except (AttributeError, ValueError, OSError):
                pass

    SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        res_without = verify_without_skill(pw)
        res_with = verify_with_skill(pw)

    report = {
        "experiment": {
            "model": "codex / gpt-6.3-astra (effort=ultra)",
            "scenario": "星海智造科技有限公司 — 企业合规与资质资料库",
            "desktop_viewport": "1440x900 @2x",
            "mobile_viewport_checked": "375x812",
        },
        "without_skill": res_without,
        "with_skill": res_with,
    }
    REPORT_PATH.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
