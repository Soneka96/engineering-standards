# Flutter

Only what Flutter forces. Examples in these files are abbreviated: the rules still require imports and doc comments.

<!-- standards-requires: languages/dart.md, architectures/redux.md, generic/ui.md -->

**FLUTTER-001 — GetIt (MUST).**
- Use GetIt for dependency registration and injection. Do not add another state or injection system.
- A widget may resolve a stateless support service, such as a logger, with `sl<T>()`.
- Widgets and view models never resolve repositories, use cases or HTTP clients.
- A widget's lookup never bypasses Redux for side effects.

**FLUTTER-002 — Logger service (MUST).**
- Logging goes through one `ILoggerService`, injected into middleware, repositories and use cases. No `print()` or `debugPrint()`.
- Logging inside third-party packages is not rewritten.

**FLUTTER-003 — Shared and failure types (MUST).**
- A shared capability with feature-like behavior lives under `shared/features/`, such as `shared/features/search_filter/`.
- Exceptions are translated by one shared `IExceptionMapper`.
- Plain entities, `Params`, `Equatable.props` and `copyWith()` need no test files of their own.

**FLUTTER-004 — Screens and widgets (MUST).**
- A `Screen` is a coherent top-level destination or screen-sized content owner.
- A `Widget` is a focused part of a screen, whether small, substantial, reusable or independently Redux-connected.
- There is no separate `Section` class category or `sections/` directory.
- For substantial composition, use descriptive widgets and meaningful nested widget folders.
- A screen can use widgets directly and can own its `StoreConnector` and ViewModel when appropriate.
- Independently Redux-connected child widgets own their own ViewModels (REDUX-005).

**FLUTTER-005 — Extract widgets by cohesive responsibility (MUST).**
- Use the `Screen` and `Widget` categories; there is no obligatory Section category.
- Extract a named Widget when it owns substantial presentation composition, its own state/interaction (such as a form's draft/validation), an independent Redux connection or a reusable contract.
- Do not generate trivial wrappers for each label, padding element or visual row.
- Keep related controllers, validation, focus and draft state together unless a child has an independent interaction responsibility.
- Parent widgets pass only needed typed values/callbacks, not another widget's full ViewModel.

```text
ProfileScreen
  ├─ ProfileFormWidget (draft/validation ownership)
  ├─ AvatarWidget (reusable)
  └─ title Text (inline; no pointless wrapper)
```

**FLUTTER-006 — Stable widget keys for interaction (MUST).**
- Give every authored interactive element a stable, meaningful `Key`: buttons, inputs, toggles, selectable list items and controls.
- Use predictable kebab-case `ValueKey` / `Key` identifiers, with stable item identity where repeated.
- Also key non-interactive containers when tests need to target their appearance or geometry.
- Do not assign arbitrary index-based keys to reordered lists or require keys on purely decorative UI.
- Keys support tests and identity; they do not replace Flutter semantics and accessible labels.

```dart
ElevatedButton(
  key: const Key('save-user'),
  onPressed: save,
  child: const Text('Save'),
)
```

**FLUTTER-007 — Test meaningful dependency graphs (MUST).**
- Test GetIt registrations/composition at meaningful feature/application boundaries where wrong resolution, scope, disposal or collaborator wiring could break real behavior.
- Verify that representative entry points resolve and, when needed, have the correct lifetime/scope.
- Do not mechanically test every `sl.register*` call to reach a registration count.
- Favor isolated test scopes and relevant Mocktail collaborators.
- Do not rely solely on manual application startup to find broken critical dependency graphs.
- Do not test GetIt internals.

```dart
final UserMiddleware middleware = sl<UserMiddleware>();
expect(middleware, isA<UserMiddleware>());
// Also verify actual wiring/lifetime when it matters.
```

**FLUTTER-008 — Feature actions and test doubles (MUST).**

Overrides STYLE-003 and STYLE-010: a feature's typed Redux action classes are grouped in its `<feature>.actions.dart` file, and test-only Mocktail mocks/fakes live in their owning test source.

```text
user.actions.dart → GetUserAction, GetUserSuccessAction, GetUserFailAction
```

**FLUTTER-009 — Domain repository I-prefix and separate Data implementation (MUST).**
- Declare each domain repository interface as `I<Resource>Repository` in `domain/repositories/i_<resource>.repository.dart`.
- Implement it in Data as `<Resource>Repository` in `data/repositories/<resource>.repository.dart`.
- Do not use an `Impl` suffix, place the domain interface in Data, or co-locate it with its Data implementation.
- Cross-layer separation takes precedence over STYLE-003, which allows co-locating an interface with a same-layer service or datasource.
- Domain use cases depend on the `I` interface; GetIt composition wires concrete implementations.

```text
features/user/domain/repositories/i_user.repository.dart
    → abstract class IUserRepository
features/user/data/repositories/user.repository.dart
    → class UserRepository implements IUserRepository
```
