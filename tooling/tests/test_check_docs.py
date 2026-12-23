import importlib.util
import re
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
        text = (ROOT / "workflows/documentation.md").read_text(encoding="utf-8")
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


if __name__ == "__main__":
    unittest.main()
