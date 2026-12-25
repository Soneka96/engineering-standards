# Minecraft modpack

Only what a Minecraft modpack forces.

<!-- standards-requires: generic/engineering.md, generic/testing.md, generic/documentation.md -->

**PACK-001 — One mod list and one lock (MUST).**
- One file lists the mods the pack wants.
- A generated lock file pins the project and file ids of every mod.
- Do not edit the lock file by hand.

**PACK-002 — Releases come from the platform (MUST).**
- A release takes every mod from the distribution platform, including the maintainer's own.
- A release archive holds no mod jar.
- A development build may be bundled between releases.
- CI fails a release that bundles a jar.

**PACK-003 — Repository layout (MUST).**
- Organize tools and tests by what the pack offers, not by file type.
- `pack/` keeps the paths the game and the mods require. Do not reorganize it.
- Create a folder only when it has content.

```text
pack/
  mods.txt
  mods.lock.json
  overrides/              what ships, in the paths each mod reads
tools/
  features/               what the pack offers, one folder each
    economy/              values, prices, loop checks
    progression/          quests and rewards
    places/               buildings, residents, loot
    shops/
    interface/            menus, textures, art
  integrations/           one folder for each mod, named by its mod id
    <mod_id>/             reads that mod's data and writes its files
  shared/                 ids, registry, files, game instances
  checks/                 verification and release checks
data/                     committed dumps of the pinned mod set
tests/                    mirrors tools/
docs/
  design/                 content that is planned and not built
test/                     game instances, ignored by Git
cache/                    downloaded mods, ignored by Git
```

**PACK-016 — Features and integrations (MUST).**
- A feature holds the pack's content and numbers.
- Only an integration knows a mod's file formats, commands and ids.
- A feature hands typed values to an integration, which writes the files.
- An integration holds no pack numbers or story content.
- A feature does not import another feature's internals.
- A maintainer's own mod gets an integration like any other mod.

**PACK-004 — Generated files (MUST).**
- A generated file is committed and never edited by hand.
- CI regenerates it and fails on a difference.

**PACK-005 — One home for numbers and facts (MUST).**
- Declare prices, rewards and limits in one typed source that the generators read.
- Generate player-facing text that states a version, a count or a mod feature from that source, or check it in CI.

**PACK-006 — Ids must exist (MUST).**
- Check every item, entity, structure and dimension id in pack content against a dump of the pinned mod set.
- The build fails on an unknown id, and on a dump taken from a different mod set.

**PACK-007 — Configuration first (MUST).**
- Change behaviour through configuration and data.
- A change that needs code belongs in a mod with its own repository.

**PACK-008 — Upgrading a mod (MUST).**
- Before changing a pinned version, compare the old and new files: ids, recipes, loot, world generation, commands, settings and screens.
- Check the new licence and dependencies.
- Write down what the pack must change.

**PACK-009 — Economy checks (MUST).**
- A change to items, recipes or item values reruns the pack's check for infinite loops.
- List every loop that remains.

**PACK-010 — Existing worlds (MUST).** Before removing a mod or an id, or changing world generation, state what happens to an existing world (ENG-008).

**PACK-011 — Isolated instances (MUST).**
- Test in instances under `test/`, never in a player's own installation.
- A script refuses to change an instance whose game is running.

**PACK-012 — The developer's game (MUST).**
- An agent asks before it launches, closes or resets a game or a world.
- A screenshot captures the game window only, never the desktop.

**PACK-013 — Level of proof (MUST).** Say whether a behaviour was loaded on a server, seen in a client or played (ENG-006).

**PACK-014 — Third-party content (MUST).**
- Redistribute a jar, structure or image only when its licence allows it.
- Record the source and licence of each one.

**PACK-015 — Clean install (MUST).** Before a release, install the release archive on a new client and a new server and start a new world.
