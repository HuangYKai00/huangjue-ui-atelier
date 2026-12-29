import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPT_PATH = REPO_ROOT / "huangjue-ui-atelier" / "scripts" / "audit_ui_code.py"
FIXTURES_DIR = REPO_ROOT / "tests" / "fixtures"
BAD_SAMPLE = FIXTURES_DIR / "bad_ai_slop_sample.tsx"
CLEAN_SAMPLE = FIXTURES_DIR / "clean_atelier_sample.tsx"

EXPECTED_RULES = {
    "anti-slop.emoji-icon",
    "anti-slop.neon-gradient",
    "anti-slop.fake-copy",
    "token.magic-spacing",
    "token.raw-pure-black",
    "platform.viewport-and-a11y",
}


class AuditUiCodeCliTests(unittest.TestCase):
    def run_cli(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(SCRIPT_PATH), *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )

    def test_bad_sample_detects_all_six_rule_categories(self) -> None:
        res = self.run_cli(str(BAD_SAMPLE), "--json")
        self.assertEqual(res.returncode, 1, res.stderr)
        report = json.loads(res.stdout)
        self.assertFalse(report["passed"])
        self.assertEqual(report["summary"]["scanned_files"], 1)
        self.assertGreater(report["summary"]["errors"], 0)
        detected_rules = {item["rule_id"] for item in report["diagnostics"]}
        self.assertEqual(detected_rules, EXPECTED_RULES)
        for diag in report["diagnostics"]:
            self.assertIn(diag["severity"], ("error", "warning"))
            self.assertGreaterEqual(diag["line"], 1)
            self.assertTrue(diag["message"])
            self.assertNotIn("\\", diag["file"])

    def test_clean_sample_passes_strict_with_zero_warnings(self) -> None:
        res = self.run_cli(str(CLEAN_SAMPLE), "--strict", "--json")
        self.assertEqual(res.returncode, 0, res.stdout + res.stderr)
        report = json.loads(res.stdout)
        self.assertTrue(report["passed"])
        self.assertEqual(report["summary"]["errors"], 0)
        self.assertEqual(report["summary"]["warnings"], 0)
        self.assertEqual(report["diagnostics"], [])

    def test_missing_target_returns_exit_code_two(self) -> None:
        res = self.run_cli(str(FIXTURES_DIR / "does_not_exist.tsx"))
        self.assertEqual(res.returncode, 2)

    def test_flat_monotonous_component_triggers_craft_warning(self) -> None:
        flat_lines = [
            "import React from 'react';",
            "export function FlatBoringPanel() {",
            "  return (",
            "    <div className='min-h-dvh p-6'>",
        ]
        for idx in range(36):
            flat_lines.append(f"      <div className='p-4'>区块条目 {idx}</div>")
        flat_lines.extend(
            [
                "      <button type='button'>保存设置</button>",
                "    </div>",
                "  );",
                "}",
            ]
        )
        with tempfile.TemporaryDirectory() as tmpdir:
            sample = Path(tmpdir) / "FlatBoringPanel.tsx"
            sample.write_text("\n".join(flat_lines), encoding="utf-8")
            res = self.run_cli(str(sample), "--strict", "--json")
            self.assertEqual(res.returncode, 1)
            report = json.loads(res.stdout)
            rules = {item["rule_id"] for item in report["diagnostics"]}
            self.assertIn("craft.flat-monotony", rules)

    def test_v1_oa_slop_shortcuts_are_hard_blocked(self) -> None:
        slop_html = "\n".join(
            [
                "<div class='atelier-framed-shell'>",
                "  <button data-page='format'><span>▤</span><span>批量排版</span><i>01</i></button>",
                "  <div class='eyebrow'>MATERIAL LIBRARY / 资料管理</div>",
                "  <div class='doc-box'><span>DOCUMENT PREVIEW</span><strong>原件预览区域</strong></div>",
                "</div>",
            ]
        )
        with tempfile.TemporaryDirectory() as tmpdir:
            sample = Path(tmpdir) / "OaSlop.html"
            sample.write_text(slop_html, encoding="utf-8")
            res = self.run_cli(str(sample), "--strict", "--json")
            self.assertEqual(res.returncode, 1)
            report = json.loads(res.stdout)
            rules = {item["rule_id"] for item in report["diagnostics"]}
            self.assertIn("anti-slop.pseudo-glyph-icon", rules)
            self.assertIn("anti-slop.eyebrow-and-index-cliche", rules)
            self.assertIn("anti-slop.hollow-preview-box", rules)

    def test_v11_disclaimers_fake_breadcrumbs_and_wireframe_lines_blocked(self) -> None:
        v2_slop_html = "\n".join(
            [
                "<header class='topbar'>",
                "  <div class='top-left'><span class='crumb'>工作空间</span><span class='crumb-sep'>/</span><strong>批量排版</strong></div>",
                "  <span class='demo-badge'>设计评审版</span>",
                "</header>",
                "<div>当前内容为虚构材料，未连接文件处理与打印设备。编号 LX-TEST-SP-003</div>",
                "<select><option>全部分类</option></select>",
                "<div class='paper'><div class='paper-line'></div><p>纸面为示意</p></div>",
            ]
        )
        with tempfile.TemporaryDirectory() as tmpdir:
            sample = Path(tmpdir) / "V2Slop.html"
            sample.write_text(v2_slop_html, encoding="utf-8")
            res = self.run_cli(str(sample), "--strict", "--json")
            self.assertEqual(res.returncode, 1)
            report = json.loads(res.stdout)
            rules = {item["rule_id"] for item in report["diagnostics"]}
            self.assertIn("anti-slop.prototype-disclaimer", rules)
            self.assertIn("anti-slop.mechanical-breadcrumb", rules)
            self.assertIn("anti-slop.wireframe-paper-line", rules)
            self.assertIn("craft.raw-native-select", rules)

    def test_v201_synonym_disclaimers_and_unused_tokens_css_are_blocked(self) -> None:
        token_css = "\n".join(
            [
                "/* Huangjue UI Atelier — Preset: frosted-airy */",
                ":root {",
                "  --bg-canvas: #F4F6F4;",
                "  --bg-surface: #FFFFFF;",
                "  --accent-primary: #1F9D6B;",
                "}",
            ]
        )
        bypass_style = ":root { --canvas: #f5f3f9; --accent: #6344ca; } body { background: var(--canvas); transition: opacity 150ms ease; }"
        bypass_html = "\n".join(
            [
                "<div class='notice'>交互练习：以下操作不会生成文件，也不会向打印机发送任务。</div>",
                "<div class='sub'>版式示意，不展示原始内容</div>",
                "<button type='button'>开始排版</button>",
            ]
        )
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            (root / "tokens.css").write_text(token_css, encoding="utf-8")
            (root / "style.css").write_text(bypass_style, encoding="utf-8")
            (root / "index.html").write_text(bypass_html, encoding="utf-8")
            res = self.run_cli(str(root), "--strict", "--json")
            self.assertEqual(res.returncode, 1)
            report = json.loads(res.stdout)
            rules = {item["rule_id"] for item in report["diagnostics"]}
            self.assertIn("anti-slop.prototype-disclaimer", rules)
            self.assertIn("token.unused-export", rules)

            # Consuming exported tokens & removing disclaimers while keeping normal product copy ("另存副本，保留原件") passes cleanly
            valid_style = "body { background: var(--bg-canvas); color: var(--text-primary); } .card { background: var(--bg-surface); transition: transform 150ms ease; }"
            valid_html = "<div>统一公文排版格式，另存副本并保留原件。</div><button type='button'>开始排版</button>"
            (root / "style.css").write_text(valid_style, encoding="utf-8")
            (root / "index.html").write_text(valid_html, encoding="utf-8")
            res_ok = self.run_cli(str(root), "--strict", "--json")
            self.assertEqual(res_ok.returncode, 0, res_ok.stdout + res_ok.stderr)

    def test_v210_universal_craft_guards_catch_raw_text_icons_negative_margin_and_unstyled_scrollbars(
        self,
    ) -> None:
        lazy_html = "\n".join(
            [
                "<aside><div class='mark'>W</div><button class='help' aria-label='帮助'>?</button></aside>",
                "<div class='list'>内容</div>",
            ]
        )
        lazy_css = "\n".join(
            [
                ".list { overflow-y: auto; transition: opacity 150ms ease; }",
                ".toolbar { margin-top: -32px; }",
            ]
        )
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            (root / "index.html").write_text(lazy_html, encoding="utf-8")
            (root / "style.css").write_text(lazy_css, encoding="utf-8")
            res = self.run_cli(str(root), "--strict", "--json")
            self.assertEqual(res.returncode, 1)
            report = json.loads(res.stdout)
            rules = {item["rule_id"] for item in report["diagnostics"]}
            self.assertIn("anti-slop.raw-text-chrome-icon", rules)
            self.assertIn("craft.negative-margin-overlap", rules)
            self.assertIn("craft.unstyled-native-scrollbar", rules)

            # Replacing raw letters with clean SVGs, using independent toolbar spacing, and adding thin scrollbar passes --strict
            polished_html = "\n".join(
                [
                    "<aside><div class='mark'><svg viewBox='0 0 24 24' aria-hidden='true'></svg></div>",
                    "<button class='help' aria-label='帮助'><svg viewBox='0 0 24 24' aria-hidden='true'></svg></button></aside>",
                    "<div class='list atelier-thin-scroll'>内容</div>",
                ]
            )
            polished_css = "\n".join(
                [
                    ".list { overflow-y: auto; scrollbar-width: thin; transition: opacity 150ms ease; }",
                    ".toolbar { margin-top: 8px; }",
                ]
            )
            (root / "index.html").write_text(polished_html, encoding="utf-8")
            (root / "style.css").write_text(polished_css, encoding="utf-8")
            res_ok = self.run_cli(str(root), "--strict", "--json")
            self.assertEqual(res_ok.returncode, 0, res_ok.stdout + res_ok.stderr)

    def test_v220_duplicate_nav_allcaps_eyebrow_spam_and_nth_child_badge_colors_blocked(
        self,
    ) -> None:
        flawed_html = "\n".join(
            [
                "<aside class='atelier-pill-rail'>",
                "  <button data-page='alpha' aria-label='模块A'><svg viewBox='0 0 24 24'></svg></button>",
                "  <button data-page='beta' aria-label='模块B'><svg viewBox='0 0 24 24'></svg></button>",
                "</aside>",
                "<nav class='atelier-floating-tabs'>",
                "  <button data-page='alpha'>模块A</button>",
                "  <button data-page='beta'>模块B</button>",
                "</nav>",
                "<section><span class='eyebrow'>FORMAT SETTINGS</span><h2>本批设置</h2></section>",
            ]
        )
        flawed_css = "\n".join(
            [
                ".row:nth-child(3n+2) .atelier-filetype-badge { background: #fdf0e1; color: #9b5c20; }",
                ".card { transition: opacity 150ms ease; }",
            ]
        )
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            (root / "index.html").write_text(flawed_html, encoding="utf-8")
            (root / "style.css").write_text(flawed_css, encoding="utf-8")
            res = self.run_cli(str(root), "--strict", "--json")
            self.assertEqual(res.returncode, 1)
            report = json.loads(res.stdout)
            rules = {item["rule_id"] for item in report["diagnostics"]}
            self.assertIn("architecture.duplicate-primary-nav", rules)
            self.assertIn("anti-slop.eyebrow-and-index-cliche", rules)
            self.assertIn("craft.nth-child-random-color", rules)

            # Orthogonal nav (data-page vs data-view), clean Chinese titles, and semantic classes pass --strict
            clean_html = "\n".join(
                [
                    "<aside class='atelier-pill-rail'>",
                    "  <button data-page='alpha' aria-label='模块A'><svg viewBox='0 0 24 24'></svg></button>",
                    "  <button data-page='beta' aria-label='模块B'><svg viewBox='0 0 24 24'></svg></button>",
                    "</aside>",
                    "<nav class='atelier-floating-tabs'>",
                    "  <button data-view='all'>全部</button>",
                    "  <button data-view='pending'>待处理</button>",
                    "</nav>",
                    "<section><h2 class='atelier-balanced-title'>本批设置</h2></section>",
                ]
            )
            clean_css = "\n".join(
                [
                    ".atelier-filetype-badge.is-sheet { background: #e0f6ec; color: #16794f; }",
                    ".card { transition: opacity 150ms ease; }",
                ]
            )
            (root / "index.html").write_text(clean_html, encoding="utf-8")
            (root / "style.css").write_text(clean_css, encoding="utf-8")
            res_ok = self.run_cli(str(root), "--strict", "--json")
            self.assertEqual(res_ok.returncode, 0, res_ok.stdout + res_ok.stderr)

    def test_v230_raw_native_controls_crude_sharp_svg_and_topleft_wordmark_blocked(
        self,
    ) -> None:
        flawed_html = "\n".join(
            [
                "<div class='shell'>",
                "  <aside class='atelier-pill-rail'><button data-page='a' aria-label='A'><svg viewBox='0 0 24 24'><path d='M3 6h7l2 2h9v11H3z'/></svg></button></aside>",
                "  <div><header class='topbar'><div class='wordmark'><strong>软件名称</strong></div></header>",
                "  <input type='checkbox' aria-label='全选'><input list='filter-opts' aria-label='筛选'><datalist id='filter-opts'></datalist></div>",
                "</div>",
            ]
        )
        flawed_css = "input { accent-color: #16a34a; } button { transition: opacity 150ms ease; }"
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            (root / "index.html").write_text(flawed_html, encoding="utf-8")
            (root / "style.css").write_text(flawed_css, encoding="utf-8")
            res = self.run_cli(str(root), "--strict", "--json")
            self.assertEqual(res.returncode, 1)
            report = json.loads(res.stdout)
            rules = {item["rule_id"] for item in report["diagnostics"]}
            self.assertIn("architecture.redundant-topleft-titlebar", rules)
            self.assertIn("craft.raw-native-control", rules)
            self.assertIn("craft.crude-handdrawn-svg", rules)

            # Rounded optical duotone SVG + custom .atelier-check (appearance:none) + clean topbar without redundant wordmark passes --strict
            clean_html = "\n".join(
                [
                    "<div class='shell'>",
                    "  <aside class='atelier-pill-rail'><button data-page='a' aria-label='A'><svg viewBox='0 0 24 24'><path class='atelier-icon-duotone' d='M3 8a2 2 0 0 1 2-2h4.2a2 2 0 0 1 1.4.58l1.4 1.42H19a2 2 0 0 1 2 2v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8z'/></svg></button></aside>",
                    "  <div><header class='topbar'><button type='button' class='atelier-pill-select'>筛选条件</button></header>",
                    "  <input type='checkbox' class='atelier-check' aria-label='全选'></div>",
                    "</div>",
                ]
            )
            clean_css = ".atelier-check { appearance: none; } button { transition: opacity 150ms ease; }"
            (root / "index.html").write_text(clean_html, encoding="utf-8")
            (root / "style.css").write_text(clean_css, encoding="utf-8")
            res_ok = self.run_cli(str(root), "--strict", "--json")
            self.assertEqual(res_ok.returncode, 0, res_ok.stdout + res_ok.stderr)

    def test_v240_left_stripe_missing_icons_unaligned_check_and_unlocked_shell_blocked(
        self,
    ) -> None:
        flawed_html = "\n".join(
            [
                "<div class='app'>",
                "  <nav class='rail atelier-pill-rail'><div class='brand'>文</div><button class='nav'>排版</button></nav>",
                "  <main><label><input class='atelier-check' type='checkbox'> 全选</label><div class='row active'>项</div></main>",
                "</div>",
            ]
        )
        flawed_css = "\n".join(
            [
                ".app { min-height: 100dvh; display: flex; }",
                "main { flex: 1; margin: auto; }",
                ".row.active { background: #e7f3e8; box-shadow: inset 3px 0 #73a877; }",
                ".atelier-check { appearance: none; transition: opacity 150ms ease; }",
            ]
        )
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            (root / "index.html").write_text(flawed_html, encoding="utf-8")
            (root / "style.css").write_text(flawed_css, encoding="utf-8")
            res = self.run_cli(str(root), "--strict", "--json")
            self.assertEqual(res.returncode, 1)
            report = json.loads(res.stdout)
            rules = {item["rule_id"] for item in report["diagnostics"]}
            self.assertIn("craft.left-accent-stripe", rules)
            self.assertIn("anti-slop.raw-text-chrome-icon", rules)
            self.assertIn("craft.missing-vector-icons", rules)
            self.assertIn("craft.unaligned-check-label", rules)
            self.assertIn("layout.flex-margin-auto-drift", rules)
            self.assertIn("layout.unlocked-desktop-shell", rules)

            # Fixed 100dvh shell + margin: 0 auto + optical SVG rail + .atelier-check-label + .atelier-active-row passes --strict
            clean_html = "\n".join(
                [
                    "<div class='app atelier-desktop-shell'>",
                    "  <nav class='rail atelier-pill-rail'><div class='brand'><svg viewBox='0 0 24 24'><circle cx='12' cy='12' r='8'/></svg></div>",
                    "  <button class='nav' aria-label='排版'><svg viewBox='0 0 24 24'><rect x='4' y='4' width='16' height='16' rx='3'/></svg></button></nav>",
                    "  <main><label class='atelier-check-label'><input class='atelier-check' type='checkbox'><span>全选</span></label>",
                    "  <div class='row atelier-active-row'>项</div></main>",
                    "</div>",
                ]
            )
            clean_css = "\n".join(
                [
                    ".atelier-desktop-shell { height: 100dvh; overflow: hidden; }",
                    "main { flex: 1; margin: 0 auto; }",
                    ".atelier-check-label { display: inline-flex; align-items: center; gap: 8px; }",
                    ".atelier-active-row { background: #eef6f0; box-shadow: inset 0 0 0 1px rgba(22,163,74,0.18); }",
                    ".atelier-check { appearance: none; transition: opacity 150ms ease; }",
                    ".atelier-check:checked:after { width: 8px; height: 4px; border-left: 2px solid #fff; border-bottom: 2px solid #fff; transform: rotate(-45deg); }",
                ]
            )
            (root / "index.html").write_text(clean_html, encoding="utf-8")
            (root / "style.css").write_text(clean_css, encoding="utf-8")
            res_ok = self.run_cli(str(root), "--strict", "--json")
            self.assertEqual(res_ok.returncode, 0, res_ok.stdout + res_ok.stderr)

    def test_v250_empty_dir_fails_chat_emoji_exempt_prototype_mode_and_deep_breadcrumb_allowed(
        self,
    ) -> None:
        # 1) Empty directory MUST NOT return passed=True
        with tempfile.TemporaryDirectory() as empty_dir:
            res_empty = self.run_cli(empty_dir, "--strict", "--json")
            self.assertEqual(res_empty.returncode, 1)
            rep_empty = json.loads(res_empty.stdout)
            self.assertFalse(rep_empty["passed"])
            rules_empty = {d["rule_id"] for d in rep_empty["diagnostics"]}
            self.assertIn("audit.no-scannable-files", rules_empty)

        # 2) Chat/user-message emoji + 3-level deep folder breadcrumb + --mode prototype sandbox notice pass cleanly
        sandbox_tsx = "\n".join(
            [
                "import React from 'react';",
                "export function SandboxChatAndDocs() {",
                "  const chatMessage = '客户反馈：合同条款已确认 👍';",
                "  return (",
                "    <div className='min-h-dvh p-6'>",
                "      <nav aria-label='breadcrumb'><span>知识库</span> / <span>2026 规范</span> / <span>安全细则</span></nav>",
                "      <p className='chat-comment'>{chatMessage}</p>",
                "      <div className='p-3'>未连接实体打印设备，当前为沙盒预览</div>",
                "      <button type='button' className='transition-opacity hover:opacity-90'>确认</button>",
                "    </div>",
                "  );",
                "}",
            ]
        )
        with tempfile.TemporaryDirectory() as tmpdir:
            sample = Path(tmpdir) / "SandboxChatAndDocs.tsx"
            sample.write_text(sandbox_tsx, encoding="utf-8")
            res_prod = self.run_cli(str(sample), "--strict", "--json")
            self.assertEqual(res_prod.returncode, 1)
            prod_rules = {d["rule_id"] for d in json.loads(res_prod.stdout)["diagnostics"]}
            self.assertEqual(prod_rules, {"anti-slop.prototype-disclaimer"})

            res_proto = self.run_cli(str(sample), "--mode", "prototype", "--strict", "--json")
            self.assertEqual(res_proto.returncode, 0, res_proto.stdout + res_proto.stderr)

    def test_v260_production_printer_status_multiline_chat_emoji_text_nav_and_invalid_files(
        self,
    ) -> None:
        # 1) Real production hardware status ("未连接打印机"), multiline chat emoji, and normal text <nav> without icons MUST PASS --strict
        prod_html = "\n".join(
            [
                "<!DOCTYPE html>",
                "<html lang='zh-CN'><body>",
                "  <nav aria-label='主导航'><a href='#docs'>资质档案</a><a href='#contracts'>历史合同</a></nav>",
                "  <div class='printer-status'>设备状态：未连接打印机（请检查 USB 或局域网连接）</div>",
                "  <section class='chat-feed'>",
                "    <div class='bubble'>",
                "      法务复核通过，可以归档：",
                "      👍",
                "    </div>",
                "  </section>",
                "  <button type='button' style='transition: opacity 150ms ease'>刷新设备状态</button>",
                "</body></html>",
            ]
        )
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            ok_file = root / "index.html"
            ok_file.write_text(prod_html, encoding="utf-8")
            res_ok = self.run_cli(str(ok_file), "--mode", "production", "--strict", "--json")
            self.assertEqual(res_ok.returncode, 0, res_ok.stdout + res_ok.stderr)
            rep_ok = json.loads(res_ok.stdout)
            self.assertTrue(rep_ok["passed"])
            self.assertEqual(rep_ok["summary"]["scanned_files"], 1)

            # 2) Empty HTML file MUST FAIL
            empty_html = root / "empty.html"
            empty_html.write_text("   \n<!-- 仅注释 -->\n", encoding="utf-8")
            res_empty = self.run_cli(str(empty_html), "--json")
            self.assertEqual(res_empty.returncode, 1)
            rep_empty = json.loads(res_empty.stdout)
            self.assertFalse(rep_empty["passed"])
            self.assertIn("audit.empty-file", rep_empty["summary"]["by_rule"])

            # 3) Undecodable (corrupted non-UTF8) HTML file MUST FAIL and scanned_files MUST be 0
            bad_bytes_html = root / "corrupted.html"
            bad_bytes_html.write_bytes(b"\xff\xfe\x00\x81\xc4\xe3<html>")
            res_corrupt = self.run_cli(str(bad_bytes_html), "--json")
            self.assertEqual(res_corrupt.returncode, 1)
            rep_corrupt = json.loads(res_corrupt.stdout)
            self.assertFalse(rep_corrupt["passed"])
            self.assertEqual(rep_corrupt["summary"]["scanned_files"], 0)
            self.assertEqual(rep_corrupt["summary"]["unreadable_files"], 1)
            self.assertIn("audit.unreadable-file", rep_corrupt["summary"]["by_rule"])

            # 4) Directly passing a .txt file MUST FAIL and scanned_files MUST be 0
            txt_file = root / "notes.txt"
            txt_file.write_text("这是一份普通文本文件", encoding="utf-8")
            res_txt = self.run_cli(str(txt_file), "--json")
            self.assertEqual(res_txt.returncode, 1)
            rep_txt = json.loads(res_txt.stdout)
            self.assertFalse(rep_txt["passed"])
            self.assertEqual(rep_txt["summary"]["scanned_files"], 0)
            self.assertIn("audit.unsupported-file", rep_txt["summary"]["by_rule"])

            # 5) Severity tiering: native <select> is an aesthetic warning (passes default, fails --strict), missing <img alt> is an accessibility error (fails default)
            native_sel_html = "<!DOCTYPE html><html><body><select aria-label='分类'><option>全部</option></select><button style='transition: opacity 150ms ease'>确定</button></body></html>"
            sel_file = root / "native_select.html"
            sel_file.write_text(native_sel_html, encoding="utf-8")
            res_default = self.run_cli(str(sel_file), "--json")
            self.assertEqual(res_default.returncode, 0, res_default.stdout)
            res_strict = self.run_cli(str(sel_file), "--strict", "--json")
            self.assertEqual(res_strict.returncode, 1)


if __name__ == "__main__":
    unittest.main()
