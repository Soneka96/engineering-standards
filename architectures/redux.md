# Redux screens

How a user interface with a Redux store is built.

<!-- standards-requires: generic/style.md, generic/testing.md, architectures/clean.md -->

**REDUX-001 — One store, typed actions (MUST).**
- One application store is composed at the root. Do not add a parallel store or a second global state system.
- State changes through typed actions, pure reducers and selectors.
- Each feature owns one immutable state, with its actions, reducer, middleware and selectors.
- A feature has no second authoritative store for its list, detail or mutation state.

**REDUX-002 — Screen to datasource flow (MUST).**
- Screen or widget → view model → action → middleware → use case → repository → datasource.
- Keep state, actions, reducer, middleware and selectors apart from view models, screens and widgets.
- Reducers are pure and synchronous. Middleware owns effects and calls use cases, not data code.
- A use-case-backed operation has request, success and failure actions. Local transitions need no middleware.

**REDUX-003 — UI state (MUST where applicable).**
- Keep ephemeral view-only state local.
- Shared or persisted state has an explicit manager and typed selectors/projections.
- The stack profile chooses Redux, toolkit state or another mechanism; this rule does not.

**REDUX-004 — Reading state (MUST).**
- Selectors are the authoritative read/derivation boundary from Redux.
- A Redux-connected widget owns a dedicated typed ViewModel built from selectors and dispatch callbacks, with its own StoreConnector.
- Pure presentational children receive values and callbacks instead of store access.
- No widget or ViewModel performs domain/data I/O.

**REDUX-005 — Focused ViewModels (MUST).**
- A Redux-connected widget owns a dedicated typed ViewModel exposing only the presentation-ready values and dispatch callbacks it needs.
- Use feature selectors to read/derive state.
- Do not expose `Store<AppState>`, full `AppState` or raw feature state objects.
- Independently connected children own their ViewModels; pure children receive props and callbacks.

```dart
ProfileViewModel(
  name: UserSelectors.displayName(state),
  isLoading: UserSelectors.isLoading(state),
  onRefresh: () => store.dispatch(GetUserAction()),
)
```

**REDUX-006 — Static UI copy stays outside ViewModels (MUST).**
- Redux-connected ViewModels expose only the application-state projections and action callbacks their widget needs.
- The widget gets fixed titles, headings, action labels, icon accessibility labels and other static copy from the localization catalog; they are not ViewModel fields.
- State-derived display values and formatted domain values may still be exposed through selectors/ViewModels.
- Formatting that depends on `BuildContext` or locale stays at the correct presentation boundary.
- Do not hardcode a static English label merely because it is not in the ViewModel.

```dart
Text(AppLocalizations.of(context)!.profileTitle);
// ProfileViewModel exposes state-derived name and onSave, not profileTitle.
```

**REDUX-007 — Simple justified memoization (MUST).**
- Selectors stay observationally pure.
- Small private memoizers for expensive derived values are allowed only with input-keyed, deterministic invalidation tied to immutable input identity/value.
- Do not memoize trivial reads or rely on global mutable application caches, TTL or ad hoc invalidation events.
- Keep one public static selectors class per feature.
- Prefer better normalization/derivation when memoization becomes complicated.

**REDUX-008 — Minimal state (MUST).**
- Store durable/cross-screen feature state and operation status centrally.
- Keep transient focus, drafts, animation and similar widget-only state local.
- Do not mirror request lifecycle flags across widget and Redux state.
- State is immutable, has explicit equality/copy semantics; avoid duplicate sources of truth.

**REDUX-009 — Per-operation status authority (MUST).**
- A feature's single Redux state owns the status and necessary result/error of each independently observable async operation.
- That operation's request/success/fail actions and reducer drive its loading, success and failure transitions.
- Do not combine independent operations into one global `isBusy` that blocks unrelated work.
- Do not duplicate authoritative request status in widget-local booleans.
- A new form does not inherit stale status from a previous unrelated submission; reset status at its owning boundary when required.
- Transient input drafts and focus may stay widget-local.
- On an unexpected error, the middleware dispatches the operation's fail action with the central unexpected-error `Failure`, logs the error and rethrows.
- No operation stays loading.

```dart
UserState(
  loadStatus: OperationStatus.loading,
  saveStatus: OperationStatus.idle,
)
```

**REDUX-010 — Collection representation by need (MUST).**
- Use typed immutable lists by default where suitable.
- Normalize by stable identity when relationships, frequent lookups or updates justify it.
- Do not maintain redundant authoritative representations.

**REDUX-011 — One middleware per feature (MUST).**
- One middleware per feature owns action routing and guards, and calls the feature's use cases directly.
- Its use cases arrive through the constructor.

**REDUX-012 — Middleware handler collaboration (MUST).**
- A middleware handler must not directly invoke another middleware handler.
- If it needs that handler's action-specific behavior, dispatch its typed Redux action so Redux owns routing, guards and lifecycle.
- Do not invent actions for general utility code, domain computations, validation, formatting or reusable business operations.
- Put such reuse in an appropriately owned class, domain use case or shared capability.
- Private helpers may hold non-action-specific local details, subject to normal cohesion and reuse rules.

```dart
// Correct: another middleware operation is reached through its action.
void _save(Store<AppState> store, SaveAction action) {
  store.dispatch(RefreshItemsAction());
}

// Incorrect: one middleware handler calls another handler directly.
// _save(...) { _refreshItems(store, RefreshItemsAction()); }
```

**REDUX-013 — Action forwarding (MUST).**
- Forward each accepted action with `next(action)` exactly once, before side effects.
- An action rejected by a valid operation guard (such as an already-pending duplicate write) is not forwarded and has no side effects.
- Actions this middleware does not handle pass through with `next(action)`.
- The Redux interface `call()` forwards and dispatches the typed private operation handlers.
- Handlers do not call `next` again, and nothing is forwarded after launching asynchronous work.
- Reducers therefore see the accepted request/loading transition before its async operation starts.
- Keep guards minimal and consistent with REDUX-014 and REDUX-009.

```dart
@override
dynamic call(Store<AppState> store, dynamic action, NextDispatcher next) {
  if (action is SaveUserAction) {
    if (store.state.user.saveStatus == OperationStatus.loading) {
      return; // Rejected: no forward, no write.
    }
    final dynamic result = next(action); // Exactly once, before effects.
    _saveUser(store, action); // Calls the use case, processes the result.
    return result;
  }
  return next(action); // Unhandled action still forwarded once.
}
```

**REDUX-014 — Minimal async correctness safeguards (MUST).**
- Keep typed request/success/fail actions and per-operation state.
- Prevent older results from replacing a newer selected or page-specific result.
- Reject duplicate pending writes when they would repeat a mutation.
- Clear private feature snapshots immediately when session authority is lost or switches.
- Guard acceptance and result dispatch at the smallest feature-owned middleware/reducer boundary with actual relevant identity/request information.
- Do not introduce generic request coordinators, generation counters, correlation-ID frameworks or global queues unless a concrete problem and the added mechanism are approved for the project.
- A successful write stays completed even if a later refresh fails.

```text
Request user 1 → Request user 2 → response user 2 → show user 2
→ late response user 1 → ignore for current selection
```

**REDUX-015 — Feature-owned logout invalidation (MUST).**
- The session/logout action reaches all applicable feature reducers in the same dispatch.
- Each feature owning private, user-scoped state clears its private snapshots and relevant operation state immediately.
- The root reducer stays composition-only.
- Do not defer private-data cleanup to later middleware-dispatched `ClearFeatureAction` operations.
- Do not reset unrelated public/application preferences merely because a session changes.
- Middleware rejects stale requests/results from the former session (REDUX-014).

```dart
ChatState chatReducer(ChatState state, dynamic action) {
  if (action is LogoutAction) {
    return ChatState.initial();
  }
  return combinedChatReducer(state, action);
}
```

**REDUX-016 — Composition-only root reducer (MUST).**
- `appReducer` composes feature reducer outputs into `AppState` and preserves state identity on no-ops.
- It does not decide authorization, clear feature data, call selectors or implement feature policy.
- Features respond to shared actions in their own reducers in the same dispatch.
- Application composition and registration are not a second source of business logic.

```dart
AppState appReducer(AppState state, dynamic action) {
  final UserState user = userReducer(state.user, action);
  final ChatState chat = chatReducer(state.chat, action);
  return state.copyWith(user: user, chat: chat);
}
```

**REDUX-017 — Route inputs synchronize through the owning Redux action (MUST).**
- Validate GoRouter destination parameters that affect Redux-owned data, selection or presentation, and synchronize them through the owning feature's typed Redux action before the ViewModel reads them through selectors.
- Do not pass a route ID or query parameter to `ViewModel.fromStore(Store<AppState>)`.
- Do not create an alternate globally mutable route context service.
- Inputs used only by pure presentational widgets may stay widget arguments or local UI state.
- Route changes update selection and protect against late results for the previous resource (REDUX-014).
- Navigation and state synchronization do not create redundant fetches on rebuild.

```text
/users/42 → parse and validate id=42 → dispatch(SelectUserAction(42))
→ UserSelectors.selectedUserId(state) → ProfileViewModel.fromStore(store)
```

**REDUX-018 — Navigation through one service (MUST).**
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

- Widget-specific ViewModel callbacks dispatch navigation actions; `NavigationMiddleware` handles them and delegates to an injected `NavigatorService`.
- The service exposes the typed operations `go`, `push`, `replace` and `pop`, translating to GoRouter.
- It does not duplicate router registration, redirect policies or GoRouter internals.
- Canonical destinations, parameter encoding and access policies stay in routing configuration.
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
