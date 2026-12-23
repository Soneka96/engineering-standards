#!/usr/bin/env python3
"""Distribute selected version-pinned engineering standards to a consumer repo.

Only ai/standards/ and ai/standards.lock.json are managed. Project instructions
and project rules are never automatically rewritten.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path, PurePosixPath

MANIFEST = ".engineering-standards.json"
DESTINATION = Path("ai/standards")
LOCK = Path("ai/standards.lock.json")
ALLOWED_ROOTS = frozenset({
    "principles", "architecture", "profiles", "workflows",
    "testing", "decisions", "templates",
})
ALLOWED_FILES = frozenset({"GOVERNANCE.md"})
SHA_PATTERN = re.compile(r"[0-9a-f]{40}\Z")
REQUIRES_PATTERN = re.compile(r"^[ \t]*<!-- standards-requires:[ \t]*(.*?)[ \t]*-->[ \t]*$")
MAX_RESOLVED_MODULES = 512
REPOSITORY_PATTERN = re.compile(
    r"https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+(?:\.git)?\Z"
)


class SyncError(Exception):
    """Invalid configuration or unsafe distribution operation."""


def digest(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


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
    if not isinstance(ref, str) or not SHA_PATTERN.fullmatch(ref):
        raise SyncError("ref must be a full lowercase 40-character commit SHA")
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


def resolve_source(manifest: dict, source_arg: str | None, stack: object) -> Path:
    if source_arg is None:
        temp = Path(stack.enter_context(tempfile.TemporaryDirectory()))
        run_git("clone", "--quiet", manifest["repository"], str(temp / "source"))
        source = temp / "source"
        run_git("-C", str(source), "checkout", "--quiet", "--detach", manifest["ref"])
    else:
        source = Path(source_arg).expanduser().resolve()
    if not source.is_dir():
        raise SyncError(f"Missing standards source: {source}")
    head = run_git("-C", str(source), "rev-parse", "HEAD")
    if head != manifest["ref"]:
        raise SyncError(f"Source HEAD {head} differs from pinned ref {manifest['ref']}")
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


def expected_lock(manifest: dict, content_by_path: dict[str, bytes]) -> dict:
    return {
        "schema": 2,
        "repository": manifest["repository"],
        "ref": manifest["ref"],
        "modules": manifest["modules"],
        "resolved_modules": sorted(content_by_path),
        "files": {p: digest(data) for p, data in sorted(content_by_path.items())},
    }


def check(repo: Path, manifest: dict) -> None:
    lock = load_lock(repo)
    if lock is None:
        raise SyncError("Lockfile missing; run sync first")
    resolved = lock.get("resolved_modules")
    if (lock.get("schema") != 2 or lock.get("repository") != manifest["repository"]
            or lock.get("ref") != manifest["ref"]
            or lock.get("modules") != manifest["modules"]
            or not isinstance(resolved, list)
            or resolved != sorted(set(resolved))
            or set(lock["files"]) != set(resolved)):
        raise SyncError("Lockfile does not match pinned manifest/resolved dependencies")

    def read_generated(module: str) -> bytes:
        target = repo / DESTINATION / module
        if (not target.is_file() or target.is_symlink()
                or (repo / DESTINATION).is_symlink()
                or any(parent.is_symlink() for parent in target.parents if parent != repo.parent)):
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


def sync(repo: Path, manifest: dict, source: Path) -> None:
    previous = load_lock(repo)
    def read_source(module: str) -> bytes:
        candidate = source / module
        if (not candidate.is_file() or candidate.is_symlink()
                or not candidate.resolve().is_relative_to(source.resolve())):
            raise SyncError(f"Missing or unsafe source module: {module}")
        return candidate.read_bytes()

    source_data = resolve_modules(manifest["modules"], read_source)

    target_root = repo / DESTINATION
    if target_root.is_symlink():
        raise SyncError("Generated standards directory cannot be a symlink")
    for module in source_data:
        target = target_root / module
        if target.is_symlink() or any(p.is_symlink() for p in target.parents if p != repo.parent):
            raise SyncError(f"Refusing symlink target: {module}")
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

    lock = expected_lock(manifest, source_data)
    (repo / LOCK).parent.mkdir(parents=True, exist_ok=True)
    (repo / LOCK).write_text(
        json.dumps(lock, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    check(repo, manifest)
    print("Agent entry points and local project rules were left untouched.")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True, help="Local consumer repository directory")
    parser.add_argument("--source", help="Local clone at the pinned commit (default: fetch)")
    parser.add_argument("--check", action="store_true", help="Offline manifest/lock verification")
    args = parser.parse_args(argv)
    repo = Path(args.repo).expanduser().resolve()
    try:
        if not repo.is_dir():
            raise SyncError(f"Missing consumer repository: {repo}")
        manifest = read_manifest(repo)
        if args.check:
            check(repo, manifest)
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
