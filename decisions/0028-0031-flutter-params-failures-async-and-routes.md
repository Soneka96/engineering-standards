# ADR-0028–0031: Flutter Params, central failures, async safeguards and routes

**Status:** Accepted by owner, 2026-12-23.
**Scope:** Canonical Dart + Flutter application architecture.

## 028 — Always use a Params class (option A)

Every use case receives a typed `<Operation>Params` object through `execute()`, including one-value inputs; truly parameterless work follows a shared no-params contract rather than fake fields. Domain Params types must not depend on transport or widgets.

## 029 — One central Failure hierarchy (option A)

Define all domain failure types through one canonical central hierarchy under `core/errors/`, including meaningful business-specific variants. Feature code imports these shared types rather than creating duplicate or divergent failure classes. Failure detection and translation remain owned by their appropriate boundaries. This replaces the earlier *proposal* to distribute feature-specific Failure definitions; no such earlier proposal was approved.

## 030 — Minimal safeguards per async operation (option A)

Implement feature-owned protection against late stale results, duplicate pending writes and session-invalid private data. Prefer the smallest correct checks for each operation. Do not preemptively impose a generic request coordinator or distributed async framework. Preserve independent write and refresh lifecycles.

## 031 — Routes for destinations; local state for in-page views (option C)

Distinct independently navigable page destinations own registered GoRouter routes and use the previously approved navigation-action/middleware/service flow. Transient tabs, panels, form state and filters inside a page can remain local or feature-owned without being separate routes; do not pretend a distinct page is an in-page toggle. Support direct entry and history where applicable.

## Consequences

The binding Flutter rules appear in `profiles/flutter.md`. These decisions modify standards only; no consuming project source code was changed. Additional details about exact failure subclasses, Params filenames and GoRouter registration structure remain subject to review where genuinely unresolved.
