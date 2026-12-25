# Flutter presentation

Theme, layout and routing in Flutter.

<!-- standards-requires: frameworks/flutter/app.md -->

**FLUTTER-019 — Theme-first styling with justified local styles (MUST).**
- Use Flutter `ThemeData` and `TextTheme` as the primary design-system source for typography, color and component treatment.
- Use `ThemeExtension` or centrally owned tokens where needed for app-specific semantics.
- Local `TextStyle` or color overrides are allowed for exceptional presentation requirements.
- A separate `TextStyles.*` library is not required.
- Reuse theme values and `copyWith()` for small adjustments.
- Avoid repeated arbitrary hardcoded styles across screens.
- This applies to every Flutter app, whatever its design language.

```dart
Text(
  'Profile',
  style: Theme.of(context).textTheme.titleLarge,
);
```

**FLUTTER-020 — Native components first (MUST).** Prefer Flutter components and theme configuration. Extract custom widgets for reusable behavior or visual contracts, not blanket wrappers.

**FLUTTER-021 — Responsive implementation by default (MUST).** Share screen behavior and adapt layout to constraints; separate platform layouts only when materially different requirements justify it.

**FLUTTER-022 — Routes for destinations, local state for in-page views (MUST).**
- Register a canonical GoRouter destination for each independently navigable page/screen.
- Use `NavigateToAction → NavigationMiddleware → NavigatorService` for page transitions.
- Preserve direct entry, refresh and browser Back/Forward on supported web targets.
- Use widget-local state or the appropriate feature Redux fields for transient or in-page tabs, filters and panels that are not distinct destinations.
- Do not switch entire independent pages with only widget `setState` or Redux-selected-page flags.
- Do not invent routes for ordinary form controls or modals purely for consistency.
- Keep page identity in the route and shared selection in feature state, without duplicate sources of truth.

```text
/users/42        # User details destination → registered route
/users/42?tab=... # Optional in-page state when useful for deep links
Expanded details panel → local widget state, no mandatory route
```

**FLUTTER-023 — Centralized AppRouteAccess policy (MUST).**
- Maintain a centrally auditable route-access policy covering each registered destination (for example `AppRouteAccess` alongside `AppRoutes`).
- GoRouter redirect/guard composition checks verified Redux session/role/authority against that policy.
- Do not scatter duplicate, inconsistent access decisions across route builders or widgets.
- Distinguish anonymous, unverified, authenticated and role-restricted routes where the product requires those states, with deterministic denial/redirect and deep-link restoration.
- Feature-owned authentication/authorization state is authoritative for UI decisions.
- Server-side resource authorization is still mandatory; router guards cannot replace it.
- Keep the full-route contract tests (FLUTTER-025).

```text
AppRoutes.profile → AppRouteAccess.authenticated
AppRoutes.admin   → AppRouteAccess.admin
GoRouter guard    → checks verified session and required access policy
Backend endpoint  → independently enforces actual resource permissions
```

**FLUTTER-024 — Central routing ownership with per-feature route files (MUST).**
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

**FLUTTER-025 — Full navigation contract verification (MUST).**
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
