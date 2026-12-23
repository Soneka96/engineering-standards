# Implementation workflow

**IMP-001 — Inspect.** Read current branch and uncommitted changes, agent instructions, relevant shared/local architecture, source and tests. Verify platform-specific assumptions against actual APIs.

**IMP-002 — Scope.** Establish observable behavior, affected boundaries, acceptance tests, risks and exclusions. Seek owner approval for material changes to approved architecture or product contracts.

**IMP-003 — Implement.** Deliver the smallest complete vertical slice for the task: production code, wiring, tests and documentation together. A large PR is acceptable when necessary for one coherent outcome.

**IMP-004 — Review.** Inspect the full diff for correctness, duplicated ownership, layering, security, performance, regressions, dead code and accidental scope.

**IMP-005 — Verify.** Run relevant checks and integration/runtime tests when behavior depends on real frameworks or servers. Record exactly what ran and what did not.

**IMP-006 — Handoff.** Report decisions, breaking changes, known limitations, branch/commits, test results and outstanding approval requirements.

**IMP-007 — Independent review (SHOULD).** For complex or risky work, seek fresh-eyes review; it complements rather than replaces executed checks.

Tools and agents differ in available skills. A repo-local step-build skill can implement these steps in smaller review gates without changing the universal workflow.
