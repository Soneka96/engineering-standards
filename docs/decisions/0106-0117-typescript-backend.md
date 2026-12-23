# ADR-0106–0117 — TypeScript backend architecture

**Status:** Accepted by owner on 2026-12-23. Custom selections resolved using inspected comparison of existing codebases.

| Decision | Accepted contract |
|---|---|
| 106 custom | Feature-owned Controller → optional meaningful application Service → UseCase → Repository → Source/Prisma, preserving real responsibilities. |
| 107 custom | Hono + Hono Forge as default, observed in both current projects. |
| 108 custom | Feature-first controllers/services/usecases/repositories/dtos; no mandatory backend `presentation/` directory. |
| 109 A | OOP controllers and centrally composed routing. |
| 110 A | Prisma preferred ORM; mandatory distinct datasource for each actual external source (ADR 152 supersedes the optional-boundary wording); avoid direct SQL by default. |
| 111 A | Typed Result/Either for expected business failures. |
| 112 B + clarification | Native HTTP statuses, typed response DTOs, consistent error envelope. Success envelopes allowed where meaningful, not universally required. |
| 113 custom | Declarative route/controller guards; verified identity and resource-level permissions. |
| 114 A | Typed DI with root/feature composition. |
| 115 A | Typed validated configuration. |
| 116 A | Explicit transactions when atomicity is required. |
| 117 A | Vitest unit and meaningful integration tests. |

## Comparative evidence

- FleetQR current `apps/api`: Hono Forge `ApiModule` imports feature modules; `OrganizationController` delegates to `OrganizationService` which delegates to use cases; `OrganizationRepository` uses Prisma via `PrismaProvider`.
- Elite Jet current `apps/api`: same pattern, `BusinessSettingsController` guarded with `@RequireAdmin()`; domain use case uses repositories and an atomic-operation abstraction.
- Elite Jet older `refactor/web-api-foundation`: places health HTTP adapters in a `presentation/` directory, which the user's approved backend direction rejects.

These examples establish architectural evidence, **not** a blanket guarantee of each project's current runtime behavior. See [TypeScript backend profile](../../profiles/typescript-backend.md) for normative rules.

## Scope

Standards-only update to existing PR #1. No consumers modified, hooks installed or PR merged.

## Sources

- [FleetQR API](https://github.com/Sonnyworks/FleetQR/tree/main/apps/api): Hono Forge feature modules, OOP controllers, application services, use cases, repository interfaces and Prisma-backed repositories.
- [Elite Jet API](https://github.com/Sonnyworks/elite-jet/tree/main/apps/api): similar structure, with protected `@RequireAdmin()` endpoints and structured HTTP DTOs.
