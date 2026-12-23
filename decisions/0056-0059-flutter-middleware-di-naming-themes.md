# ADR-0056–0059: Flutter middleware, DI tests, getter names and theme styling

**Status:** Accepted by owner, 2026-12-23.
**Scope:** Canonical Dart + Flutter application architecture.

## 056 — FleetQR exact forwarding (option A)

Every accepted action is forwarded through `next(action)` exactly once **before side effects**. Rejected actions are neither forwarded nor acted upon, and actions not handled by the current middleware are forwarded. The middleware interface's `call()` handles forwarding; typed private operation handlers own accepted effects. This maintains request status updates before async work and complements previously approved minimal duplicate-write guards.

## 057 — Test meaningful dependency graphs (option B)

Test meaningful GetIt feature/application composition paths where missing registration, incorrect lifetime or wiring would break behavior. Do not mechanically assert every registration solely for a complete list; test representative resolution and relevant scope/lifetime contracts.

## 058 — Allow getX() everywhere (option B)

Do not ban `getX()` method names. They can be used for getters, synchronous APIs and async retrieval methods when clear. Unlike the local another codebase convention, do not force `fetch`/`load` names or prohibit `get` method prefixes. Continue to require meaningful, consistent API names and explicit Dart return types.

## 059 — Theme first, local styles when justified (option B)

Use Flutter ThemeData/TextTheme and suitable ThemeExtensions/tokens as the default typography/color system. Local TextStyle or color customization is permitted for genuine special cases. Do not require raw per-widget styles or force a parallel TextStyles.* library for every app.

## Consequences

Binding conventions live in `profiles/flutter.md`. This is a standards-only change on PR #1. No consuming application code was changed, and the PR was not merged.
