# C++23 / native integration — explicit process boundaries and feature-owned behavior

**Status:** Decisions 138–147 accepted on 2026-12-23. This is the general native host/adapter profile; adapt platform-specific mechanics only where the actual host requires them. Use [DovahLink](https://github.com/OrunelStudio/DovahLink) as engineering evidence, not an architecture to clone blindly.

## Architecture and ownership

**CPP-001 (138A).** Organize **process boundaries first**: adapter/plugin, host and protocol are separate build/runtime owners when deployed as separate processes. Inside each runtime, organize by feature and shared infrastructure with typed domain/application contracts; do not scatter the same product capability across technical folders without a meaningful reason. A product spanning multiple processes may have matching capability names, but its process-specific implementation stays in that process. This rule never mandates IPC where the product has only one process.

**CPP-002 (139A).** Use RAII and explicit ownership by default, e.g. `std::unique_ptr` for unique heap ownership, stack/values for local lifetime and references/observers for borrowed dependencies. Use `std::shared_ptr` only when actual shared ownership is proven. Introduce interfaces at genuine seams (transport, game adapter, time, persistence, runtime boundary, testing), not one interface for every class. Document borrowing, callback capture, initialization and shutdown ordering where safety depends on them.

**CPP-003 (142B).** Application-owned business operations have explicit classes/use-case boundaries when they coordinate meaningful domain behavior or cross-component workflows. Native mechanics (SKSE callbacks, Win32 functions, capture codecs and socket calls) belong in focused adapters, not obligatory one-method business use cases. This preserves a discoverable OOP architecture without turning each platform API call into a redundant use case.

**CPP-004 (145A).** Before adding a dependency, check C++ standard facilities, the host/game SDK, existing maintained project packages and viable external libraries. Prefer an established, secure dependency over maintaining genuinely complex commodity infrastructure without justification; however, measure added platform/ABI/build risk. The reference project is not automatically proof that its current custom code is optimal.

## IPC, wire contracts and safe lifecycle

**CPP-005 (140B).** Compare existing bounded WinSock IPC and socket lifecycle against Asio (or a suitable maintained platform API) using a concrete connection/shutdown prototype and measurements. Evaluate cancellation semantics, complexity, code size, reliability, CPU/latency, testability and packaging. **No transport replacement is automatically approved** until evidence justifies it. A transport library does not eliminate IPC or serialization.

**CPP-006 (144; 144B revised at owner's explicit invitation).** Preserve **package-bound, compatibility-fingerprint-verified, validated independently typed wire contracts** for cross-process/C++↔C# messages (ADR 156). Reuse shared schema definitions or generated wire DTOs to remove duplicated manual model definitions when beneficial, but **do not send internal C++ structs directly by memcpy or use pointers/ABI layout as the wire contract**. Keep host and adapter internal models independently evolvable. Prefer owned plain-value IPC envelopes, explicit bounded encoding/decoding, a matching contract fingerprint, little-endian/UTF-8 contracts and cross-language golden fixtures. The owner's 144B preference for reusing models was conditional on whether it was technically better; direct internal-model wire reuse was rejected because process isolation and language/ABI differences make it unsafe. The chosen design keeps the author's primary intent—minimal duplication—through shared schemas/code generation rather than unsafe memory layout coupling.

**CPP-007 (141A).** Model startup, connected/reconnecting, stopping and stopped states explicitly, with lifecycle-safe cancellation, teardown, resource ownership and callback ordering. Game/render-thread callbacks must remain bounded and nonblocking. Queue capacities, backpressure, stale work cancellation, host crash/restart and shutdown behavior need concrete contracts and tests. Preserve valid platform-specific loader-lock restrictions rather than applying RAII destructor rules blindly during DLL detach.

**CPP-008 (143A).** Use `std::expected<T, Error>` for ordinary recoverable operations when the supported C++ toolchain provides it; an equivalent typed error contract is acceptable for other toolchain targets. Do not mask programming errors with generic success/failure booleans. Use exceptions only where permitted and where they have a defined ownership boundary; prevent them crossing game callback/C ABI boundaries unexpectedly.

## Verification

**CPP-009 (146A).** Test pure domain/use-case rules and codecs, IPC framing/versioning, two-process authentication and connection lifecycle, cancellation, bounded queues, reconnection, race/shutdown paths and cross-language fixtures. Add real-game/SKSE smoke tests when relevant and disclose unavailable runtime coverage. Prefer deterministic targeted concurrency stress/sanitizer runs where supported.

**CPP-010 (147A).** Use CMake, clang-format and suitable clang-tidy/static-analysis checks in shared version-pinned **pre-commit automatic formatting/verification** and independent platform CI. Use actual MSVC/Windows and game-SDK integration builds where required. Preserve partial staging or fail safely; **never invoke git commit automatically**. Formatter and analysis hooks remain a documented requirement until a tested installer/runner is delivered.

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

## Verified DovahLink evidence

- `ARCHITECTURE.md` declares a separate C++ Skyrim adapter and out-of-process C# host.
- `adapter/ipc/ipc_message.hpp` uses an owned-value `std::variant`; it explicitly prohibits borrowed Skyrim/CommonLib pointers in IPC messages.
- `adapter/ipc/ipc_frame_codec.hpp` defines bounded framed encoding/decoding, `std::expected` for decode errors, and a private installation-bound peer-proof contract; the private host↔adapter codec does not use a negotiated version field. **Do not incorrectly claim that the current private IPC is already version-negotiated.** ADR 156 requires an explicit deterministic contract fingerprint, covering message kinds, field widths and encoding/layout semantics (or equivalent canonical schema hash). Paired binaries must validate equality and reject mismatches **before application messages**; independent version negotiation is not required for package-bound deployment. Existing peer-ownership proof does **not** implement the fingerprint and must not be reported as compliant.
- `adapter/ipc/ipc_capture_result_message.hpp` uses copied payload bytes and typed identifiers, rather than raw internal object layout.
- `adapter-host-ipc/README.md` distinguishes the private IPC channel from the public host/client protocol.
