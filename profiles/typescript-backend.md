# TypeScript backend — canonical feature-first OOP architecture

**Status:** Decisions 106–117 approved, with investigated choices 106/107/108/113 grounded in FleetQR and Elite Jet. Target runtimes include Node and Cloudflare Workers; do not make a Worker-specific implementation mandatory in Node.

## Architecture and feature boundaries

<!-- standards-requires: profiles/typescript.md -->

**TSBACK-001 (106).** Follow the established current FleetQR / Elite Jet backend structure: HTTP Controller → feature application Service (only when it owns useful endpoint orchestration, caching or composition) → operation-specific UseCase → domain repository interface → data repository → dedicated datasource (mandatory for each actual external source) → external persistence or service. Keep use cases and business rules independent of Hono, Prisma and request contexts. Feature services must not simply become an excuse to duplicate use case logic; thin forwarding services may be consolidated where not required by the established application API. Compared with Flutter, the backend has neither UI ViewModels nor Redux state; it owns HTTP presentation at the controller boundary.

```text
features/organizations/
  organizations.module.ts
  controllers/organization.controller.ts
  services/organization.service.ts
  usecases/get-organization.usecase.ts
  entities/organization.entity.ts
  interfaces/i_organization.repository.ts
  repositories/organization.repository.ts
  datasources/organization.datasource.ts
  dtos/requests/get-organization.request.ts
  dtos/responses/organization.response.ts
```

**TSBACK-002 (107).** Hono + Hono Forge is the default HTTP module/controller/DI stack for a TypeScript backend: feature-owned `@Module`, `@Controller`, typed `@Get`/`@Post` operations and guard/dependency annotations where supported. This choice is grounded in both current FleetQR and Elite Jet. Avoid introducing NestJS/Express just to duplicate these capabilities. Keep application/domain independent of this framework. Framework/runtime-specific differences require documented exceptions.

**TSBACK-003 (108).** Feature-first structure with `controllers/`, `services/` where justified, `usecases/`, `entities/`, `interfaces/`, `repositories/`, `dtos/` and feature modules as needed. **Do not create a `presentation/` directory in backend projects merely to mirror Flutter.** Controllers are HTTP adapters. Root `api.module.ts` composes feature-owned modules; shared HTTP/security/persistence infrastructure stays outside product feature logic. Avoid unused directories.

**TSBACK-004 (109).** OOP controllers and centralized route registration through root module composition. Each controller owns its cohesive resource endpoints, request validation, domain result translation and HTTP response mapping; it delegates business operations to application services/use cases. Define route ownership and typed endpoint documentation declaratively. Never place business persistence in controllers.

## Persistence, errors and HTTP

**TSBACK-005 (110; superseded in part by ADR 152).** Prisma is the default ORM. Every data-backed feature has a distinct domain-facing repository interface, data repository implementation and datasource for each actually used remote/local/external source. Datasources own Prisma/HTTP/storage SDK calls, source models and typed source exceptions. Repositories map source models to domain entities, coordinate sources and map recognized failures to central Failure variants. A thin dedicated datasource is intentional for predictable layers; never create unused source variants. Do not expose Prisma types to use cases. Direct SQL requires an approved ORM limitation or verified performance need and parameterization. Respect Cloudflare D1 transaction constraints.

**TSBACK-006 (111, refined by ADR 155).** Expected application/business outcomes use a central typed `Result<T, Failure>` / `Either<Failure,T>` contract; each application business operation has an explicit use case. Datasources report typed external failures, repositories translate recognized errors to central Failures, and use cases return typed domain results. Unexpected programming bugs remain exceptional, logged safely at an appropriate boundary rather than converted to normal business outcomes. Domain/application logic never returns Hono responses or HTTP status codes. Central HTTP mapping must protect resource identity and never expose raw exception messages.

**TSBACK-007 (112).** Use native HTTP status codes with explicit typed success response DTOs and a consistent **error response envelope** with a stable machine-readable code and safe message (and permitted validation details). A success response envelope (`{data, meta}`) is allowed when it is a meaningful endpoint or published API contract, but is **not mandatory for every endpoint**: ordinary `200 → UserResponse` is valid. Avoid sending internal exception/identity details to clients.

```ts
// Successful resource response:
{ id: '42', name: 'Example' }
// Paginated/list envelope where meaningful:
{ data: [{ id: '42' }], meta: { total: 1 } }
// Consistent expected error response:
{ error: { code: 'USER_NOT_FOUND', message: 'User not found' } }
```

**TSBACK-007A — Shared HTTP failure mapping (MUST; ADR 155).** A single shared translator/filter exhaustively maps central failures to native HTTP statuses and a stable typed `{ error: { code, message } }` schema (validation 400/422 per contract, unauthenticated 401, forbidden 403, not found 404 only if disclosure permitted, conflict 409, unexpected safe 500). Controllers delegate to it rather than duplicating switches. Tests cover each mapping and redaction of protected resources/identities.

**TSBACK-008 (113).** Declare access requirements on each controller/route using Hono Forge guards/decorators: prefer dedicated typed policies such as `@RequireAdmin()`, `@UseGuards(...)` and explicit public designation rather than repeatedly duplicating token validation. Resolve verified actor identity from request context; never accept an unverified caller-provided identity. A feature use case/resource owner must additionally check tenant membership/ownership and any resource-specific rights **before revealing existence or performing writes**. Missing/invalid credentials → 401, valid credentials without permission → 403 (subject to secure non-disclosure policies). Rate limiting and secure default exposure remain HTTP boundary obligations. Never rely on frontend visibility as authorization.

## Composition, configuration and verification

**TSBACK-009 (114).** Use the approved typed DI container with one root composition graph and feature-owned module registrations. Resolve dependencies at application boundary using runtime tokens/class identifiers; business use cases and repository collaborators receive dependencies explicitly. Do not depend on TypeScript generics alone for runtime DI identity.

**TSBACK-010 (115).** Central typed and validated configuration/environment bindings; fail safely on invalid or missing required values before handling affected requests. Do not read raw environment variables inside domain operations or expose secrets in responses/logs.

**TSBACK-011 (116).** Set an explicit atomic transaction boundary when one business operation requires coordinated writes. Prefer database-native/ORM transaction support where available; in environments with limitations (e.g. Cloudflare D1), use a verified atomic alternative or split the workflow with a documented consistency guarantee. Do not wrap every single-statement operation in a ceremonial transaction.

**TSBACK-012 (117).** Use Vitest for source-mirrored meaningful unit tests plus integration tests for HTTP contracts, real persistence behavior, authorization, transactions and Worker/runtime boundaries where relevant. Mock ownership boundaries rather than framework internals; verify status codes, safe error schemas, identity/role cases and Prisma mapping with representative test fixtures.

## Sources and distinctions

- [FleetQR API](https://github.com/Sonnyworks/FleetQR/tree/main/apps/api): Hono Forge feature modules, OOP controllers, application services, use cases, repository interfaces and Prisma-backed repositories.
- [Elite Jet API](https://github.com/Sonnyworks/elite-jet/tree/main/apps/api): similar module/controller/use-case/service/DI structure, with protected `@RequireAdmin()` endpoints and structured HTTP DTOs. Previous `refactor/web-api-foundation` had a `presentation/` layer for the health feature, not the current default.

The profile does not silently change approved Flutter architecture or the separately pending executable cross-language pre-commit hook implementation.
