# C# / ASP.NET Core clean architecture — canonical profile

<!-- standards-requires: workflows/commit-hooks.md -->

This is the general ASP.NET Core application profile; native/C++ hosting is a separate profile. Applies to an opted-in new or changed .NET application, with recorded project exceptions for code that predates adoption or for different host types.

## Layering

**DOTNET-001 — Four Clean Architecture projects, feature-first inside (MUST).** Use Clean Architecture with `Core` (domain entities/value objects), `Application` (use cases, request/response DTOs, repository interfaces), `Infrastructure` (EF Core persistence/repository implementations, external systems) and `API` (controllers, endpoint-facing services and host composition). Keep inward dependency direction: Core independent; Application depends on Core; Infrastructure implements contracts defined inward; API composes the system. Do not import ASP.NET Core or EF Core into Application business operations. Maintain four Clean Architecture projects/assemblies by default, with feature-owned directories *inside each*: `API/Features/User/`, `Application/Features/User/`, `Core/Features/User/`, `Infrastructure/Features/User/`. Root/shared cross-cutting infrastructure belongs in appropriately owned shared areas. Business features span layers through contracts without cyclic project references. Different host topologies require approved exceptions.

**DOTNET-002 — Typed request and response per use case (MUST).** Each business use case has a dedicated typed request DTO and typed response DTO, including single-input/single-output operations, and exposes `ExecuteAsync(request)`. Keep DTOs as validated transport/application contracts with no business rule implementation. One use case owns one primary operation and uses repository interfaces rather than EF Core directly. Avoid duplicate independent business logic inside controllers and API services.

```csharp
public interface IUseCase<TRequest, TResponse>
{
    Task<TResponse> ExecuteAsync(TRequest request, CancellationToken cancellationToken);
}
```

**DOTNET-003 — EF Core behind repository interfaces (MUST).** Use EF Core behind repository interfaces. Infrastructure repository implementations own LINQ filtering, sorting, paging and eager loading as required by their documented contracts; application use cases depend on repository interfaces. Prefer `AsNoTracking()` for read-only queries, inspect generated queries, and use migrations for schema changes. Avoid raw SQL unless justified by a real platform limitation or measured need; keep such exceptions parameterized and behind infrastructure. Database-specific settings remain project-owned.

**DOTNET-004 — Built-in dependency injection (MUST).** Use the built-in ASP.NET Core `IServiceCollection` / dependency injection container and constructor injection with correct scoped, singleton and transient lifetimes. Compose registrations at host boundaries, rather than calling `IServiceProvider` ad hoc from business operations or inventing a parallel GetIt clone. Validate useful DI graphs in tests. Feature-level registration extension methods are fine.

**DOTNET-005 — Declarative and resource-level authorization (MUST).** Require declarative authentication and authorization on HTTP endpoints (e.g. `[Authorize]`, `[AllowAnonymous]`, and policy/role requirements). Prefer class-level `[Authorize]` when all endpoints are protected; make genuinely public endpoints explicit. Extract verified identity from trusted authentication claims and enforce resource/tenant-level authorization in the owning business workflow; attribute presence alone is insufficient. Preserve 401 vs 403 semantics without exposing confidential resource existence.

**DOTNET-006 — One API service per feature (MUST).** Each implemented API business feature has one cohesive `I<Feature>Service` / `<Feature>Service` API-layer boundary called by its controller. It orchestrates appropriate operation-specific use cases, endpoint caching and API-specific coordination; it must not duplicate domain rules or directly own EF Core persistence. Thin forwarding methods within this feature service are permitted because they provide a stable controller-to-application boundary. Create no fake service for a feature with no actual API behavior.

## C# conventions

**DOTNET-007 — Private field naming (MUST).** Private fields use the conventional underscore + camelCase prefix, e.g. `_repository`, `_logger`. Public type/property naming uses ordinary .NET PascalCase and async methods end in `Async`. Project-specific naming that predates adoption can be recorded as an exception.

**DOTNET-008 — Member section order (MUST).** Keep class member **sections** in this order: private fields → constructors → public properties → public methods → private methods. **New members are appended at the end of their appropriate section** (chronological within section); do not alphabetically resort or inject next to semantically related existing members. When editing a class, do not gratuitously reorder pre-existing methods. Respect framework-required declarations and clearly documented specialized class layouts (e.g. cache services).

```csharp
public sealed class UserService
{
    private readonly IUserRepository _repository;

    public UserService(IUserRepository repository) { _repository = repository; }

    public Task<UserResponse> GetUserAsync(GetUserRequest request) =>
        ...;
    // New public methods append after existing public methods.
}
```

**DOTNET-009 — Tests with xUnit and Moq (MUST).** Use xUnit and Moq, meaningful source-mirrored `<Subject>Tests.cs` tests, behavior-based test names, and representative controller/use-case/repository tests including negative paths. Avoid synthetic tests for DTO getters and entity boilerplate unless they enforce actual validation or mapping contracts. Test repository persistence boundaries using real/integration providers when important; do not rely solely on mocked EF Core behavior. Keep verification deterministic.

**DOTNET-010 — Automatic pre-commit verification (MUST).** Require **automatic pre-commit formatting and static analysis** using the shared, pinned commit-hook tooling, just as for Flutter and TypeScript. Use `dotnet format` (or its supported IDE-independent equivalent) on appropriate staged C# files, then run analyzers/build checks before accepting the developer's commit. CI independently verifies formatting, analyzers, build and meaningful tests. A hook **must not create commits automatically** or silently stage unrelated files. Preserve partial staging or fail safely with instructions; use cross-platform tooling rather than assuming Unix-only scripts. See [shared hook contract](../workflows/commit-hooks.md).

## Boundaries

None of these C# rules automatically applies to Java/NeoForge or native C++.
