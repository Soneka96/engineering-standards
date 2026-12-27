# ADR-0173: Features without parts

**Status:** Accepted by owner, 2026-12-27.

| Topic | Decision | Why |
|---|---|---|
| NeoForge layout | A feature holds only its layer folders and its `Slice`. A folder that needs its own layers is a feature. | Parts put a second folder of the same name inside another feature, so one feature's code was read in two places. |

## Effect

- **Projects:** NeoForge projects only.
- **Compatibility:** nothing changes until a project syncs. New and changed code follows the rule (ENG-014).
- **Dependencies:** moving a part into its feature can leave two features importing each other; NEOFORGE-001 says to avoid it, so the change states why (ENG-012).
- **Not verified:** the layout in a running game.
- **Rollout:** a project moves its parts as its own task.

## Related

`NEOFORGE-001`, `NEOFORGE-014`, `FEAT-001`.
