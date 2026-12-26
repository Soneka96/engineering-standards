"""The Python check finds missing comments, crowded files and mismatched names."""
import importlib.util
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
        child = 'class Child(Base):\n    """c"""\n\n    def run(self):\n        pass\n'
        test = 'class XTests:\n    """x"""\n\n    def setUp(self):\n        pass\n\n    def test_it(self):\n        pass\n'
        self.assertEqual(self.problems({"base.py": base, "child.py": child, "tests/test_x.py": test}), [])

    def test_every_dataclass_field_needs_a_comment(self):
        head = '@dataclass\nclass A:\n    """a"""\n\n'
        found = self.problems({"a.py": head + "    x: int\n    y: int  # why\n    # also why\n    z: int\n"})
        self.assertEqual(found, ["a.py:5: A.x has no comment (STYLE-001)"])


if __name__ == "__main__":
    unittest.main()
