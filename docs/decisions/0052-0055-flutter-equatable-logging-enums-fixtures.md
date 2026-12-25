# ADR-0052–0055: Flutter equality, logging, enum docs and test fixtures

**Status:** Accepted by owner, 2026-12-23.
**Scope:** Canonical Dart + Flutter application architecture.

## 052 — Equatable for domain and presentation value types (option A)

Use Equatable for domain entities, value objects, Redux states and ViewModels, with all equality-relevant values in props. Exclude callback/function members from ViewModel equality props. Use List<Object?> when nullable equality fields require it, and do not silently substitute another generated equality system.

## 053 — Central ILoggerService only (option A)

All authored production diagnostics go through a shared ILoggerService with controlled levels and non-sensitive context. Business services receive it through injection; UI-only lookup follows the previously approved limited GetIt exception. Do not retain print/debugPrint for application logging or add competing logger APIs.

## 054 — Document every enum value (option A)

Add a meaningful one-line /// documentation comment to every authored enum case, and separately document the enum itself. This extends the approved public-declaration documentation convention; it does not reintroduce artificial none/unknown values.

## 055 — Centralized test/files by feature (option A)

Place authored JSON fixture files under test/files/<feature>/ and load them through a shared test-only fixture reader. Keep fixtures deterministic and avoid unused fixture infrastructure. Small inline JSON values inside tests remain valid when no fixture file is needed.

## Consequences

The binding Flutter requirements are placed in profiles/flutter.md. No consuming repositories or production implementations were modified. PR #1 remains unmerged.
