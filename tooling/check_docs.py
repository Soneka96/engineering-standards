#!/usr/bin/env python3
"""Check changelogs (DOC-005, DOC-006) and that agent entry points load themselves (DOC-008)."""
import argparse
import re
import sys
from pathlib import Path

GROUPS = {"Added", "Changed", "Fixed", "Removed"}
RELEASE = re.compile(r"## \d+\.\d+\.\d+ - \d{4}-\d{2}-\d{2}")
MAX_WORDS = 20
# Where the answer rules sit: in a project that syncs them, and in the standards repository itself.
ANSWERS = ("ai/standards/generic/answers.md", "generic/answers.md")
SKIPPED = {".git", "node_modules", "build", ".dart_tool", ".standards-tool", "standards"}


def check_changelog(text: str) -> list[str]:
    problems: list[str] = []
    groups: list[list[str]] = []  # groups used by each release section
    entry: list[str] = []
    entry_line = 0

    def flush() -> None:
        words = len(" ".join(entry).split())
        if words > MAX_WORDS:
            problems.append(f"{entry_line}: entry has {words} words, limit {MAX_WORDS}")
        entry.clear()

    fenced = False
    for number, line in enumerate(text.splitlines(), 1):
        if line.startswith("```"):
            fenced = not fenced
            continue
        if fenced:
            continue
        if line.startswith(("- ", "* ")):
            flush()
            entry_line = number
            entry.append(line[2:])
            continue
        if entry and line.startswith(" ") and line.strip():
            entry.append(line.strip())
            continue
        flush()
        if line.startswith("## "):
            groups.append([])
            if line.rstrip() != "## Unreleased" and not RELEASE.fullmatch(line.rstrip()):
                problems.append(f"{number}: section must be 'Unreleased' or 'X.Y.Z - YYYY-MM-DD'")
        elif line.startswith("### "):
            name = line[4:].strip()
            if name not in GROUPS:
                problems.append(f"{number}: unknown group '{name}'")
            if groups:
                groups[-1].append(name)
    flush()
    if groups and set(groups[-1]) - {"Added"}:
        problems.append("first release may only have 'Added'")
    return problems


def imports(path: Path) -> set[str]:
    """The `@path` lines of a file that an agent loads; a line inside a code block is only text."""
    found, fenced = set(), False
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("```"):
            fenced = not fenced
        elif not fenced and line.strip().startswith("@"):
            found.add(line.strip()[1:])
    return found


def check_entry_points(repo: Path) -> list[str]:
    """What keeps an agent from reading the index and the answer rules on its own."""
    answers = next((name for name in ANSWERS if (repo / name).is_file()), None)
    index, claude = repo / "AGENTS.md", repo / "CLAUDE.md"
    if not answers or not index.is_file():
        return []
    problems = []
    if answers not in imports(index):
        problems.append(f"AGENTS.md: add a line '@{answers}' (DOC-008)")
    if claude.is_file() and "AGENTS.md" not in imports(claude):
        problems.append("CLAUDE.md: add a line '@AGENTS.md' (DOC-008)")
    return problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path("."))
    repo = parser.parse_args(argv).repo
    found = [
        f"{path.relative_to(repo).as_posix()}: {problem}"
        for path in sorted(repo.rglob("CHANGELOG.md"))
        if not SKIPPED & set(path.relative_to(repo).parts)
        for problem in check_changelog(path.read_text(encoding="utf-8"))
    ]
    found += check_entry_points(repo)
    print("\n".join(found) if found else "OK: documents follow DOC-005, DOC-006 and DOC-008")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
