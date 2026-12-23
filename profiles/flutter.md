# Dart + Flutter application architecture — canonical Redux foundation

**Status:** Decision 003 approved; **detailed convention reconciliation still in progress**. This architecture applies to every opted-in Flutter app (mobile, web, desktop). A Dart backend is a distinct stack and does not inherit Flutter state conventions.

## Approved architectural contract

**FLUTTER-001 — Redux and dependency injection (MUST).** Flutter application-wide and feature state uses Redux, with one application `Store<AppState>` composed at the root. Use Redux middleware, pure reducers, typed actions, selectors, feature state and presentation ViewModels. Use GetIt for dependency registration/injection, consistent with the FleetQR architecture. Do not silently introduce Bloc, Riverpod, Provider as an alternative global state system, or a parallel store.

**FLUTTER-002 — Feature ownership (MUST).** Organize by feature then responsibility, with each Redux feature owning a single immutable `<Feature>State` within `AppState`, its actions, reducer, middleware and selectors as applicable. A feature must not invent independently authoritative list/detail/mutation state stores for the same feature. Cross-feature composition has explicit ownership.

**FLUTTER-003 — State updates (MUST).** Reducers are pure and synchronous; typed actions represent state transitions. Middleware owns asynchronous effects and calls injected *domain use cases*, not repositories, datasources, HTTP clients or platform APIs directly. For a use-case-backed asynchronous operation, use operation-specific request, success and failure actions. Pure local Redux transitions do not need middleware.

**FLUTTER-004 — Reading state (MUST).** Selectors are the authoritative read/derivation boundary from Redux. A Redux-connected widget owns a dedicated typed ViewModel built from selectors and dispatch callbacks, with its own StoreConnector. Pure presentational children receive values and callbacks instead of store access. No widget or ViewModel performs domain/data I/O.

**FLUTTER-005 — Feature boundaries (MUST).** For real data-backed business operations, use feature-owned presentation -> domain use case -> repository contract -> data repository -> datasource, with domain types independent of Flutter, Redux and transport DTOs. A UI-only action does not need invented data layers or a use case. Feature code must preserve dependency direction.

**FLUTTER-006 — Minimal state (MUST).** Store durable/cross-screen feature state and operation status centrally; keep transient focus, drafts, animation and similar widget-only state local. Do not mirror request lifecycle flags across widget and Redux state. State must be immutable, have explicit equality/copy semantics and avoid duplicate sources of truth.

**FLUTTER-007 — Dependency ownership (MUST).** Register collaborators through GetIt at application/feature composition boundaries, and use explicit dependencies in application/domain code. Do not resolve a service locator inside a business operation. Maintain one canonical dependency/feature implementation.

## Review still required before broad adoption

FleetQR's full `ai/conventions/FLUTTER.md` also specifies exact reducer handler naming, `copyWith` Optional usage, navigation middleware/GoRouter, screen/section/widget ownership, file suffixes, test structures and UI requirements. We must compare those against the existing detailed TEKT and Flutter Clean Architecture Starter rules and bring **each useful, approved shared convention** into this profile or a focused Flutter subdocument.

This initial adoption of FleetQR **architecture and Redux structure** is not permission to silently transplant FleetQR product-specific routes, auth, Cloudflare constraints or UI design decisions. New conflicts will be shown to the owner before resolution.

Source of candidate architecture: FleetQR `ai/conventions/FLUTTER.md`, `ai/conventions/FLUTTER_TESTING.md` and `docs/platform/flutter.md`, inspected 2026-12-23. Do not depend on them at consumer runtime; final shared rules must be self-contained in this repository.
