# Hono

Only what a Hono backend forces. It runs on Node or Cloudflare Workers; a Worker-specific implementation is not mandatory in Node.

<!-- standards-requires: languages/typescript.md, architectures/layered-http.md -->

**HONO-001 — Hono and Hono Forge (MUST).**
- Hono + Hono Forge is the default HTTP module/controller/DI stack for a TypeScript backend: feature-owned `@Module`, `@Controller`, typed `@Get`/`@Post` and guard/dependency annotations where supported.
- Avoid introducing NestJS/Express just to duplicate these capabilities.
- Keep application/domain independent of this framework.
- Framework/runtime-specific differences require documented exceptions.

**HONO-002 — Feature folders (MUST).**
- Organize feature-first, with `controllers/`, `services/`, `usecases/`, `entities/`, `interfaces/`, `repositories/`, `dtos/` and feature modules as needed.
- Backend projects have no `presentation/` directory.
- Controllers are HTTP adapters.
- Root `api.module.ts` composes feature-owned modules.
- Shared HTTP/security/persistence infrastructure stays outside product feature logic.
- Avoid unused directories.

**HONO-003 — Prisma (MUST).**
- Prisma is the default ORM.
- Every data-backed feature has a domain-facing repository interface, a data repository and a datasource for each remote/local/external source actually used.
- Datasources own Prisma/HTTP/storage SDK calls, source models and typed source exceptions.
- Repositories map source models to domain entities, coordinate sources and map recognized failures to central Failure variants.
- A thin dedicated datasource is intentional for predictable layers; never create unused source variants.
- Do not expose Prisma types to use cases.
- Direct SQL requires an approved ORM limitation or verified performance need, and parameterization.
- Respect Cloudflare D1 transaction constraints.

**HONO-004 — Typed results (MUST).**
- Expected business outcomes use a central typed `Result<T, Failure>` / `Either<Failure,T>` contract.
- Each application business operation has an explicit use case.
- Datasources report typed external failures, repositories translate recognized errors to central Failures, use cases return typed domain results.
- Unexpected programming bugs stay exceptional, logged safely at an appropriate boundary, not converted to business outcomes.
- Domain/application logic never returns Hono responses or HTTP status codes.
- Central HTTP mapping protects resource identity and never exposes raw exception messages.

**HONO-005 — Framework stays outside (MUST).**
- Use cases and business rules do not depend on Hono, Prisma or request contexts.

**HONO-006 — Guards and policies (MUST).**
- Declare access requirements on each controller/route with Hono Forge guards/decorators.
- Prefer typed policies such as `@RequireAdmin()`, `@UseGuards(...)` and explicit public designation over repeated token validation.
- Take verified actor identity from request context; never accept an unverified caller-provided identity.
- The feature use case/resource owner also checks tenant membership/ownership and resource rights before revealing existence or writing.
- Missing/invalid credentials → 401; valid credentials without permission → 403 (subject to secure non-disclosure policies).
- Rate limiting and secure default exposure are HTTP boundary obligations.
- Never rely on frontend visibility as authorization.

**HONO-007 — Integration tests (MUST).**
- Use Vitest for meaningful source-mirrored unit tests.
- Add integration tests for HTTP contracts, real persistence, authorization, transactions and Worker/runtime boundaries where relevant.
- Mock ownership boundaries, not framework internals.
- Verify status codes, safe error schemas, identity/role cases and Prisma mapping with representative fixtures.
