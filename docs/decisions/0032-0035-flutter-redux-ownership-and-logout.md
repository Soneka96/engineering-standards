# ADR-0032–0035: Flutter root reducer, operation status, ViewModels and logout

**Status:** Accepted by owner, 2026-12-23.
**Scope:** Canonical Dart + Flutter application architecture.

## 032 — Composition-only appReducer (option A)

Root reducer composes feature reducers and keeps no-op identity; it does not perform domain, authorization or feature business logic. Features respond themselves to relevant shared actions.

## 033 — Separate status per independent operation (option A)

The single owning feature state holds authoritative status and relevant result/error for each independently visible async operation, rather than one combined busy flag or locally duplicated request-state variables. Request, success and failure actions update only the appropriate operation lifecycle.

## 034 — ViewModels expose only needed fields and callbacks (option A)

Each independently Redux-connected widget uses its own typed ViewModel, built from pure feature selectors and dispatch callbacks. Do not surface the Store, AppState or complete feature state to widgets.

## 035 — Each feature reducer handles logout (option A)

A shared logout/session invalidation action reaches all feature reducers in one dispatch; each clears its private user-scoped state synchronously, with middleware preventing old results from resurfacing. Keep composition-only root ownership and preserve unrelated public/global state.

## Consequences

The binding Flutter requirements are placed in `profiles/flutter.md`. This changes only the shared standards repository; no application code, PR merges or consumer migrations were performed.
