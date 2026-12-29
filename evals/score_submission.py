#!/usr/bin/env python3
"""Huangjue UI Atelier 同模型 A/B 对照基准自动化评分工具（without_skill vs with_skill）。

仅使用 Python 3.10+ 标准库：对同一道基准题目的 baseline（不开 Skill）与 candidate（开启 Skill）
产出目录运行确定性静态审计、设计令牌实装率、无障碍与视口工程特征对比，输出结构化 JSON 或 Markdown 报告。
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

    combined = []
    for ext in ("*.html", "*.css", "*.scss", "*.js", "*.jsx", "*.tsx", "*.vue", "*.svelte"):
        for fp in sorted(target_dir.rglob(ext)):
            try:
                combined.append(fp.read_text(encoding="utf-8"))
            except OSError:
                pass
    full_text = "\n".join(combined)
    signals = {name: bool(pat.search(full_text)) for name, pat in SIGNAL_PATTERNS.items()}

    errors = audit_report["summary"]["errors"]
    warnings = audit_report["summary"]["warnings"]
    signal_score = sum(5 for ok in signals.values() if ok)  # max 30
    penalty = errors * 12 + warnings * 5
    deterministic_score = max(0, min(100, 70 + signal_score - penalty)) if audit_report["summary"]["scanned_files"] > 0 else 0

    return {
        "path": target_dir.as_posix(),
        "strict_passed": audit_report["passed"],
        "scanned_files": audit_report["summary"]["scanned_files"],
        "errors": errors,
        "warnings": warnings,
        "by_rule": audit_report["summary"]["by_rule"],
        "engineering_signals": signals,
        "deterministic_score": deterministic_score,
    }


def main(argv: list[str] | None = None) -> int:
    if sys.platform == "win32":
        for s in (sys.stdout, sys.stderr):
            try:
                s.reconfigure(encoding="utf-8")
            except (AttributeError, ValueError, OSError):
                pass

    parser = argparse.ArgumentParser(description="对比不开 Skill 与开启 Skill 的两组 UI 代码产出质量")
    parser.add_argument("--baseline", required=True, help="without_skill 基准产出目录")
    parser.add_argument("--candidate", required=True, help="with_skill 开启技能产出目录")
    parser.add_argument("--mode", choices=("production", "prototype"), default="production")
    parser.add_argument("--json", action="store_true", dest="as_json", help="输出 JSON 对照结果")
    args = parser.parse_args(argv)

    base_res = evaluate_directory(Path(args.baseline), mode=args.mode)
    cand_res = evaluate_directory(Path(args.candidate), mode=args.mode)
    delta = cand_res["deterministic_score"] - base_res["deterministic_score"]

    payload = {
        "mode": args.mode,
        "baseline_without_skill": base_res,
        "candidate_with_skill": cand_res,
        "score_delta": delta,
    }

    if args.as_json:
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print("=== Huangjue UI Atelier A/B 对照静态基线评分 ===")
        print(
            f"- Baseline (without_skill): {base_res['deterministic_score']}/100 "
            f"(errors={base_res['errors']}, warnings={base_res['warnings']}, strict_passed={base_res['strict_passed']})"
        )
        print(
            f"- Candidate (with_skill)  : {cand_res['deterministic_score']}/100 "
            f"(errors={cand_res['errors']}, warnings={cand_res['warnings']}, strict_passed={cand_res['strict_passed']})"
        )
        print(f"- 净提升分差 (Delta)      : {delta:+d} 分")
    return 0


if __name__ == "__main__":
    sys.exit(main())
