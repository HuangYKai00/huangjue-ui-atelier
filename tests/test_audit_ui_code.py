import json
import subprocess
import sys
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


if __name__ == "__main__":
    unittest.main()
