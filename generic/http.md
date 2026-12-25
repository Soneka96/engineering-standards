# Services that answer requests

Rules for any code that serves requests.

<!-- standards-requires: generic/engineering.md -->

**API-001 — Declared access, checked per resource (MUST).**
- Each endpoint declares its authentication and authorization, and public endpoints are marked as public.
- Take the identity from verified credentials, never from caller input.
- The owning operation also checks tenant, ownership and resource rights before it reveals or writes anything.
- Missing or invalid credentials give 401 and missing permission gives 403, without revealing confidential resources.

**API-002 — HTTP status codes and error envelope (MUST).**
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

**API-003 — Shared HTTP failure mapping (MUST).**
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

**API-004 — Validated configuration (MUST).**
- Type and validate configuration/environment bindings centrally.
- Fail safely on invalid or missing required values before handling affected requests.
- Do not read raw environment variables inside domain operations.
- Do not expose secrets in responses or logs.

**API-005 — Explicit transactions (MUST).**
- A business operation that needs coordinated writes has an explicit atomic transaction boundary.
- Prefer database-native/ORM transaction support where available.
- With limitations (e.g. Cloudflare D1), use a verified atomic alternative or split the workflow with a documented consistency guarantee.
- Do not wrap single-statement operations in a ceremonial transaction.
