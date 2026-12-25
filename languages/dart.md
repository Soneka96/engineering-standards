# Dart

Only what Dart does differently. Examples are abbreviated: the rules still require imports and doc comments.

<!-- standards-requires: generic/style.md, generic/testing.md, generic/commit-checks.md -->

**DART-001 — Explicit local types and final by default (MUST).**
- Declare local variables with an explicit Dart type.
- Use `final` for locals that are not reassigned; omit it only when reassignment is needed.
- Avoid `var` and inferred `final name = ...` for authored local declarations.
- Standard Dart formatting and existing lint constraints still apply.
- This is a local-variable policy: it does not demand redundant type annotations where Dart syntax already defines a type.

```dart
final UserEntity user = result;
final List<UserEntity> users = <UserEntity>[];
int retries = 0; // Reassigned in a retry loop.
```

**DART-002 — Guard nullability; justify `!` and `late` (MUST).**
- Prefer constructor initialization, type promotion, explicit null checks and safe fallbacks over forced `!` unwrapping or `late` state.
- Use `!` only with a documented, provable local invariant, not convenience or wishful thinking.
- Use `late` only when initialization cannot occur normally and the lifecycle guarantees initialization before reading.
- An otherwise avoidable uninitialized read is a correctness bug.
- Framework-managed lifecycle fields are permitted when properly initialized and disposed.

```dart
if (user == null) return;
show(user.name);

// Justified only when a lifecycle method initializes it before any read:
late final StreamSubscription<int> subscription;
```

**DART-003 — Named parameters for larger calls and booleans (MUST).**
- An authored function or constructor with more than two input parameters uses named parameters; mark meaningful required arguments with `required`.
- Every boolean argument is named, even with only one or two inputs; avoid positional flags such as `updateUser(42, true)`.
- Existing framework callback signatures and language-required override interfaces keep their prescribed parameter shapes.
- Do not misuse optional positional arguments or create a wrapper object solely to get around this rule.
- Domain use cases use the profile's Params contract.

```dart
void updateUser(
  int id, {
  required String name,
  required bool notify,
}) {}

updateUser(42, name: 'Ana', notify: true);
```

**DART-004 — Clear asynchronous control flow (MUST).**
- Prefer `async`/`await` for sequential asynchronous steps, error handling or resource lifecycles.
- Do not mark a forwarding method `async` when it simply returns an existing `Future` and needs no `await`; return the Future directly.
- Use `Future<void>` for asynchronous no-result work.
- Reserve `Completer` for callback-to-Future bridging or another justified need.
- `.then()` and Future combinators are valid when they express composition more clearly than imperative await; avoid needless nested chains.

```dart
Future<UserEntity> load() async {
  final UserEntity user = await fetch();
  return user;
}

Future<UserEntity> forward() => fetch();
```

**DART-005 — Const whenever eligible (MUST).**
- Mark authored constructors `const` whenever Dart permits an immutable construction contract.
- Use `const` at eligible instantiation sites, including const collections where appropriate.
- Do not manufacture artificial immutability or change lifecycle ownership just to force a const constructor; respect framework-managed mutable state.
- Prefer analyzer/lint enforcement for mechanical const opportunities when available.

```dart
class UserBadge {
  /// Creates the user badge.
  const UserBadge();
}

const UserBadge badge = UserBadge();
```

**DART-006 — Method names (MUST).**
- `getX()`, such as `getUser()` or `getSelectedUser()`, is a valid method name; do not rename it to `fetch` or `load` for style.
- Use a getter for property-like synchronous access.
- Async methods expose their `Future` types.
- Method names need not say whether I/O happens.

```dart
Future<UserEntity> getUser(int id);
UserEntity? getSelectedUser();
```

- A use case's entry method is `execute()`. A domain-independent service may use a name such as `fetchUser()`.
- Do not require `execute()` of every class.

**DART-007 — Doc comment form (MUST).**
- Doc comments use `///`.

```dart
/// A user profile that can be displayed in the application.
class UserEntity {
  /// The stable identifier of the user.
  final int id;

  /// Creates a user profile with the specified [id].
  const UserEntity(this.id);

  /// Returns whether this user has a valid identifier.
  bool get hasValidId => id > 0;
}
```

```dart
/// Current synchronization lifecycle.
enum SyncStatus {
  /// No synchronization has started.
  idle,

  /// Synchronization finished successfully.
  synced,
}
```

**DART-008 — Names of types and files (MUST).**
- A use case input is `<Operation>Params`, and an interface is named `I<Name>`.
- Central constants are in `core/constants/constants.dart` and enums in `core/constants/enums.dart`.
- Name authored Dart files by architectural responsibility, so they are recognizable outside their folder:
  - `user.entity.dart`, `user.model.dart`, `get_user.usecase.dart`
  - `user.state.dart`, `user.actions.dart`, `user.reducer.dart`, `user.middleware.dart`, `user.selectors.dart`
  - `profile.viewmodel.dart`, `settings.screen.dart`, `profile.widget.dart`
  - `user.repository.dart`, `user_remote.datasource.dart`
- Keep the central `constants.dart`/`enums.dart` and cohesive configuration conventions (STYLE-004).
- Generated `.g.dart`/framework files keep their generated names.
- Suffixes for DTOs, abstract interfaces and tests follow the owning layer's rules; where no rule names one, ask rather than guess.
- There is no `.section.dart` suffix.

**DART-009 — Expected failures (MUST).**
- Use cases return `Either<Failure, T>`, or `Future<Either<Failure, T>>`.
- Failures extend a common `Failure` base with typed variants.
- Use `rethrow`, not `throw error`.

**DART-010 — Automated import sorting (MUST).**
- Use one standardized, configured import-sorting tool per canonical Flutter profile; `import_sorter` (or its centrally designated successor) is the sorting authority for authored source.
- Run the import-sorting command before committing touched Dart files, with CI or formatter checks where available.
- Do not separately require manual grouping or alphabetizing that conflicts with the sorter.
- Keep `dart format` for formatting; it does not replace import sorting.
- When adopted, the tool version and exact command should be pinned/documented in project tooling.

```sh
dart run import_sorter:main --no-comments
dart format .
```

**DART-011 — Standard lints first (MUST).**
- Use standard analyzer/lint tooling before custom rules.
- Add or upgrade enforced_lints only for valuable uncovered conventions.
- Existing package quality is not a reason to require adoption.

**DART-012 — Mocktail (MUST).**
- Use `mocktail` for collaborator mocks in unit and widget tests.
- Declare explicit `Mock` implementations for meaningful dependency seams.
- Use `Fake` implementations where Mocktail needs typed fallback values via `registerFallbackValue`.
- Do not write manual stubs as an alternative mocking framework.
- Do not mock the subject under test.
- Avoid speculative mocks and unnecessary interaction assertions.
- Deterministic fixtures and real/simple value objects need no mocking.

```dart
class MockUserRepository extends Mock implements IUserRepository {}
class FakeUserParams extends Fake implements UserParams {}
```

**DART-013 — Test files (MUST).**
- A test file is named `_test.dart` after its source file, keeping the suffixes, under `test/`.
- Integration tests live in `integration_test/`, and JSON fixtures in `test/files/<feature>/`.
- Put `setUp()` in `main()` only for what every group needs, clean up with `tearDown()` or `addTearDown()`, and prefer small file-local `pump<Widget>()` helpers.
