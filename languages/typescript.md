# TypeScript

Only what TypeScript does differently.

<!-- standards-requires: generic/style.md, generic/testing.md, generic/commit-checks.md -->

**TS-001 — Responsibility suffixes (MUST).** Use explicit responsibility suffixes such as user.entity.ts, user.repository.ts and user.screen.tsx where applicable.

**TS-002 — Typed entities and validated boundaries (MUST).** Use typed entities and runtime schema validation at external boundaries. Use Zod to validate external input in model fromJson(input: unknown) factories; expose toJson() for explicit wire serialization. Domain entities remain independent of Zod and wire contracts. Test meaningful round trips and invalid input.

**TS-003 — Strict types, formatting and linting (MUST).** Use strict TypeScript, Prettier and ESLint. Shared version-pinned pre-commit hooks must automatically format and run static analysis/typechecking; CI independently verifies. See [hook contract](../generic/commit-checks.md).

**TS-004 — npm by default (MUST).** npm is the default package manager; commit package-lock.json and use npm ci in CI. Workspaces are permitted when justified; alternative managers require an approved exception.

**TS-005 — Vitest (MUST).**
- Use Vitest for unit tests.

**TS-006 — Injection tokens (MUST).**
- Resolve dependencies with runtime tokens or class identifiers. Generic types are erased at runtime.
