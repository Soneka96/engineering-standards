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
        self.ref = ref
        self.select("profiles/java-neoforge.md")

    def select(self, *modules):
        self.write(".engineering-standards.json", json.dumps({"ref": self.ref, "modules": list(modules)}))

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
        self.select("profiles/python-tool.md")
        install.install(self.root, ROOT)
        install.check(self.root, ROOT)
        adapter = json.loads((self.root / ".standards-hooks/adapter.json").read_text())
        self.assertEqual(adapter["suffix"], ".py")
        self.assertIn(".standards-hooks/pre_commit.py", (self.root / ".git/hooks/pre-commit").read_text())

    def test_two_profiles_get_both_hooks(self):
        self.select("profiles/java-neoforge.md", "profiles/python-tool.md")
        install.install(self.root, ROOT)
        install.check(self.root, ROOT)
        script = (self.root / ".git/hooks/pre-commit").read_text()
        self.assertIn("gradle/standards/pre_commit.py", script)
        self.assertIn(".standards-hooks/pre_commit.py", script)

    def test_a_profile_without_an_adapter_installs_nothing(self):
        self.select("profiles/flutter.md")
        with self.assertRaises(SystemExit):
            install.install(self.root, ROOT)
        self.assertFalse((self.root / ".git/hooks/pre-commit").exists())

    def test_java_rule_files_without_the_profile_still_get_the_java_hook(self):
        self.select("languages/java.md", "frameworks/neoforge.md")
        install.install(self.root, ROOT)
        self.assertTrue((self.root / "gradle/standards/pre_commit.py").is_file())

    def test_a_recorded_commit_that_differs_from_a_pinned_one_is_refused(self):
        lock = self.root / "ai/standards.lock.json"
        lock.parent.mkdir()
        lock.write_text(json.dumps({"ref": self.ref, "commit": "0" * 40}))
        with self.assertRaises(SystemExit):
            install.install(self.root, ROOT)
        lock.write_text(json.dumps({"ref": "main", "commit": self.ref}))
        with self.assertRaises(SystemExit):
            install.install(self.root, ROOT)
        lock.write_text(json.dumps({"ref": self.ref, "commit": self.ref}))
        install.install(self.root, ROOT)

    def test_the_python_hook_leaves_the_java_hook_files_alone(self):
        adapter = json.loads((ROOT / "tooling/hooks/python.json").read_text())
        self.assertEqual(hook.wanted(adapter, ["gradle/standards/pre_commit.py", "a.py"]), ["a.py"])


class CheckAllTests(Repo):
    def test_all_checks_tracked_files_and_rewrites_none(self):
        self.write("A.java", "a\n")
        self.git("add", ".")
        adapter = dict(ADAPTER, verify=[sys.executable, "-c", "raise SystemExit(1)"])
        self.assertEqual(hook.main(self.root, adapter, everything=True), 1)
        self.assertEqual((self.root / "A.java").read_text(), "a\n")
        passing = dict(ADAPTER, verify=[sys.executable, "-c", ""])
        self.assertEqual(hook.main(self.root, passing, everything=True), 0)

    def test_mypy_gets_a_target_only_when_the_project_names_none(self):
        command = ["mypy", "{mypy_target}"]
        self.assertEqual(hook.arguments(self.root, command, []), ["mypy", "."])
        self.write("pyproject.toml", "[tool.mypy]\nstrict = true\n")
        self.assertEqual(hook.arguments(self.root, command, []), ["mypy", "."])
        self.write("pyproject.toml", '[tool.mypy]\nfiles = ["src"]\n')
        self.assertEqual(hook.arguments(self.root, command, []), ["mypy"])

    def test_mypy_leaves_the_java_hook_out_with_or_without_a_target(self):
        command = ["mypy", "{mypy_target}"]
        (self.root / "gradle/standards").mkdir(parents=True)
        excluded = ["--exclude", "gradle/standards/"]
        self.assertEqual(hook.arguments(self.root, command, []), ["mypy", ".", *excluded])
        self.write("pyproject.toml", '[tool.mypy]\nfiles = "."\n')
        self.assertEqual(hook.arguments(self.root, command, []), ["mypy", *excluded])

    def test_the_hook_script_tells_mypy_to_leave_it_alone(self):
        # A target such as "**/*.py" reaches the Java hook even with --exclude.
        source = (ROOT / "tooling/hooks/pre_commit.py").read_text(encoding="utf-8")
        self.assertIn("\n# mypy: ignore-errors\n", source)


if __name__ == "__main__":
    unittest.main()
