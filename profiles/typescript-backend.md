# TypeScript backend — canonical feature-first OOP architecture

Target runtimes include Node and Cloudflare Workers; do not make a Worker-specific implementation mandatory in Node.

## Architecture and feature boundaries

<!-- standards-requires: profiles/base.md, profiles/typescript.md -->

**TSBACK-001 — Layered request flow (MUST).**
- Use this flow: HTTP Controller → feature application Service (always present) → operation-specific UseCase → domain repository interface → data repository → dedicated datasource (mandatory for each actual external source) → external persistence or service.
- Use cases and business rules are independent of Hono, Prisma and request contexts.
- The service owns endpoint orchestration, caching and composition, and never duplicates use case logic.
- A service that only forwards is still required.
- Unlike Flutter, the backend has no UI ViewModels or Redux state; the controller owns HTTP presentation.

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

**TSBACK-002 — Hono and Hono Forge (MUST).**
- Hono + Hono Forge is the default HTTP module/controller/DI stack for a TypeScript backend: feature-owned `@Module`, `@Controller`, typed `@Get`/`@Post` and guard/dependency annotations where supported.
- Avoid introducing NestJS/Express just to duplicate these capabilities.
- Keep application/domain independent of this framework.
- Framework/runtime-specific differences require documented exceptions.

**TSBACK-003 — Feature-first folders (MUST).**
- Organize feature-first, with `controllers/`, `services/`, `usecases/`, `entities/`, `interfaces/`, `repositories/`, `dtos/` and feature modules as needed.
- Backend projects have no `presentation/` directory.
- Controllers are HTTP adapters.
- Root `api.module.ts` composes feature-owned modules.
- Shared HTTP/security/persistence infrastructure stays outside product feature logic.
- Avoid unused directories.

**TSBACK-004 — OOP controllers and central routing (MUST).**
- Use OOP controllers, with routes registered centrally through root module composition.
- Each controller owns its cohesive resource endpoints, request validation, domain result translation and HTTP response mapping.
- It delegates business operations to the feature application service.
- Define route ownership and typed endpoint documentation declaratively.
- Never put business persistence in controllers.

## Persistence, errors and HTTP

**TSBACK-005 — Prisma, repositories and datasources (MUST).**
- Prisma is the default ORM.
- Every data-backed feature has a domain-facing repository interface, a data repository and a datasource for each remote/local/external source actually used.
- Datasources own Prisma/HTTP/storage SDK calls, source models and typed source exceptions.
- Repositories map source models to domain entities, coordinate sources and map recognized failures to central Failure variants.
- A thin dedicated datasource is intentional for predictable layers; never create unused source variants.
- Do not expose Prisma types to use cases.
- Direct SQL requires an approved ORM limitation or verified performance need, and parameterization.
- Respect Cloudflare D1 transaction constraints.

**TSBACK-006 — Typed results for expected failures (MUST).**
- Expected business outcomes use a central typed `Result<T, Failure>` / `Either<Failure,T>` contract.
- Each application business operation has an explicit use case.
- Datasources report typed external failures, repositories translate recognized errors to central Failures, use cases return typed domain results.
- Unexpected programming bugs stay exceptional, logged safely at an appropriate boundary, not converted to business outcomes.
- Domain/application logic never returns Hono responses or HTTP status codes.
- Central HTTP mapping protects resource identity and never exposes raw exception messages.

**TSBACK-007 — HTTP status codes and error envelope (MUST).**
- Use native HTTP status codes with explicit typed success response DTOs.
- Use a consistent error response envelope with a stable machine-readable code, a safe message and permitted validation details.
- A success envelope (`{data, meta}`) is allowed when it is a meaningful endpoint or published API contract, but is not mandatory: an ordinary `200 → UserResponse` is valid.
- Avoid sending internal exception/identity details to clients.

```ts
// Successful resource response:
{ id: '42', name: 'Example' }
// Paginated/list envelope where meaningful:
{ data: [{ id: '42' }], meta: { total: 1 } }
// Consistent expected error response:
{ error: { code: 'USER_NOT_FOUND', message: 'User not found' } }
```

**TSBACK-007A — Shared HTTP failure mapping (MUST).**
- One shared translator/filter exhaustively maps central failures to HTTP statuses and a typed `{ error: { code, message } }` schema:

| Failure | Status |
| --- | --- |
| Validation | 400/422 per contract |
| Unauthenticated | 401 |
| Forbidden | 403 |
| Not found | 404, only if disclosure is permitted |
| Conflict | 409 |
| Unexpected | safe 500 |

- Controllers delegate to it instead of duplicating switches.
- Tests cover each mapping and redaction of protected resources/identities.

**TSBACK-008 — Declared access requirements (MUST).**
- Declare access requirements on each controller/route with Hono Forge guards/decorators.
- Prefer typed policies such as `@RequireAdmin()`, `@UseGuards(...)` and explicit public designation over repeated token validation.
- Take verified actor identity from request context; never accept an unverified caller-provided identity.
- The feature use case/resource owner also checks tenant membership/ownership and resource rights before revealing existence or writing.
- Missing/invalid credentials → 401; valid credentials without permission → 403 (subject to secure non-disclosure policies).
- Rate limiting and secure default exposure are HTTP boundary obligations.
- Never rely on frontend visibility as authorization.

## Composition, configuration and verification

**TSBACK-009 — Typed dependency injection (MUST).**
- Use one typed DI container with one root composition graph and feature-owned module registrations.
- Resolve dependencies at the application boundary using runtime tokens/class identifiers.
- Business use cases and repository collaborators receive dependencies explicitly.
- Do not depend on TypeScript generics alone for runtime DI identity.

**TSBACK-010 — Validated configuration (MUST).**
- Type and validate configuration/environment bindings centrally.
- Fail safely on invalid or missing required values before handling affected requests.
- Do not read raw environment variables inside domain operations.
- Do not expose secrets in responses or logs.

**TSBACK-011 — Explicit transactions (MUST).**
- A business operation that needs coordinated writes has an explicit atomic transaction boundary.
- Prefer database-native/ORM transaction support where available.
- With limitations (e.g. Cloudflare D1), use a verified atomic alternative or split the workflow with a documented consistency guarantee.
- Do not wrap single-statement operations in a ceremonial transaction.

**TSBACK-012 — Tests with Vitest (MUST).**
- Use Vitest for meaningful source-mirrored unit tests.
- Add integration tests for HTTP contracts, real persistence, authorization, transactions and Worker/runtime boundaries where relevant.
- Mock ownership boundaries, not framework internals.
- Verify status codes, safe error schemas, identity/role cases and Prisma mapping with representative fixtures.

