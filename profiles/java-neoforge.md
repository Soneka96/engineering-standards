# Java 21 / NeoForge — feature-first Clean Architecture

<!-- standards-requires: profiles/base.md, architecture/feature-ownership.md, architecture/dependencies.md, workflows/commit-hooks.md -->
Apply to Java 21 / NeoForge mods where compatible with their actual Minecraft/NeoForge version. Project-specific registry names and persistence details remain owned by the mod.

## Structure and ownership

**NEOFORGE-001 — Feature-first Clean Architecture (MUST).**
- Clean Architecture is feature-first, not as top-level presentation/domain/data folders.
- Put real capabilities under `features/`, reusable independent capabilities/infrastructure under `shared/`, and composition/entry points at `app/` or an equivalent mod root.
- Each implemented feature groups its domain rules, data/persistence adapters, platform integration or API only as needed.
- A cohesive feature may group components by responsibility (domain/, data/, integration/) inside it, never at the top level.
- Respect dependency direction into business contracts.
- Avoid cyclic feature imports.
- Do not add empty layer folders or wrappers for trivial native APIs.

```text
src/main/java/com/example/mod/
  ModEntry.java
  app/
    ModRegistrations.java
  features/
    landmark/
      domain/
        Landmark.java
        LandmarkPolicy.java
      data/
        LandmarkSavedData.java
        LandmarkCodec.java
      integration/
        LandmarkLifecycle.java
    resident/
      domain/
      data/
      integration/
  shared/
    api/
    persistence/
    platform/
```

The example depicts ownership, not a mandatory folder/file count. Feature public APIs must not expose internal implementation details merely for convenience.

**NEOFORGE-011 — When an operation gets its own class (MUST).** This narrows ARCH-011 for NeoForge mods.

- A decision about one object's state lives on that object.
- A multi-step operation, such as charge, run, verify and refund, gets its own use-case class with no Minecraft imports and a test.
- Everything else stays in the class that talks to Minecraft.

**NEOFORGE-002 — Native registration and lifecycle (MUST).**
- Use NeoForge-native DeferredRegister, event buses and lifecycle callbacks for registration and initialization.
- Keep lifecycle and client/server callbacks in appropriate adapters/composition modules, not in business/domain logic.
- Do not invent a parallel registry framework or rely on unsafe static initialization order.

**NEOFORGE-003 — Typed cross-feature collaboration (MUST).**
- Features coordinate through typed public contracts, events or explicit application orchestration, not by reading each other's mutable internals.
- Use native event mechanisms when adequate.
- Do not create an event bus solely to hide direct calls.

## Persistence, safety and modpacks

**NEOFORGE-004 — Native world persistence (MUST).**
- Use native Minecraft SavedData, existing codecs and registry-aware serialization for durable world/level state.
- Clearly define identity, lifecycle, migration/versioning requirements and dirty-state marking.
- When relevant, verify save/reload across restart, dimension changes and conversions.
- Avoid ad hoc external files for ordinary world state.

**NEOFORGE-005 — Server-authoritative state (MUST).**
- Gameplay and persistent state are server-authoritative.
- Keep client-only rendering, UI and initialization out of common/dedicated-server class loading.
- Route client requests through validated network paths; do not trust client state.
- Test dedicated-server loading where platform behavior warrants it.

**NEOFORGE-006 — Validate datapack input (MUST).**
- Datapack and modpack definitions pass typed parsing and meaningful domain validation before registration/use.
- Diagnostics identify invalid records and actionable causes without dumping untrusted content.
- Where safe, isolate or reject invalid entries rather than corrupting valid definitions or crashing the server by default.

**NEOFORGE-007 — Native configuration and data-driven extension (MUST).**
- Prefer native configuration and data-driven extension points (JSON/SNBT/datapacks) to hardcoded modpack-specific integrations.
- Define stable typed config contracts, defaults and reload behavior consistent with the NeoForge lifecycle.
- Do not build a speculative custom scripting language.

**NEOFORGE-008 — Bounded tick work (MUST).**
- Budget per-tick work.
- Avoid eager chunk loading, unbounded scans and blocking operations on the game thread.
- Favor event-driven updates, stable indexes and bounded/deferred processing with lifecycle-correct cleanup.
- Measure worst-case behavior under realistic world sizes.
- Preserve deterministic world-generation constraints.

## Verification and toolchain

**NEOFORGE-009 — Unit and runtime verification (MUST).**
- Use JUnit for meaningful pure domain, parser, codec and selection tests.
- When relevant, verify registration, world lifecycle, dedicated server compatibility, save/load and gameplay on a supported NeoForge runtime.
- Do not attempt to mock the whole engine; deterministic fixtures and targeted runtime smoke tests are preferred.

**NEOFORGE-010 — Gradle verification and pre-commit hooks (MUST).**
- Use Gradle for build, test and analysis verification.
- Use shared version-pinned pre-commit Java formatting and analysis, run automatically.
- Select a supported formatter/Spotless and appropriate Java checks only once for the stack.
- CI independently verifies the same contracts.
- Hook installation is explicit and preserves partial staging and unrelated edits.
- Never automatically create a Git commit.
- See [shared hook contract](../workflows/commit-hooks.md).
