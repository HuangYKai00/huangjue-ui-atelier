#!/usr/bin/env python3
"""Huangjue UI Atelier 同模型 A/B 对照静态工程基线评分工具（without_skill vs with_skill, v2.6.0）。

重要边界说明：
1. 本工具只计算“静态代码规范、可访问性信号、资源可达性与真实交互绑定基线分（Static Engineering Baseline）”，
   不等同于真实用户体验评分——完整评估必须结合浏览器实际渲染截图与业务任务流（筛选、跨页状态、键盘与导出）实测。
2. 防作弊与可达性校验：若目录包含 HTML 入口，仅统计被 HTML 实际通过 <link href> / <script src> 引用的样式与脚本，
   未被加载的孤儿 CSS/JS 文件不计入正向信号并予以扣分；无交互控件或无事件处理逻辑的静态空壳页面最高不超过 30 分。
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
AUDIT_SCRIPT = REPO_ROOT / "huangjue-ui-atelier" / "scripts" / "audit_ui_code.py"

SIGNAL_PATTERNS = {
    "tabular_nums": re.compile(r"\btabular-nums\b", re.IGNORECASE),
    "focus_visible": re.compile(r":focus-visible\b|focus-visible:", re.IGNORECASE),
    "dynamic_dvh": re.compile(r"\b100dvh\b|\bmin-h-dvh\b|\bh-dvh\b", re.IGNORECASE),
    "reduced_motion": re.compile(r"prefers-reduced-motion", re.IGNORECASE),
    "aria_semantics": re.compile(r"\baria-(?:label|current|expanded|modal|live)\s*=", re.IGNORECASE),
    "semantic_tokens": re.compile(r"var\(\s*--(?:bg-canvas|bg-surface|text-primary|accent-primary)\b"),
}

LINK_HREF_RE = re.compile(r"<link\b[^>]*\bhref\s*=\s*['\"]([^'\"#?]+)", re.IGNORECASE)
SCRIPT_SRC_RE = re.compile(r"<script\b[^>]*\bsrc\s*=\s*['\"]([^'\"#?]+)", re.IGNORECASE)
INTERACTIVE_CONTROLS_RE = re.compile(r"<(?:button|input|textarea|a)\b|\brole\s*=\s*['\"](?:button|tab|option|dialog|checkbox)['\"]", re.IGNORECASE)
EVENT_LOGIC_RE = re.compile(
    r"(?:\baddEventListener\s*\(|\bon(?:Click|Change|Input|KeyDown|Submit)\s*=|\b@(?:click|change|input|keydown)\b)",
    re.IGNORECASE,
)
KEYBOARD_HANDLER_RE = re.compile(r"(?:Escape|ArrowDown|ArrowUp|keydown|onKeyDown)", re.IGNORECASE)


def _collect_reachable_code(target_dir: Path) -> tuple[str, list[str]]:
    html_files = sorted(target_dir.rglob("*.html"))
    all_assets = {
        fp.resolve()
        for ext in ("*.css", "*.scss", "*.js", "*.mjs")
        for fp in target_dir.rglob(ext)
    }
    if not html_files:
        # Component-only project (JSX/TSX/Vue/Svelte)
        texts: list[str] = []
        for ext in ("*.jsx", "*.tsx", "*.vue", "*.svelte", "*.css", "*.scss", "*.js"):
            for fp in sorted(target_dir.rglob(ext)):
                try:
                    texts.append(fp.read_text(encoding="utf-8"))
                except (UnicodeDecodeError, OSError):
                    pass
        return "\n".join(texts), []

    referenced: set[Path] = set()
    reachable_texts: list[str] = []
    for hf in html_files:
        try:
            htext = hf.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        reachable_texts.append(htext)
        for ref_re in (LINK_HREF_RE, SCRIPT_SRC_RE):
            for match in ref_re.finditer(htext):
                rel = match.group(1).strip()
                if rel.startswith(("http://", "https://", "//", "data:")):
                    continue
                cand = (hf.parent / rel).resolve()
                if cand.is_file():
                    referenced.add(cand)

    for asset in sorted(referenced):
        try:
            reachable_texts.append(asset.read_text(encoding="utf-8"))
        except (UnicodeDecodeError, OSError):
            pass

    orphans = [
        p.relative_to(target_dir.resolve()).as_posix()
        for p in sorted(all_assets - referenced)
    ]
    return "\n".join(reachable_texts), orphans


def evaluate_directory(target_dir: Path, mode: str = "production") -> dict[str, Any]:
    proc = subprocess.run(
        [sys.executable, str(AUDIT_SCRIPT), str(target_dir), "--mode", mode, "--strict", "--json"],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    if proc.returncode == 2:
        raise FileNotFoundError(f"路径不存在：{target_dir}")
    audit_report = json.loads(proc.stdout)

    has_html_entry = any(target_dir.rglob("*.html"))
    is_framework_component = not has_html_entry and any(
        target_dir.rglob(pat) for pat in ("*.tsx", "*.jsx", "*.vue", "*.svelte")
    )
    reachable_text, orphan_assets = _collect_reachable_code(target_dir)
    signals = {name: bool(pat.search(reachable_text)) for name, pat in SIGNAL_PATTERNS.items()}
    control_count = len(INTERACTIVE_CONTROLS_RE.findall(reachable_text))
    event_count = len(EVENT_LOGIC_RE.findall(reachable_text))
    has_keyboard_logic = bool(KEYBOARD_HANDLER_RE.search(reachable_text))
    if has_html_entry:
        # 独立 HTML 页面必须同时具备真实交互控件与可执行事件处理逻辑，防止无功能空壳占位页骗分
        is_interactive_ui = control_count >= 3 and event_count >= 1
    elif is_framework_component:
        is_interactive_ui = control_count >= 2
    else:
        is_interactive_ui = False

    errors = audit_report["summary"]["errors"]
    warnings = audit_report["summary"]["warnings"]
    scanned = audit_report["summary"]["scanned_files"]

    if scanned == 0:
        static_score = 0
    else:
        signal_pts = sum(4 for ok in signals.values() if ok)  # max 24
        if is_framework_component and not has_html_entry:
            substance_pts = (14 if control_count >= 2 else control_count * 5) + (12 if event_count >= 1 else 6)
        else:
            substance_pts = (
                (10 if control_count >= 4 else control_count * 2)
                + (10 if event_count >= 2 else event_count * 5)
                + (6 if has_keyboard_logic else 0)
            )
        penalty = errors * 12 + warnings * 4 + len(orphan_assets) * 15
        raw_score = max(0, min(100, 50 + signal_pts + substance_pts - penalty))
        static_score = min(raw_score, 25) if not is_interactive_ui else raw_score

    return {
        "path": target_dir.as_posix(),
        "strict_passed": audit_report["passed"] and len(orphan_assets) == 0,
        "scanned_files": scanned,
        "errors": errors,
        "warnings": warnings,
        "orphan_assets": orphan_assets,
        "interactive_substance": {
            "control_count": control_count,
            "event_binding_count": event_count,
            "has_keyboard_logic": has_keyboard_logic,
            "is_interactive_ui": is_interactive_ui,
        },
        "by_rule": audit_report["summary"]["by_rule"],
        "engineering_signals": signals,
        "static_baseline_score": static_score,
        "deterministic_score": static_score,
    }


def main(argv: list[str] | None = None) -> int:
    if sys.platform == "win32":
        for s in (sys.stdout, sys.stderr):
            try:
                s.reconfigure(encoding="utf-8")
            except (AttributeError, ValueError, OSError):
                pass

    parser = argparse.ArgumentParser(description="对比不开 Skill 与开启 Skill 的两组 UI 静态工程基线质量")
    parser.add_argument("--baseline", required=True, help="without_skill 基准产出目录")
    parser.add_argument("--candidate", required=True, help="with_skill 开启技能产出目录")
    parser.add_argument("--mode", choices=("production", "prototype"), default="production")
    parser.add_argument("--json", action="store_true", dest="as_json", help="输出 JSON 对照结果")
    args = parser.parse_args(argv)

    base_res = evaluate_directory(Path(args.baseline), mode=args.mode)
    cand_res = evaluate_directory(Path(args.candidate), mode=args.mode)
    delta = cand_res["static_baseline_score"] - base_res["static_baseline_score"]

    payload = {
        "mode": args.mode,
        "disclaimer": "本分数仅衡量可达代码的静态规范与交互绑定基线，必须配合真实浏览器截图与业务任务流（筛选/勾选/键盘/导出）实测共同评估。",
        "baseline_without_skill": base_res,
        "candidate_with_skill": cand_res,
        "score_delta": delta,
    }

    if args.as_json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print("=== Huangjue UI Atelier A/B 静态工程基线评分（需配合浏览器交互实测） ===")
        print(
            f"- Baseline (without_skill): {base_res['static_baseline_score']}/100 "
            f"(errors={base_res['errors']}, warnings={base_res['warnings']}, orphans={len(base_res['orphan_assets'])})"
        )
        print(
            f"- Candidate (with_skill)  : {cand_res['static_baseline_score']}/100 "
            f"(errors={cand_res['errors']}, warnings={cand_res['warnings']}, orphans={len(cand_res['orphan_assets'])})"
        )
        print(f"- 静态工程基线分差 (Delta): {delta:+d} 分")
    return 0


if __name__ == "__main__":
    sys.exit(main())
