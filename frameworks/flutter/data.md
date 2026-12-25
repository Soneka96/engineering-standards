# Flutter data

Serialization in Flutter.

<!-- standards-requires: frameworks/flutter/app.md -->

**FLUTTER-016 — Generated JSON serialization (MUST).**
- A new JSON-backed data model extending a domain entity uses `json_serializable` with `build_runner` and generated `fromJson()`/`toJson()`.
- Where this generated convention applies, do not write manual JSON mapping for a new model.
- Keep generated files alongside their model with Dart's `part` mechanism.
- Verify that fields inherited from the entity are included in round-trip serialization.
- Non-JSON data representations need no invented JSON methods.

**FLUTTER-017 — Generated JSON defaults (MUST).**
- Use json_serializable defaults for matching field names and ordinary supported types.
- Add JsonKey or converter annotations only for actual wire-contract differences, defaults, custom conversions or exclusions.
- Test inherited fields and non-default mappings.

**FLUTTER-018 — Expected failures are explicit (MUST).**
- Use cases return `Either<Failure, T>` (`Future<Either<Failure, T>>` where needed) for recoverable, expected domain/operation failures.
- Middleware folds success/failure into typed Redux success/fail actions.
- Do not convert programming defects (invalid state invariants, implementation bugs) into a `Left` to make them disappear.
- Let unexpected exceptions surface to an appropriate exception/logging boundary.
- The repository boundary can translate recoverable transport exceptions into meaningful expected domain failures.
- Failure types belong to domain/shared failure vocabulary; transport exception types do not leak into presentation.

```dart
Future<Either<Failure, UserEntity>> execute(GetUserParams params);
// Expected: Left(UserNotFoundFailure()) or Right(user).
// A programming bug is not disguised as UserNotFoundFailure.
```

**FLUTTER-042 — Models extend entities (MUST).**
- A serializable `Model` extends its `Entity` for ordinary domain data (CLEAN-009).

```text
UserModel extends UserEntity              # Default domain-data mapping.
CreateUserRequestDtoModel                 # Only if the create payload has
                                          # a genuinely distinct contract.
```
