# ADR-0169: Minecraft modpack profile and Python rules

**Status:** Accepted by owner, 2026-12-25. Pilot in one pack pending.

| Topic | Decision | Why |
|---|---|---|
| Scope | A profile for Minecraft modpacks, not modpacks in general. | Only Minecraft packs give evidence; other games handle load order and files differently. |
| Python | A language file, separate from the modpack rules. | Other Python tools can use it alone. |
| Layout | A pack holds content; Packwright holds one integration per mod. | A breaking change in a mod stays in one folder, for every pack. |
| Classes per file | One, tests included, with no family exception. | A file name then says what is inside. |
| Comments | Every function has one, in plain words, three lines at most. | A short label that only the author understands documents nothing. |
| Enforcement | A script checks comments, classes and file names. | The rules existed and nothing checked them. |
| Doc strings | Overrides and test methods need none. | The overridden method and the test name already say it. |
| Commit hook | The shared hook gets a Python adapter. | HOOK-001 asks for one for each stack. |
| Checks | `ruff` and `mypy`. | One linter and formatter, and a type check. |
| Python tools | A second profile without the modpack rules. | A build tool is not a pack and ships no mods. |
| Classes | Constructor dependencies and `Protocol` contracts; inheritance only for data. | It keeps ENG-003 concrete in Python and lets tests hand in fakes. |
| Build tool | Packs build with Packwright, and shared code lives there. | One home for code any pack can use. |

## Consequences

- The pilot pack adopts the rules on a branch, and the rules change until they fit.
- The pull request for these rules opens first, then Packwright's, then the pack's.
- Existing Python projects adopt the hook with `tooling/hooks/install.py`.

## Related

`PY-001` to `PY-009`, `PACK-001` to `PACK-017`.
