# ADR-0172: Product features and type names

**Status:** Accepted by owner, 2026-12-26.

| Topic | Decision | Why |
|---|---|---|
| Feature | A product area listed by the owner; smaller things are folders inside one. Replaces ADR-0171. | The one-sentence test let almost any capability pass. |
| Shared code | Only code that would work unchanged in another project. | Product code gathered in `shared/`. |
| Java names | A class name ends with its type, and its folder is the plural of the type. | A folder tree showed neither what a class is nor what it affects. |
| Mod types | A mod also has `Menu`, `Codec` and `Registry`. | Menus, saved forms and registrations fit no other type. |
| Constants | One holder class with a nested class for each area. | One file for each area grew into many files. |
| Visibility | Folders of one feature use `public`; imports keep the feature boundary. | Java package visibility does not cross subfolders. |

## Effect

- **Projects:** every profile with feature-first gets the new FEAT rules; Java and NeoForge projects also get the names.
- **Compatibility:** nothing changes until a project syncs. New and changed code follows the rules (ENG-014).
- **Verification:** an earlier form of the layout and names compiled and passed the tests on a scratch copy of one mod.
- **Not verified:** the final type list, a running game, and the other stacks.
- **Rollout:** a project adds its `## Features` table when it syncs; moving old code is its own task.

## Related

`FEAT-001`, `FEAT-004`, `JAVA-001`, `JAVA-003`, `JAVA-007`, `NEOFORGE-001`, `NEOFORGE-014`. Removes `FEAT-006`.
