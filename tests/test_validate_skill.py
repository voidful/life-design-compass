from __future__ import annotations

import importlib.util
import json
import re
from datetime import date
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

    def test_compatibility_lives_in_metadata(self) -> None:
        meta = MODULE.parse_frontmatter((ROOT / "SKILL.md").read_text(encoding="utf-8"))
        self.assertNotIn("compatibility", meta)
        self.assertTrue(meta["metadata"]["compatibility"])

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

    def test_copyable_return_examples_keep_the_same_dates_across_years(self) -> None:
        cards = []
        for filename in ("README.md", "templates/return-card.md"):
            text = (ROOT / filename).read_text(encoding="utf-8")
            example = text.split("```text", 1)[1].split("```", 1)[0]
            dates = [date.fromisoformat(d) for d in re.findall(r"\d{4}-\d{2}-\d{2}", example)]
            self.assertEqual(len(dates), 2)
            self.assertLess(dates[0].year, dates[1].year)
            self.assertIn("待定", text)
            cards.append(dates)
        self.assertEqual(cards[0], cards[1])

    def test_card_and_return_scenarios(self) -> None:
        text = (ROOT / "templates/return-card.md").read_text(encoding="utf-8")
        for term in ("48 小時", "回顧日", "尚未觀察", "沒開始", "想停下"):
            self.assertIn(term, text)
        cases = json.loads((ROOT / "evals/evals.json").read_text(encoding="utf-8"))
        self.assertEqual({case["id"] for case in cases if case["id"].startswith("return-")},
                         {"return-small-step", "return-partial", "return-not-started",
                          "return-stop", "return-missing"})

    def test_private_card_is_excluded_from_archive_and_validation(self) -> None:
        from tempfile import TemporaryDirectory
        from zipfile import ZipFile
        import shutil
        import subprocess
        import sys

        with TemporaryDirectory() as tmp:
            root = Path(tmp) / ROOT.name
            shutil.copytree(ROOT, root, ignore=shutil.ignore_patterns(".git", ".private", "dist",
                                                                     "*.local.*", "__pycache__"))
            for rel in [".private/私人.md", "templates/try.local.md", "try.local.yaml", "try.local.yml"]:
                path = root / rel
                path.parent.mkdir(exist_ok=True)
                path.write_text("[private-example](missing-file)", encoding="utf-8")
            self.assertEqual(MODULE.validate(root), [])
            subprocess.run([sys.executable, "-I", "scripts/package_skill.py"], cwd=root,
                           check=True, capture_output=True)
            with ZipFile(next((root / "dist").glob("*.zip"))) as archive:
                self.assertIn(f"{root.name}/templates/return-card.md", archive.namelist())
                for name in archive.namelist():
                    self.assertNotIn(".private/", name)
                    self.assertNotIn(".local.", name)


if __name__ == "__main__":
    unittest.main()
