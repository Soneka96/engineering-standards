# Final consistency audit — decisions 148–157

**Date:** 2026-12-23
**Scope:** Normative Markdown architecture profiles, supersession ADRs, profile synchronization and its tests. The audit is a source/contract review; it is **not** a Flutter/React/.NET/C++ consumer build, DovahLink IPC migration or pre-commit hook implementation.

## Results

| Decision | Normative location | Consistency check | Status |
|---|---|---|---|
| 148 | FLUTTER-012 and FLUTTER-084 | Pure selectors plus small input-keyed memoization; no unbounded global mutable cache. | Reconciled |
| 149 | FLUTTER-015/058/092, FLUTTER-024/068, REACT-002/009 | One registered middleware per feature; injected operation handler classes; dispatch-forwarding unchanged; no runtime service lookup. | Reconciled |
| 150 | ARCH-011, FLUTTER-029, REACT-009, TSBACK-006, DOTNET-002, CPP-003 | Mandatory application operation use cases; low-level native adapter mechanics excluded. | Reconciled |
| 151 | DOTNET-001 | Four projects, features grouped inside each project, preserving dependency direction. | Reconciled |
| 152 | FLUTTER-005/026, REACT-009, TSBACK-001/005 | Repository interface → repository → datasource for each actual external source; no unused placeholders. | Reconciled |
| 153 | REACT-008, FLUTTER-088 | Internal libraries evaluated first; package suitability is verified and compared with external alternatives. | Reconciled |
| 154 | profiles/flutter.md and TypeScript profile dependency markers; tooling/sync.py | Explicit transitive normative dependencies; pinned hashes; schema-2 lock; offline closure validation, path and cycle checks. | Implemented, GitHub CI test passed at cd8d303 |
| 155 | TSBACK-006/007/007A | Shared typed Failures, centralized HTTP mapping and safe error envelope; no HTTP types in use cases. | Reconciled (runtime pilot pending) |
| 156 | CPP-006 and DovahLink ADR | Package-bound contract fingerprint required; current DovahLink only has ownership proof. | Normative requirement recorded; **consumer implementation pending** |
| 157 | workflows/commit-hooks.md | Contract frozen, implementation explicitly assigned to a later Claude session. | Deferred as requested |

## Verification evidence

- GitHub Actions **standards/verify** passed on commit `cd8d303`, including Python compilation and synchronization/validation tests.
- The module resolver supports nested dependencies, cycle rejection, unsafe/missing paths, tampering and lockfile closure validation, with test cases in `tooling/tests/test_sync.py`.
- Tests for the current follow-up consistency-only commit should also pass before PR merge.
- No executable pre-commit hooks were added, no consumer application changed, and the PR remains unmerged.

## Remaining work, not an unresolved approved policy choice

1. **DovahLink IPC:** implement fingerprint calculation, handshake validation and mismatched-pair tests inside DovahLink when that consumer is refactored.
2. **Runtime adoption pilots:** test Flutter, TypeScript, .NET, Java and C++ profile compliance in representative consumers; standards text alone does not prove code compatibility.
3. **Automation:** a later Claude session must implement and test the shared pre-commit format/analyze runner and adapters; this audit did not touch executable hook code.
4. **Legacy consumer migration:** profile adoption remains opt-in, version-pinned and reviewable. New normative layouts do not implicitly mass-refactor existing repositories.

**Conclusion:** Approved rules are now coherent at the standards level, with explicit implementation exceptions and no intentional duplicate authoritative business state. Broader runtime/tooling compliance remains to be demonstrated by consumer pilots.
