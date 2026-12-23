# Shared Dart conventions

Apply to all authored Dart, in any application kind.

Examples are abbreviated: they may omit imports, documentation comments and unrelated members. The rules still require them.

**DART-001 — Explicit local types and final by default (MUST).**
- Declare local variables with an explicit Dart type.
- Use `final` for locals that are not reassigned; omit it only when reassignment is genuinely needed.
- Avoid `var` and inferred `final name = ...` for authored local declarations.
- Standard Dart formatting and existing lint constraints still apply.
- This is a local-variable policy: it does not demand redundant type annotations where Dart syntax already defines a type.

```dart
final UserEntity user = result;
final List<UserEntity> users = <UserEntity>[];
int retries = 0; // Reassigned in a retry loop.
```

**DART-002 — Constructor fields first, then constructor, then behavior-grouped members (MUST).**
- Declare fields used or initialized by a constructor before that constructor, so its dependencies and state are visible first.
- Group other members and related methods by cohesion, responsibility and behavior.
- Do not impose an unrelated public-first/private-first ordering or scatter related methods to match visibility.
- Avoid gratuitous member shuffling unrelated to a code change.
- Narrow framework/generated requirements may override this order only through a rule that says so.

```dart
class UserService {
  final IUserRepository repository;
  UserService(this.repository);

  Future<UserEntity> fetch(int id) => repository.fetch(id);
  void _validateId(int id) { /* validation */ }
}
```

**DART-003 — One authored production class per file, with narrow exceptions (MUST).**
- A Dart production source file has one primary class.
- An interface and its directly related implementation may share a file when genuinely cohesive and consistent with layer boundaries.
- Do not mix unrelated entities, models, use cases or repositories in one large file to avoid normal source suffixes.
- Generated declarations retain their generated ownership.

```text
user.entity.dart → UserEntity
user.model.dart  → UserModel
```

**DART-004 — Guard nullability; justify `!` and `late` (MUST).**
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

**DART-005 — Document every public declaration (MUST).**
- Authored public Dart classes, enums, extensions, typedefs, public constructors, public fields, getters, setters and methods have `///` documentation describing their purpose or API contract.
- Do not skip a member because it looks obvious.
- Brief factual docs suffice for simple members; include invariants, units, errors, side effects and parameter semantics when relevant.
- Avoid misleading boilerplate, duplicated narratives and documentation of generated code.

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

**DART-006 — Named parameters for larger calls and booleans (MUST).**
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

**DART-007 — Clear asynchronous control flow (MUST).**
- Prefer `async`/`await` for sequential asynchronous steps, error handling or resource lifecycles.
- Do not mark a forwarding method `async` when it simply returns an existing `Future` and needs no `await`; return the Future directly.
- Use `Future<void>` for asynchronous no-result work.
- Reserve `Completer` for genuine callback-to-Future bridging or another justified need.
- `.then()` and Future combinators are valid when they express composition more clearly than imperative await; avoid needless nested chains.

```dart
Future<UserEntity> load() async {
  final UserEntity user = await fetch();
  return user;
}

Future<UserEntity> forward() => fetch();
```

**DART-008 — Const whenever eligible (MUST).**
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

**DART-009 — Document each enum value (MUST).**
- Every authored enum case has its own meaningful one-line `///` comment explaining what the value represents, even for simple values.
- The enum itself is documented under DART-005.
- Do not add meaningless `none` cases to document: represent absence only when real.

```dart
/// Current synchronization lifecycle.
enum SyncStatus {
  /// No synchronization has started.
  idle,

  /// Synchronization finished successfully.
  synced,
}
```

**DART-010 — `getX()` names (MUST).**
- `getX()`, such as `getUser()` or `getSelectedUser()`, is a valid method name; do not rename it to `fetch` or `load` for style.
- Use a getter for property-like synchronous access.
- Async methods expose their `Future` types.
- Method names need not say whether I/O happens.

```dart
Future<UserEntity> getUser(int id);
UserEntity? getSelectedUser();
```
