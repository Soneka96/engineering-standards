# Java 21 / NeoForge — feature-first Clean Architecture

<!-- standards-requires: architecture/feature-ownership.md, architecture/dependencies.md, workflows/commit-hooks.md -->
Apply to Java 21 / NeoForge mods where compatible with their actual Minecraft/NeoForge version. Project-specific registry names and persistence details remain owned by the mod.

## Structure and ownership

**NEOFORGE-001 — Feature-first Clean Architecture (MUST).** **Clean Architecture is feature-first**, not a top-level split into presentation/domain/data folders. Organize real capabilities beneath `features/` and reusable independent capabilities/infrastructure beneath `shared/`, with composition/entry points at `app/` or an equivalent mod root. Each *implemented* feature internally groups its domain rules, data/persistence adapters, platform integration or API only as needed. Respect dependency direction into business contracts, avoid cyclic feature imports, and don't introduce empty layer folders or architecture wrappers for trivial native APIs. Every business operation has its own use case (ARCH-011); calling a package, helper or NeoForge API that carries no business operation needs none. A cohesive feature may group components by responsibility (e.g. domain/, data/, integration/), but these are **inside** that feature, not the top-level architecture.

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

The example depicts ownership, not a mandatory folder/file count. Feature public APIs must not expose internal implementation details merely for convenience. This preserves the intent of shared ARCH-001–005.

**NEOFORGE-002 — Native registration and lifecycle (MUST).** Use NeoForge-native DeferredRegister, event buses and lifecycle callbacks for game registration and initialization. Keep lifecycle and client/server platform callbacks in appropriate adapters/composition modules, not inside independent business/domain logic. Do not invent a parallel registry framework or rely on unsafe static initialization order.

**NEOFORGE-003 — Typed cross-feature collaboration (MUST).** Coordinate between features through typed public contracts, events or explicit application orchestration, not by reading another feature's mutable implementation internals. Use native event mechanisms when adequate; do not create an event bus solely to hide direct calls.

## Persistence, safety and modpacks

**NEOFORGE-004 — Native world persistence (MUST).** Use native Minecraft SavedData, existing codecs and registry-aware serialization for durable world/level state. Clearly define identity, lifecycle, migration/versioning requirements and dirty-state marking. Verify save/reload behavior across restart, dimension changes and conversions when relevant; avoid ad hoc external files for ordinary world state.

**NEOFORGE-005 — Server-authoritative state (MUST).** Gameplay and persistent state are server-authoritative. Isolate client-only rendering, UI and initialization from common/dedicated-server class loading; route client requests through validated network paths, not trusted client state. Tests must cover dedicated-server loading where platform behavior warrants it.

**NEOFORGE-006 — Validate datapack input (MUST).** Datapack and modpack-provided definitions pass typed parsing plus meaningful domain validation before registration/use; diagnostics identify invalid records and actionable causes without dumping untrusted content. Isolate or reject invalid entries where safe, rather than corrupting valid definitions or crashing the entire server by default.

**NEOFORGE-007 — Native configuration and data-driven extension (MUST).** Prefer supported native configuration mechanisms and data-driven extension points (JSON/SNBT/datapacks) to hardcoded modpack-specific integrations. Define stable typed config contracts, default handling and reload behavior consistent with NeoForge lifecycle. Do not build a speculative custom scripting language.

**NEOFORGE-008 — Bounded tick work (MUST).** Budget per-tick work and avoid eager chunk loading, unbounded scans or blocking operations on the game thread. Favor event-driven updates, stable indexes and bounded/deferred processing with lifecycle-correct cleanup. Measure worst-case behavior under realistic world sizes; preserve deterministic world-generation constraints.

## Verification and toolchain

**NEOFORGE-009 — Unit and runtime verification (MUST).** Use JUnit for meaningful pure domain, parser, codec and selection tests; verify game registration, world lifecycle, dedicated server compatibility, save/load and gameplay integration on an actual supported NeoForge runtime when relevant. Do not attempt to mock the whole engine; deterministic fixtures and targeted runtime smoke tests are preferred.

**NEOFORGE-010 — Gradle verification and pre-commit hooks (MUST).** Use Gradle-based build/test/analysis verification and shared version-pinned automatic pre-commit Java formatting and analysis. Select a supported formatter/Spotless and appropriate Java checks only once for the stack; CI independently verifies the same contracts. Hook installation is explicit and must safely preserve partial staging and unrelated edits; **never automatically create a Git commit**. See [shared hook contract](../workflows/commit-hooks.md).
