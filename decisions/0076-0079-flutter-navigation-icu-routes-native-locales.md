# ADR-0076–0079: Flutter navigation API, complete translations, centralized routes and native locales

**Status:** Accepted by owner, 2026-12-23.
**Scope:** Canonical Dart + Flutter application architecture.

## 076 — Small typed navigation API (option A)

Continue the approved `NavigateToAction → NavigationMiddleware → NavigatorService → GoRouter` path. The injected navigation service exposes a small `go`, `push`, `replace`, `pop` interface with typed parameter contracts and delegates to GoRouter. Avoid full framework duplication or Redux action coupling in the service.

## 077 — Complete ICU messages in ARB (option A)

All text that forms a complete translated utterance, punctuation, interpolation or plural/select variation belongs inside a complete ICU ARB message with correct placeholder metadata. Widgets supply values rather than concatenating fragments and punctuation; maintain locale parity and semantic camelCase keys.

## 078 — Centralized AppRoutes and GoRouter registration (option A)

One central application `app/routing/` module owns canonical route paths/names, registered GoRouter destinations and the already-approved central AppRouteAccess policy. **Within this routing folder, use separate route-definition files by feature where useful**, such as `user_routes.dart` and `chat_routes.dart`, assembled into one authoritative GoRouter graph by `app_router.dart`. The per-feature files are centrally located; feature business modules do not independently register routes or duplicate canonical paths. Feature screens remain owned by their business features.

## 079 — Native platform resources with synchronized supported locales (option A)

Use Android/iOS native localization resources for OS-facing text and ARB for Flutter UI text. Keep native locale coverage synchronized for the relevant supported platform language set, including permission and notification strings where used. Do not replace native OS strings with ARB-only content.

## Consequences

Binding conventions live in `profiles/flutter.md`. This is a standards-only update on existing PR #1; no consumer repositories were modified or PRs merged. Specific platform translation tooling may be implemented per application without changing the responsibility boundary.
