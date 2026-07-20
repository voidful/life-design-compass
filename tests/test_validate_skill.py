from __future__ import annotations

import importlib.util
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "scripts" / "validate_skill.py"
SPEC = importlib.util.spec_from_file_location("validate_skill", MODULE_PATH)
assert SPEC and SPEC.loader
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class SkillValidationTest(unittest.TestCase):
    def test_skill_is_valid(self) -> None:
        self.assertEqual(MODULE.validate(ROOT), [])

    def test_frontmatter_name_matches_directory(self) -> None:
        text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        meta = MODULE.parse_frontmatter(text)
        self.assertEqual(meta["name"], ROOT.name)

    def test_eval_suite_is_present(self) -> None:
        eval_path = ROOT / "evals" / "evals.json"
        self.assertTrue(eval_path.is_file())
        self.assertGreater(eval_path.stat().st_size, 500)

    def test_manifest_covers_payload(self) -> None:
        manifest = json.loads((ROOT / "MANIFEST.json").read_text(encoding="utf-8"))
        expected = {
            path.relative_to(ROOT).as_posix()
            for path in MODULE.payload_files(ROOT, include_manifest=False)
        }
        self.assertEqual(set(manifest["files"]), expected)

    def test_locale_is_zh_tw(self) -> None:
        text = (ROOT / "SKILL.md").read_text(encoding="utf-8")
        meta = MODULE.parse_frontmatter(text)
        self.assertEqual(meta["metadata"]["languages"], "zh-TW")
        self.assertIn("正體中文（臺灣）", text)


if __name__ == "__main__":
    unittest.main()
