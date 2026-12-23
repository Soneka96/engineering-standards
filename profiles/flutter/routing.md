# Flutter — routing

[Profile index](../flutter.md)

**FLUTTER-014 — Redux-backed navigation through a service (MUST).**
- A connected ViewModel dispatches a typed `NavigateToAction` (such as `NavigateToAction.go(routeName)`).
- A single `NavigationMiddleware` handles navigation actions and delegates routing to an injected `NavigatorService`.
- That service wraps `GoRouter` and owns router-specific invocation and context/key concerns.
- Views and ViewModels do not navigate directly.
- Navigation needs no domain use case or feature reducer.
- Central route registration and access policy stay separate from UI and middleware.

```dart
// ViewModel callback:
store.dispatch(NavigateToAction.go(AppRoutes.settings));

// Shared navigation middleware, conceptually:
_navigationService.go(action.name);
```

**FLUTTER-033 — Routes for destinations, local state for in-page views (MUST).**
- Register a canonical GoRouter destination for each independently navigable page/screen.
- Use `NavigateToAction → NavigationMiddleware → NavigatorService` for page transitions.
- Preserve direct entry, refresh and browser Back/Forward on supported web targets.
- Use widget-local state or the appropriate feature Redux fields for transient or in-page tabs, filters and panels that are not distinct destinations.
- Do not switch entire independent pages with only widget `setState` or Redux-selected-page flags.
- Do not invent routes for ordinary form controls or modals purely for consistency.
- Keep page identity in the route and genuinely shared selection in feature state, without duplicate sources of truth.

```text
/users/42        # User details destination → registered route
/users/42?tab=... # Optional in-page state when useful for deep links
Expanded details panel → local widget state, no mandatory route
```

**FLUTTER-065 — Full navigation contract verification (MUST).**
- For every registered page destination, verify its canonical named route/path, navigation from applicable UI entry points and the correct selected destination.
- Cover direct URL/deep-link entry, valid/invalid path and query handling, missing destinations and access/role/session guards as relevant.
- On Flutter web, cover refresh and browser Back/Forward at the appropriate integration/runtime level; a unit/widget test does not prove browser runtime behavior.
- Test single-store/shell continuity where route changes must preserve it.
- The backend enforces security and authorization, not merely route guards.
- Prefer representative shared test helpers over repeated tests of framework internals, but do not omit any destination's contract coverage.

```text
/settings/account → registered destination, valid deep link
/unknown         → not-found fallback
Restricted page  → rejected/redirected for invalid session
Web history      → Back/Forward and refresh integration checks
```

**FLUTTER-073 — Centralized AppRouteAccess policy (MUST).**
- Maintain a centrally auditable route-access policy covering each registered destination (for example `AppRouteAccess` alongside `AppRoutes`).
- GoRouter redirect/guard composition checks verified Redux session/role/authority against that policy.
- Do not scatter duplicate, inconsistent access decisions across route builders or widgets.
- Distinguish anonymous, unverified, authenticated and role-restricted routes where the product genuinely requires those states, with deterministic denial/redirect and deep-link restoration.
- Feature-owned authentication/authorization state is authoritative for UI decisions.
- Server-side resource authorization is still mandatory; router guards cannot replace it.
- Keep the full-route contract tests (FLUTTER-065).

```text
AppRoutes.profile → AppRouteAccess.authenticated
AppRoutes.admin   → AppRouteAccess.admin
GoRouter guard    → checks verified session and required access policy
Backend endpoint  → independently enforces actual resource permissions
```

**FLUTTER-078 — Small typed NavigatorService API (MUST).**
- Widget-specific ViewModel callbacks dispatch navigation actions; `NavigationMiddleware` handles them and delegates to an injected `NavigatorService`.
- The service exposes the typed operations `go`, `push`, `replace` and `pop`, translating to GoRouter.
- It does not duplicate router registration, redirect policies or GoRouter internals.
- Canonical destinations, parameter encoding and access policies stay in routing configuration (FLUTTER-080).
- The service does not import Redux actions or own feature/domain data; callers request typed destinations with required parameters.
- Tests mock this service at the middleware boundary.

```dart
/// Navigates between registered app destinations.
abstract class INavigatorService {
  /// Navigates to [route] with optional path parameters.
  void go(String route, {Map<String, String> pathParameters = const {}});

  /// Pushes [route] with optional path parameters.
  void push(String route, {Map<String, String> pathParameters = const {}});

  /// Replaces the current route with [route].
  void replace(String route, {Map<String, String> pathParameters = const {}});

  /// Returns to the previous route.
  void pop();
}
```

**FLUTTER-080 — Central routing ownership with per-feature route files (MUST).**
- Keep one application-owned `app/routing/` module with canonical `AppRoutes` identities/paths, central `AppRouteAccess` policy and one root GoRouter graph.
- Route definitions may be split into one file per feature inside that folder, such as `user_routes.dart` and `chat_routes.dart`; `app_router.dart` composes them.
- This is file organization, not per-feature routing systems.
- Do not scatter GoRoute registrations, duplicate path constants or access policies under feature code.
- Screens and route-input actions stay in their business features.
- Routing files reference screens and compose guards, shells and parameter parsing/encoding.
- Avoid placeholder route files for features with no destinations.

```text
app/routing/
  app_routes.dart        # Canonical paths and route names
  app_route_access.dart  # Central policy for all destinations
  app_router.dart        # Composes one GoRouter graph
  user_routes.dart       # User page route definitions
  chat_routes.dart       # Chat page route definitions
```


