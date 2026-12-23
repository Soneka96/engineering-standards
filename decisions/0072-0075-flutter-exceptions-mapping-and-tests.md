# ADR-0072–0075: Flutter datasource failures, exception mapping, localization and Redux tests

**Status:** Accepted by owner, 2026-12-23.
**Scope:** Canonical Dart + Flutter application architecture.

## 072 — Datasources throw typed exceptions (option A)

Datasources return models on success and throw typed source/transport/storage exceptions on recognized failures; they never return `Either<Failure, Model>` or expose domain Failure objects. Repositories convert recognized exceptions to central Failures and return Either; use cases carry the domain contract to middleware. Unexpected implementation defects remain exceptional. This refines Decisions 024, 025 and 048.

## 073 — One shared IExceptionMapper (option A)

Use one shared `IExceptionMapper` contract and implementation for converting known expected datasource exceptions into central domain Failure variants. Repositories receive this mapper through constructor injection instead of resolving it within the method from GetIt. Contextual mapping is supported where required without introducing independent duplicate mapper hierarchies. Do not map unknown programming defects into normal failures.

## 074 — ARB parity plus meaningful UI tests (option B)

Retain mandatory all-supported-locale key and placeholder parity CI. Test meaningful localized rendering, interpolation, relevant accessibility and exceptional locale behaviors at the owning widgets; avoid exhaustive duplicated per-widget/per-locale assertions. Use flat FleetQR-compatible `<Widget> translations` groups where needed.

## 075 — Full middleware and reducer behavior for each handled action (option A)

Through public Redux boundaries, test accepted forwarding and ordering, guards, meaningful use-case parameters, and typed terminal success/fail dispatches. For reducers, test all meaningful state fields in each complete transition rather than one test per field. Cover session invalidation, stale responses, relevant no-ops; never test internal framework dispatch mechanics or private handlers directly.

## Consequences

The binding Flutter conventions are maintained in `profiles/flutter.md`. This is a standards-only change on PR #1; no consumer repositories were modified or PRs merged.
