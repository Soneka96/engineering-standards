# ADR-0170: Follow a branch and record the commit

**Status:** Accepted by owner, 2026-12-26.

| Topic | Decision | Why |
|---|---|---|
| Ref | A manifest names a commit or a branch. | A project can follow `main` without editing commit ids. |
| Lock | The lockfile records the commit synced, and CI verifies against it. | A change upstream breaks no project until it updates. |
| Git dependencies | The same model: a recorded commit that a tool moves. | Builds repeat, and updating is one command. |
| Precedence | The more specific rule wins and names what it overrides. | A framework can need what a general rule forbids. |
| Stacks | Every matching hook adapter is installed. | One stack must not switch another off. |
| CI | The hook has a mode that checks every file. | CI then checks what the hook checks, without rewriting files. |
| Enums | They may share a file, named after what they hold. | Constants are grouped by topic. |
| Inheritance | What the language or a framework requires is allowed. | Tests and exceptions cannot avoid it. |

## Related

`PY-001`, `PY-003`, `PY-009`, `PACK-017`, `HOOK-003`, `FLUTTER-008`. Extends [0001](0001-version-pinned-local-standards.md).
