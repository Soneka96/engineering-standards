# ADR-0174: A domain layer, and lessons from building a modpack

**Status:** Proposed, 2027-01-02.

| Topic | Decision | Why |
|---|---|---|
| Fifth layer | `domains/` holds how a kind of content is designed, whatever builds it. | Design rules for places apply to mods and packs, and no framework forces them. |
| Structure rules | `LAND` and `BUILD` rules move from one pack to `domains/minecraft-structures/`, with their IDs. | Another mod or pack can build places. |
| Story and materials | Story is checked first; metal and gem blocks are not decoration. | Designs drifted from the story, and players mine costly blocks. |
| Study first | Behaviour is studied before it is designed; code still follows the standards. | Designs improved once platform behaviour was checked. |
| Questions | A request to analyze, show or plan changes nothing. | Work was changed when only an answer was wanted. |
| Pictures | New screens, art and buildings are shown before they are built. | Built designs were rejected and redone. |
| Test steps | One line for each check, with the expected result. | Long instructions were not read. |
| Rule placement | RULE-009 holds the layer table. | Projects did not receive it, so agents could not place a rule. |
| Modpack files | PACK-003, PACK-004 and PACK-017 match a pack built from content files. | The pilot pack needed three exceptions. |

## Effect

- **Projects:** IMP-008 to IMP-010, ANSWER-002 and RULE-009 reach every profile. PACK rules reach modpacks.
- **Structures:** a project adds `profiles/minecraft-structures.md` to its manifest.
- **Compatibility:** nothing changes until a project syncs. An older sync tool refuses `domains/` files.
- **Rollout:** the pack syncs, adds the profile, then removes its local copies and the exceptions that end.
- **Not verified:** no project has synced the new layer.

## Related

`LAND-001` to `LAND-027`, `BUILD-001` to `BUILD-008`, `IMP-008` to `IMP-010`, `RULE-009`.
