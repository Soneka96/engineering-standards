# Structure generation

How Minecraft and placement mods treat a saved building.

<!-- standards-requires: generic/engineering.md, domains/minecraft-structures/design.md -->

## Template and generation behaviour

**LAND-022 — Save the template to survive placement (MUST).**

| Behaviour | Do |
| --- | --- |
| A stair or slab beside its own water is soaked, and floods | Rim pools with whole blocks |
| World generation puts trees and snow on open grass | Pave; a tree can hide the focal point |
| Columns a template says nothing about keep the world's ground | List air in every column |
| Fence, wall and pane connections stay as saved | Recompute them after the last edit, then read them back |
| Entities in a template, such as item frames and displays, are placed with it | Check their positions in game |
| A frame saved with a template position logs "invalid position" and still lands right | Check the frame, not the log |
| Loot chests turn with the building | Set positions in the template's own frame |
| Water freezes in a cold biome | Light the pool |
| A door half placed live copies the other half | Set both to air, then place lower, then upper |

**LAND-023 — World generation settings (MUST).**

| Behaviour | Do |
| --- | --- |
| A later `step`, such as `top_layer_modification`, slices trees flat and leaves floating logs | Keep the step; stop trees with the ground |
| Ore and other terrain features can replace stone in a built place | Read back and restore |
| A mod can refuse a `surface_structures` place near a rarer structure | Set `"step": "strongholds"` |
| A placement mod's own check may not see that rule | Confirm with `/locate` |
| Spacing above 24 can push a place thousands of blocks farther | Start from 16 for early places, 24 for most, 32 for late ones; move further only when measured distances call for it |
| Clearing the sides leaves a slope that climbs 2 blocks for each block out | Put a margin of ground and air in the template |

**LAND-025 — Blocks that generation leaves alone (MUST).**
- Do not build with stone, granite, diorite, andesite, tuff or deepslate: ores and dirt patches replace them.
- Use cobblestone, polished stones or bricks instead.
