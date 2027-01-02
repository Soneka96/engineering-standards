# Structure design

What makes a good place: a generated Minecraft structure with a building, residents, loot and an anchor, the block that marks its heart.

<!-- standards-requires: generic/engineering.md -->

## World fit

**LAND-001 — Design for where it spawns (MUST).**
- Design the place as part of a Minecraft world, not as a model on a blank plane.
- Choose only biomes whose ground and plants suit its materials, and look at it against each one.
- Choose a size that the chosen biomes can place, and state it with the design.

**LAND-002 — Level border, no borrowed terrain (MUST).**
- The whole outer border of the template sits at one height, as ground with air above it.
- Do not build a cliff, hillside or backdrop that only looks right if the surrounding land matches it.
- Keep tall ground and tall parts inside the border.
- Leave at least 2 blocks of flat ground with air above between the outermost wall or part and the edge.

## Anchor

**LAND-003 — The anchor is the heart of the place (MUST).**
- The anchor is a main element of the design that says what the place is, such as a great anvil at a smithy or a crystal at a library.
- Give it a setting that marks it out: a pedestal, a room or a space built around it.
- Do not add a small prop to the finished building to serve as the anchor.

**LAND-004 — One anchor position (MUST).**
- The anchor is one block position. The same block may appear elsewhere in the building.
- It can be reached on foot. It needs no guard.

## Loot

**LAND-005 — Meaningful treasure (MUST).**
- Every place has one treasure container.
- It always gives at least one signature item of the place, drawn from a pool that belongs there, such as a blade at a barracks or a book at a library.
- Ordinary loot is extra, never the whole treasure.

**LAND-006 — Where loot sits (MUST).**
- Loot stands indoors, unless the place has no indoors.
- Use the building's own chests, or remove them. No empty chest stands beside a loot one.
- A chest stands against something and has air above it, so it opens.
- No container is empty. A barrel or chest that is only decoration becomes a block that does not open.
- Leave some shelves and corners free for decoration.

## Residents and guards

**LAND-007 — Guards fit the setting (MUST).**
- A guard is a character or a mob whose story puts it at that place.
- When the story puts none there, or that one does not work well enough, use an iron golem.
- Guards stand at the entrances.

**LAND-008 — Residents belong (MUST).**
- A resident fits its spot: a librarian in the library, students in the classrooms.
- A named character lives only where the story puts them.
- Every resident stands on free floor they can walk from, and nowhere they can get stuck.
- In a large place, every main section has at least one resident.

**LAND-009 — Counts by size (MUST).** The numbers are for the whole place. Loot containers and residents are minimums, not a reason to fill every space.

| Size | Such as | Loot containers | Better chests | Residents | Named | Guards |
| --- | --- | --- | --- | --- | --- | --- |
| Small | Monument, camp | 3 to 6 | 1 | 2 to 4 | 1 | 0 to 1 |
| Medium | School, village, manor | 8 to 15 | 1 to 2 | 6 to 10 | 1 to 2 | 2 |
| Large | Castle | 30 to 40 | 3 to 4, counting the treasure | 18 to 25 | 2 to 3 | 4 |

**LAND-024 — No monsters at a place (MUST).**
- Every place stops monsters spawning in it and at least 16 blocks around it.
- A place that should have monsters says why in its task file.

## Shapes

**LAND-016 — Shapes that hold up (MUST).**

Prefer what the table says (ENG-012).

| Topic | Rule |
| --- | --- |
| Ceiling | About 6 to 7 blocks high. Lower a tall one and give it beams |
| Walls | Two materials split by timber: wainscot below, pale panels above, posts between |
| Wide walls | A wall wider than 4 blocks gets a column, shelf or opening |
| Furniture | Against walls and around a focal point, varied, never stamped in rows |
| Walking | Routes 3 wide and 4 high where the room allows, never under 2 wide; main entrances 3 wide; nothing at head height |
| Widening | Widen the side that has room and keep the other wall, after checking what is behind it |
| Crude solid shapes | Decorate them before cutting them away |
| Small rooms and lofts | A clear place to walk and stand; a rail does not take up the floor |
| Windows | Nothing solid behind the glass; check the shape the panes take |
| Stairs | Never across a window or walled in on both sides; walkable without jumping; judged from both floors |
| Heavy pieces | No column, post or desk big enough to hide the room |
| Entrances | A frame, a roof or lintel, light and a path to it |
| Doors | One door, a pair or an open arch, never three; after widening, check both sides |
| Roofs | One design for every roof of a place: tiles, edges and ridge ends |
| Emblems | Fixed item frames and displays for swords or signs, so players cannot take them |
| Rugs | One colour and a clean shape |
| Floors | Reach the walls everywhere, including crowns and attics where walls step out |
| Galleries | A clear walkway, with shelves against solid wall |
| Rails | Unbroken, on a floor, round every opening, with ladder tops open; vary them beyond fences |
| Statues | Readable in size, pose and face from where they are seen; never across the way in |
| Grounds | A focal point may stand between gate and main door, with a clear lane past each side |
| Ground cover | Pave inside the walls; leave soil only where a tree is wanted |
| Fences | No narrow strip between a fence and a wall where a resident can get stuck |

## Story and materials

**LAND-026 — Story first (MUST).**
- For a place from an existing story, check how the story shows it before designing it.
- Say what comes from the story and what is new.

**LAND-027 — Nothing costly as decoration (MUST).**
- Do not decorate with blocks of metal or gems, such as iron, gold or lapis blocks. Players mine them.
