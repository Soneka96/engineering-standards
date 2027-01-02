# Building places

How places are stored, named, built and shipped.

<!-- standards-requires: generic/engineering.md, domains/minecraft-structures/method.md -->

## Files and names

**BUILD-001 — One source for each place (MUST).**
- An approved place lives in one folder named after its id, with its definition, template and loot.
- A copy that the build writes elsewhere is never edited by hand.

**BUILD-002 — One id, one name (MUST).**
- The id is the folder name, in `snake_case`, and follows the display name.
- Change an id only with the rename command, which updates files, folders and loot table paths.
- An id may change before the place is released. After that only the display name changes (ENG-008).

## Code

**BUILD-003 — One implementation per operation (MUST).**
- Reading, writing, checking, renaming and shipping exist once, in a shared tool (ENG-002).
- A project holds its places, their recipes and their settings.
- Do not copy a shared operation into a script for one place.

**BUILD-004 — A moved place equals its recipe (MUST).**
- A place with a `recipe.json` is built from the parts the recipe lists.
- A test rebuilds it and fails when any block or entity differs from the shipped template.
- Change the recipe or a part, then build. Do not edit its template alone.

**BUILD-005 — Parts declare their area (MUST).**
- A part has a position and a size.
- Two parts overlap only when the later one says it goes over the earlier one.

**BUILD-006 — Bring game fixes back (MUST).**
- A fix made in a world is saved into its part or template before it counts as done.

**BUILD-007 — Checks never write (MUST).**
- Only the `new`, `build`, `rename` and `ship` commands change files.
- A command that fails changes nothing.

**BUILD-008 — One check command (MUST).**
- One command runs the automated checks on every place.
- It names what it does not check, so a pass is not read as approval (LAND-019).
