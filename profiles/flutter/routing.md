# Flutter — routing

[Profile index](../flutter.md)

**FLUTTER-014 — Redux-backed navigation through a service (MUST).** A connected ViewModel dispatches a typed `NavigateToAction` (such as `NavigateToAction.go(routeName)`). A single `NavigationMiddleware` handles navigation actions and delegates routing to an injected `NavigatorService`. That service wraps `GoRouter` and owns router-specific invocation and context/key concerns; Views and ViewModels do not navigate directly. Navigation itself needs no domain use case or feature reducer. Central route registration and access policy stay separate from UI and middleware. This deliberately combines the existing FleetQR navigation actions with the NavigatorService abstraction already used in other Flutter projects. This middle-layer abstraction is a new approved shared standard.

```dart
// ViewModel callback:
store.dispatch(NavigateToAction.go(AppRoutes.settings));

// Shared navigation middleware, conceptually:
_navigationService.go(action.name);
```

**FLUTTER-033 — Routes for destinations, local state for in-page views (MUST).** Register a canonical GoRouter destination for each independently navigable page/screen. Use `NavigateToAction → NavigationMiddleware → NavigatorService` for page transitions, and preserve direct entry, refresh and browser Back/Forward on supported web targets. Use widget-local state or the appropriate feature Redux fields for transient or in-page tabs, filters and panels that are *not* distinct navigation destinations. Do not switch entire independent pages using only widget `setState` or Redux-selected-page flags, and do not invent routes for ordinary form controls or modals purely for consistency. Keep page identity in the route and any genuinely shared selection in the owning feature state without duplicate sources of truth.

```text
/users/42        # User details destination → registered route
/users/42?tab=... # Optional in-page state when useful for deep links
Expanded details panel → local widget state, no mandatory route
```

**FLUTTER-065 — Full navigation contract verification (MUST).** For every registered independently navigable page destination, verify its canonical named route/path, actual navigation from applicable UI entry points and correct selected destination. Cover direct URL/deep-link entry, valid/invalid path and query handling, missing destinations and access/role/session guards as relevant. On Flutter web, cover refresh and browser Back/Forward at the appropriate integration/runtime level; do not pretend a unit/widget test proves browser runtime behavior. Test single-store/shell continuity where route changes must preserve it. Security and authorization remain enforced by the backend, not merely hidden via route guards. Prefer representative shared test helpers over repetitive tests of framework internals, but do not omit individual destination contract coverage.

```text
/settings/account → registered destination, valid deep link
/unknown         → not-found fallback
Restricted page  → rejected/redirected for invalid session
Web history      → Back/Forward and refresh integration checks
```

**FLUTTER-073 — Centralized AppRouteAccess policy (MUST).** Maintain a centrally auditable route-access policy that explicitly covers each independently navigable registered destination (for example `AppRouteAccess` alongside `AppRoutes`). GoRouter redirect/guard composition checks verified Redux session/role/authority against that policy; do not scatter duplicate, inconsistent access decisions across individual route builders or widgets. Distinguish anonymous, unverified, authenticated and role-restricted routes where the product genuinely requires those states, with deterministic denial/redirect and deep-link restoration behavior. Feature-owned authentication/authorization state remains authoritative for UI decisions; server-side resource authorization is **still mandatory** and cannot be replaced by router guards. Keep all previously approved full-route contract tests.

```text
AppRoutes.profile → AppRouteAccess.authenticated
AppRoutes.admin   → AppRouteAccess.admin
GoRouter guard    → checks verified session and required access policy
Backend endpoint  → independently enforces actual resource permissions
```

**FLUTTER-078 — Small typed NavigatorService API (MUST).** Navigation actions are dispatched from widget-specific ViewModel callbacks and handled as side effects by `NavigationMiddleware`, which delegates to an injected `NavigatorService`. The service exposes the small typed operations `go`, `push`, `replace` and `pop`, translating to the corresponding GoRouter operations; it does not duplicate router registration, redirect policies or GoRouter internals. Keep canonical destinations, path/query parameter encoding and access policies in the approved routing configuration. The service must not import Redux actions or own feature/domain data; callers request typed destinations with required parameters. Testing mocks this narrow service at the middleware boundary.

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

**FLUTTER-080 — Central routing ownership with per-feature route files (MUST).** Keep one application-owned `app/routing/` module with canonical `AppRoutes` route identities/paths, centralized `AppRouteAccess` policy and one root GoRouter registration/composition graph. **Route definitions may be split into one file per feature inside the central routing folder**, such as `user_routes.dart` and `chat_routes.dart`; the root `app_router.dart` composes those lists. This is organizational separation, not independent per-feature routing systems: do not scatter GoRoute registrations, duplicate path constants or route access policies under feature code. Screens and feature-owned route-input actions remain in their corresponding business features; routing files reference their screens and compose guards, shells and parameter parsing/encoding. Avoid placeholder route files when a feature has no navigable destinations.

```text
app/routing/
  app_routes.dart        # Canonical paths and route names
  app_route_access.dart  # Central policy for all destinations
  app_router.dart        # Composes one GoRouter graph
  user_routes.dart       # User page route definitions
  chat_routes.dart       # Chat page route definitions
```


