"""The commit hook formats only what is committed and never touches half-staged files."""
import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def load(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / f"tooling/hooks/{name}.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


hook, install = load("pre_commit"), load("install")
UPPER = "import pathlib,sys\nfor f in sys.argv[1].split(','): p=pathlib.Path(f); p.write_text(p.read_text().upper())"
ADAPTER = {"suffix": ".java", "format": [sys.executable, "-c", UPPER, "{files}"], "check": [sys.executable, "-c", ""]}


class Repo(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.git("init", "-q")
        self.git("config", "core.autocrlf", "false")

    def git(self, *args):
        return subprocess.run(["git", "-C", str(self.root), *args], capture_output=True, text=True, check=True).stdout

    def write(self, name, text):
        (self.root / name).write_text(text)


class PreCommitTests(Repo):
    def test_formats_and_restages_only_staged_java_files(self):
        self.write("A.java", "a\n")
        self.write("B.java", "b\n")
        self.write("note.md", "n\n")
        self.git("add", "A.java", "note.md")
        self.assertEqual(hook.main(self.root, ADAPTER), 0)
        self.assertEqual(self.git("show", ":A.java"), "A\n")
        self.assertEqual((self.root / "B.java").read_text(), "b\n")
        self.assertEqual((self.root / "note.md").read_text(), "n\n")

    def test_many_files_are_formatted_in_batches(self):
        hook.LIMIT, limit = 1, hook.LIMIT
        self.addCleanup(setattr, hook, "LIMIT", limit)
        for name in ("A.java", "B.java"):
            self.write(name, "x\n")
        self.git("add", ".")
        self.assertEqual(hook.main(self.root, ADAPTER), 0)
        self.assertEqual(self.git("show", ":A.java") + self.git("show", ":B.java"), "X\nX\n")

    def test_blocks_a_half_staged_file_without_changing_it(self):
        self.write("A.java", "staged\n")
        self.git("add", "A.java")
        self.write("A.java", "staged\nmore\n")
        self.assertEqual(hook.main(self.root, ADAPTER), 1)
        self.assertEqual((self.root / "A.java").read_text(), "staged\nmore\n")
        self.assertEqual(self.git("show", ":A.java"), "staged\n")

    def test_a_failing_check_blocks_the_commit(self):
        self.write("A.java", "a\n")
        self.git("add", "A.java")
        failing = dict(ADAPTER, check=[sys.executable, "-c", "raise SystemExit(1)"])
        self.assertEqual(hook.main(self.root, failing), 1)

    def test_nothing_to_format_passes_without_running_tools(self):
        self.write("note.md", "n\n")
        self.git("add", "note.md")
        self.assertEqual(hook.main(self.root, dict(ADAPTER, format=["missing-tool"])), 0)


class CommandTests(Repo):
    def test_a_files_list_argument_becomes_one_argument_for_each_file(self):
        filled = hook.arguments(self.root, ["tool", "{files...}"], ["a.py", "b.py"])
        self.assertEqual(filled, ["tool", "a.py", "b.py"])

    def test_excluded_folders_are_left_alone(self):
        (self.root / "ai").mkdir()
        self.write("ai/x.py", "x\n")
        self.git("add", ".")
        adapter = {"suffix": ".py", "exclude": ["ai/"], "format": ["missing-tool"], "check": ["missing-tool"]}
        self.assertEqual(hook.main(self.root, adapter), 0)

    def test_the_second_check_does_not_run_after_the_first_fails(self):
        marker = "import pathlib; pathlib.Path('ran').write_text('x')"
        commands = [[sys.executable, "-c", "raise SystemExit(1)"], [sys.executable, "-c", marker]]
        self.assertEqual(hook.run(self.root, commands, []), 1)
        self.assertFalse((self.root / "ran").exists())


class InstallTests(Repo):
    def setUp(self):
        super().setUp()
        ref = subprocess.run(["git", "-C", str(ROOT), "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
        self.write(".engineering-standards.json", json.dumps({"ref": ref}))

    def test_keeps_a_hook_it_did_not_write(self):
        (self.root / ".git/hooks/pre-commit").write_text("#!/bin/sh\necho mine\n")
        with self.assertRaises(SystemExit):
            install.install(self.root, ROOT)
        self.assertIn("mine", (self.root / ".git/hooks/pre-commit").read_text())

    def test_check_reports_an_edited_copy(self):
        install.install(self.root, ROOT)
        install.check(self.root, ROOT)
        self.write("gradle/standards/adapter.json", "{}")
        with self.assertRaises(SystemExit):
            install.check(self.root, ROOT)

    def test_a_python_profile_gets_the_python_adapter(self):
        ref = json.loads((self.root / ".engineering-standards.json").read_text())["ref"]
        self.write(".engineering-standards.json", json.dumps({"ref": ref, "modules": ["profiles/python-tool.md"]}))
        install.install(self.root, ROOT)
        install.check(self.root, ROOT)
        adapter = json.loads((self.root / ".standards-hooks/adapter.json").read_text())
        self.assertEqual(adapter["suffix"], ".py")
        self.assertIn(".standards-hooks/pre_commit.py", (self.root / ".git/hooks/pre-commit").read_text())


if __name__ == "__main__":
    unittest.main()
