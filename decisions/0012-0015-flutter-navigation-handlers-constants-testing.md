# ADR-0012–0015: Flutter navigation, handlers, constants and tests

**Status:** Accepted by owner, 2026-12-23.
**Scope:** Dart + Flutter apps using the canonical Redux architecture.

## 012 — Navigation action → middleware → NavigatorService → GoRouter

A ViewModel dispatches `NavigateToAction`; navigation middleware delegates to an injected `NavigatorService`, which wraps GoRouter. This adapts the Redux-navigation behavior observed in FleetQR and another codebase with the NavigatorService approach used in TEKT/Flutter Starter. The service boundary is a new approved standard. The exact service API and routing edge cases are to be reviewed before migration.

## 013 — another codebase typed Redux handlers and reducer comments

Use typed feature middleware handlers taking the Store and Action, named after the action without its suffix. Use typed reducers with `TypedReducer` and `combineReducers`, with another codebase's two-line documentation comments identifying the action and updated fields. Preserve Redux purity and the earlier rule to dispatch another action instead of calling another middleware handler directly. Do not invent async machinery for synchronously handled actions.

## 014 — Centralized constants/enums

For Flutter, ordinary application constants live in `core/constants/constants.dart`, and enums in `core/constants/enums.dart`. Cohesive route/theme configuration retains its own authoritative home; generated or framework-owned code is not relocated. No unapproved cross-language policy is inferred.

## 015 — Combine Flutter test conventions by explicit review

Use FleetQR's focused test philosophy as a foundation. Potentially useful external rules must each be reviewed and approved, not brought in wholesale. Further decisions will settle test naming, grouping, mocking, widget keys and assertion habits before declaring the Flutter profile adoption-ready.

## Migration status

The canonical profile has been updated. Existing repositories and their code were not changed. The user’s final sentence following the approval was incomplete, so any additional D13 refinement remains open for clarification, not silently decided.
