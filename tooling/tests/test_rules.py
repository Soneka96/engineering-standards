"""Checks that rule files follow generic/writing-rules.md."""
import importlib.util
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RULE_DIRS = ("generic", "architectures", "languages", "frameworks", "domains", "profiles")
spec = importlib.util.spec_from_file_location("rules_sync", ROOT / "tooling/sync.py")
sync = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = sync
spec.loader.exec_module(sync)

ID = r"[A-Z]+-\d{3}[A-Z]?"
HEADER = re.compile(rf"\*\*({ID}) — .+? \(MUST(?: [^)]*)?\)\.\*\*")
# writing-rules.md quotes the forbidden phrases, so it is not scanned for them.
HISTORY = re.compile(
    r"\bDecisions? \d|\bADR[ -]?\d|\(\d{3}[A-C]?\)|\*\*Status:|"
    r"previously approved|already[- ]approved|separately approved|"
    r"(?:pilot|audit|implementation|tooling)[^.]* pending|remains? pending|"
    r"owner refinement|FleetQR|\bTEKT\b|Elite ?Jet|DovahLink|Steadings",
    re.IGNORECASE,
)


def rule_files():
    return sorted(p for d in RULE_DIRS for p in (ROOT / d).rglob("*.md"))


def defined_ids(text):
    return [m.group(1) for line in text.splitlines() if (m := HEADER.match(line))]


class RuleWritingTests(unittest.TestCase):
    def test_no_history_or_source_projects(self):
        found = [
            f"{p.relative_to(ROOT)}:{number}: {match.group(0)}"
            for p in rule_files() if p.name != "writing-rules.md"
            for number, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1)
            for match in [HISTORY.search(line)] if match
        ]
        self.assertEqual(found, [])

    def test_rule_lines_stay_short(self):
        found = []
        for path in rule_files():
            text = re.sub(r"```.*?```", "", path.read_text(encoding="utf-8"), flags=re.S)
            found += [f"{path.name}: {line[:60]}" for line in text.splitlines()
                      if len(line.split()) > 60 and not line.startswith(("|", "<"))]
        self.assertEqual(found, [])

    def test_headers_are_well_formed_and_unique(self):
        seen, problems = {}, []
        for path in rule_files():
            for line in path.read_text(encoding="utf-8").splitlines():
                if not re.match(rf"\*\*{ID}\b", line):
                    continue
                match = HEADER.match(line)
                if not match:
                    problems.append(f"{path.name}: {line[:60]}")
                elif match.group(1) in seen:
                    problems.append(f"{match.group(1)} defined twice")
                else:
                    seen[match.group(1)] = path
        self.assertEqual(problems, [])

    def test_profiles_ship_every_rule_they_cite(self):
        def read(module):
            return (ROOT / module).read_bytes()

        # Modules distributed only through a root profile are checked with it.
        roots = [p.relative_to(ROOT).as_posix()
                 for p in sorted((ROOT / "profiles").glob("*.md")) if p.name != "README.md"]
        for root in roots:
            with self.subTest(root=root):
                texts = [c.decode("utf-8")
                         for c in sync.resolve_modules([root], read).values()]
                defined = {i for t in texts for i in defined_ids(t)}
                prefixes = {i.split("-")[0] for t in
                            (p.read_text(encoding="utf-8") for p in rule_files())
                            for i in defined_ids(t)}
                cited = {i for t in texts for i in re.findall(rf"\b{ID}\b", t)
                         if i.split("-")[0] in prefixes}
                self.assertEqual(sorted(cited - defined), [])


    def test_profiles_ship_every_shared_file_they_link(self):
        link = re.compile(r"\]\(([^)#]*(?:generic|architectures|languages|frameworks|domains)/[^)#]+\.md)")
        for profile in sorted((ROOT / "profiles").glob("*.md")):
            if profile.name == "README.md":
                continue
            module = profile.relative_to(ROOT).as_posix()
            with self.subTest(profile=module):
                shipped = set(sync.resolve_modules(
                    [module], lambda m: (ROOT / m).read_bytes()))
                for path in (ROOT / m for m in list(shipped)):
                    for target in link.findall(path.read_text(encoding="utf-8")):
                        linked = (path.parent / target).resolve().relative_to(ROOT).as_posix()
                        # Sub-modules ship with their root profile, checked there.
                        if path.parent == ROOT / "profiles":
                            self.assertIn(linked, shipped)


if __name__ == "__main__":
    unittest.main()
