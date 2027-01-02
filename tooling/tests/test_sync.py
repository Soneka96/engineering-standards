"""Offline tests for the pinned standards distribution tool."""
import importlib.util
import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "sync.py"
spec = importlib.util.spec_from_file_location("standards_sync", SCRIPT)
sync = importlib.util.module_from_spec(spec)
import sys
sys.modules[spec.name] = sync
spec.loader.exec_module(sync)


class SyncTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        root = Path(self.temp.name)
        self.source = root / "standards"
        self.consumer = root / "consumer"
        self.source.mkdir()
        self.consumer.mkdir()
        (self.source / "generic").mkdir()
        (self.source / "architectures").mkdir()
        (self.source / "generic/engineering.md").write_text("Shared rules\n")
        (self.source / "architectures/dependencies.md").write_text("Boundaries\n")
        subprocess.run(["git", "init", "-q", str(self.source)], check=True)
        subprocess.run(["git", "-C", str(self.source), "add", "."], check=True)
        subprocess.run(["git", "-C", str(self.source), "-c", "user.name=Test",
                        "-c", "user.email=test@example.com", "commit", "-qm", "baseline"],
                       check=True)
        self.ref = subprocess.check_output(
            ["git", "-C", str(self.source), "rev-parse", "HEAD"], text=True
        ).strip()
        self.manifest = {
            "repository": "https://github.com/Soneka96/engineering-standards.git",
            "ref": self.ref,
            "modules": ["generic/engineering.md", "architectures/dependencies.md"],
        }
        self.write_manifest()

    def write_manifest(self):
        (self.consumer / sync.MANIFEST).write_text(json.dumps(self.manifest))

    def test_roundtrip_and_offline_check(self):
        self.assertEqual(sync.main(["--repo", str(self.consumer),
                                    "--source", str(self.source)]), 0)
        self.assertEqual(sync.main(["--repo", str(self.consumer), "--check"]), 0)
        self.assertEqual((self.consumer / sync.DESTINATION /
                          "generic/engineering.md").read_text(), "Shared rules\n")

    def test_detects_local_modification(self):
        sync.main(["--repo", str(self.consumer), "--source", str(self.source)])
        (self.consumer / sync.DESTINATION / "generic/engineering.md").write_text("Tampered")
        self.assertEqual(sync.main(["--repo", str(self.consumer), "--check"]), 1)

    def run_sync(self):
        return sync.main(["--repo", str(self.consumer), "--source", str(self.source)])

    def link_directory(self, link, target):
        if os.name == "nt":
            import _winapi
            _winapi.CreateJunction(str(target), str(link))
        else:
            os.symlink(target, link, target_is_directory=True)

    def test_check_accepts_converted_line_endings(self):
        self.run_sync()
        target = self.consumer / sync.DESTINATION / "generic/engineering.md"
        target.write_bytes(b"Shared rules\r\n")
        self.assertEqual(sync.main(["--repo", str(self.consumer), "--check"]), 0)

    def test_distributes_the_pinned_commit_not_local_edits(self):
        (self.source / "generic/engineering.md").write_text("Uncommitted\n")
        self.assertEqual(self.run_sync(), 0)
        self.assertEqual((self.consumer / sync.DESTINATION /
                          "generic/engineering.md").read_text(), "Shared rules\n")

    def test_cleanup_does_not_follow_a_linked_directory(self):
        self.run_sync()
        outside = Path(self.temp.name) / "outside"
        managed = self.consumer / sync.DESTINATION / "architectures"
        managed.rename(outside)
        self.link_directory(managed, outside)
        self.manifest["modules"] = ["generic/engineering.md"]
        self.write_manifest()
        self.assertEqual(self.run_sync(), 1)
        self.assertTrue((outside / "dependencies.md").exists())

    def test_refuses_a_linked_lockfile(self):
        external = Path(self.temp.name) / "external.json"
        external.write_text('{"files": {}}')
        (self.consumer / "ai").mkdir()
        try:
            os.symlink(external, self.consumer / sync.LOCK)
        except OSError:
            self.skipTest("this account cannot create file symlinks")
        self.assertEqual(self.run_sync(), 1)
        self.assertEqual(external.read_text(), '{"files": {}}')

    def test_detects_manifest_drift(self):
        sync.main(["--repo", str(self.consumer), "--source", str(self.source)])
        self.manifest["modules"] = ["generic/engineering.md"]
        self.write_manifest()
        self.assertEqual(sync.main(["--repo", str(self.consumer), "--check"]), 1)

    def test_rejects_traversal(self):
        self.manifest["modules"] = ["architectures/../../README.md"]
        self.write_manifest()
        self.assertEqual(sync.main(["--repo", str(self.consumer),
                                    "--source", str(self.source)]), 1)

    def test_ref_mismatch(self):
        self.manifest["ref"] = "0" * 40
        self.write_manifest()
        self.assertEqual(sync.main(["--repo", str(self.consumer),
                                    "--source", str(self.source)]), 1)

    def test_preserves_unmanaged_file(self):
        target = self.consumer / sync.DESTINATION / "generic/engineering.md"
        target.parent.mkdir(parents=True)
        target.write_text("Owner's content")
        self.assertEqual(sync.main(["--repo", str(self.consumer),
                                    "--source", str(self.source)]), 1)
        self.assertEqual(target.read_text(), "Owner's content")

    def test_rejects_duplicate_modules(self):
        self.manifest["modules"] = ["generic/engineering.md"] * 2
        self.write_manifest()
        self.assertEqual(sync.main(["--repo", str(self.consumer), "--check"]), 1)

    def test_removes_obsolete_managed_file(self):
        sync.main(["--repo", str(self.consumer), "--source", str(self.source)])
        self.manifest["modules"] = ["generic/engineering.md"]
        self.write_manifest()
        sync.main(["--repo", str(self.consumer), "--source", str(self.source)])
        self.assertFalse((self.consumer / sync.DESTINATION /
                          "architectures/dependencies.md").exists())
        self.assertEqual(sync.main(["--repo", str(self.consumer), "--check"]), 0)

    def commit_source(self):
        subprocess.run(["git", "-C", str(self.source), "add", "."], check=True)
        subprocess.run(["git", "-C", str(self.source),
                        "-c", "user.name=Test", "-c", "user.email=test@example.com",
                        "commit", "-qm", "dependencies"], check=True)
        self.ref = subprocess.check_output(
            ["git", "-C", str(self.source), "rev-parse", "HEAD"], text=True
        ).strip()
        self.manifest["ref"] = self.ref
        self.write_manifest()

    def test_a_branch_ref_records_the_commit_and_checks_against_it(self):
        branch = subprocess.check_output(
            ["git", "-C", str(self.source), "branch", "--show-current"], text=True).strip()
        first = self.ref
        self.manifest["ref"] = branch
        self.write_manifest()
        self.assertEqual(self.run_sync(), 0)
        self.assertEqual(json.loads((self.consumer / sync.LOCK).read_text())["commit"], first)
        (self.source / "generic/engineering.md").write_text("Newer rules\n")
        self.commit_source()
        self.manifest["ref"] = branch
        self.write_manifest()
        # The branch moved; the consumer still verifies against the commit it synced.
        subprocess.run(["git", "-C", str(self.source), "checkout", "-q", first], check=True)
        self.assertEqual(sync.main(["--repo", str(self.consumer), "--check",
                                    "--source", str(self.source)]), 0)
        self.assertEqual(self.run_sync(), 0)
        self.assertEqual((self.consumer / sync.DESTINATION / "generic/engineering.md").read_text(), "Newer rules\n")
        self.assertEqual(json.loads((self.consumer / sync.LOCK).read_text())["commit"], self.ref)

    def test_rejects_an_unsafe_or_unknown_branch(self):
        for ref in ("--upload-pack=x", "a..b", "no-such-branch"):
            self.manifest["ref"] = ref
            self.write_manifest()
            self.assertEqual(self.run_sync(), 1)

    def test_refuses_a_commit_whose_own_check_cannot_read_the_lockfile(self):
        (self.source / "tooling").mkdir()
        (self.source / "tooling/sync.py").write_text('LOCK = {\n    "schema": 2,\n}\n')
        self.commit_source()
        self.assertEqual(self.run_sync(), 1)
        self.assertFalse((self.consumer / sync.LOCK).exists())
        self.assertFalse((self.consumer / sync.DESTINATION).exists())

    def test_resolves_transitive_profile_dependencies(self):
        (self.source / "profiles/flutter").mkdir(parents=True)
        (self.source / "profiles/flutter.md").write_text(
            "<!-- standards-requires: profiles/flutter/redux.md -->\nMain\n")
        (self.source / "profiles/flutter/redux.md").write_text(
            "<!-- standards-requires: architectures/dependencies.md -->\nRedux\n")
        self.commit_source()
        self.manifest["modules"] = ["profiles/flutter.md"]
        self.write_manifest()
        self.assertEqual(sync.main(["--repo", str(self.consumer),
                                    "--source", str(self.source)]), 0)
        lock = json.loads((self.consumer / sync.LOCK).read_text())
        self.assertEqual(lock["schema"], 3)
        self.assertEqual(lock["commit"], self.ref)
        self.assertEqual(lock["modules"], ["profiles/flutter.md"])
        self.assertEqual(lock["resolved_modules"], [
            "architectures/dependencies.md", "profiles/flutter.md",
            "profiles/flutter/redux.md"])
        self.assertEqual(sync.main(["--repo", str(self.consumer), "--check"]), 0)

    def test_distributes_a_domain_rule_file(self):
        (self.source / "domains/structures").mkdir(parents=True)
        (self.source / "domains/structures/design.md").write_text("Design\n")
        self.commit_source()
        self.manifest["modules"] = ["domains/structures/design.md"]
        self.write_manifest()
        self.assertEqual(self.run_sync(), 0)
        self.assertEqual((self.consumer / sync.DESTINATION /
                          "domains/structures/design.md").read_text(), "Design\n")

    def test_rejects_dependency_cycle(self):
        (self.source / "profiles").mkdir()
        (self.source / "profiles/a.md").write_text(
            "<!-- standards-requires: profiles/b.md -->\n")
        (self.source / "profiles/b.md").write_text(
            "<!-- standards-requires: profiles/a.md -->\n")
        self.commit_source()
        self.manifest["modules"] = ["profiles/a.md"]
        self.write_manifest()
        self.assertEqual(sync.main(["--repo", str(self.consumer),
                                    "--source", str(self.source)]), 1)

    def test_rejects_unsafe_transitive_dependency(self):
        (self.source / "profiles").mkdir()
        (self.source / "profiles/a.md").write_text(
            "<!-- standards-requires: profiles/../../secrets.md -->\n")
        self.commit_source()
        self.manifest["modules"] = ["profiles/a.md"]
        self.write_manifest()
        self.assertEqual(sync.main(["--repo", str(self.consumer),
                                    "--source", str(self.source)]), 1)

    def test_rejects_missing_dependency(self):
        (self.source / "profiles").mkdir()
        (self.source / "profiles/a.md").write_text(
            "<!-- standards-requires: profiles/missing.md -->\n")
        self.commit_source()
        self.manifest["modules"] = ["profiles/a.md"]
        self.write_manifest()
        self.assertEqual(sync.main(["--repo", str(self.consumer),
                                    "--source", str(self.source)]), 1)

    def test_check_detects_omitted_transitive_module(self):
        (self.source / "profiles").mkdir()
        (self.source / "profiles/a.md").write_text(
            "<!-- standards-requires: architectures/dependencies.md -->\n")
        self.commit_source()
        self.manifest["modules"] = ["profiles/a.md"]
        self.write_manifest()
        self.assertEqual(sync.main(["--repo", str(self.consumer),
                                    "--source", str(self.source)]), 0)
        lockpath = self.consumer / sync.LOCK
        lock = json.loads(lockpath.read_text())
        lock["resolved_modules"] = ["profiles/a.md"]
        lock["files"].pop("architectures/dependencies.md")
        lockpath.write_text(json.dumps(lock))
        self.assertEqual(sync.main(["--repo", str(self.consumer), "--check"]), 1)

    def test_check_detects_tampered_dependency(self):
        (self.source / "profiles").mkdir()
        (self.source / "profiles/a.md").write_text(
            "<!-- standards-requires: architectures/dependencies.md -->\n")
        self.commit_source()
        self.manifest["modules"] = ["profiles/a.md"]
        self.write_manifest()
        sync.main(["--repo", str(self.consumer), "--source", str(self.source)])
        (self.consumer / sync.DESTINATION / "architectures/dependencies.md").write_text("Changed")
        self.assertEqual(sync.main(["--repo", str(self.consumer), "--check"]), 1)

    def test_check_with_source_detects_a_rewritten_lockfile(self):
        self.run_sync()
        target = self.consumer / sync.DESTINATION / "generic/engineering.md"
        target.write_bytes(b"Rewritten rules\n")
        lockpath = self.consumer / sync.LOCK
        lock = json.loads(lockpath.read_text())
        lock["files"]["generic/engineering.md"] = sync.digest(b"Rewritten rules\n")
        lockpath.write_text(json.dumps(lock))
        self.assertEqual(sync.main(["--repo", str(self.consumer), "--check"]), 0)
        self.assertEqual(sync.main(["--repo", str(self.consumer), "--check",
                                    "--source", str(self.source)]), 1)

    def test_check_with_source_accepts_an_untouched_copy(self):
        self.run_sync()
        self.assertEqual(sync.main(["--repo", str(self.consumer), "--check",
                                    "--source", str(self.source)]), 0)


if __name__ == "__main__":
    unittest.main()
