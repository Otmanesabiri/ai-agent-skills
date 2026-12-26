import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import validate_repo  # noqa: E402


class ValidateRepoTests(unittest.TestCase):
    def setUp(self) -> None:
        validate_repo.errors.clear()
        validate_repo.warnings.clear()

    def test_frontmatter_parses_folded_description_and_version(self) -> None:
        text = (
            "---\n"
            "name: sample-skill\n"
            "description: >\n"
            "  Use for sample testing when needed.\n"
            "  Skip for trivial edits.\n"
            "metadata:\n"
            "  author: Otmane Sabiri\n"
            '  version: "2026.12.25"\n'
            "---\n"
            "# Sample\n"
        )
        fm = validate_repo.frontmatter(text)
        self.assertEqual(fm["name"], "sample-skill")
        self.assertEqual(
            fm["description"],
            "Use for sample testing when needed. Skip for trivial edits.",
        )
        self.assertEqual(fm["version"], "2026.12.25")
        self.assertNotIn("top_level_version", fm)

    def test_duplicate_list_numbers_detected(self) -> None:
        md = "1. First\n2. Second\n2. Oops duplicate\n"
        validate_repo.check_duplicate_list_numbers("demo", md)
        self.assertEqual(len(validate_repo.errors), 1)
        self.assertIn("repeats ordered list number `2.`", validate_repo.errors[0])

    def test_duplicate_list_numbers_ignores_code_blocks(self) -> None:
        md = "```markdown\n1. One\n1. One\n```\n"
        validate_repo.check_duplicate_list_numbers("demo", md)
        self.assertEqual(validate_repo.errors, [])

    def test_broken_reference_link_detected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            skill_dir = Path(tmp)
            (skill_dir / "references").mkdir()
            (skill_dir / "references" / "example.md").write_text("# ok\n", encoding="utf-8")
            md = "See [example](references/example.md) and [missing](references/nope.md)."
            validate_repo.check_reference_links("demo", skill_dir, md)
            self.assertEqual(len(validate_repo.errors), 1)
            self.assertIn("references/nope.md", validate_repo.errors[0])

    def test_npm_files_covers_directories_and_files(self) -> None:
        files = ["index.js", "assets/", "skills/"]
        self.assertTrue(validate_repo._npm_files_covers(files, "./assets/icon.png"))
        self.assertTrue(validate_repo._npm_files_covers(files, "index.js"))
        self.assertFalse(validate_repo._npm_files_covers(files, "scripts/validate_repo.py"))

    def test_full_repository_validation_passes(self) -> None:
        rc = validate_repo.main()
        self.assertEqual(rc, 0, f"Unexpected errors: {validate_repo.errors}")
        self.assertEqual(validate_repo.warnings, [], f"Unexpected warnings: {validate_repo.warnings}")


if __name__ == "__main__":
    unittest.main()
