import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import check_tasks

HEADER = "| Task | What | Status | Pull requests |\n| --- | --- | --- | --- |\n"
FILE = "# 0002\n\n## Task\n\nDo it.\n\n## Done when\n\nIt is done.\n"


class CheckTasksTest(unittest.TestCase):
    def check(self, register, **files):
        with tempfile.TemporaryDirectory() as temp:
            repo = pathlib.Path(temp)
            (repo / "docs" / "tasks").mkdir(parents=True)
            (repo / "docs" / "tasks.md").write_text(register, encoding="utf-8")
            for name, text in files.items():
                (repo / "docs" / "tasks" / f"{name[1:]}.md").write_text(text, encoding="utf-8")
            return check_tasks.check(repo)

    def test_register_and_files_that_agree_pass(self):
        register = HEADER + "| 0001 | Old | Done | #1 |\n| [0002](tasks/0002.md) | New | In review | #2 |\n"
        self.assertEqual(self.check(register, t0002=FILE), [])

    def test_no_register_passes(self):
        with tempfile.TemporaryDirectory() as temp:
            self.assertEqual(check_tasks.check(pathlib.Path(temp)), [])

    def test_status_column_is_required(self):
        found = self.check("| Task | What |\n| --- | --- |\n| 0001 | Old |\n")
        self.assertIn("no 'Status' column", found[0])

    def test_unknown_status_fails(self):
        found = self.check(HEADER + "| 0001 | Old | Finished | |\n")
        self.assertIn("status of 0001", found[0])

    def test_repeated_task_fails(self):
        row = "| 0001 | Old | Done | |\n"
        self.assertIn("listed twice", self.check(HEADER + row + row)[0])

    def test_unfinished_task_needs_a_file(self):
        found = self.check(HEADER + "| 0001 | New | Planned | |\n")
        self.assertIn("has no docs/tasks/0001.md", found[0])

    def test_finished_task_after_the_first_file_needs_one(self):
        register = HEADER + "| 0002 | A | Done | |\n| 0003 | B | Done | |\n"
        found = self.check(register, t0002=FILE)
        self.assertEqual(len(found), 1)
        self.assertIn("0003", found[0])

    def test_file_needs_its_sections_and_a_row(self):
        found = self.check(HEADER, t0002="# 0002\n")
        self.assertEqual(len(found), 3)

    def test_done_task_has_no_open_box(self):
        text = FILE + "\n## To check\n\n- [ ] In game\n"
        self.assertIn("open boxes", self.check(HEADER + "| 0002 | A | Done | |\n", t0002=text)[0])
        self.assertEqual(self.check(HEADER + "| 0002 | A | In review | |\n", t0002=text), [])
        ticked = text.replace("[ ]", "[x]")
        self.assertEqual(self.check(HEADER + "| 0002 | A | Done | |\n", t0002=ticked), [])


if __name__ == "__main__":
    unittest.main()
