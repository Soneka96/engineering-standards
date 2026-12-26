"""Install the shared commit hook into a project, at the commit its manifest pins.

  install.py --repo PROJECT            copy the files and install the hook
  install.py --repo PROJECT --check    verify the copies were not edited (for CI)

Each profile in the manifest that has an adapter gets one: Python (ruff, mypy) and Java (Spotless, Error Prone).
"""
import argparse
import json
import pathlib
import re
import subprocess
import sys
from dataclasses import dataclass

SOURCE = pathlib.Path(__file__).resolve().parents[2]
MARKER = "# engineering-standards hook"


@dataclass(frozen=True)
class Stack:
    """Where one language's hook files live and which files they are."""

    destination: pathlib.Path
    files: dict


JAVA = Stack(pathlib.Path("gradle/standards"), {
    "tooling/hooks/pre_commit.py": "pre_commit.py",
    "tooling/hooks/java-gradle.json": "adapter.json",
    "tooling/hooks/java-format.gradle": "java-format.gradle",
    "tooling/hooks/java-analysis.gradle": "java-analysis.gradle",
})
PYTHON = Stack(pathlib.Path(".standards-hooks"), {
    "tooling/hooks/pre_commit.py": "pre_commit.py",
    "tooling/hooks/python.json": "adapter.json",
    "tooling/check_python.py": "check_python.py",
})
PYTHON_MODULES = {"profiles/python-tool.md", "profiles/minecraft-modpack.md"}
JAVA_MODULES = {"profiles/java-neoforge.md", "languages/java.md", "frameworks/neoforge.md"}
STACKS = ((JAVA_MODULES, JAVA), (PYTHON_MODULES, PYTHON))
SHA = re.compile(r"[0-9a-f]{40}")


def manifest(repo):
    return json.loads((repo / ".engineering-standards.json").read_text(encoding="utf-8"))


def stacks_of(repo):
    """Every stack the manifest's profiles select; a project may have more than one."""
    modules = set(manifest(repo).get("modules", []))
    found = [stack for selected, stack in STACKS if selected & modules]
    if not found:
        raise SystemExit("ERROR: no commit hook exists for the profiles in the manifest")
    return found


def commit_of(repo):
    """The standards commit this project has: the one sync recorded, or the pinned one before a sync.

    Raises when the record was made for another `ref` than the manifest now has.
    """
    ref = manifest(repo)["ref"]
    lock = repo / "ai" / "standards.lock.json"
    record = json.loads(lock.read_text(encoding="utf-8")) if lock.is_file() else {}
    recorded = record.get("commit")
    if recorded and (record.get("ref", ref) != ref or (SHA.fullmatch(ref) and recorded != ref)):
        raise SystemExit("ERROR: the manifest changed since the last sync; run sync.py first")
    commit = recorded or ref
    if not SHA.fullmatch(commit):
        raise SystemExit("ERROR: no recorded standards commit; run sync.py first")
    return commit


def hook_script(stacks):
    runs = "".join(f'        "$py" {s.destination.as_posix()}/pre_commit.py || exit 1\n' for s in stacks)
    return f"""#!/bin/sh
{MARKER}
for py in python3 python py; do
    if "$py" -c "" >/dev/null 2>&1; then
{runs}        exit 0
    fi
done
echo "pre-commit: Python 3.11 or newer is required" >&2
exit 1
"""


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, check=True).stdout


def pinned(repo, source, stack):
    ref = commit_of(repo)
    return {target: git(source, "show", f"{ref}:{path}").replace(b"\r\n", b"\n")
            for path, target in stack.files.items()}


def hook_path(repo):
    return (repo / git(repo, "rev-parse", "--git-path", "hooks").decode().strip()) / "pre-commit"


def check(repo, source):
    wrong = []
    for stack in stacks_of(repo):
        for name, content in pinned(repo, source, stack).items():
            copy = repo / stack.destination / name
            if not copy.is_file() or copy.read_bytes().replace(b"\r\n", b"\n") != content:
                wrong.append(f"{stack.destination.as_posix()}/{name}")
    if wrong:
        raise SystemExit(f"ERROR: missing or modified hook files: {', '.join(wrong)}")
    print("OK: hook files match the pinned standards")


def install(repo, source):
    hook = hook_path(repo)
    if hook.exists() and MARKER not in hook.read_text(encoding="utf-8", errors="replace"):
        raise SystemExit(f"ERROR: {hook} already exists and is not ours. Nothing was changed.")
    stacks = stacks_of(repo)
    copies = [(stack, pinned(repo, source, stack)) for stack in stacks]
    for stack, files in copies:
        (repo / stack.destination).mkdir(parents=True, exist_ok=True)
        for name, content in files.items():
            (repo / stack.destination / name).write_bytes(content)
    hook.parent.mkdir(parents=True, exist_ok=True)
    hook.write_text(hook_script(stacks), encoding="utf-8", newline="\n")
    hook.chmod(0o755)
    folders = ", ".join(f"{s.destination.as_posix()}/" for s in stacks)
    print(f"OK: hook installed. Commit the files in {folders}")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True, type=pathlib.Path)
    parser.add_argument("--source", default=SOURCE, type=pathlib.Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    (check if args.check else install)(args.repo.resolve(), args.source.resolve())


if __name__ == "__main__":
    sys.exit(main())
