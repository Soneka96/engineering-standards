"""The Python check finds missing comments, crowded files and mismatched names."""
import importlib.util
import subprocess
import tempfile
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location("check_python", Path(__file__).resolve().parents[1] / "check_python.py")
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)


class CheckPythonTests(unittest.TestCase):
    def problems(self, files):
        with tempfile.TemporaryDirectory() as tmp:
            for name, text in files.items():
                path = Path(tmp) / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8")
            return checker.check(Path(tmp).resolve())

    def test_git_ignores_local_scripts_but_checks_tracked_and_visible_files(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            (root / ".gitignore").write_text("local/\ntracked.py\n", encoding="utf-8")
            (root / "local").mkdir()
            (root / "local" / "ignored.py").write_text("def broken(:\n", encoding="utf-8")
            for name in ("tracked.py", "visible.py", "deleted.py"):
                (root / name).write_text("def f(): pass\n", encoding="utf-8")
            subprocess.run(["git", "add", "-f", "tracked.py", "deleted.py"], cwd=root, check=True)
            (root / "deleted.py").unlink()
            self.assertEqual(checker.check(root), [
                "tracked.py:1: f has no doc string (STYLE-001)",
                "visible.py:1: f has no doc string (STYLE-001)",
            ])

    def test_private_and_nested_functions_need_a_comment(self):
        found = self.problems({"a.py": 'def _read():\n    def inner():\n        pass\n'})
        self.assertEqual(len(found), 2)

    def test_two_classes_in_one_file_are_refused_but_enums_may_share(self):
        two = 'class A:\n    """a"""\n\n\nclass B:\n    """b"""\n'
        enums = 'class A(Enum):\n    """a"""\n\n\nclass B(Enum):\n    """b"""\n'
        self.assertIn("holds 2 classes", self.problems({"a.py": two})[0])
        self.assertEqual(self.problems({"enums.py": enums}), [])

    def test_a_file_is_named_after_its_class_and_may_leave_out_the_folder_word(self):
        body = 'class {}:\n    """x"""\n'
        self.assertEqual(self.problems({"chapters/mage.py": body.format("MageChapter")}), [])
        self.assertEqual(self.problems({"curseforge/projects.py": body.format("CurseForgeProjects")}), [])
        self.assertIn("not named after", self.problems({"curseforge/client.py": body.format("CurseForge")})[0])

    def test_test_methods_overrides_and_inherited_methods_need_no_comment(self):
        base = 'class Base:\n    """b"""\n\n    def run(self):\n        """Runs."""\n'
        child = 'from base import Base\n\n\nclass Child(Base):\n    """c"""\n\n    def run(self):\n        pass\n'
        test = 'class XTests:\n    """x"""\n\n    def setUp(self):\n        pass\n\n    def test_it(self):\n        pass\n'
        self.assertEqual(self.problems({"base.py": base, "child.py": child, "tests/test_x.py": test}), [])

    def test_every_dataclass_field_needs_a_comment(self):
        head = '@dataclass\nclass A:\n    """a"""\n\n'
        found = self.problems({"a.py": head + "    x: int\n    y: int  # why\n    # also why\n    z: int\n"})
        self.assertEqual(found, ["a.py:5: A.x has no comment (STYLE-001)"])


    def test_generated_folder_names_are_skipped_only_at_the_root(self):
        bare = 'def f():\n    pass\n'
        self.assertEqual(self.problems({"cache/a.py": bare, "build/b.py": bare, "src/.venv/c.py": bare}), [])
        self.assertEqual(len(self.problems({"src/features/cache/reader.py": bare})), 1)

    def test_a_class_starting_with_test_matches_its_own_file(self):
        self.assertEqual(self.problems({"test_result.py": 'class TestResult:\n    """x"""\n'}), [])

    def test_a_parent_is_found_through_its_import(self):
        base = 'class Base:\n    """b"""\n\n    def __init__(self):\n        """Makes it."""\n'
        other = 'class Base:\n    """b"""\n'
        child = 'class Child(Base):\n    """c"""\n\n    def __init__(self):\n        pass\n'
        files = {"a/base.py": base, "b/base.py": other, "child.py": "from a.base import Base\n\n\n" + child}
        self.assertEqual(self.problems(files), [])
        files["child.py"] = "from b.base import Base\n\n\n" + child
        self.assertEqual(len(self.problems(files)), 1)
        exported = {"src/pkg/__init__.py": "from .base import Base\n", "src/pkg/base.py": base,
                    "child.py": "import pkg\n\n\n" + child.replace("(Base)", "(pkg.Base)")}
        self.assertEqual(self.problems(exported), [])

    def test_a_nested_helper_named_like_a_test_needs_a_comment(self):
        code = 'class XTests:\n    """x"""\n\n    def test_a(self):\n        def test_input():\n            pass\n'
        self.assertEqual(len(self.problems({"tests/test_x.py": code})), 1)

    def test_a_field_comment_is_a_real_comment_on_or_above_the_field(self):
        head = '@dataclass\nclass Row:\n    """r"""\n\n'
        self.assertEqual(len(self.problems({"row.py": head + '    marker: str = "#"\n'})), 1)
        multiline = head + '    items: list = field(  # the items\n        default_factory=list\n    )\n'
        self.assertEqual(self.problems({"row.py": multiline}), [])

    def test_a_nested_class_counts_as_a_second_class(self):
        code = 'class Outer:\n    """o"""\n\n    class Inner:\n        """i"""\n'
        self.assertIn("holds 2 classes", self.problems({"outer.py": code})[0])

    def test_a_single_enum_is_named_after_its_class_outside_the_constants_folder(self):
        status = 'class Status(Enum):\n    """s"""\n'
        self.assertIn("not named after", self.problems({"unrelated.py": status})[0])
        self.assertEqual(self.problems({"status.py": status, "core/constants/economy.py": status}), [])
        enumerator = status.replace("(Enum)", "(Enumerator)")
        self.assertIn("not named after", self.problems({"core/constants/economy.py": enumerator})[0])
    def test_the_java_hook_files_are_not_the_projects_code(self):
        bare = 'def f():\n    pass\n'
        self.assertEqual(self.problems({"gradle/standards/pre_commit.py": bare}), [])
        self.assertEqual(len(self.problems({"gradle/other.py": bare})), 1)

    def test_an_enum_built_on_a_project_enum_is_still_an_enum(self):
        code = 'class Named(Enum):\n    """n"""\n\n\nclass Color(Named):\n    """c"""\n'
        self.assertEqual(self.problems({"kinds.py": code}), [])

    def test_a_standard_library_import_is_not_taken_for_a_project_file(self):
        mine = 'class Handler:\n    """h"""\n\n    def emit(self):\n        """e"""\n'
        sub = 'from logging import Handler\n\n\nclass Mine(Handler):\n    """m"""\n\n    def emit(self):\n        pass\n'
        found = self.problems({"pkg/logging.py": mine, "mine.py": sub})
        self.assertIn("mine.py:7: emit has no doc string (STYLE-001)", found)

    def test_a_script_folder_neighbour_wins_over_the_standard_library_name(self):
        base = 'class Base:\n    """b"""\n\n    def run(self):\n        """r"""\n'
        sub = 'from queue import Base\n\n\nclass Sub(Base):\n    """s"""\n\n    def run(self):\n        pass\n'
        files = {"tools/queue.py": base, "tools/sub.py": sub}
        self.assertEqual([p for p in self.problems(files) if "run has" in p], [])
        files["tools/__init__.py"] = ""
        self.assertIn("tools/sub.py:7: run has no doc string (STYLE-001)", self.problems(files))


if __name__ == "__main__":
    unittest.main()
