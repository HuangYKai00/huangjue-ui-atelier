import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPT_PATH = REPO_ROOT / "huangjue-ui-atelier" / "scripts" / "export_tokens.py"


def _load_export_tokens():
    spec = importlib.util.spec_from_file_location("export_tokens", SCRIPT_PATH)
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod
EXPECTED_PRESETS = {
    "precision-tool",
    "frosted-airy",
    "tactile-control",
    "dense-cockpit",
    "immersive-void",
    "editorial-narrative",
    "industrial-hud",
    "retro-nostalgic",
}


class ExportTokensCliTests(unittest.TestCase):
    def run_cli(self, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(SCRIPT_PATH), *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            check=False,
        )

    def test_list_presets_human_and_json(self) -> None:
        res_text = self.run_cli("--list")
        self.assertEqual(res_text.returncode, 0, res_text.stderr)
        for preset_id in EXPECTED_PRESETS:
            self.assertIn(preset_id, res_text.stdout)

        res_json = self.run_cli("--list", "--json")
        self.assertEqual(res_json.returncode, 0, res_json.stderr)
        payload = json.loads(res_json.stdout)
        self.assertIn("presets", payload)
        ids = {item["id"] for item in payload["presets"]}
        self.assertEqual(ids, EXPECTED_PRESETS)

    def test_all_presets_and_formats_succeed(self) -> None:
        formats = ("css", "tailwind", "json", "client")
        for preset in EXPECTED_PRESETS:
            for fmt in formats:
                with self.subTest(preset=preset, fmt=fmt):
                    res = self.run_cli("--preset", preset, "--format", fmt)
                    self.assertEqual(res.returncode, 0, res.stderr)
                    self.assertTrue(res.stdout.strip())
                    self.assertNotIn("#000000", res.stdout.upper())
                    if fmt == "json":
                        parsed = json.loads(res.stdout)
                        self.assertEqual(parsed["preset"]["id"], preset)
                        self.assertIn("light", parsed["color"])
                        self.assertIn("dark", parsed["color"])

    def test_preset_aliases_resolve_cleanly(self) -> None:
        res = self.run_cli("--preset", "fluid-consumer", "--format", "json")
        self.assertEqual(res.returncode, 0, res.stderr)
        parsed = json.loads(res.stdout)
        self.assertEqual(parsed["preset"]["id"], "frosted-airy")
        self.assertIn("optional_pastel_surfaces", parsed["color"])

    def test_custom_accent_override_and_pure_black_rejection(self) -> None:
        ok = self.run_cli("--preset", "precision-tool", "--format", "css", "--accent", "#0F766E")
        self.assertEqual(ok.returncode, 0, ok.stderr)
        self.assertIn("#0F766E", ok.stdout.upper())

        pure_black = self.run_cli("--preset", "precision-tool", "--accent", "#000000")
        self.assertEqual(pure_black.returncode, 2)

        bad_hex = self.run_cli("--preset", "precision-tool", "--accent", "not-a-color")
        self.assertEqual(bad_hex.returncode, 2)

        bad_preset = self.run_cli("--preset", "unknown-style")
        self.assertEqual(bad_preset.returncode, 2)

    def test_output_file_creation(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            out_file = Path(tmpdir) / "tokens" / "theme.css"
            res = self.run_cli(
                "--preset",
                "tactile-control",
                "--format",
                "css",
                "--output",
                str(out_file),
            )
            self.assertEqual(res.returncode, 0, res.stderr)
            self.assertTrue(out_file.is_file())
            content = out_file.read_text(encoding="utf-8")
            self.assertIn(":root", content)
            self.assertIn("tabular-nums", content)

    def test_all_16_preset_palettes_and_custom_accents_meet_wcag_aa_contrast(self) -> None:
        mod = _load_export_tokens()
        for pid, preset in mod.PRESETS.items():
            for mode in ("palette_light", "palette_dark"):
                pal = preset[mode]
                btn_cr = mod._contrast_ratio(pal["accent_primary"], pal["accent_foreground"])
                txt_cr = mod._contrast_ratio(pal["bg_surface"], pal["text_primary"])
                sub_cr = mod._contrast_ratio(pal["bg_surface"], pal["text_secondary"])
                with self.subTest(preset=pid, mode=mode):
                    self.assertGreaterEqual(
                        btn_cr,
                        4.5,
                        f"{pid}.{mode} button contrast {btn_cr:.2f}:1 ({pal['accent_primary']}/{pal['accent_foreground']}) < 4.5:1",
                    )
                    self.assertGreaterEqual(txt_cr, 7.0)
                    self.assertGreaterEqual(sub_cr, 4.5)
                    for bg_key in ("bg_canvas", "bg_surface", "bg_elevated"):
                        muted_cr = mod._contrast_ratio(pal[bg_key], pal["text_muted"])
                        self.assertGreaterEqual(
                            muted_cr,
                            4.5,
                            f"{pid}.{mode} text_muted ({pal['text_muted']}) on {bg_key} ({pal[bg_key]}) contrast {muted_cr:.2f}:1 < 4.5:1",
                        )

        for pname, pvals in mod.OPTIONAL_PASTEL_SURFACES.items():
            pastel_cr = mod._contrast_ratio(pvals["bg"], pvals["ink"])
            self.assertGreaterEqual(pastel_cr, 5.5, f"Pastel {pname} contrast {pastel_cr:.2f}:1 < 5.5:1")

        # Verify _pick_foreground achieves >= 4.5:1 even on tricky mid-luminance custom accents (incl. #999999 and #777777)
        for custom_hex in ("#16A34A", "#FF5500", "#8B6CFB", "#0284C7", "#FACC15", "#1D4ED8", "#999999", "#777777"):
            resolved = mod._resolve_preset("precision-tool", custom_hex)
            fg = resolved["palette_light"]["accent_foreground"]
            self.assertGreaterEqual(mod._contrast_ratio(custom_hex, fg), 4.5)


if __name__ == "__main__":
    unittest.main()
