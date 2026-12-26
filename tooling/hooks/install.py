"""Install the shared commit hook into a project, at the commit its manifest pins.

  install.py --repo PROJECT            copy the files and install the hook
  install.py --repo PROJECT --check    verify the copies were not edited (for CI)

The pinned manifest's profile picks the adapter: a Python profile gets ruff and mypy, anything else the Java one.
"""
import argparse
import json
import pathlib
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
PYTHON_PROFILES = {"profiles/python-tool.md", "profiles/minecraft-modpack.md"}


def manifest(repo):
    return json.loads((repo / ".engineering-standards.json").read_text(encoding="utf-8"))


def stack_of(repo):
    return PYTHON if PYTHON_PROFILES & set(manifest(repo).get("modules", [])) else JAVA


def hook_script(stack):
    return f"""#!/bin/sh
{MARKER}
for py in python3 python py; do
    "$py" -c "" >/dev/null 2>&1 && exec "$py" {stack.destination.as_posix()}/pre_commit.py
done
echo "pre-commit: Python 3.11 or newer is required" >&2
exit 1
"""


def git(repo, *args):
    return subprocess.run(["git", "-C", str(repo), *args], capture_output=True, check=True).stdout


def pinned(repo, source):
    ref = manifest(repo)["ref"]
    return {target: git(source, "show", f"{ref}:{path}").replace(b"\r\n", b"\n")
            for path, target in stack_of(repo).files.items()}


def hook_path(repo):
    return (repo / git(repo, "rev-parse", "--git-path", "hooks").decode().strip()) / "pre-commit"


def check(repo, source):
    destination = stack_of(repo).destination
    wrong = [name for name, content in pinned(repo, source).items()
             if not (repo / destination / name).is_file()
             or (repo / destination / name).read_bytes().replace(b"\r\n", b"\n") != content]
    if wrong:
        raise SystemExit(f"ERROR: missing or modified hook files: {', '.join(wrong)}")
    print("OK: hook files match the pinned standards")


def install(repo, source):
    hook = hook_path(repo)
    if hook.exists() and MARKER not in hook.read_text(encoding="utf-8", errors="replace"):
        raise SystemExit(f"ERROR: {hook} already exists and is not ours. Nothing was changed.")
    stack = stack_of(repo)
    files = pinned(repo, source)
    (repo / stack.destination).mkdir(parents=True, exist_ok=True)
    for name, content in files.items():
        (repo / stack.destination / name).write_bytes(content)
    hook.parent.mkdir(parents=True, exist_ok=True)
    hook.write_text(hook_script(stack), encoding="utf-8", newline="\n")
    hook.chmod(0o755)
    print(f"OK: hook installed. Files are in {stack.destination.as_posix()}/")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True, type=pathlib.Path)
    parser.add_argument("--source", default=SOURCE, type=pathlib.Path)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    (check if args.check else install)(args.repo.resolve(), args.source.resolve())


if __name__ == "__main__":
    sys.exit(main())
