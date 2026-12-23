# Flutter — redux

[Profile index](../flutter.md)

**FLUTTER-003 — State updates (MUST).**
- Reducers are pure and synchronous; typed actions represent state transitions.
- Feature middleware owns asynchronous effects and calls injected domain use cases, not repositories, datasources, HTTP clients or platform APIs.
- A use-case-backed asynchronous operation has its own request, success and failure actions.
- Pure local Redux transitions need no middleware.

**FLUTTER-004 — Reading state (MUST).**
- Selectors are the authoritative read/derivation boundary from Redux.
- A Redux-connected widget owns a dedicated typed ViewModel built from selectors and dispatch callbacks, with its own StoreConnector.
- Pure presentational children receive values and callbacks instead of store access.
- No widget or ViewModel performs domain/data I/O.

**FLUTTER-011 — Redux copyWith and nullable fields (MUST).**
- Each immutable feature state and `AppState` provides a field-independent `copyWith()`; supplying one property does not implicitly change another.
- Non-nullable properties use nullable parameters and `value ?? this.value`.
- Nullable properties that must support retaining and clearing use `Optional<T>?` from Dart's `optional` package:
  - omitted/null wrapper keeps the value;
  - `Optional.ofNullable(value)` provides or clears it;
  - `.orElseNull` reads it.
- Do not introduce `clearX` flags, sentinel objects or homemade `Optional` variants.
- A copy equal to the current state returns `this`, preserving reducer no-op identity.
- `copyWith` contains no business logic or side effects.
- Include state fields relevant to equality in `Equatable.props`.

```dart
UserState copyWith({Optional<UserEntity>? selectedUser}) {
  final UserState next = UserState(
    selectedUser: selectedUser == null
        ? this.selectedUser
        : selectedUser.orElseNull,
    // Preserve every other field in the real state constructor.
  );
  return next == this ? this : next;
}
// copyWith() preserves selectedUser;
// copyWith(selectedUser: Optional.ofNullable(null)) clears it.
```

**FLUTTER-012 — One selector class per feature (MUST).**
- Place all feature selectors as typed static methods on one non-instantiable `abstract final class <Feature>Selectors` in `<feature>.selectors.dart`.
- They are observationally pure and perform no I/O, DI or dispatch.
- Small private deterministic memoization keyed only by immutable selector inputs is allowed under FLUTTER-084; a global mutable state cache is not.
- No stray top-level selector functions.
- ViewModels use these selectors instead of reading raw Redux structures.

```dart
abstract final class UserSelectors {
  static UserEntity? selectedUser(AppState state) =>
      state.user.selectedUser;
}
```

**FLUTTER-006 — Minimal state (MUST).**
- Store durable/cross-screen feature state and operation status centrally.
- Keep transient focus, drafts, animation and similar widget-only state local.
- Do not mirror request lifecycle flags across widget and Redux state.
- State is immutable, has explicit equality/copy semantics; avoid duplicate sources of truth.

**FLUTTER-009 — Middleware handler collaboration (MUST).**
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

**FLUTTER-015 — Typed middleware and reducer handlers (MUST).**

- The feature middleware handles each action in its own private method, `_operation(Store<AppState> store, XxxAction action)`. That method calls the injected use case and processes the result, dispatching the success or fail action. There are no separate handler classes.
- Asynchronous methods return `Future<void>`. Synchronous ones return `void`, never a pointless `async`.
- These methods take the typed action and the Store, never arbitrary business parameters or `BuildContext`.
- Method names remove the `Action` suffix and lowercase the first letter.
- Each feature reducer uses a typed `FeatureState _operationReducer(FeatureState state, XxxAction action)` function registered through `TypedReducer`/`combineReducers`.
- Every `TypedReducer` registration and its handler have **two `///` comment lines**: the first describes the handled action/condition, the second lists the state fields updated.
- Reducers remain pure and should generally return one `copyWith()`.
- One middleware operation reaches another only by dispatching its action (FLUTTER-009).
- A navigation middleware's `call()` is a Redux interface method, not a feature-operation handler, and does not take the handler signature.

```dart
Future<void> _getUsers(Store<AppState> store, GetUsersAction action) async {
  final Either<Failure, List<UserEntity>> result = await getUsers.execute(
    const NoParams(),
  );
  result.fold(
    (Failure failure) => store.dispatch(GetUsersFailAction(failure)),
    (List<UserEntity> users) => store.dispatch(GetUsersSuccessAction(users)),
  );
}

/// Handles a successful user request.
/// Updates UserState.users.
UserState _getUsersSuccessReducer(
  UserState state,
  GetUsersSuccessAction action,
) => state.copyWith(users: action.users);
```

**FLUTTER-032 — Minimal async correctness safeguards (MUST).**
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

**FLUTTER-034 — Composition-only root reducer (MUST).**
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

**FLUTTER-035 — Per-operation status authority (MUST).**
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

**FLUTTER-036 — Focused ViewModels (MUST).**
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

**FLUTTER-037 — Feature-owned logout invalidation (MUST).**
- The session/logout action reaches all applicable feature reducers in the same dispatch.
- Each feature owning private, user-scoped state clears its private snapshots and relevant operation state immediately.
- The root reducer stays composition-only.
- Do not defer private-data cleanup to later middleware-dispatched `ClearFeatureAction` operations.
- Do not reset unrelated public/application preferences merely because a session changes.
- Middleware rejects stale requests/results from the former session (FLUTTER-032).

```dart
ChatState chatReducer(ChatState state, dynamic action) {
  if (action is LogoutAction) {
    return ChatState.initial();
  }
  return combinedChatReducer(state, action);
}
```

**FLUTTER-054 — Equatable for domain and presentation value types (MUST).**
- Domain entities, value objects, Redux states and presentation ViewModels use `Equatable` for meaningful value equality.
- Include every equality-relevant value in `props`.
- Exclude ViewModel callback/function fields from `props`: callback identity is not display-value equality.
- Do not introduce a different value-equality code generator.
- Respect nullable fields with `List<Object?>` where necessary.
- Never use equality to hide mutable state.

```dart
/// A user identified by a stable identifier.
class UserEntity extends Equatable {
  /// The identifier for this user.
  final int id;

  /// Creates a user with [id].
  const UserEntity(this.id);

  /// The values used for equality.
  @override
  List<Object> get props => <Object>[id];
}
```

**FLUTTER-058 — Action forwarding (MUST).**
- Forward each accepted action with `next(action)` exactly once, before side effects.
- An action rejected by a valid operation guard (such as an already-pending duplicate write) is not forwarded and has no side effects.
- Actions this middleware does not handle pass through with `next(action)`.
- The Redux interface `call()` forwards and dispatches the typed private operation handlers.
- Handlers do not call `next` again, and nothing is forwarded after launching asynchronous work.
- Reducers therefore see the accepted request/loading transition before its async operation starts.
- Keep guards minimal and consistent with FLUTTER-032 and FLUTTER-035.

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

**FLUTTER-062 — Mandatory Store-only ViewModel factory (MUST).**
- Every independently Redux-connected widget's typed immutable ViewModel exposes `factory <Widget>ViewModel.fromStore(Store<AppState> store)` as its Redux converter.
- The factory reads state through feature selectors and creates only the dispatch callbacks its widget needs.
- The Store is its only argument: no route IDs, widget inputs, use cases or repositories.
- Route identity and in-page inputs are owned at their appropriate navigation/feature or widget boundary, without parallel state or leaked full Redux state.
- Unconnected presentational widgets need no ViewModel or factory.
- Follow DART-002 member order.
- Exclude callbacks from `Equatable` equality (FLUTTER-054).

```dart
/// Immutable presentation values for the profile widget.
class ProfileViewModel extends Equatable {
  /// Displayed profile name.
  final String name;
  /// Reloads the profile.
  final void Function() onRefresh;

  /// Creates profile presentation values and callbacks.
  const ProfileViewModel({required this.name, required this.onRefresh});

  /// Builds the presentation contract from the application store.
  factory ProfileViewModel.fromStore(Store<AppState> store) =>
      ProfileViewModel(
        name: UserSelectors.name(store.state),
        onRefresh: () => store.dispatch(GetUserAction()),
      );

  /// Equality-relevant presentation values, excluding callbacks.
  @override
  List<Object> get props => <Object>[name];
}
```

**FLUTTER-066 — Route inputs synchronize through the owning Redux action (MUST).**
- Validate GoRouter destination parameters that affect Redux-owned data, selection or presentation, and synchronize them through the owning feature's typed Redux action before the ViewModel reads them through selectors.
- Do not pass a route ID or query parameter to `ViewModel.fromStore(Store<AppState>)`.
- Do not create an alternate globally mutable route context service.
- Inputs used only by pure presentational widgets may stay widget arguments or local UI state.
- Route changes update selection and protect against late results for the previous resource (FLUTTER-032, FLUTTER-033).
- Navigation and state synchronization do not create redundant fetches on rebuild.

```text
/users/42 → parse and validate id=42 → dispatch(SelectUserAction(42))
→ UserSelectors.selectedUserId(state) → ProfileViewModel.fromStore(store)
```

**FLUTTER-072 — Equality-safe StoreConnector distinct optimization (MUST).**
- Use `StoreConnector(distinct: true)` when the ViewModel's `Equatable.props` covers every state-derived value that changes rendering or callback behavior.
- Callback identity stays excluded from equality (FLUTTER-054), but state values/IDs captured by callbacks are in `props`, so callbacks do not go stale.
- When callback meaning can change without reflected equality, do not enable distinct until the contract is corrected; ordinary rebuilds are safer than stale dispatch.
- Do not blanket-enable distinct on every connected widget.
- Where the equality contract is complete, do not require profiling first.

```dart
StoreConnector<AppState, ProfileViewModel>(
  distinct: true, // Only if props cover render and callback semantics.
  converter: ProfileViewModel.fromStore,
  builder: (context, viewModel) => ProfileWidget(viewModel: viewModel),
)
```

**FLUTTER-084 — Simple justified memoization (MUST).**
- Selectors stay observationally pure.
- Small private memoizers for expensive derived values are allowed only with input-keyed, deterministic invalidation tied to immutable input identity/value.
- Do not memoize trivial reads or rely on global mutable application caches, TTL or ad hoc invalidation events.
- Keep one public static selectors class per feature.
- Prefer better normalization/derivation when memoization becomes complicated.

**FLUTTER-085 — Collection representation by need (MUST).**
- Use typed immutable lists by default where suitable.
- Normalize by stable identity when relationships, frequent lookups or updates justify it.
- Do not maintain redundant authoritative representations.

**FLUTTER-092 — One middleware per feature (MUST).**
- Register one Redux middleware per feature.
- It owns action routing, accepted-action guards and FLUTTER-058 forwarding, and calls the feature's use cases directly (FLUTTER-015).
- Its use cases arrive through the constructor, registered in the feature GetIt module.
- Never perform `sl<T>()` lookups inside dispatch, use cases or repositories.

```dart
class UserMiddleware {
  UserMiddleware(this.getUsers, this.saveUser);
  final GetUsersUseCase getUsers;
  final SaveUserUseCase saveUser;
  // call() forwards accepted actions once and runs the matching private method.
}
```
