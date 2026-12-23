# Flutter — data

[Profile index](../flutter.md)

**FLUTTER-010 — Generated JSON serialization (MUST).**
- A new JSON-backed data model extending a domain entity uses `json_serializable` with `build_runner` and generated `fromJson()`/`toJson()`.
- Where this generated convention applies, do not write manual JSON mapping for a new model.
- Keep generated files alongside their model with Dart's `part` mechanism.
- Verify that fields inherited from the entity are included in round-trip serialization.
- Non-JSON data representations need no invented JSON methods.

**FLUTTER-026 — Only necessary datasources (MUST).**
- A feature's data repository accesses external sources through its appropriate data-layer datasource contracts.
- Create remote, local or other datasource implementations only when the feature actually uses those sources; no empty or placeholder datasource.
- The repository owns source coordination, model-to-entity conversion and domain failure translation.
- Middleware, ViewModels, widgets and domain use cases do not call a datasource directly.

```text
features/user/data/
  datasources/user_remote.datasource.dart
  repositories/user.repository.dart
# Add user_local.datasource.dart only when persistent local data is required.
```

**FLUTTER-027 — Expected failures are explicit (MUST).**
- Use cases return `Either<Failure, T>` (`Future<Either<Failure, T>>` where needed) for recoverable, expected domain/operation failures.
- Middleware folds success/failure into typed Redux success/fail actions.
- Do not convert programming defects (invalid state invariants, implementation bugs) into a `Left` to make them disappear.
- Let unexpected exceptions surface to an appropriate exception/logging boundary.
- The repository boundary can translate genuinely recoverable transport exceptions into meaningful expected domain failures.
- Failure types belong to domain/shared failure vocabulary; transport exception types do not leak into presentation.

```dart
Future<Either<Failure, UserEntity>> execute(GetUserParams params);
// Expected: Left(UserNotFoundFailure()) or Right(user).
// A programming bug is not disguised as UserNotFoundFailure.
```

**FLUTTER-031 — One central Failure hierarchy (MUST).**
- Define and maintain expected failure types in the application's single central domain-safe hierarchy under `core/errors/` (or its canonical equivalent).
- Use a common `Failure` base with meaningfully typed variants, including business-specific variants when justified.
- Do not scatter independent `Failure` classes across feature directories or duplicate equivalent failures.
- A feature can refer to a central failure type without owning a parallel class.
- The hierarchy is independent of Flutter widgets, transport DTOs, platform networking and repository implementations.
- Only failure type definitions are centralized; the responsible layer detects, catches and translates errors (FLUTTER-027).

```text
core/errors/
  failure.dart             # Failure base and canonical variants
# Example variants: NetworkFailure, ValidationFailure, UserNotFoundFailure
# features/user/domain/ imports the shared failure vocabulary
```

**FLUTTER-042 — Entities first, DTOs only when semantically necessary (MUST).**
- Use the `Entity` + extending serializable `Model` boundary for ordinary domain data.
- Add a separate DTO contract or DTO model only when a transfer/operation payload differs in semantics or shape from the entity and model.
- Do not generate parallel DTO classes as boilerplate.
- Data-only request/response representations may stay in the data layer.
- Domain-visible DTO contracts are domain-safe and have explicit mapping at the appropriate boundary.
- This does not bypass domain `Params` types (FLUTTER-030) or generated serialization for JSON-backed data models.

```text
UserModel extends UserEntity              # Default domain-data mapping.
CreateUserRequestDtoModel                 # Only if the create payload has
                                          # a genuinely distinct contract.
```

**FLUTTER-050 — Typed exception handling with an explicit boundary fallback (MUST).**
- Catch known, recoverable runtime/transport exceptions by type at the layer authorized to translate them into a central `Failure` when appropriate.
- Do not blanket-convert unknown errors into `Left(UnknownFailure())`; an unexpected implementation bug stays exceptional.
- A broad `catch (error, stackTrace)` may be used at a genuine application boundary to log bounded, non-sensitive context and `rethrow`, preserving the original stack.
- Handle asynchronous errors.
- Do not silently swallow exceptions or use `throw error` when `rethrow` is possible.

```dart
try {
  final UserModel model = await datasource.getUser(id);
  return Right(model);
} on NetworkException catch (error) {
  return Left(exceptionMapper.mapExceptionToFailure(error));
} catch (error, stackTrace) {
  logger.error('User request failed', error, stackTrace);
  rethrow;
}
```

**FLUTTER-053 — Empty versus absent collections (MUST).**
- A successfully evaluated collection with zero elements is an appropriately typed empty collection, not `null`.
- A nullable collection is permitted only when `null` means something materially different, such as not loaded, unavailable or not provided, and the contract documents it.
- Do not make `null` and `[]` interchangeable.
- For Redux-backed operations, the operation status (FLUTTER-035) is the authority for loading/error lifecycle.

```dart
final List<UserEntity> users = <UserEntity>[]; // Loaded with no users.
List<UserEntity>? cachedUsers;          // Null means cache not loaded.
```

**FLUTTER-074 — Datasources throw typed external exceptions (MUST).**
- A datasource returns the source's data-layer model on success.
- On an expected source failure it throws an appropriate typed external/transport/storage exception.
- It does not return `Either<Failure, Model>`, reference domain `Failure` types or translate errors into domain semantics.
- Its repository catches recognized exceptions, maps them into the central Failure hierarchy and returns `Either<Failure, Entity>`; the domain use case carries that contract to middleware.
- Unexpected implementation errors stay exceptions, not business outcomes.
- This applies to remote and local datasources.

```text
UserRemoteDatasource.getUser() → UserModel or throws NotFoundException
UserRepository.getUser() → Right(UserEntity) or Left(Failure)
GetUserUseCase.execute(params) → Either<Failure, UserEntity>
```

**FLUTTER-075 — Shared injected IExceptionMapper (MUST).**
- Maintain exactly one shared `IExceptionMapper` domain-safe exception-to-Failure contract, with its concrete implementation composed through GetIt.
- Repositories receive it by constructor injection and use it for recognized expected datasource exceptions, instead of recreating mapping tables.
- The mapping can express meaningful typed domain failures; pass operation context where necessary without making the mapper depend on widget or network layers.
- Typed catches remain preferred.
- An unexpected defect is logged/rethrown only at a legitimate boundary, not mapped to a recoverable `Failure`.
- Do not acquire the mapper with `sl<IExceptionMapper>()` within a repository method (FLUTTER-024).

```dart
/// Repository for user data.
class UserRepository implements IUserRepository {
  final IUserRemoteDatasource datasource;
  final IExceptionMapper exceptionMapper;

  /// Creates the user repository with its required collaborators.
  UserRepository(this.datasource, this.exceptionMapper);

  /// Returns a user or an expected failure.
  Future<Either<Failure, UserEntity>> getUser(int id) async {
    try {
      final UserModel model = await datasource.getUser(id);
      return Right(model);
    } on NotFoundException catch (error) {
      return Left(exceptionMapper.mapExceptionToFailure(error));
    }
  }
}
```

**FLUTTER-082 — Generated JSON defaults (MUST).**
- Use json_serializable defaults for matching field names and ordinary supported types.
- Add JsonKey or converter annotations only for actual wire-contract differences, defaults, custom conversions or exclusions.
- Test inherited fields and non-default mappings.
