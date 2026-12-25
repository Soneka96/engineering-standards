# ADR-0128–0137 — Java / NeoForge feature-first architecture

**Status:** Accepted by owner, 2026-12-23.

| Decision | Accepted contract |
|---|---|
| 128 Custom | Clean Architecture is **feature-first**: top-level `features/`, `shared/`, composition root; feature-owned inner layers by actual responsibility, not global top-level presentation/domain/data folders. |
| 129A | NeoForge-native registration and lifecycle. |
| 130A | Typed public interfaces and explicit/native events for cross-feature collaboration. |
| 131A | Native SavedData and codecs for world persistence. |
| 132A | Server-authoritative gameplay and isolated client adapters. |
| 133A | Typed validation and actionable diagnostics for datapacks. |
| 134A | Native configuration plus data-driven modpack extension. |
| 135A | Bounded work, event-driven updates and no unbounded scans/eager chunk loading. |
| 136A | JUnit pure tests plus actual runtime/dedicated-server validation where relevant. |
| 137A | Gradle checks with shared autoformat/analysis pre-commit hooks and independent CI. |

The binding canonical profile is [Java / NeoForge](../../profiles/java-neoforge.md). Existing Steadings is reference evidence only; new standards do not automatically refactor its source tree. No consumers modified or PRs merged. Java hook implementation is pending.

## Sources

- [Steadings](https://github.com/CubloomMods/Steadings): examples of cohesive feature packages and JUnit tests.
