#!/usr/bin/env python3
"""Check the task register and the task files (GIT-005, GIT-010)."""
import argparse
import re
import sys
from pathlib import Path

REGISTER = Path("docs/tasks.md")
FOLDER = Path("docs/tasks")
STATUSES = ("Planned", "In progress", "In review", "Done", "Dropped")
FINISHED = {"Done", "Dropped"}
NEEDED = ("## Task", "## Done when")
ID = re.compile(r"\[?(\d{4})\b")


def cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def rows(register: str) -> tuple[list[str], dict[str, str]]:
    """The problems of the register's tables, and the status of each task."""
    problems: list[str] = []
    found: dict[str, str] = {}
    column = None
    for number, line in enumerate(register.splitlines(), 1):
        if not line.lstrip().startswith("|"):
            column = None
            continue
        values = cells(line)
        if values[0] == "Task":
            column = values.index("Status") if "Status" in values else None
            if column is None:
                problems.append(f"{number}: the table has no 'Status' column")
            continue
        task = ID.match(values[0])
        if not task or column is None:
            continue
        status = values[column] if column < len(values) else ""
        if status not in STATUSES:
            problems.append(f"{number}: status of {task[1]} must be one of {', '.join(STATUSES)}")
        if task[1] in found:
            problems.append(f"{number}: task {task[1]} is listed twice")
        found[task[1]] = status
    return problems, found


def open_boxes(text: str) -> int:
    section, count = "", 0
    for line in text.splitlines():
        if line.startswith("## "):
            section = line.rstrip()
        elif section == "## To check" and line.lstrip().startswith("- [ ]"):
            count += 1
    return count


def check(repo: Path) -> list[str]:
    register = repo / REGISTER
    if not register.is_file():
        return []
    problems, tasks = rows(register.read_text(encoding="utf-8"))
    problems = [f"{REGISTER.as_posix()}:{problem}" for problem in problems]
    files = {path.stem: path for path in sorted((repo / FOLDER).glob("[0-9][0-9][0-9][0-9].md"))}
    # Tasks finished before the first task file are from before the project adopted them.
    first = min(files, default=None)
    for task, status in tasks.items():
        required = status not in FINISHED or (first is not None and task >= first)
        if required and task not in files:
            problems.append(f"{REGISTER.as_posix()}: task {task} has no {FOLDER.as_posix()}/{task}.md")
    for task, path in files.items():
        name = path.relative_to(repo).as_posix()
        text = path.read_text(encoding="utf-8")
        headings = {line.rstrip() for line in text.splitlines()}
        problems += [f"{name}: missing '{heading}'" for heading in NEEDED if heading not in headings]
        if task not in tasks:
            problems.append(f"{name}: task {task} is not in {REGISTER.as_posix()}")
        elif tasks[task] == "Done" and open_boxes(text):
            problems.append(f"{name}: task {task} is 'Done' with open boxes under '## To check'")
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path("."))
    found = check(parser.parse_args(argv).repo)
    print("\n".join(found) if found else "OK: tasks follow GIT-005 and GIT-010")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
