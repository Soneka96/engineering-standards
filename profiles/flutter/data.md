# Flutter — data

[Profile index](../flutter.md)

**FLUTTER-010 — Generated JSON serialization (MUST).** A new JSON-backed data model extending a domain entity uses `json_serializable` with `build_runner` and generated `fromJson()`/`toJson()` implementations. Do not write manual JSON mapping for a new model where this generated convention applies. Keep generated files alongside their owning model via Dart's `part` mechanism. Explicitly verify that fields inherited from the entity are included in round-trip serialization; the inheritance contract is not an excuse for silently missing inherited fields. Non-JSON data representations are not required to invent JSON methods.

**FLUTTER-026 — Only necessary datasources (MUST).** A feature's data repository accesses concrete external sources through its appropriate data-layer datasource contract(s). Create remote, local or other datasource implementations **only when the feature actually uses those sources**: a remote-only feature does not need an empty local datasource, and a local-only feature does not need a remote placeholder. The repository still owns source coordination, model-to-entity conversion and domain failure translation. Do not have middleware, ViewModels, widgets or domain use cases call a datasource directly.

```text
features/user/data/
  datasources/user_remote.datasource.dart
  repositories/user.repository.dart
# Add user_local.datasource.dart only when persistent local data is required.
```

**FLUTTER-027 — Expected failures are explicit (MUST).** Use cases return `Either<Failure, T>` (asynchronously `Future<Either<Failure, T>>` where needed) for recoverable, expected domain/operation failures. Middleware folds success/failure into the approved typed Redux success/fail actions. Do not convert programming defects (e.g. invalid state invariants or implementation bugs) into a normal `Left` merely to make them disappear; allow unexpected exceptions to surface to an appropriate exception/logging boundary. Transport exceptions can be translated at the repository boundary into meaningful expected domain failures when genuinely recoverable. Failure types belong to domain/shared failure vocabulary; transport exception types do not leak into presentation.

```dart
Future<Either<Failure, UserEntity>> execute(GetUserParams params);
// Expected: Left(UserNotFoundFailure()) or Right(user).
// A programming bug is not disguised as UserNotFoundFailure.
```

**FLUTTER-031 — One central Failure hierarchy (MUST).** Expected failure types are defined and maintained in the application's single central domain-safe failure hierarchy under `core/errors/` (or its canonical equivalent). Use a common `Failure` base with meaningfully typed variants, including business-specific variants when justified. Do not scatter independent `Failure` class definitions across feature directories or duplicate equivalent failures. A feature can refer to an existing central failure type without owning a parallel class. The central hierarchy remains independent of Flutter widgets, transport DTOs, platform networking and repository implementations. This is a deliberate decision to centralize *failure type definitions*; where errors are detected, caught and translated remains with the responsible layer (Decision 025).

```text
core/errors/
  failure.dart             # Failure base and canonical variants
# Example variants: NetworkFailure, ValidationFailure, UserNotFoundFailure
# features/user/domain/ imports the shared failure vocabulary
```

**FLUTTER-042 — Entities first, DTOs only when semantically necessary (MUST).** Use the established `Entity` + extending serializable `Model` boundary for ordinary domain data. Introduce a separate DTO contract or DTO model only when a distinct transfer/operation payload has different semantics or shape from the entity and model; do not generate parallel DTO classes as boilerplate. Data-only request/response representations may stay in the data layer; domain-visible DTO contracts must be domain-safe and have explicit mapping at the appropriate boundary. This does not bypass the separately approved operation-specific domain `Params` types or generated serialization for JSON-backed data models.

```text
UserModel extends UserEntity              # Default domain-data mapping.
CreateUserRequestDtoModel                 # Only if the create payload has
                                          # a genuinely distinct contract.
```

**FLUTTER-050 — Typed exception handling with an explicit boundary fallback (MUST).** Catch known, recoverable runtime/transport exceptions by type at the layer authorized to translate them into a central `Failure` when appropriate. Do not blanket-convert unknown errors into `Left(UnknownFailure())`; an unexpected implementation bug remains exceptional. A broad `catch (error, stackTrace)` may be used at a genuine application boundary to log bounded, non-sensitive diagnostic context and `rethrow` while preserving the original stack. Handle asynchronous errors; do not silently swallow exceptions or use `throw error` when `rethrow` is possible. This refines, rather than replaces, decisions 025 and 029.

```dart
try {
  return await remote.fetchUser();
} on DioException catch (error) {
  return Left(NetworkFailure());
} catch (error, stackTrace) {
  logger.error(error, stackTrace);
  rethrow;
}
```

**FLUTTER-053 — Empty versus absent collections (MUST).** A successfully evaluated collection result with zero elements returns an appropriately typed empty collection, not `null`. A nullable collection is permitted only when `null` communicates a materially different state such as not loaded, unavailable or not provided, and the contract documents that distinction. Do not make `null` and `[]` interchangeable. Maintain the separately approved Redux operation status as the authority for loading/error lifecycle when that operation is Redux-backed.

```dart
List<UserEntity> users = <UserEntity>[]; // Loaded with no users.
List<UserEntity>? cachedUsers;          // Null means cache not loaded.
```

**FLUTTER-074 — Datasources throw typed external exceptions (MUST).** A datasource returns the source's data-layer model on success and throws an appropriate typed external/transport/storage exception for an expected source failure. It does **not** return `Either<Failure, Model>`, reference application-domain `Failure` types or translate external errors to final domain semantics itself. Its owning repository catches recognized exceptions, maps them into the centralized Failure hierarchy and returns `Either<Failure, Entity>`; a domain use case carries that contract to middleware. Unexpected implementation errors must continue to surface as exceptions rather than being converted to normal business outcomes. Applies consistently to remote and local datasources.

```text
UserRemoteDatasource.getUser() → UserModel or throws NotFoundException
UserRepository.getUser() → Right(UserEntity) or Left(Failure)
GetUserUseCase.execute(params) → Either<Failure, UserEntity>
```

**FLUTTER-075 — Shared injected IExceptionMapper (MUST).** Maintain exactly one shared `IExceptionMapper` domain-safe exception-to-Failure mapping contract with a concrete implementation composed through GetIt. Repositories use this central mapper, injected through their constructors, for recognized expected datasource exceptions rather than independently recreating common mapping tables. The mapping remains capable of expressing meaningful typed domain failures; pass operation context where necessary without making the mapper depend on widget or network layers. Typed catches remain preferred, and an unexpected defect is logged/rethrown only at a legitimate boundary, not blindly mapped to a recoverable `Failure`. Do **not** acquire the mapper via `sl<IExceptionMapper>()` within a repository method, preserving Decision 022.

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

**FLUTTER-082 — Generated JSON defaults (MUST).** Use json_serializable defaults for matching field names and ordinary supported types. Add JsonKey or converter annotations only for actual wire-contract differences, defaults, custom conversions or exclusions. Test inherited fields and non-default mappings.
