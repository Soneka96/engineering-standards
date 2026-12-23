# Flutter — architecture

[Profile index](../flutter.md)

**FLUTTER-001 — Redux and dependency injection (MUST).**
- Application-wide and feature state uses Redux, with one application `Store<AppState>` composed at the root.
- Use Redux middleware, pure reducers, typed actions, selectors, feature state and presentation ViewModels.
- Use GetIt for dependency registration/injection.
- Do not silently introduce Bloc, Riverpod, Provider as an alternative global state system, or a parallel store.

**FLUTTER-002 — Feature ownership (MUST).**
- Organize by feature, then responsibility.
- Each Redux feature owns a single immutable `<Feature>State` within `AppState`, plus its actions, reducer, middleware and selectors as applicable.
- A feature must not invent independently authoritative list/detail/mutation state stores for itself.
- Cross-feature composition has explicit ownership.

**FLUTTER-005 — Feature boundaries (MUST).**
- Real data-backed business operations flow: feature-owned presentation -> domain use case -> repository contract -> data repository -> datasource.
- The **domain entity** is the typed representation used by domain logic, Redux state and presentation; it does not require JSON serialization.
- The **data model** extends its domain entity and owns `fromJson()`/`toJson()` and source-specific representations.
- Datasources return models, repositories map and return entities, use cases return entities.
- This inheritance is the Flutter data contract, not a blanket preference for inheritance across all types or languages.
- A UI-only action needs no invented data layers or use case.

**FLUTTER-013 — Shared method conventions with explicit layer contracts (MUST).**
- General Dart method naming, documentation and signature conventions live in one authoritative language-style home.
- Do not duplicate generic method rules across domain, data, shared and presentation layers.
- Each layer documents only its real additional contract. For example, a domain use case's entry method is `execute()`, while a domain-independent service may use a name such as `fetchUser()`.
- Do not require `execute()` of every class.
- A new layer gets naming or signature rules only when they are written as rules.

**FLUTTER-007 — Dependency ownership (MUST).**
- Register collaborators through GetIt at application/feature composition boundaries.
- Use explicit dependencies in application/domain code.
- Do not resolve a service locator inside a business operation.
- Maintain one canonical dependency/feature implementation.

**FLUTTER-008 — Shared feature ownership (MUST).**
- General reusable capabilities with their own feature-like behavior may live under `shared/features/`, apart from product features, e.g. `shared/features/search_filter/`.
- A shared capability is independent of product-specific business models and could be extracted as a package without depending on the host product.
- Do not extract packages merely for the sake of an abstraction.
- `shared/` also holds appropriately reusable smaller widgets/services.
- Product-specific business behavior stays feature-owned even if reused.

**FLUTTER-024 — Dependency injection by responsibility (MUST).**
- Register dependencies with GetIt at application/feature composition boundaries.
- Business logic, one middleware per feature, repositories, use cases and state collaborators receive dependencies by constructor injection; they do not call the service locator inside their operations.
- A widget may resolve a stateless UI/lifecycle support service (such as a logger or formatting adapter) with `sl<T>()` at its owning use site.
- Widgets and ViewModels MUST NOT resolve repositories, use cases, HTTP clients or other data-access dependencies directly.
- Do not use a widget's GetIt exemption to bypass Redux side-effect ownership.

```dart
class UserMiddleware {
  UserMiddleware(this.getUsers, this.saveUser);
  final GetUsersUseCase getUsers;
  final SaveUserUseCase saveUser;
}

// Allowed in a widget for a UI-owned helper only:
final ILoggerService logger = sl<ILoggerService>();
```

**FLUTTER-029 — One use case per data-backed business operation (MUST).**
- Each data-backed business operation has its own domain use-case class exposing `execute()`, even for initially thin CRUD.
- The use case depends on repository *interfaces*, not data implementations.
- The feature middleware invokes use cases, never repositories or datasources.
- Group genuinely shared logic through domain collaborators, not one giant `UserUseCase` with unrelated methods.
- UI-only selections, navigation, reducers, formatters and other non-data-backed local operations need no use case.
- This follows ARCH-011; Flutter adds its Params and data-layer contracts.

```text
GetUserUseCase.execute(params) → IUserRepository.getUser(id)
UpdateUserUseCase.execute(params) → IUserRepository.updateUser(user)
```

**FLUTTER-030 — Dedicated Params for use cases (MUST).**
- Every use-case `execute()` receives a dedicated typed `<Operation>Params` object, even for one primitive argument.
- Params belong to the domain contract and expose no Flutter or data/transport dependencies.
- A genuinely parameterless operation uses the application's single shared no-parameters type, not invented fake inputs.
- Reuse a Params type only when it is truly the same operation contract, not merely because fields match.

```dart
final GetUserParams params = GetUserParams(userId: 42);
final Either<Failure, UserEntity> result = await getUser.execute(params);
```

**FLUTTER-059 — Test meaningful dependency graphs (MUST).**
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

**FLUTTER-063 — Domain repository I-prefix and separate Data implementation (MUST).**
- Declare each domain repository interface as `I<Resource>Repository` in `domain/repositories/i_<resource>.repository.dart`.
- Implement it in Data as `<Resource>Repository` in `data/repositories/<resource>.repository.dart`.
- Do not use an `Impl` suffix, place the domain interface in Data, or co-locate it with its Data implementation.
- Cross-layer separation takes precedence over DART-003, which allows co-locating an interface with a same-layer service or datasource.
- Domain use cases depend on the `I` interface; GetIt composition wires concrete implementations.

```text
features/user/domain/repositories/i_user.repository.dart
    → abstract class IUserRepository
features/user/data/repositories/user.repository.dart
    → class UserRepository implements IUserRepository
```

**FLUTTER-068 — Root infrastructure and feature-owned DI containers (MUST).**
- Register cross-cutting infrastructure (e.g. `ILoggerService`, HTTP client, root routing dependencies) at the root composition boundary.
- Each implemented business feature owns an injection-container module registering its actual datasources, data repository, domain use cases and one feature middleware as needed.
- The root composition invokes those feature registrations in a controlled order.
- Avoid empty containers for UI-only future placeholders.
- Avoid moving feature-specific registrations into root.
- Keep constructor injection and meaningful graph tests.
- All features use the same application GetIt instance, not competing registries.

```dart
/// Registers application infrastructure and its implemented features.
void configureDependencies() {
  registerCoreInfrastructure();
  registerUserFeature();
  registerChatFeature();
}
```

**FLUTTER-088 — Reuse before adding dependencies (MUST).**
- Check existing project implementations and reusable internal packages before building or adopting a dependency.
- Prefer SDK/existing capabilities.
- Extract a reusable internal package when stable ownership and reuse justify it.
- Prefer a mature maintained external package for genuinely complex commodity functionality (e.g. chat infrastructure) when appropriate.
- Assess license, maintenance, security and integration cost.
- Do not copy private code without authorization.
