# Shared Dart conventions

Apply to all authored Dart, in any application kind.

Examples are abbreviated: they may omit imports, documentation comments and unrelated members. The rules still require them.

**DART-001 — Explicit local types and final by default (MUST).** Declare local variables with an explicit Dart type. Use `final` for locals that are not reassigned; omit `final` only when reassignment is genuinely needed. Avoid `var` and inferred `final name = ...` for authored local declarations. Standard Dart formatting and existing lint constraints still apply. This is a local-variable policy; it does not demand redundant type annotations on unrelated contexts where Dart syntax already defines a type.

```dart
final UserEntity user = result;
final List<UserEntity> users = <UserEntity>[];
int retries = 0; // Reassigned in a retry loop.
```

**DART-002 — Constructor fields first, then constructor, then behavior-grouped members (MUST).** Declare fields used or initialized by a constructor **before that constructor** so its dependencies and state are visible first. Keep other members and related methods grouped by cohesion, responsibility and behavior; do not impose an unrelated public-first/private-first ordering or scatter related methods just to match visibility. Avoid gratuitous member shuffling unrelated to a code change. Narrow framework/generated requirements may override this ordering only through a rule that says so.

```dart
class UserService {
  final IUserRepository repository;
  UserService(this.repository);

  Future<UserEntity> fetch(int id) => repository.fetch(id);
  void _validateId(int id) { /* validation */ }
}
```

**DART-003 — One authored production class per file, with narrow exceptions (MUST).** A Dart production source file has one primary class. An interface and its directly related implementation may share a file when genuinely cohesive and consistent with layer boundaries. Do not mix unrelated entities, models, use cases or repositories in a single large file to avoid normal source suffixes. Generated declarations retain their generated ownership.

```text
user.entity.dart → UserEntity
user.model.dart  → UserModel
```

**DART-004 — Guard nullability; justify `!` and `late` (MUST).** Prefer constructor initialization, type promotion, explicit null checks and safe fallback handling over forced `!` unwrapping or `late` state. Use `!` only with a documented, provable local invariant (not convenience or wishful thinking); use `late` only when initialization cannot occur normally and the lifecycle guarantees initialization before reading. An otherwise avoidable uninitialized read is a correctness bug. Framework-managed lifecycle fields are permitted when properly initialized and disposed.

```dart
if (user == null) return;
show(user.name);

// Justified only when a lifecycle method initializes it before any read:
late final StreamSubscription<int> subscription;
```

**DART-005 — Document every public declaration (MUST).** Authored public Dart classes, enums, extensions, typedefs, public constructors, public fields, getters, setters, and methods must have `///` documentation describing their purpose or API contract. Do not skip a member because it looks obvious. Brief factual docs are sufficient for simple members; include invariants, units, errors, side effects and parameter semantics when relevant. Avoid misleading boilerplate, duplicated narratives or documentation of generated code.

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

**DART-006 — Named parameters for larger calls and booleans (MUST).** Use named parameters whenever an authored Dart function or constructor has **more than two input parameters**, keeping meaningful required arguments explicit via `required`. All boolean arguments must be **named**, even when a method has only one or two inputs; avoid positional flags such as `updateUser(42, true)`. Existing framework callback signatures and language-required override interfaces retain their prescribed parameter shapes. Do not misuse optional positional arguments or create a wrapper object solely to circumvent this naming rule; use the profile's Params contract for domain use cases.

```dart
void updateUser(
  int id, {
  required String name,
  required bool notify,
}) {}

updateUser(42, name: 'Ana', notify: true);
```

**DART-007 — Clear asynchronous control flow (MUST).** Prefer `async`/`await` for operations with sequential asynchronous steps, error handling or resource lifecycles. Do not mark a forwarding method `async` when it simply returns an existing `Future` and needs no `await`; prefer direct Future return in that case. Use `Future<void>` for asynchronous no-result work, and reserve `Completer` for genuine callback-to-Future bridging or another justified need. `.then()` and Future combinators remain valid when they express actual composition more clearly than imperative await; avoid needless nested chains.

```dart
Future<UserEntity> load() async {
  final UserEntity user = await fetch();
  return user;
}

Future<UserEntity> forward() => fetch();
```

**DART-008 — Const whenever eligible (MUST).** Mark authored constructors `const` whenever Dart permits an immutable construction contract, and use `const` for eligible value instantiation sites (including const collections where appropriate). Do not manufacture artificial immutability or change lifecycle ownership just to force a constructor to be const; respect framework-managed mutable state. Prefer analyzer/lint enforcement for mechanical const opportunities when available.

```dart
class UserBadge {
  /// Creates the user badge.
  const UserBadge();
}

const UserBadge badge = UserBadge();
```

**DART-009 — Document each enum value (MUST).** Every authored enum case has its own meaningful one-line `///` comment explaining what that value represents, even for simple values; the enum itself is separately documented under DART-005. The documentation policy does not require adding meaningless `none` cases: represent absence only when real.

```dart
/// Current synchronization lifecycle.
enum SyncStatus {
  /// No synchronization has started.
  idle,

  /// Synchronization finished successfully.
  synced,
}
```

**DART-010 — `getX()` names are allowed (MUST).** Dart application code may use `getUser()`, `getSelectedUser()` or other `getX()` method names when clear for the codebase; reviewers and agents MUST NOT ban `get`-prefixed methods or force `fetch`/`load` renaming. Normal API clarity, responsibility and naming consistency still apply. Getters remain appropriate for property-like synchronous access, and async methods must expose their `Future` types. Method names are not required to encode whether I/O happens.

```dart
Future<UserEntity> getUser(int id);
UserEntity? getSelectedUser();
```
