# Flutter — architecture

[Profile index](../flutter.md)

**FLUTTER-001 — Redux and dependency injection (MUST).** Flutter application-wide and feature state uses Redux, with one application `Store<AppState>` composed at the root. Use Redux middleware, pure reducers, typed actions, selectors, feature state and presentation ViewModels. Use GetIt for dependency registration/injection, consistent with the FleetQR architecture. Do not silently introduce Bloc, Riverpod, Provider as an alternative global state system, or a parallel store.

**FLUTTER-002 — Feature ownership (MUST).** Organize by feature then responsibility, with each Redux feature owning a single immutable `<Feature>State` within `AppState`, its actions, reducer, middleware and selectors as applicable. A feature must not invent independently authoritative list/detail/mutation state stores for the same feature. Cross-feature composition has explicit ownership.

**FLUTTER-005 — Feature boundaries (MUST).** For real data-backed business operations, use feature-owned presentation -> domain use case -> repository contract -> data repository -> datasource. The **domain entity** is the typed representation consumed by domain logic, Redux state and the presentation layer; it must not require JSON serialization. The **data model** extends its corresponding domain entity and owns `fromJson()`/`toJson()` and source-specific representations. Datasources return models; repositories map/return entities; use cases return entities. Inheritance here is an approved Flutter data contract, **not a blanket preference for inheritance across all types or languages**. A UI-only action does not need invented data layers or a use case.

**FLUTTER-013 — Shared method conventions with explicit layer contracts (MUST).** General Dart method naming, documentation and signature conventions live in one authoritative language-style home. Do not duplicate generic method rules across the domain, data, shared and presentation layers. Each layer documents only its real additional contract; for example, a domain use case's public entry method follows its approved `execute()` contract, whereas a domain-independent service may use a behavior-specific method such as `fetchUser()`. Exact naming/signature rules for future layers are reviewed individually before becoming mandatory; this decision does not invent a universal `execute()` requirement for every class.

**FLUTTER-007 — Dependency ownership (MUST).** Register collaborators through GetIt at application/feature composition boundaries, and use explicit dependencies in application/domain code. Do not resolve a service locator inside a business operation. Maintain one canonical dependency/feature implementation.

**FLUTTER-008 — Shared feature ownership (MUST).** General reusable capabilities with their own feature-like behavior may be organized under `shared/features/`, separately from product features, e.g. `shared/features/search_filter/`. A shared capability is independent of product-specific business models and could be package-extracted without depending on the host product. Do not extract packages merely for the sake of an abstraction. `shared/` also holds appropriately reusable smaller widgets/services. Product-specific business behavior remains feature-owned even if reused.

**FLUTTER-024 — Dependency injection by responsibility (MUST).** Register dependencies with GetIt at application/feature composition boundaries. Business logic, one coordinating middleware per feature, typed operation handlers, repositories, use cases and state collaborators receive dependencies explicitly (constructor injection); they do not call the service locator inside their operations. A widget may resolve an approved, stateless UI/lifecycle support service (for example a logger or formatting adapter) with `sl<T>()` at its owning use site. Widgets and ViewModels MUST NOT resolve repositories, use cases, HTTP clients or other data-access dependencies directly. Do not use a widget's GetIt exemption to bypass Redux side-effect ownership.

```dart
class UserMiddleware {
  UserMiddleware(this.getUsers, this.saveUser);
  final GetUsersHandler getUsers;
  final SaveUserHandler saveUser;
}

// Allowed in a widget for a UI-owned helper only:
final ILoggerService logger = sl<ILoggerService>();
```

**FLUTTER-029 — One use case per data-backed business operation (MUST).** Each data-backed business operation has its own operation-specific domain use-case class, exposing `execute()`, even for initially thin CRUD; it depends on repository *interfaces*, not data implementations. The middleware's injected operation handlers invoke use cases, never repositories or datasources. Group related behavior through domain collaborators where there is genuinely shared logic, rather than a single giant `UserUseCase` with unrelated methods. Pure UI-only selections, navigation, reducers, formatters and other non-data-backed local operations do not require artificial use cases. This follows the cross-stack mandatory business operation use-case contract in ARCH-011; Flutter adds its approved Params and data-layer contracts.

```text
GetUserUseCase.execute(params) → IUserRepository.getUser(id)
UpdateUserUseCase.execute(params) → IUserRepository.updateUser(user)
```

**FLUTTER-030 — Dedicated Params for use cases (MUST).** Every use-case `execute()` operation receives a dedicated typed `<Operation>Params` object, even for an operation with one primitive argument. Params belong to the domain contract and must not expose Flutter or data/transport dependencies. A genuinely parameterless operation uses the shared established no-parameters contract rather than inventing arbitrary fake inputs. Reuse an existing semantically identical Params type only when it is truly the same operation contract, not simply because fields happen to match.

```dart
final GetUserParams params = GetUserParams(userId: 42);
final Either<Failure, UserEntity> result = await getUser.execute(params);
```

**FLUTTER-059 — Test meaningful dependency graphs (MUST).** Test GetIt registrations/composition at meaningful feature/application boundaries where incorrect resolution, scope, disposal or collaborator wiring could break real behavior. Verify that representative entry points can be resolved and, when needed, have correct lifetime/scope—not mechanically every individual `sl.register*` call just to achieve a registration count. Favor isolated test scopes and relevant Mocktail collaborators. Do not rely solely on manual application startup to discover broken critical dependency graphs, and do not test framework GetIt internals.

```dart
final UserMiddleware middleware = sl<UserMiddleware>();
expect(middleware, isA<UserMiddleware>());
// Also verify actual wiring/lifetime when it matters.
```

**FLUTTER-063 — Domain repository I-prefix and separate Data implementation (MUST).** Declare each domain repository interface as `I<Resource>Repository` under `domain/repositories/i_<resource>.repository.dart`; implement it in Data as `<Resource>Repository` under `data/repositories/<resource>.repository.dart`. Do not use an `Impl` suffix, place the domain interface in Data, or co-locate a domain repository interface with its Data implementation: cross-layer separation takes precedence over the earlier narrow allowance to co-locate an interface with a same-layer service/datasource. Domain use cases depend on the `I` interface, with GetIt composition wiring concrete implementations.

```text
features/user/domain/repositories/i_user.repository.dart
    → abstract class IUserRepository
features/user/data/repositories/user.repository.dart
    → class UserRepository implements IUserRepository
```

**FLUTTER-068 — Root infrastructure and feature-owned DI containers (MUST).** Register cross-cutting infrastructure (e.g. `ILoggerService`, HTTP client and root routing dependencies) at the root application composition boundary. Each implemented business feature owns a feature-level injection-container module registering its actual datasource(s), data repository, domain use cases, typed operation handlers and one coordinating feature middleware as needed. The root composition invokes those feature registrations in a controlled order. Avoid empty containers for UI-only future placeholders, avoid moving feature-specific registrations into root, and maintain approved constructor injection and meaningful graph tests. All features use the same application GetIt instance rather than independent competing registries.

```dart
/// Registers application infrastructure and its implemented features.
void configureDependencies() {
  registerCoreInfrastructure();
  registerUserFeature();
  registerChatFeature();
}
```

**FLUTTER-088 — Reuse before adding dependencies (MUST).** Check existing project implementations and reusable internal packages before building or adopting a dependency. Prefer SDK/existing capabilities; extract a reusable internal package when stable ownership and reuse justify it. Prefer a mature maintained external package for genuinely complex commodity functionality (e.g. chat infrastructure) when appropriate. Assess license, maintenance, security and integration cost; do not copy private code without authorization.
