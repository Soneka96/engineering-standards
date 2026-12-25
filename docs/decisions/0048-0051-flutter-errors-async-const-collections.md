# ADR-0048–0051: Flutter exceptions, asynchronous style, const and collection semantics

**Status:** Accepted by owner, 2026-12-23.
**Scope:** Canonical Dart + Flutter application architecture.

## 048 — Typed catches, with an explicit boundary fallback (option B)

Handle known recoverable exception categories with typed catches at the correct translating boundary. A broad catch is permitted only for an actual application diagnostic boundary, logging and rethrowing unexpected failures without falsely converting bugs into expected `Either<Failure, T>` results. Preserve original traces with `rethrow`.

## 049 — Prefer async/await; avoid unnecessary wrappers (option A)

Use `async`/`await` for real sequencing, error handling and lifecycle management, not for redundant forwarders. Return an existing Future directly when no await is needed. Use `Completer` for legitimate callback bridging, and Future combinators when their semantics are clearer than await.

## 050 — Use const whenever eligible (option A)

Use `const` on constructors and invocations where Dart permits it without changing genuine lifecycle/mutability requirements. This includes eligible stateless widgets and immutable values. Prefer analyzer tooling for straightforward enforcement.

## 051 — Empty means none; null only for distinct meaning (option B)

Use empty typed collections for successful zero-element results. Permit `null` only when the API contract distinguishes absence, lack of loading or unavailability from emptiness. The existing per-operation Redux status remains authoritative for request lifecycle.

## Consequences

The canonical requirements are added to `profiles/flutter.md`. This is a standards-only update to the existing PR; no consuming application source was altered.
