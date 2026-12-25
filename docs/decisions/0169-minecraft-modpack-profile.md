# ADR-0169: Minecraft modpack profile and Python rules

**Status:** Accepted by owner, 2026-12-25. Pilot in one pack pending.

| Topic | Decision | Why |
|---|---|---|
| Scope | A profile for Minecraft modpacks, not modpacks in general. | Only Minecraft packs give evidence; other games handle load order and files differently. |
| Python | A language file, separate from the modpack rules. | Other Python tools can use it alone. |
| Layout | Features hold content; one integration per mod knows that mod's formats. | A breaking change in a mod stays in one folder. |
| Checks | `ruff` and `mypy`. | One linter and formatter, and a type check. |

## Consequences

- The pilot pack adopts the rules on a branch, and the rules change until they fit.
- The pull request for these rules opens after that pack branch is merged.
- A commit hook for Python does not exist yet.

## Related

`PY-001` to `PY-008`, `PACK-001` to `PACK-016`.
