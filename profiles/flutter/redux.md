# Flutter — redux

[Profile index](../flutter.md)

**FLUTTER-003 — State updates (MUST).** Reducers are pure and synchronous; typed actions represent state transitions. Feature middleware and its injected typed operation handlers own asynchronous effects; operation handlers call injected *domain use cases*, not repositories, datasources, HTTP clients or platform APIs directly. For a use-case-backed asynchronous operation, use operation-specific request, success and failure actions. Pure local Redux transitions do not need middleware.

**FLUTTER-004 — Reading state (MUST).** Selectors are the authoritative read/derivation boundary from Redux. A Redux-connected widget owns a dedicated typed ViewModel built from selectors and dispatch callbacks, with its own StoreConnector. Pure presentational children receive values and callbacks instead of store access. No widget or ViewModel performs domain/data I/O.

**FLUTTER-011 — Redux copyWith and nullable fields (MUST).** Each immutable feature state and `AppState` provides a field-independent `copyWith()`. Supplying one property must not implicitly change another. For non-nullable properties, use nullable parameters and `value ?? this.value`. For nullable properties that must support both retaining and clearing, use `Optional<T>?` from Dart's `optional` package: omitted/null wrapper means unchanged, `Optional.ofNullable(value)` provides or clears, and `.orElseNull` reads. Do not introduce `clearX` flags, sentinel objects, or homemade `Optional` variants. A copy returning equal state returns `this` (preserving reducer no-op identity); `copyWith` contains neither business logic nor side effects. Include state fields relevant to equality in `Equatable.props`.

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

**FLUTTER-012 — One selector class per feature (MUST).** Place all feature selectors as typed static methods on one non-instantiable `abstract final class <Feature>Selectors` in `<feature>.selectors.dart`. They are observationally pure and perform no I/O, DI or dispatch; small private deterministic memoization keyed only by immutable selector inputs is allowed under FLUTTER-084, but not a global mutable state cache. Do not introduce stray top-level selector functions. ViewModels consume these selectors rather than reading raw Redux structures directly.

```dart
abstract final class UserSelectors {
  static UserEntity? selectedUser(AppState state) =>
      state.user.selectedUser;
}
```

**FLUTTER-006 — Minimal state (MUST).** Store durable/cross-screen feature state and operation status centrally; keep transient focus, drafts, animation and similar widget-only state local. Do not mirror request lifecycle flags across widget and Redux state. State must be immutable, have explicit equality/copy semantics and avoid duplicate sources of truth.

**FLUTTER-009 — Middleware handler collaboration (MUST).** A middleware handler **must not directly invoke another middleware handler**. If it needs that handler's action-specific behavior, dispatch the handler's typed Redux action so Redux owns routing, guards and the action lifecycle. Do **not** invent actions for general utility code, domain computations, validation, formatting or reusable business operations. Such reuse belongs in an appropriately owned class, domain use case or shared capability. Private helpers may exist for non-action-specific local implementation details, subject to normal cohesion and reuse rules.

```dart
// Correct: another middleware operation is reached through its action.
void _onSave(Store<AppState> store, SaveAction action) {
  store.dispatch(RefreshItemsAction());
}

// Incorrect: one middleware handler calls another handler directly.
// _onSave(...) { _refreshItems(store, RefreshItemsAction()); }
```

**FLUTTER-015 — typed middleware and reducer handlers (MUST).** The coordinating feature middleware's private **action routing** methods use the named `_operation(Store<AppState> store, XxxAction action)` contract and delegate to typed injected operation-handler classes, which expose `Future<void> execute(Store<AppState> store, XxxAction action)` for asynchronous business operations. Router/handler methods take the typed action and Store, never arbitrary business parameters or `BuildContext`. For entirely synchronous routing/handlers use `void`, not pointless `async`. Handler names remove the `Action` suffix and lowercase the first letter. Synchronous handlers with no asynchronous work use `void` instead of pointless `async`. Each feature reducer uses a typed `FeatureState _operationReducer(FeatureState state, XxxAction action)` function registered through `TypedReducer`/`combineReducers`; follow another codebase's method-signature and naming convention for reducers rather than silently changing the existing action semantics. Every `TypedReducer` registration and its handler have **two `///` comment lines**, the first describing the handled action/condition, the second listing the state fields updated. Reducers remain pure and should generally return one `copyWith()`. Keep rule 007: a middleware operation invokes another middleware operation by dispatching its action, not calling the other handler directly. Framework-level navigation middleware's `call()` is a Redux interface method, not a feature-operation handler and does not have the same `Future<void>` signature.

```dart
Future<void> _getUsers(Store store, GetUsersAction action) async {
  await getUsers.execute(store, action); // Delegates to operation handler.
}

/// Handles a successful user request.
/// Updates UserState.users.
UserState _getUsersSuccessReducer(
  UserState state,
  GetUsersSuccessAction action,
) => state.copyWith(users: action.users);
```

**FLUTTER-032 — Minimal async correctness safeguards (MUST).** Preserve existing typed request/success/fail actions and per-operation state. Prevent older request results from replacing a newer selected/page-specific result, reject duplicate pending writes when they would repeat a mutation, and clear private feature snapshots immediately when session authority is lost or switches. Guard acceptance and result dispatch at the smallest feature-owned middleware/reducer boundary with actual relevant identity/request information. Do not introduce generic request coordinators, generation counters, correlation-ID frameworks or global queues unless a concrete problem and added mechanism have separately been approved. A successful write remains completed even if a subsequent refresh fails.

```text
Request user 1 → Request user 2 → response user 2 → show user 2
→ late response user 1 → ignore for current selection
```

**FLUTTER-034 — Composition-only root reducer (MUST).** The application `appReducer` composes feature reducer outputs into `AppState` and preserves original state identity on no-ops; it does not perform authorization decisions, clear individual feature data, call selectors or implement feature policy. Features respond to shared actions through their own reducers in the same dispatch. Application composition and registration are not a second source of business logic.

```dart
AppState appReducer(AppState state, dynamic action) {
  final UserState user = userReducer(state.user, action);
  final ChatState chat = chatReducer(state.chat, action);
  return state.copyWith(user: user, chat: chat);
}
```

**FLUTTER-035 — Per-operation status authority (MUST).** A feature's single Redux state owns each independently observable async operation's status and necessary result/error. Loading, successful completion and failure transitions are driven by that operation's request/success/fail actions and reducer. Do not combine independent operations into a single global `isBusy` that blocks unrelated work; do not duplicate authoritative request status in widget-local booleans. A new form must not inherit stale status from a previous unrelated submission; reset lifecycle status at its actual owning boundary when required. Transient input drafts and focus may remain widget-local.

```dart
UserState(
  loadStatus: OperationStatus.loading,
  saveStatus: OperationStatus.idle,
)
```

**FLUTTER-036 — Focused ViewModels (MUST).** A Redux-connected widget owns a dedicated typed ViewModel that exposes only the selected, presentation-ready values and typed dispatch callbacks needed by that widget. Use approved feature selectors to read/derive state; do not expose `Store<AppState>`, full `AppState` or raw feature state objects as a shortcut. Keep independently connected children responsible for their own ViewModels; pure children receive props and callbacks.

```dart
ProfileViewModel(
  name: UserSelectors.displayName(state),
  isLoading: UserSelectors.isLoading(state),
  onRefresh: () => store.dispatch(GetUserAction()),
)
```

**FLUTTER-037 — Feature-owned logout invalidation (MUST).** The session/logout action reaches all applicable feature reducers in the same Redux dispatch. Every feature that owns private, user-scoped state clears its own private snapshots and relevant operation state immediately; the root reducer remains composition-only. Do not defer private-data cleanup to successive middleware-dispatched `ClearFeatureAction` operations or reset unrelated public/application preferences merely because a session changes. Middleware rejects stale requests/results from the former session as required by the previously approved async-safety rule.

```dart
ChatState chatReducer(ChatState state, dynamic action) {
  if (action is LogoutAction) {
    return ChatState.initial();
  }
  return combinedChatReducer(state, action);
}
```

**FLUTTER-054 — Equatable for domain and presentation value types (MUST).** Domain entities, domain value objects, Redux states and presentation ViewModels use `Equatable` for meaningful value-based equality. Include every equality-relevant value in `props`; exclude ViewModel callback/function fields from `props` because callback identity is not display-value equality. This extends the already approved immutable Redux-state `Equatable` contract without introducing a different value-equality code generator. Respect nullable fields with `List<Object?>` where necessary; never use equality to hide mutable state.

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

**FLUTTER-058 — FleetQR action forwarding (MUST).** A Redux middleware dispatch path forwards each **accepted** action with `next(action)` **exactly once and before side effects**. An action rejected by a valid operation guard (for example an already-pending duplicate write) must neither forward nor perform side effects. Actions not handled by that middleware pass through via `next(action)`. The Redux interface `call()` remains responsible for forwarding and for dispatching the approved typed private operation handlers; do not make handlers call `next` again or forward after launching asynchronous work. This ensures reducers see the accepted request/loading transition before its async operation starts. Keep guards minimal and consistent with Decisions 030 and 033.

```dart
@override
dynamic call(Store<AppState> store, dynamic action, NextDispatcher next) {
  if (action is SaveUserAction) {
    if (store.state.user.saveStatus == OperationStatus.loading) {
      return; // Rejected: no forward, no write.
    }
    final dynamic result = next(action); // Exactly once, before effects.
    saveUser.execute(store, action); // Injected operation handler, async.
    return result;
  }
  return next(action); // Unhandled action still forwarded once.
}
```

**FLUTTER-062 — Mandatory Store-only ViewModel factory (MUST).** Every independently Redux-connected widget's typed immutable ViewModel exposes `factory <Widget>ViewModel.fromStore(Store<AppState> store)` as its canonical Redux converter. The factory reads state through approved feature selectors and creates only its widget's needed typed dispatch callbacks. It accepts the Store as its **only argument**; do not introduce additional route IDs, local widget inputs or direct use cases/repositories into this signature. Route identity and in-page inputs are owned at their appropriate navigation/feature or widget boundary, without inventing parallel state or leaking full Redux state. Plain presentational widgets that do not connect to Redux do not require a ViewModel or factory. Preserve the previously approved constructor-fields-before-constructors order and `Equatable` equality excluding callbacks.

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

**FLUTTER-066 — Route inputs synchronize through the owning Redux action (MUST).** A canonical GoRouter destination's parameters that affect Redux-owned data, selection or presentation are validated and synchronized through the owning feature's typed Redux action before its connected ViewModel reads them through selectors. Do not pass an additional route ID or query parameter to the approved `ViewModel.fromStore(Store<AppState>)` factory, and do not create an alternate globally mutable route context service. Inputs used only by pure presentational widgets may remain widget arguments or local UI state. Route changes must update selection and protect against late results for the previous resource, consistent with Decisions 030 and 031; navigation and state synchronization must not create redundant fetches on rebuild.

```text
/users/42 → parse and validate id=42 → dispatch(SelectUserAction(42))
→ UserSelectors.selectedUserId(state) → ProfileViewModel.fromStore(store)
```

**FLUTTER-072 — Equality-safe StoreConnector distinct optimization (MUST).** Use `StoreConnector(distinct: true)` when the immutable widget-specific ViewModel's `Equatable.props` covers every state-derived value that changes rendering **or callback behavior**. Callback function identity remains excluded from equality (Decision 052), but state values/IDs captured by callbacks must participate in props so distinct does not preserve semantically stale callbacks. When callback meaning can change without reflected equality, do **not** enable distinct until the contract is corrected; ordinary rebuilds are safer than stale dispatch behavior. Do not blanket-enable distinct on every connected widget, and do not require profiling as a prerequisite where the equality contract is already complete.

```dart
StoreConnector<AppState, ProfileViewModel>(
  distinct: true, // Only if props cover render and callback semantics.
  converter: ProfileViewModel.fromStore,
  builder: (context, viewModel) => ProfileWidget(viewModel: viewModel),
)
```

**FLUTTER-084 — Simple justified memoization (MUST; ADR 148).** Selectors remain observationally pure. Small, private memoizers for expensive derived values are allowed only with input-keyed, deterministic invalidation tied to immutable input identity/value. Do not memoize trivial reads or rely on global mutable application caches, TTL or ad hoc invalidation events. Keep one public static selectors class per feature. Prefer better normalization/derivation when memoization becomes complicated.

**FLUTTER-085 — Collection representation by need (MUST).** Use typed immutable lists by default where suitable; normalize by stable identity when relationships, frequent lookups or updates justify it. Do not maintain redundant authoritative representations.

**FLUTTER-092 — Coordinating feature middleware (MUST; ADR 149).** Register **one Redux middleware per feature** that owns action routing, accepted-action guards and FLUTTER-058 next(action) forwarding exactly once. It coordinates multiple **typed operation-handler collaborators**, each using its injected operation-specific domain use case. These collaborators are internal feature handlers, not more Redux middleware and not substitutes for domain use cases. Register them in the feature GetIt module and inject into the middleware at composition; never perform sl<T>() lookups inside dispatch, handlers, use cases or repositories. Preserve FLUTTER-015 typed handler action signatures and Redux operation status semantics.

```dart
class UserMiddleware {
  UserMiddleware(this.getUsers, this.saveUser);
  final GetUsersHandler getUsers;
  final SaveUserHandler saveUser;
  // call() forwards accepted actions once and delegates execution.
}
class GetUsersHandler {
  GetUsersHandler(this.useCase);
  final GetUsersUseCase useCase;
  Future<void> execute(Store<AppState> store, GetUsersAction action) async {
    // useCase.execute(...) and dispatch typed success/failure.
  }
}
```
