# ADR-0076–0079: Flutter navigation API, complete translations, centralized routes and native locales

**Status:** Accepted by owner, 2026-12-23.
**Scope:** Canonical Dart + Flutter application architecture.

## 076 — Small typed navigation API (option A)

Continue the approved `NavigateToAction → NavigationMiddleware → NavigatorService → GoRouter` path. The injected navigation service exposes a small `go`, `push`, `replace`, `pop` interface with typed parameter contracts and delegates to GoRouter. Avoid full framework duplication or Redux action coupling in the service.

## 077 — Complete ICU messages in ARB (option A)

All text that forms a complete translated utterance, punctuation, interpolation or plural/select variation belongs inside a complete ICU ARB message with correct placeholder metadata. Widgets supply values rather than concatenating fragments and punctuation; maintain locale parity and semantic camelCase keys.

## 078 — Centralized AppRoutes and GoRouter registration (option A)

One central application routing module owns canonical route paths/names, registered GoRouter destinations and the already-approved central AppRouteAccess policy. Feature screens remain feature-owned, but feature modules do not independently register route definitions or duplicate canonical paths.

## 079 — Native platform resources with synchronized supported locales (option A)

Use Android/iOS native localization resources for OS-facing text and ARB for Flutter UI text. Keep native locale coverage synchronized for the relevant supported platform language set, including permission and notification strings where used. Do not replace native OS strings with ARB-only content.

## Consequences

Binding conventions live in `profiles/flutter.md`. This is a standards-only update on existing PR #1; no consumer repositories were modified or PRs merged. Specific platform translation tooling may be implemented per application without changing the responsibility boundary.
