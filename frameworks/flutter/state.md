# Flutter state

Redux as it is written in Flutter.

<!-- standards-requires: frameworks/flutter/app.md -->

**FLUTTER-010 — Redux copyWith and nullable fields (MUST).**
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

**FLUTTER-011 — One selector class per feature (MUST).**
- Place all feature selectors as typed static methods on one non-instantiable `abstract final class <Feature>Selectors` in `<feature>.selectors.dart`.
- They are observationally pure and perform no I/O, DI or dispatch.
- Small private deterministic memoization keyed only by immutable selector inputs is allowed under REDUX-007; a global mutable state cache is not.
- No stray top-level selector functions.
- ViewModels use these selectors instead of reading raw Redux structures.

```dart
abstract final class UserSelectors {
  static UserEntity? selectedUser(AppState state) =>
      state.user.selectedUser;
}
```

**FLUTTER-012 — Typed middleware and reducer handlers (MUST).**
- The feature middleware handles each action in its own private method, `_operation(Store<AppState> store, XxxAction action)`. That method calls the injected use case and processes the result, dispatching the success or fail action. There are no separate handler classes.
- Asynchronous methods return `Future<void>`. Synchronous ones return `void`, never a pointless `async`.
- These methods take the typed action and the Store, never arbitrary business parameters or `BuildContext`.
- Method names remove the `Action` suffix and lowercase the first letter.
- Each feature reducer uses a typed `FeatureState _operationReducer(FeatureState state, XxxAction action)` function registered through `TypedReducer`/`combineReducers`.
- Every `TypedReducer` registration and its handler have **two `///` comment lines**: the first describes the handled action/condition, the second lists the state fields updated.
- Reducers remain pure and should generally return one `copyWith()`.
- One middleware operation reaches another only by dispatching its action (REDUX-012).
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

**FLUTTER-013 — Equatable for domain and presentation value types (MUST).**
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

**FLUTTER-014 — Mandatory Store-only ViewModel factory (MUST).**
- Every independently Redux-connected widget's typed immutable ViewModel exposes `factory <Widget>ViewModel.fromStore(Store<AppState> store)` as its Redux converter.
- The factory reads state through feature selectors and creates only the dispatch callbacks its widget needs.
- The Store is its only argument: no route IDs, widget inputs, use cases or repositories.
- Route identity and in-page inputs are owned at their appropriate navigation/feature or widget boundary, without parallel state or leaked full Redux state.
- Unconnected presentational widgets need no ViewModel or factory.
- Follow STYLE-002 member order.
- Exclude callbacks from `Equatable` equality (FLUTTER-013).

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

**FLUTTER-015 — Equality-safe StoreConnector distinct optimization (MUST).**
- Use `StoreConnector(distinct: true)` when the ViewModel's `Equatable.props` covers every state-derived value that changes rendering or callback behavior.
- Callback identity stays excluded from equality (FLUTTER-013), but state values/IDs captured by callbacks are in `props`, so callbacks do not go stale.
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
