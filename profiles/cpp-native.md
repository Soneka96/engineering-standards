# C++23 / native integration — explicit process boundaries and feature-owned behavior

<!-- standards-requires: architecture/dependencies.md, workflows/commit-hooks.md -->

This is the general native host/adapter profile; adapt platform-specific mechanics only where the actual host requires them.

## Architecture and ownership

**CPP-001 — Process boundaries first (MUST).** Organize **process boundaries first**: adapter/plugin, host and protocol are separate build/runtime owners when deployed as separate processes. Inside each runtime, organize by feature and shared infrastructure with typed domain/application contracts; do not scatter the same product capability across technical folders without a meaningful reason. A product spanning multiple processes may have matching capability names, but its process-specific implementation stays in that process. This rule never mandates IPC where the product has only one process.

**CPP-002 — RAII and explicit ownership (MUST).** Use RAII and explicit ownership by default, e.g. `std::unique_ptr` for unique heap ownership, stack/values for local lifetime and references/observers for borrowed dependencies. Use `std::shared_ptr` only when actual shared ownership is proven. Introduce interfaces at genuine seams (transport, game adapter, time, persistence, runtime boundary, testing), not one interface for every class. Document borrowing, callback capture, initialization and shutdown ordering where safety depends on them.

**CPP-003 — Use cases for business operations, adapters for native mechanics (MUST).** Every business operation has its own use case (ARCH-011), including a thin one. Calling a package, helper or platform API (SKSE callbacks, Win32 functions, capture codecs, socket calls) is not by itself a business operation: it belongs in a focused adapter and needs no use case.

**CPP-004 — Check before adding a dependency (MUST).** Before adding a dependency, check C++ standard facilities, the host/game SDK, existing maintained project packages and viable external libraries. Prefer an established, secure dependency over maintaining genuinely complex commodity infrastructure without justification; however, measure added platform/ABI/build risk. Custom code that already works is not proof that it is the best option.

## IPC, wire contracts and safe lifecycle

**CPP-005 — Evidence before replacing a transport (MUST).** Replace an IPC or socket transport only when a connection/shutdown prototype with measurements shows that a maintained library or platform API is better than the current implementation. Evaluate cancellation semantics, complexity, code size, reliability, CPU/latency, testability and packaging. A transport library does not eliminate IPC or serialization.

**CPP-006 — Explicit cross-process wire contracts (MUST).** Preserve **package-bound, compatibility-fingerprint-verified, validated independently typed wire contracts** for cross-process/C++↔C# messages. Reuse shared schema definitions or generated wire DTOs to remove duplicated manual model definitions when beneficial, but **do not send internal C++ structs directly by memcpy or use pointers/ABI layout as the wire contract**. Keep host and adapter internal models independently evolvable. Prefer owned plain-value IPC envelopes, explicit bounded encoding/decoding, a matching contract fingerprint, little-endian/UTF-8 contracts and cross-language golden fixtures. Minimize duplication through shared schemas or code generation, never through shared memory layout: process isolation and language/ABI differences make it unsafe.

**CPP-007 — Explicit lifecycle and bounded work (MUST).** Model startup, connected/reconnecting, stopping and stopped states explicitly, with lifecycle-safe cancellation, teardown, resource ownership and callback ordering. Game/render-thread callbacks must remain bounded and nonblocking. Queue capacities, backpressure, stale work cancellation, host crash/restart and shutdown behavior need concrete contracts and tests. Preserve valid platform-specific loader-lock restrictions rather than applying RAII destructor rules blindly during DLL detach.

**CPP-008 — Typed recoverable errors (MUST).** Use `std::expected<T, Error>` for ordinary recoverable operations when the supported C++ toolchain provides it; an equivalent typed error contract is acceptable for other toolchain targets. Do not mask programming errors with generic success/failure booleans. Use exceptions only where permitted and where they have a defined ownership boundary; prevent them crossing game callback/C ABI boundaries unexpectedly.

## Verification

**CPP-009 — Test codecs, IPC, lifecycle and runtime (MUST).** Test pure domain/use-case rules and codecs, IPC framing/versioning, two-process authentication and connection lifecycle, cancellation, bounded queues, reconnection, race/shutdown paths and cross-language fixtures. Add real-game/SKSE smoke tests when relevant and disclose unavailable runtime coverage. Prefer deterministic targeted concurrency stress/sanitizer runs where supported.

**CPP-010 — Automated formatting and analysis (MUST).** Use CMake, clang-format and suitable clang-tidy/static-analysis checks in shared version-pinned **pre-commit automatic formatting/verification** and independent platform CI. Use actual MSVC/Windows and game-SDK integration builds where required. Preserve partial staging or fail safely; **never invoke git commit automatically**. See [shared hook contract](../workflows/commit-hooks.md).

## Example architectural boundaries

```text
adapter/
  features/capture/{domain,application,platform}
  shared/{ipc,lifecycle,skse}
host/
  features/{sessions,identity,state}
  shared/{ipc,networking}
protocol/
  schemas/
  fixtures/
integration/
  ipc/
  runtime/
```

These represent semantic ownership; create only actual useful layers. Pure platform mechanics remain adapters. If a standalone C# host is involved, apply its **host-specific** profile separately, not ASP.NET controller rules.
