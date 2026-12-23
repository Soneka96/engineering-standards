"""Offline tests for the pinned standards distribution tool."""
import importlib.util
import json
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
        (self.source / "principles").mkdir()
        (self.source / "architecture").mkdir()
        (self.source / "principles/engineering.md").write_text("Shared rules\n")
        (self.source / "architecture/dependencies.md").write_text("Boundaries\n")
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
            "modules": ["principles/engineering.md", "architecture/dependencies.md"],
        }
        self.write_manifest()

    def write_manifest(self):
        (self.consumer / sync.MANIFEST).write_text(json.dumps(self.manifest))

    def test_roundtrip_and_offline_check(self):
        self.assertEqual(sync.main(["--repo", str(self.consumer),
                                    "--source", str(self.source)]), 0)
        self.assertEqual(sync.main(["--repo", str(self.consumer), "--check"]), 0)
        self.assertEqual((self.consumer / sync.DESTINATION /
                          "principles/engineering.md").read_text(), "Shared rules\n")

    def test_detects_local_modification(self):
        sync.main(["--repo", str(self.consumer), "--source", str(self.source)])
        (self.consumer / sync.DESTINATION / "principles/engineering.md").write_text("Tampered")
        self.assertEqual(sync.main(["--repo", str(self.consumer), "--check"]), 1)

    def test_detects_manifest_drift(self):
        sync.main(["--repo", str(self.consumer), "--source", str(self.source)])
        self.manifest["modules"] = ["principles/engineering.md"]
        self.write_manifest()
        self.assertEqual(sync.main(["--repo", str(self.consumer), "--check"]), 1)

    def test_rejects_traversal(self):
        self.manifest["modules"] = ["architecture/../../README.md"]
        self.write_manifest()
        self.assertEqual(sync.main(["--repo", str(self.consumer),
                                    "--source", str(self.source)]), 1)

    def test_ref_mismatch(self):
        self.manifest["ref"] = "0" * 40
        self.write_manifest()
        self.assertEqual(sync.main(["--repo", str(self.consumer),
                                    "--source", str(self.source)]), 1)

    def test_preserves_unmanaged_file(self):
        target = self.consumer / sync.DESTINATION / "principles/engineering.md"
        target.parent.mkdir(parents=True)
        target.write_text("Owner's content")
        self.assertEqual(sync.main(["--repo", str(self.consumer),
                                    "--source", str(self.source)]), 1)
        self.assertEqual(target.read_text(), "Owner's content")

    def test_rejects_duplicate_modules(self):
        self.manifest["modules"] = ["principles/engineering.md"] * 2
        self.write_manifest()
        self.assertEqual(sync.main(["--repo", str(self.consumer), "--check"]), 1)

    def test_removes_obsolete_managed_file(self):
        sync.main(["--repo", str(self.consumer), "--source", str(self.source)])
        self.manifest["modules"] = ["principles/engineering.md"]
        self.write_manifest()
        sync.main(["--repo", str(self.consumer), "--source", str(self.source)])
        self.assertFalse((self.consumer / sync.DESTINATION /
                          "architecture/dependencies.md").exists())
        self.assertEqual(sync.main(["--repo", str(self.consumer), "--check"]), 0)


if __name__ == "__main__":
    unittest.main()
