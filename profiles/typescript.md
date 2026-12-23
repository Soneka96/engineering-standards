# Shared TypeScript conventions

**TS-001 (097A).** Use explicit responsibility suffixes such as user.entity.ts, user.repository.ts and user.screen.tsx where applicable.

**TS-002 (098A).** Use typed entities and runtime schema validation at external boundaries. Zod is an existing candidate used in Elite Jet; preserve explicit conversion between wire representations and domain values. Exact model serialization API remains a refinement, not a new approved mandate.

**TS-003 (102A).** Use strict TypeScript, Prettier and ESLint. Shared version-pinned pre-commit hooks must automatically format and run static analysis/typechecking; CI independently verifies. See [hook contract](../workflows/commit-hooks.md). Executable hooks remain pending implementation.

Package manager policy (103) remains pending.
