#!/usr/bin/env python3
"""Check changelog shape and entry length (DOC-005, DOC-006)."""
import argparse
import re
import sys
from pathlib import Path

GROUPS = {"Added", "Changed", "Fixed", "Removed"}
RELEASE = re.compile(r"## \d+\.\d+\.\d+ - \d{4}-\d{2}-\d{2}")
MAX_WORDS = 20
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
    print("\n".join(found) if found else "OK: changelogs follow DOC-005 and DOC-006")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
