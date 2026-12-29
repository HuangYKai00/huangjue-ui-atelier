import importlib.util
import json
import re
import subprocess
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILL_ROOT = REPO_ROOT / "huangjue-ui-atelier"
ROUTER_SCRIPT = SKILL_ROOT / "scripts" / "resolve_blueprint.py"
TOKENS_SCRIPT = SKILL_ROOT / "scripts" / "export_tokens.py"
CRAFT_CSS = SKILL_ROOT / "assets" / "atelier-craft.css"
PRESETS_MD = SKILL_ROOT / "references" / "presets.md"
RECIPES_MD = SKILL_ROOT / "references" / "craft-recipes.md"
BENCHMARKS_JSON = REPO_ROOT / "evals" / "benchmarks.json"
SCORE_SCRIPT = REPO_ROOT / "evals" / "score_submission.py"


def _load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class ResolveBlueprintAndConsistencyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.router_mod = _load_module("resolve_blueprint", ROUTER_SCRIPT)
        cls.tokens_mod = _load_module("export_tokens", TOKENS_SCRIPT)

    def run_cli(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(ROUTER_SCRIPT), *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )

    def test_list_blueprints_and_natural_language_routing(self) -> None:
        res_list = self.run_cli("--list", "--json")
        self.assertEqual(res_list.returncode, 0, res_list.stderr)
        items = json.loads(res_list.stdout)["blueprints"]
        self.assertGreaterEqual(len(items), 12)

        cases = [
            ("三栏AI笔记和文档排版工作台桌面端", "ai-notes-workbench", "desktop", "frosted-airy", "Module B"),
            ("柔和玻璃睡眠与心率透明数据手机App", "emotional-data-app", "mobile", "frosted-airy", "Module B"),
            ("加密大文件快传瑞士极简工具", "swiss-single-utility", "web", "precision-tool", "Module A"),
            ("海事船队地图监控调度台", "fleet-and-ops-cockpit", "desktop", "dense-cockpit", "Module A"),
            ("AI智能硬件圆屏OLED交互", "hardware-oled-hud", "hardware", "industrial-hud", "Module F"),
            ("80年代复古桌面合成器", "retro-80s-desktop", "desktop", "retro-nostalgic", "Module G"),
        ]
        for query, exp_bp, exp_target, exp_preset, exp_mod in cases:
            with self.subTest(query=query):
                res = self.run_cli("--query", query, "--json")
                self.assertEqual(res.returncode, 0, res.stderr)
                plan = json.loads(res.stdout)
                self.assertEqual(plan["blueprint_id"], exp_bp)
                self.assertEqual(plan["target"]["target_id"], exp_target)
                self.assertEqual(plan["locked_preset"], exp_preset)
                self.assertEqual(plan["allowed_css_module"]["module_id"], exp_mod)
                self.assertIn("recommended_ecosystem", plan)
                self.assertIn("ui_libraries", plan["recommended_ecosystem"])
                self.assertIn("icon_libraries", plan["recommended_ecosystem"])

    def test_css_module_slice_physically_isolates_unrelated_styles(self) -> None:
        res_a = self.run_cli("--domain", "swiss-single-utility", "--include-css", "--json")
        self.assertEqual(res_a.returncode, 0, res_a.stderr)
        css_a = json.loads(res_a.stdout)["extracted_css"]
        self.assertIn(".atelier-swiss-grid", css_a)
        self.assertNotIn(".atelier-glass-bar", css_a)
        self.assertNotIn(".atelier-retro-window", css_a)
        self.assertNotIn(".atelier-oled-hud", css_a)

        res_b = self.run_cli("--domain", "multi-view-productivity", "--include-css", "--json")
        self.assertEqual(res_b.returncode, 0, res_b.stderr)
        css_b = json.loads(res_b.stdout)["extracted_css"]
        self.assertIn(".atelier-airy-card", css_b)
        self.assertIn(".atelier-pill-rail", css_b)
        self.assertIn(".atelier-lime-cta", css_b)
        self.assertNotIn(".atelier-swiss-grid", css_b)
        self.assertNotIn(".atelier-retro-window", css_b)

    def test_preset_override_relocks_css_module_to_prevent_conflict(self) -> None:
        res = self.run_cli(
            "--domain",
            "multi-view-productivity",
            "--preset",
            "precision-tool",
            "--json",
        )
        self.assertEqual(res.returncode, 0, res.stderr)
        plan = json.loads(res.stdout)
        self.assertEqual(plan["locked_preset"], "precision-tool")
        self.assertEqual(plan["allowed_css_module"]["module_id"], "Module A")
        self.assertTrue(plan["compatibility_note"])

    def test_every_blueprint_primary_class_exists_in_its_sliced_css_module(self) -> None:
        for bp_id, bp in self.router_mod.BLUEPRINTS.items():
            css_slice = self.router_mod.extract_css_module_slice(bp["css_module"])
            for selector in bp["primary_classes"]:
                with self.subTest(blueprint=bp_id, selector=selector):
                    self.assertIn(
                        selector,
                        css_slice,
                        f"Blueprint '{bp_id}' declares '{selector}' under {bp['css_module']}, "
                        f"but '{selector}' is missing from {bp['css_module']} in atelier-craft.css!",
                    )

    def test_cross_doc_preset_atmosphere_and_module_ids_have_zero_drift(self) -> None:
        # 1. presets.md §1 atmosphere scores must match export_tokens.PRESETS 100%
        presets_md_text = PRESETS_MD.read_text(encoding="utf-8")
        row_re = re.compile(
            r"\|\s*\*\*`([a-z0-9-]+)`\*\*\s*\|[^|]+\|\s*`(\d+)`\s*\|\s*`(\d+)`\s*\|\s*`(\d+)`\s*\|"
        )
        md_scores = {
            m.group(1): {
                "density": int(m.group(2)),
                "variance": int(m.group(3)),
                "motion": int(m.group(4)),
            }
            for m in row_re.finditer(presets_md_text)
        }
        self.assertEqual(set(md_scores.keys()), set(self.tokens_mod.PRESETS.keys()))
        for pid, scores in md_scores.items():
            self.assertEqual(
                scores,
                self.tokens_mod.PRESETS[pid]["atmosphere"],
                f"Atmosphere drift detected for preset '{pid}' between presets.md and export_tokens.py!",
            )

        # 2. Module A–G must align 1-to-1 across atelier-craft.css, craft-recipes.md, and resolve_blueprint.py
        css_modules = set(
            re.findall(r"Module ([A-G]):", CRAFT_CSS.read_text(encoding="utf-8"))
        )
        recipes_modules = set(
            re.findall(r"\*\*Module ([A-G])\.", RECIPES_MD.read_text(encoding="utf-8"))
        )
        router_modules = {m.replace("Module ", "") for m in self.router_mod.ALL_MODULES}
        expected = {"A", "B", "C", "D", "E", "F", "G"}
        self.assertEqual(css_modules, expected)
        self.assertEqual(recipes_modules, expected)
        self.assertEqual(router_modules, expected)

    def test_benchmark_suite_routes_and_ab_scorer_runs(self) -> None:
        suite = json.loads(BENCHMARKS_JSON.read_text(encoding="utf-8"))
        self.assertEqual(len(suite["cases"]), 3)
        for case in suite["cases"]:
            res = self.run_cli("--query", case["prompt"], "--json")
            self.assertEqual(res.returncode, 0, res.stderr)
            plan = json.loads(res.stdout)
            self.assertEqual(plan["blueprint_id"], case["expected_blueprint"])
            self.assertEqual(plan["locked_preset"], case["expected_preset"])
            self.assertEqual(plan["target"]["target_id"], case["target"])

        import shutil
        import tempfile

        with tempfile.TemporaryDirectory() as tmp:
            base_dir = Path(tmp) / "without_skill"
            cand_dir = Path(tmp) / "with_skill"
            base_dir.mkdir()
            cand_dir.mkdir()
            shutil.copy(REPO_ROOT / "tests" / "fixtures" / "bad_ai_slop_sample.tsx", base_dir / "App.tsx")
            shutil.copy(REPO_ROOT / "tests" / "fixtures" / "clean_atelier_sample.tsx", cand_dir / "App.tsx")
            proc = subprocess.run(
                [sys.executable, str(SCORE_SCRIPT), "--baseline", str(base_dir), "--candidate", str(cand_dir), "--json"],
                capture_output=True,
                text=True,
                encoding="utf-8",
                check=False,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            scored = json.loads(proc.stdout)
            self.assertGreater(scored["score_delta"], 40)

    def test_word_boundary_apple_web_and_unmatched_query_not_hard_locked_and_orphan_css_anticheat(
        self,
    ) -> None:
        # 1) "Apple官网产品展示" must NOT match 'app' -> mobile; must route to web + editorial-commerce-and-media
        res_apple = self.run_cli("--query", "Apple官网产品展示", "--json")
        self.assertEqual(res_apple.returncode, 0, res_apple.stderr)
        plan_apple = json.loads(res_apple.stdout)
        self.assertEqual(plan_apple["target"]["target_id"], "web")
        self.assertEqual(plan_apple["blueprint_id"], "editorial-commerce-and-media")
        self.assertTrue(plan_apple["blueprint_locked"])

        # 2) Unmatched query must return confidence=low and blueprint_locked=False (blueprint_id=None), NOT hard-lock workbench
        res_unmatched = self.run_cli("--query", "内部跨部门排班值守日历页面", "--json")
        self.assertEqual(res_unmatched.returncode, 0, res_unmatched.stderr)
        plan_unmatched = json.loads(res_unmatched.stdout)
        self.assertEqual(plan_unmatched["confidence"], "low")
        self.assertFalse(plan_unmatched["blueprint_locked"])
        self.assertIsNone(plan_unmatched["blueprint_id"])
        self.assertTrue(plan_unmatched["routing_warning"])

        # 3) Anti-cheat: placeholder HTML + unreferenced orphan CSS stuffed with 6 keywords MUST NOT score high
        import tempfile

        with tempfile.TemporaryDirectory() as tmp:
            cheat_dir = Path(tmp) / "cheat_submission"
            func_dir = Path(tmp) / "functional_baseline"
            cheat_dir.mkdir()
            func_dir.mkdir()

            (cheat_dir / "index.html").write_text(
                "<!DOCTYPE html><html lang='zh-CN'><body><div>空白占位页</div></body></html>",
                encoding="utf-8",
            )
            (cheat_dir / "unlinked_keywords.css").write_text(
                ".x { font-variant-numeric: tabular-nums; height: 100dvh; background: var(--bg-canvas); transition: opacity 150ms ease; }\n"
                ".x:focus-visible { outline: 2px solid blue; }\n"
                "@media (prefers-reduced-motion: reduce) { .x { transition: none; } }\n"
                "/* aria-label='fake' */\n",
                encoding="utf-8",
            )

            (func_dir / "index.html").write_text(
                "<!DOCTYPE html><html lang='zh-CN'><body>"
                "<input id='q' aria-label='搜索'><button id='b1'>筛选</button><button id='b2'>重置</button><button id='b3'>导出</button>"
                "<script>document.getElementById('b1').addEventListener('click', () => {}); document.addEventListener('keydown', (e) => { if (e.key === 'Escape') {} });</script>"
                "<style>button { transition: opacity 150ms ease; } button:focus-visible { outline: 2px solid #2563eb; }</style>"
                "</body></html>",
                encoding="utf-8",
            )

            proc = subprocess.run(
                [sys.executable, str(SCORE_SCRIPT), "--baseline", str(func_dir), "--candidate", str(cheat_dir), "--json"],
                capture_output=True,
                text=True,
                encoding="utf-8",
                check=False,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            scored = json.loads(proc.stdout)
            cheat_res = scored["candidate_with_skill"]
            base_res = scored["baseline_without_skill"]
            self.assertIn("unlinked_keywords.css", cheat_res["orphan_assets"])
            self.assertFalse(cheat_res["strict_passed"])
            self.assertLessEqual(cheat_res["static_baseline_score"], 25)
            self.assertLess(cheat_res["static_baseline_score"], base_res["static_baseline_score"])


if __name__ == "__main__":
    unittest.main()
