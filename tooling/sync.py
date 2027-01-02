#!/usr/bin/env python3
"""Distribute selected version-pinned engineering standards to a consumer repo.

The manifest's `ref` is a commit or a branch. The lockfile records the exact commit that was synced, and
`--check` verifies against that commit, so following a branch changes nothing until the next sync.

Only ai/standards/ and ai/standards.lock.json are managed. Project instructions
and project rules are never automatically rewritten.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
from pathlib import Path, PurePosixPath

MANIFEST = ".engineering-standards.json"
DESTINATION = Path("ai/standards")
LOCK = Path("ai/standards.lock.json")
ALLOWED_ROOTS = frozenset({
    "generic", "architectures", "languages", "frameworks", "domains",
    "profiles", "templates",
})
ALLOWED_FILES = frozenset({"GOVERNANCE.md"})
SHA_PATTERN = re.compile(r"[0-9a-f]{40}\Z")
BRANCH_PATTERN = re.compile(r"(?!-)(?!.*\.\.)[A-Za-z0-9._/-]+\Z")
REQUIRES_PATTERN = re.compile(r"^[ \t]*<!-- standards-requires:[ \t]*(.*?)[ \t]*-->[ \t]*$")
MAX_RESOLVED_MODULES = 512
REPOSITORY_PATTERN = re.compile(
    r"https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+(?:\.git)?\Z"
)


class SyncError(Exception):
    """Invalid configuration or unsafe distribution operation."""


def digest(content: bytes) -> str:
    """Hash text independently of the line endings a Git checkout chooses."""
    return hashlib.sha256(content.replace(b"\r\n", b"\n")).hexdigest()


def is_link(path: Path) -> bool:
    """True for a symlink or a Windows junction."""
    if path.is_symlink():
        return True
    try:
        tag = getattr(os.lstat(path), "st_reparse_tag", 0)
    except OSError:
        return False
    return tag != 0 and tag == getattr(stat, "IO_REPARSE_TAG_MOUNT_POINT", None)


def reject_links(repo: Path, path: Path) -> None:
    """Refuse a path that reaches its target through a link inside the repo."""
    current = repo
    for part in path.relative_to(repo).parts:
        current = current / part
        if is_link(current):
            raise SyncError(f"Refusing linked path: {current.relative_to(repo).as_posix()}")


def read_manifest(repo: Path) -> dict:
    file = repo / MANIFEST
    try:
        data = json.loads(file.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise SyncError(f"Cannot read {file}: {error}") from error
    if not isinstance(data, dict) or set(data) != {"repository", "ref", "modules"}:
        raise SyncError("Manifest must contain exactly repository, ref, and modules")
    url, ref, modules = data["repository"], data["ref"], data["modules"]
    if not isinstance(url, str) or not REPOSITORY_PATTERN.fullmatch(url):
        raise SyncError("repository must be a public GitHub HTTPS repository URL")
    if not isinstance(ref, str) or not BRANCH_PATTERN.fullmatch(ref):
        raise SyncError("ref must be a branch name or a full lowercase 40-character commit SHA")
    if not isinstance(modules, list) or not modules or len(modules) != len(set(map(str, modules))):
        raise SyncError("modules must be a nonempty list without duplicates")
    for module in modules:
        validate_module(module)
    data["modules"] = sorted(modules)
    return data


def validate_module(module: object) -> str:
    if not isinstance(module, str) or "\\" in module or module.startswith("/"):
        raise SyncError(f"Unsafe module path: {module!r}")
    path = PurePosixPath(module)
    if (str(path) != module or ".." in path.parts or "." in path.parts
            or not module.endswith(".md") or not path.parts):
        raise SyncError(f"Unsafe module path: {module!r}")
    if module not in ALLOWED_FILES and (
        len(path.parts) < 2 or path.parts[0] not in ALLOWED_ROOTS
    ):
        raise SyncError(f"Non-distributable module: {module!r}")
    return module


def load_lock(repo: Path) -> dict | None:
    file = repo / LOCK
    reject_links(repo, file)
    if not file.exists():
        return None
    try:
        data = json.loads(file.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        raise SyncError(f"Invalid lockfile {file}: {error}") from error
    if not isinstance(data, dict) or not isinstance(data.get("files"), dict):
        raise SyncError("Invalid lockfile schema")
    for path in data["files"]:
        validate_module(path)
    return data


def run_git(*args: str) -> str:
    try:
        result = subprocess.run(
            ["git", *args], check=True, capture_output=True, text=True
        )
    except (OSError, subprocess.CalledProcessError) as error:
        raise SyncError(f"Git operation failed ({' '.join(args[:3])}): {error}") from error
    return result.stdout.strip()


def resolve_commit(ref: str, source: Path) -> str:
    """The commit a manifest ref means in the source clone; a branch is taken from `origin` when it has one."""
    if SHA_PATTERN.fullmatch(ref):
        return ref
    for name in (f"refs/remotes/origin/{ref}", f"refs/heads/{ref}"):
        try:
            return run_git("-C", str(source), "rev-parse", "--verify", "--quiet", f"{name}^{{commit}}")
        except SyncError:
            continue
    raise SyncError(f"No branch {ref!r} in {source}")


def resolve_source(manifest: dict, source_arg: str | None, stack: object, commit: str | None = None) -> Path:
    """The clone to read from. With `commit`, or a pinned SHA, a given clone must have it checked out."""
    if source_arg is None:
        temp = Path(stack.enter_context(tempfile.TemporaryDirectory()))
        run_git("clone", "--quiet", manifest["repository"], str(temp / "source"))
        source = temp / "source"
        wanted = commit or resolve_commit(manifest["ref"], source)
        run_git("-C", str(source), "checkout", "--quiet", "--detach", wanted)
    else:
        source = Path(source_arg).expanduser().resolve()
    if not source.is_dir():
        raise SyncError(f"Missing standards source: {source}")
    expected = commit or (manifest["ref"] if SHA_PATTERN.fullmatch(manifest["ref"]) else None)
    head = run_git("-C", str(source), "rev-parse", "HEAD")
    if expected and head != expected:
        raise SyncError(f"Source HEAD {head} differs from pinned commit {expected}")
    return source


def resolve_modules(roots: list[str], reader) -> dict[str, bytes]:
    """Resolve only explicit, transitive, normative Markdown dependencies."""
    result: dict[str, bytes] = {}
    visiting: set[str] = set()

    def visit(path: str) -> None:
        validate_module(path)
        if path in visiting:
            raise SyncError(f"Cyclic standards dependency: {path}")
        if path in result:
            return
        if len(result) + len(visiting) >= MAX_RESOLVED_MODULES:
            raise SyncError("Too many resolved standards modules")
        visiting.add(path)
        try:
            content = reader(path)
            if not isinstance(content, bytes):
                raise SyncError(f"Invalid source module bytes: {path}")
            try:
                lines = content.decode("utf-8").splitlines()
            except UnicodeDecodeError as error:
                raise SyncError(f"Non-UTF8 standards module: {path}") from error
            for line in lines:
                if "standards-requires:" not in line:
                    continue
                match = REQUIRES_PATTERN.fullmatch(line)
                if match is None:
                    raise SyncError(f"Malformed standards dependency declaration in {path}")
                names = [name.strip() for name in match.group(1).split(",")]
                if any(not name for name in names):
                    raise SyncError(f"Empty standards dependency in {path}")
                for name in names:
                    visit(name)
            result[path] = content
        finally:
            visiting.remove(path)

    for root in roots:
        visit(root)
    return dict(sorted(result.items()))


def expected_lock(manifest: dict, commit: str, content_by_path: dict[str, bytes]) -> dict:
    return {
        "schema": 3,
        "repository": manifest["repository"],
        "ref": manifest["ref"],
        "commit": commit,
        "modules": manifest["modules"],
        "resolved_modules": sorted(content_by_path),
        "files": {p: digest(data) for p, data in sorted(content_by_path.items())},
    }


def check(repo: Path, manifest: dict) -> None:
    lock = load_lock(repo)
    if lock is None:
        raise SyncError("Lockfile missing; run sync first")
    resolved = lock.get("resolved_modules")
    commit = lock.get("commit")
    if (lock.get("schema") != 3
            or not isinstance(commit, str) or not SHA_PATTERN.fullmatch(commit)
            or (SHA_PATTERN.fullmatch(manifest["ref"]) and commit != manifest["ref"]) or lock.get("repository") != manifest["repository"]
            or lock.get("ref") != manifest["ref"]
            or lock.get("modules") != manifest["modules"]
            or not isinstance(resolved, list)
            or resolved != sorted(set(resolved))
            or set(lock["files"]) != set(resolved)):
        raise SyncError("Lockfile does not match pinned manifest/resolved dependencies")

    def read_generated(module: str) -> bytes:
        target = repo / DESTINATION / module
        reject_links(repo, target)
        if not target.is_file():
            raise SyncError(f"Missing or unsafe generated standard: {module}")
        content = target.read_bytes()
        if digest(content) != lock["files"].get(module):
            raise SyncError(f"Missing or modified generated standard: {module}")
        return content

    actual = resolve_modules(manifest["modules"], read_generated)
    if set(actual) != set(resolved):
        raise SyncError("Lockfile omits or adds required transitive modules")

    managed = repo / DESTINATION
    if managed.exists():
        extra = {
            p.relative_to(managed).as_posix()
            for p in managed.rglob("*") if p.is_file()
        } - set(lock["files"])
        if extra:
            raise SyncError(f"Unexpected files in generated standards: {sorted(extra)}")
    print(f"OK: {len(lock['files'])} pinned standard files verified")


def source_reader(ref: str, source: Path):
    def read_source(module: str) -> bytes:
        # Read the commit, never the working tree of the source clone.
        entry = run_git("-C", str(source), "ls-tree", ref, "--", module)
        if not entry.startswith(("100644 blob ", "100755 blob ")):
            raise SyncError(f"Missing or unsafe source module: {module}")
        return subprocess.run(
            ["git", "-C", str(source), "cat-file", "blob", f"{ref}:{module}"],
            check=True, capture_output=True,
        ).stdout

    return read_source


def verify_source(repo: Path, manifest: dict, source: Path) -> None:
    """Compare the lockfile with the pinned commit, so that editing both copies is caught."""
    lock = load_lock(repo)
    files = lock["files"]
    content = resolve_modules(manifest["modules"], source_reader(lock["commit"], source))
    pinned = expected_lock(manifest, lock["commit"], content)["files"]
    wrong = sorted(p for p in set(files) | set(pinned) if files.get(p) != pinned.get(p))
    if wrong:
        raise SyncError(f"Standards differ from the pinned commit: {wrong}")
    print("OK: standards match the pinned commit")


def require_readable_lock(commit: str, source: Path) -> None:
    """Refuse a commit whose own sync.py, which CI runs, expects an older lockfile than this one writes."""
    if not run_git("-C", str(source), "ls-tree", commit, "--", "tooling/sync.py"):
        return
    script = run_git("-C", str(source), "show", f"{commit}:tooling/sync.py")
    found = re.search(r'"schema": (\d+),', script)
    if found and int(found[1]) < 3:
        raise SyncError(f"Commit {commit[:7]} cannot check this lockfile; set ref to a newer commit or branch")


def sync(repo: Path, manifest: dict, source: Path) -> None:
    previous = load_lock(repo)
    commit = resolve_commit(manifest["ref"], source)
    require_readable_lock(commit, source)
    source_data = resolve_modules(manifest["modules"], source_reader(commit, source))

    target_root = repo / DESTINATION
    # Every path this run writes or removes, checked before the first change.
    for module in set(source_data) | set(previous["files"] if previous else ()):
        reject_links(repo, target_root / module)
    for module in source_data:
        target = target_root / module
        if target.exists() and (previous is None or module not in previous["files"]):
            raise SyncError(f"Refusing to overwrite unmanaged file: {module}")

    if previous:
        for old in previous["files"]:
            if old not in source_data:
                old_target = target_root / old
                if old_target.is_file() and not old_target.is_symlink():
                    if digest(old_target.read_bytes()) != previous["files"][old]:
                        raise SyncError(f"Refusing to remove locally modified file: {old}")
                else:
                    raise SyncError(f"Previously managed file missing: {old}")

    for module, content in source_data.items():
        dest = target_root / module
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(content)
    if previous:
        for old in previous["files"]:
            if old not in source_data:
                (target_root / old).unlink()

    lock = expected_lock(manifest, commit, source_data)
    (repo / LOCK).parent.mkdir(parents=True, exist_ok=True)
    (repo / LOCK).write_text(
        json.dumps(lock, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    check(repo, manifest)
    print("Agent entry points and local project rules were left untouched.")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True, help="Local consumer repository directory")
    parser.add_argument("--source", help="Local clone of the standards (default: fetch); with --check, compare against it")
    parser.add_argument("--check", action="store_true", help="Offline verification of the copies")
    args = parser.parse_args(argv)
    repo = Path(args.repo).expanduser().resolve()
    try:
        if not repo.is_dir():
            raise SyncError(f"Missing consumer repository: {repo}")
        manifest = read_manifest(repo)
        if args.check:
            check(repo, manifest)
            if args.source:
                commit = load_lock(repo)["commit"]
                verify_source(repo, manifest, resolve_source(manifest, args.source, None, commit))
        else:
            from contextlib import ExitStack
            with ExitStack() as stack:
                source = resolve_source(manifest, args.source, stack)
                sync(repo, manifest, source)
        return 0
    except SyncError as error:
        print(f"ERROR: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
