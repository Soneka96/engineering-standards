# ASP.NET Core

Only what ASP.NET Core forces.

<!-- standards-requires: languages/csharp.md, architectures/layered-http.md -->

**ASPNET-001 — Four Clean Architecture projects, feature-first inside (MUST).**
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

**ASPNET-002 — EF Core behind repository interfaces (MUST).**
- Use EF Core behind repository interfaces; application use cases depend on the interfaces.
- Infrastructure repositories own LINQ filtering, sorting, paging and eager loading as their documented contracts require.
- Prefer `AsNoTracking()` for read-only queries.
- Inspect generated queries.
- Use migrations for schema changes.
- Avoid raw SQL unless justified by a real platform limitation or measured need; keep exceptions parameterized and behind infrastructure.
- Database-specific settings stay project-owned.

**ASPNET-003 — Built-in dependency injection (MUST).**
- Use the built-in ASP.NET Core `IServiceCollection` container and constructor injection, with correct scoped, singleton and transient lifetimes.
- Compose registrations at host boundaries.
- Do not call `IServiceProvider` ad hoc from business operations or invent a parallel GetIt clone.
- Validate useful DI graphs in tests.
- Feature-level registration extension methods are fine.

**ASPNET-004 — Authorization attributes (MUST).**
- HTTP endpoints declare authentication and authorization (e.g. `[Authorize]`, `[AllowAnonymous]`, policy/role requirements).
- Prefer class-level `[Authorize]` when all endpoints are protected.
- Make public endpoints explicit.
- Take verified identity from trusted authentication claims.
- Enforce resource/tenant-level authorization in the owning business workflow; an attribute alone is insufficient.
- Preserve 401 vs 403 semantics without exposing that a confidential resource exists.

**ASPNET-005 — Feature service name (MUST).**
- The service of a feature is `I<Feature>Service` and `<Feature>Service`.
