# Shared TypeScript conventions

**TS-001 (097A).** Use explicit responsibility suffixes such as user.entity.ts, user.repository.ts and user.screen.tsx where applicable.

**TS-002 (098A).** Use typed entities and runtime schema validation at external boundaries. Use Zod to validate external input in model fromJson(input: unknown) factories; expose toJson() for explicit wire serialization. Domain entities remain independent of Zod and wire contracts. Test meaningful round trips and invalid input (105).

**TS-003 (102A).** Use strict TypeScript, Prettier and ESLint. Shared version-pinned pre-commit hooks must automatically format and run static analysis/typechecking; CI independently verifies. See [hook contract](../workflows/commit-hooks.md). Executable hooks remain pending implementation.

**TS-004 (103).** npm is the default package manager; commit package-lock.json and use npm ci in CI. Workspaces are permitted when justified; alternative managers require an approved exception.
