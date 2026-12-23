# C# / ASP.NET Core clean architecture — canonical profile

<!-- standards-requires: profiles/base.md, workflows/commit-hooks.md -->

This is the general ASP.NET Core application profile; native/C++ hosting is a separate profile. Applies to an opted-in new or changed .NET application, with recorded project exceptions for code that predates adoption or for different host types.

## Layering

**DOTNET-001 — Four Clean Architecture projects, feature-first inside (MUST).**
- Use four Clean Architecture projects/assemblies by default:

| Project | Holds |
| --- | --- |
| `Core` | domain entities/value objects |
| `Application` | use cases, request/response DTOs, repository interfaces |
| `Infrastructure` | EF Core persistence/repository implementations, external systems |
| `API` | controllers, endpoint-facing services, host composition |

- Dependencies point inward: Core is independent, Application depends on Core, Infrastructure implements inward contracts, API composes the system.
- Do not import ASP.NET Core or EF Core into Application business operations.
- Each project has feature-owned directories: `API/Features/User/`, `Application/Features/User/`, `Core/Features/User/`, `Infrastructure/Features/User/`.
- Root/shared cross-cutting infrastructure belongs in appropriately owned shared areas.
- Features span layers through contracts, without cyclic project references.
- Different host topologies require approved exceptions.

**DOTNET-002 — Typed request and response per use case (MUST).**
- Each business use case has a dedicated typed request DTO and response DTO, even with a single input and output, and exposes `ExecuteAsync(request)`.
- DTOs are validated transport/application contracts with no business rules.
- One use case owns one primary operation and uses repository interfaces, not EF Core directly.
- Avoid duplicate business logic in controllers and API services.

```csharp
public interface IUseCase<TRequest, TResponse>
{
    Task<TResponse> ExecuteAsync(TRequest request, CancellationToken cancellationToken);
}
```

**DOTNET-003 — EF Core behind repository interfaces (MUST).**
- Use EF Core behind repository interfaces; application use cases depend on the interfaces.
- Infrastructure repositories own LINQ filtering, sorting, paging and eager loading as their documented contracts require.
- Prefer `AsNoTracking()` for read-only queries.
- Inspect generated queries.
- Use migrations for schema changes.
- Avoid raw SQL unless justified by a real platform limitation or measured need; keep exceptions parameterized and behind infrastructure.
- Database-specific settings stay project-owned.

**DOTNET-004 — Built-in dependency injection (MUST).**
- Use the built-in ASP.NET Core `IServiceCollection` container and constructor injection, with correct scoped, singleton and transient lifetimes.
- Compose registrations at host boundaries.
- Do not call `IServiceProvider` ad hoc from business operations or invent a parallel GetIt clone.
- Validate useful DI graphs in tests.
- Feature-level registration extension methods are fine.

**DOTNET-005 — Declarative and resource-level authorization (MUST).**
- HTTP endpoints declare authentication and authorization (e.g. `[Authorize]`, `[AllowAnonymous]`, policy/role requirements).
- Prefer class-level `[Authorize]` when all endpoints are protected.
- Make public endpoints explicit.
- Take verified identity from trusted authentication claims.
- Enforce resource/tenant-level authorization in the owning business workflow; an attribute alone is insufficient.
- Preserve 401 vs 403 semantics without exposing that a confidential resource exists.

**DOTNET-006 — One API service per feature (MUST).**
- Each implemented API business feature has one cohesive `I<Feature>Service` / `<Feature>Service` API-layer boundary called by its controller.
- It orchestrates appropriate operation-specific use cases, endpoint caching and API-specific coordination.
- It does not duplicate domain rules or own EF Core persistence.
- Thin forwarding methods are permitted: they give a stable controller-to-application boundary.
- Create no service for a feature with no API behavior.

## C# conventions

**DOTNET-007 — Private field naming (MUST).**
- Private fields use underscore + camelCase, e.g. `_repository`, `_logger`.
- Public types and properties use ordinary .NET PascalCase.
- Async methods end in `Async`.
- Project naming that predates adoption can be recorded as an exception.

**DOTNET-008 — Member section order (MUST).**
- Order member sections: private fields → constructors → public properties → public methods → private methods.
- Append new members at the end of their appropriate section (chronological); do not alphabetically resort or insert next to related members.
- When editing a class, do not reorder existing methods without a reason.
- Respect framework-required declarations and clearly documented specialized layouts (e.g. cache services).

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

**DOTNET-009 — Tests with xUnit and Moq (MUST).**
- Use xUnit and Moq.
- Write meaningful source-mirrored `<Subject>Tests.cs` tests with behavior-based names.
- Include representative controller, use-case and repository tests, with negative paths.
- Avoid tests for DTO getters and entity boilerplate unless they enforce validation or mapping contracts.
- When important, test repository persistence with real/integration providers, not only mocked EF Core.
- Keep verification deterministic.

**DOTNET-010 — Automatic pre-commit verification (MUST).**
- Require automatic pre-commit formatting and static analysis with the shared, pinned commit-hook tooling.
- Run `dotnet format` (or its supported IDE-independent equivalent) on appropriate staged C# files, then analyzers/build checks, before accepting the commit.
- CI independently verifies formatting, analyzers, build and meaningful tests.
- A hook must not create commits automatically or silently stage unrelated files.
- Preserve partial staging or fail safely with instructions.
- Use cross-platform tooling, not Unix-only scripts.
- See [shared hook contract](../workflows/commit-hooks.md).

## Boundaries

None of these C# rules automatically applies to Java/NeoForge or native C++.
