import importlib.util
import re
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location("check_docs", ROOT / "tooling/check_docs.py")
check_docs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(check_docs)

VALID = """# Changelog

## Unreleased

### Fixed

- The app no longer closes when the network drops.

## 1.0.0 - 2026-01-31

### Added

- Export a report as CSV.
"""


class ChangelogTests(unittest.TestCase):
    def test_valid_changelog_passes(self):
        self.assertEqual(check_docs.check_changelog(VALID), [])

    def test_the_documented_example_passes(self):
        text = (ROOT / "generic/documentation.md").read_text(encoding="utf-8")
        example = re.search(r"```markdown\n(.*?)```", text, re.S)[1]
        # The example is one section of a longer changelog, not a first release.
        self.assertEqual(check_docs.check_changelog(example + "\n## 0.1.0 - 2026-01-01\n"), [])

    def test_each_break_is_reported(self):
        long_entry = "- " + "word " * 10 + "\n  " + "word " * 11
        for label, text in {
            "section": "## [0.5.5] - Released\n",
            "group": "## Unreleased\n### Deployment\n## 1.0.0 - 2026-01-31\n",
            "length": "## Unreleased\n### Added\n" + long_entry,
            "first release": "## 1.0.0 - 2026-01-31\n### Fixed\n- A crash.\n",
        }.items():
            with self.subTest(label):
                self.assertTrue(check_docs.check_changelog(text))


class EntryPointTests(unittest.TestCase):
    def problems(self, files):
        with tempfile.TemporaryDirectory() as tmp:
            for name, content in files.items():
                path = Path(tmp) / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8")
            return check_docs.check_entry_points(Path(tmp))

    def setUp(self):
        self.files = {
            "ai/standards/generic/answers.md": "Answers\n",
            "AGENTS.md": "# Agents\n\n@ai/standards/generic/answers.md\n",
            "CLAUDE.md": "# Claude\n\n@AGENTS.md\n",
        }

    def test_both_imports_pass(self):
        self.assertEqual(self.problems(self.files), [])

    def test_a_link_instead_of_an_import_is_reported(self):
        self.files["CLAUDE.md"] = "Read [AGENTS.md](AGENTS.md).\n"
        self.files["AGENTS.md"] = "[Answers](ai/standards/generic/answers.md)\n"
        found = self.problems(self.files)
        self.assertEqual(len(found), 2)

    def test_an_import_inside_a_code_block_does_not_count(self):
        self.files["CLAUDE.md"] = "```\n@AGENTS.md\n```\n"
        self.assertEqual(len(self.problems(self.files)), 1)

    def test_no_claude_file_needs_no_import_of_the_index(self):
        del self.files["CLAUDE.md"]
        self.assertEqual(self.problems(self.files), [])

    def test_a_project_without_the_answer_rules_is_not_checked(self):
        self.assertEqual(self.problems({"AGENTS.md": "# Agents\n", "CLAUDE.md": "Notes\n"}), [])

    def test_this_repository_loads_its_own_answer_rules(self):
        self.assertEqual(check_docs.check_entry_points(ROOT), [])

if __name__ == "__main__":
    unittest.main()
