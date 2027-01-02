# Structure method

How a place is analysed, designed, built, checked and approved.

<!-- standards-requires: generic/engineering.md, generic/testing.md, generic/implementation.md, domains/minecraft-structures/design.md, domains/minecraft-structures/generation.md -->

## Order of work

**LAND-010 — Order of work (MUST).**

| Step | What to do | Done when | Owner's say |
| --- | --- | --- | --- |
| 1. Analyse the whole place | Every building, room, floor, tower, wall, gate, road and ground feature | Each section has what works, what is wrong and what stays | Confirms the list and order |
| 2. Study examples | Finished builds for each kind of space (LAND-012) | Notes on what they do that ours does not | Approves any download |
| 3. Design one section | Layout, materials, furniture, light and route, before writing blocks | Before and after pictures | Keeps, rejects or asks for another |
| 4. Build | Only what was kept (LAND-015) | The script runs on a saved copy | |
| 5. Check | LAND-017 and LAND-018 | All pass, or each failure is reported | |
| 6. Read back from the game | LAND-020 | Differences are explained | Asked first |
| 7. Fresh world | The whole place new, same seed | The owner walks it | Approves |

- Do not start a step the owner has not allowed. "Show me" means pictures only, with no change to a draft or world.
- Take one section at a time. When the owner asks for several, each still gets its own pictures and can be undone alone.
- Agree one layout of the whole yard before designing any zone of it.

**LAND-011 — Analyse from the whole (MUST).**
- Start from the whole, not from the part last mentioned. A fault usually repeats elsewhere.
- Follow the player: gate, grounds, each door, each floor, each dead end, and back.
- At each doorway, stair head, ladder top and window, look ahead, up, down and behind.
- Judge a piece from where it is met, such as a statue from the gate and the main road.
- Read the blocks before claiming anything about them.
- Reuse the positions of the owner's screenshots for pictures.

**LAND-012 — Study finished builds (MUST).**
- Study at least three builds for each kind of space, at eye level as well as from above.
- Note ceiling height, wall division, material count, what stands at the walls and in the middle, light and entrances.
- Copy blocks only when the licence file allows it. Ask before downloading.
- Say how much was studied.

**LAND-013 — Design each section (MUST).**
- Offer a real design with layout, materials and focal point, not only the broken block moved.
- Offer two options when the owner may reasonably differ, with one recommended.
- Keep the outside look unless the owner asks otherwise, and say what changes outside.
- Design interiors by hand. Do not fill rooms with a script by rule.

**LAND-014 — Show pictures before asking (MUST).**
- This is how IMP-010 applies to a place.
- Show before and after from the same spots, at eye level, plus one view from above.
- Look from every side a player can stand on, with doors open and closed.
- Run the checks first, then open every picture, criticise it and say what is still weak.

## Building

**LAND-015 — Structure first (MUST).**
- Build the structure first, then chests, then residents and loot tables.
- Move a resident, never the structure.
- Back up the draft before each save, and save only what the owner kept.
- In a live world, list the area you touch and never clear a building's own walls.

## Checks

**LAND-017 — Nothing broken (MUST).** Passing means nothing is broken, not that the place looks good.

| Check | Fails when |
| --- | --- |
| Reach | A chest, resident, room or the anchor cannot be walked to from outside |
| Holes | Open air leads into a room, counting stairs and slabs as see-through |
| Floor gaps | A floor stops short of its wall |
| Falls | A drop of 4 or more has no rail, ladders aside, including ladder tops and tower crowns |
| Water | Water touches air, or a waterloggable block touches water |
| In the way | A lone post, a low ceiling over a step, a doorway under LAND-016's width, or no room to stand |
| Floating | A block, plant, banner or lantern hangs on nothing |
| Ground | A column inside the outline has no block and no air |
| Edges | Clearing around the place is not set, terrain stands against the walls, or the border is not level (LAND-002) |
| Light | A monster can spawn indoors, including sealed space above a ceiling |
| Chests | A container has no loot, or cannot open |
| Blocks | A block name or state is not valid for the pinned game version |
| Empty | A recess, corner or large floor has nothing in it |
| Banners | A wall banner is saved without a direction |
| Plants | A plant stands on a block that is not soil |

**LAND-018 — Check again and say what was checked (MUST).**
- Run every check again after any change.
- Run a new check on approved places too.
- Never change blocks only to pass a check. Judge the change by how it looks.
- Say which checks ran, over which area, and which were done by eye (TEST-005).

**LAND-019 — Proof is in the game (MUST).**
- File checks and pictures are not a game test. Say which is which.
- "Reachable" does not mean "works". Do not report it as such.
- Walk the place in game before calling it finished.

**LAND-020 — Read back every block (MUST).**
- Compare every position of the place with the design, including the air.
- Loot chests replacing chests, biome snow, ice, trees and grass, and doors closed by residents are expected.
- Anything else is a fault until explained.

**LAND-021 — Test worlds (MUST).**
- Ask before starting, restarting or closing a game, server or world. Stop only programs you started.
- Building files are read when a world opens, so test a change in a new world or with live block commands.
- Use a new world for every run or measurement, and keep the earlier ones.
- Players have `mobGriefing` on. Turn it off in a test world only after asking, and check walls after time with it on.
