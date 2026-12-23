# Java 21 / NeoForge profile

- Prefer cohesive Java classes and records, explicit imports, typed contracts and defensive copies of mutable collections.
- Keep Minecraft/NeoForge lifecycle callbacks, registration and server-thread access at platform boundaries. Do not invent a parallel engine if native APIs satisfy the requirement.
- Game state persisted across chunks, dimensions, restarts or entity conversions must have explicit identity and lifecycle ownership.
- Avoid eager chunk loading, global scans and assumptions that a client exists on a dedicated server. Validate world-generation ordering and determinism when relevant.
- Separate modpack configuration validation from native registry integration; reject or isolate bad definitions with actionable diagnostics where safe.
- Test pure selection/codec logic with unit tests and actual gameplay/lifecycle on a dedicated server when platform behavior matters.
- The consuming mod determines Minecraft and NeoForge versions and its actual package/registry structure.
