# Language and framework profiles

Profiles contain only stack-specific rules; they specialize, but do not override, shared engineering principles.

Available profiles:

- [Dart and Flutter](flutter.md) — feature-first Redux/GetIt projects and their alternatives.
- [TypeScript / React / Cloudflare](typescript-web.md) — browser, API and runtime boundaries.
- [Java / NeoForge](java-neoforge.md) — native Minecraft registration, world lifecycle and dedicated-server correctness.
- [C# / native integration](dotnet-native.md) — host processes, IPC and native adapters.

A consumer selects only relevant profiles. These profiles are initial baselines, not mechanically merged copies of existing repositories; compare detailed local rules before migrating.
