# Flutter — style

[Profile index](../flutter.md)

**FLUTTER-016 — Central constants and enums (MUST).** Manually authored ordinary application constants are declared in one central `core/constants/constants.dart` file, and enums in `core/constants/enums.dart`, rather than having feature-local duplicate files. Name and scope exceptions for genuinely cohesive structured configuration (e.g. route configuration and theme tokens) must remain with their owning configuration: don't flatten routes or theme definitions into unrelated constants. Generated code is not moved. This file-location convention applies to the canonical Flutter stack; other language stacks require their own explicit decisions.

**FLUTTER-019 — Explicit Dart source suffixes (MUST).** Name authored Dart files by their architectural responsibility so they remain recognizable outside their containing folder: `user.entity.dart`, `user.model.dart`, `get_user.usecase.dart`, `user.state.dart`, `user.actions.dart`, `user.reducer.dart`, `user.middleware.dart`, `user.selectors.dart`, `profile.viewmodel.dart`, `settings.screen.dart`, `profile.widget.dart`, `user.repository.dart`, `user_remote.datasource.dart`. Preserve the central `constants.dart`/`enums.dart` and cohesive configuration conventions previously approved; generated `.g.dart`/framework files retain their generated names. Exact special-case suffixes for DTOs, abstract interfaces and tests are reviewed with their owning layer rather than guessed. No `.section.dart` requirement: Decision 016 explicitly rejected Sections as a separate presentation class type.

**FLUTTER-028 — Explicit local types and final by default (MUST).** Declare local variables with an explicit Dart type. Use `final` for locals that are not reassigned; omit `final` only when reassignment is genuinely needed. Avoid `var` and inferred `final name = ...` for authored local declarations. This reconciles another codebase's preference for explicit types with reference immutability; it **does not adopt** its ban on local `final`. Standard Dart formatting and existing lint constraints still apply. This is a local-variable policy; it does not demand redundant type annotations on unrelated contexts where Dart syntax already defines a type.

```dart
final UserEntity user = result;
final List<UserEntity> users = <UserEntity>[];
int retries = 0; // Reassigned in a retry loop.
```

**FLUTTER-043 — Enum absence only when meaningful (MUST).** Keep the approved Flutter enum definitions in the central `core/constants/enums.dart`, but do not insert `none`, `unknown`, or any other synthetic fallback as a mandatory first case. Include an absent/unknown case only when the domain or integration contract can genuinely represent it. Handle invalid external values explicitly rather than automatically mapping them to a misleading state.

```dart
enum UserStatus { active, inactive }
enum SyncStatus { unknown, synced, failed }
```

**FLUTTER-044 — Automated import sorting (MUST).** Use one standardized, configured Dart import-sorting tool per canonical Flutter profile, with `import_sorter` (or its centrally approved successor) as the sorting authority for authored source. Run the standard import-sorting command before committing touched Dart files, with CI or formatter checks where available. Do not separately require manually maintained category groupings or alphabetical rewriting that conflicts with the configured sorter. Keep `dart format` for formatting; it does not replace import sorting. Tool version and exact command should be pinned/documented in consumer project tooling when adopted.

```sh
dart run import_sorter:main --no-comments
dart format .
```

**FLUTTER-045 — Constructor fields first, then constructor, then behavior-grouped members (MUST).** Declare fields used or initialized by a constructor **before that constructor** so its dependencies and state are visible first. Keep other members and related methods grouped by cohesion, responsibility and behavior; do not impose an unrelated public-first/private-first ordering or scatter related methods just to match visibility. Avoid gratuitous member shuffling unrelated to a code change. Narrow framework/generated requirements may override this ordering only through an explicitly applicable contract.

```dart
class UserService {
  final IUserRepository repository;
  UserService(this.repository);

  Future<UserEntity> fetch(int id) => repository.fetch(id);
  void _validateId(int id) { /* validation */ }
}
```

**FLUTTER-046 — One authored production class per file, with narrow exceptions (MUST).** A Dart production source file has one primary class. Group the feature's typed Redux action classes in its established `<feature>.actions.dart` file; an interface and its directly related implementation may share their service or datasource file when genuinely cohesive and consistent with approved layer boundaries. Test-only Mocktail mocks/fakes live in their owning test source. Do not mix unrelated entities, models, use cases or repositories in a single large file to avoid normal source suffixes. Generated declarations retain their generated ownership.

```text
user.entity.dart           → UserEntity
user.model.dart            → UserModel
user.actions.dart          → GetUserAction, GetUserSuccessAction, GetUserFailAction
```

**FLUTTER-047 — Guard nullability; justify `!` and `late` (MUST).** Prefer constructor initialization, type promotion, explicit null checks and safe fallback handling over forced `!` unwrapping or `late` state. Use `!` only with a documented, provable local invariant (not convenience or wishful thinking); use `late` only when initialization cannot occur normally and the lifecycle guarantees initialization before reading. An otherwise avoidable uninitialized read is a correctness bug. Framework lifecycle cases such as `late final AnimationController` are permitted when properly initialized/disposed.

```dart
if (user == null) return;
print(user.name);

// May be justified with an explicit initState()/dispose() lifecycle:
late final AnimationController controller;
```

**FLUTTER-048 — Document every public declaration (MUST).** Authored public Dart classes, enums, extensions, typedefs, public constructors, public fields, getters, setters, and methods must have `///` documentation describing their purpose or API contract. Follow another codebase's public-declaration documentation policy but **do not weaken the owner's approved requirement** simply because a member looks obvious. Brief factual docs are sufficient for simple members; include invariants, units, errors, side effects and parameter semantics when relevant. Avoid misleading boilerplate, duplicated narratives or documentation of generated code. The previously approved mandatory two-line Redux reducer comments remain in force even for private reducer handlers and registrations.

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

**FLUTTER-049 — Named parameters for larger calls and booleans (MUST).** Use named parameters whenever an authored Dart function or constructor has **more than two input parameters**, keeping meaningful required arguments explicit via `required`. All boolean arguments must be **named**, even when a method has only one or two inputs; avoid positional flags such as `updateUser(42, true)`. Existing framework callback signatures and language-required override interfaces retain their prescribed parameter shapes. Do not misuse optional positional arguments or create a wrapper object solely to circumvent this naming rule; use the approved Params class contract for domain use cases.

```dart
void updateUser(
  int id, {
  required String name,
  required bool notify,
}) {}

updateUser(42, name: 'Ana', notify: true);
```

**FLUTTER-051 — Clear asynchronous control flow (MUST).** Prefer `async`/`await` for operations with sequential asynchronous steps, error handling or resource lifecycles. Do not mark a forwarding method `async` when it simply returns an existing `Future` and needs no `await`; prefer direct Future return in that case. Use `Future<void>` for asynchronous no-result work, and reserve `Completer` for genuine callback-to-Future bridging or another justified need. `.then()` and Future combinators remain valid when they express actual composition more clearly than imperative await; avoid needless nested chains.

```dart
Future<UserEntity> load() async {
  final UserEntity user = await fetch();
  return user;
}

Future<UserEntity> forward() => fetch();
```

**FLUTTER-052 — Const whenever eligible (MUST).** Mark authored constructors `const` whenever Dart permits an immutable construction contract, and use `const` for eligible widget/value instantiation sites (including const collections where appropriate). Do not manufacture artificial immutability or change lifecycle ownership just to force a constructor to be const; respect framework-managed mutable state. Prefer analyzer/lint enforcement for mechanical const opportunities when available.

```dart
class UserBadge extends StatelessWidget {
  /// Creates the user badge.
  const UserBadge({super.key});

  // Other documented public members as applicable.
}

// Where a widget instance is stable:
const UserBadge();
```

**FLUTTER-055 — Central injected ILoggerService for production diagnostics (MUST).** Application and Flutter-feature logging uses one canonical `ILoggerService` interface and its configured concrete logger. Inject it into middleware, repositories, use cases and other business collaborators as appropriate; widgets may access the explicitly approved UI-only logger via limited GetIt lookup. Do not retain `print()`, `debugPrint()` or competing loggers in application-owned production diagnostics. Use appropriate log levels, and keep messages/exception context bounded and free of private tokens, user identifiers and sensitive payloads. Runtime-specific framework logging performed by third-party packages is not rewritten solely for this policy.

```dart
logger.info('User list loaded');
logger.error('User request failed', error);
```

**FLUTTER-056 — Document each enum value (MUST).** Every authored enum case has its own meaningful one-line `///` comment explaining what that value represents, even for simple values; the enum itself is separately documented under the approved public-declaration documentation rule. The documentation policy does not require adding meaningless `none` cases: follow the earlier rule to represent absence only when real.

```dart
/// Current synchronization lifecycle.
enum SyncStatus {
  /// No synchronization has started.
  idle,

  /// Synchronization finished successfully.
  synced,
}
```

**FLUTTER-060 — `getX()` names are allowed (MUST NOT ban).** Dart application code may use `getUser()`, `getSelectedUser()` or other `getX()` method names when clear for the codebase; unlike another codebase's local style, do **not** ban `get`-prefixed methods or enforce mandatory `fetch`/`load` renaming. Normal API clarity, responsibility and naming consistency still apply. Getters remain appropriate for property-like synchronous access, and async methods must expose their `Future` types. Method names are not required to encode whether I/O happens.

```dart
Future<UserEntity> getUser(int id);
UserEntity? getSelectedUser();
```

**FLUTTER-089 — Standard lints first (MUST).** Use standard analyzer/lint tooling before custom rules. Add or upgrade enforced_lints only for valuable uncovered conventions; existing package quality is not a reason to require adoption.
