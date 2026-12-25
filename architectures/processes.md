# Separate processes

How a product that runs as several processes is divided.

<!-- standards-requires: architectures/state-and-contracts.md -->

**PROC-001 — Process boundaries first (MUST).**
- Organize process boundaries first.
- When deployed as separate processes, adapter/plugin, host and protocol are separate build/runtime owners.
- Inside each runtime, organize by feature and shared infrastructure with typed domain/application contracts.
- Do not scatter one product capability across technical folders without a meaningful reason.
- Processes may have matching capability names, but process-specific implementation stays in its process.
- This rule never mandates IPC for a single-process product.

**PROC-002 — Explicit cross-process wire contracts (MUST).**
- Cross-process and C++↔C# messages use package-bound, compatibility-fingerprint-verified, validated, independently typed wire contracts.
- When beneficial, reuse shared schema definitions or generated wire DTOs to remove duplicated manual model definitions.
- Do not send internal C++ structs directly by memcpy or use pointers/ABI layout as the wire contract.
- Keep host and adapter internal models independently evolvable.
- Prefer owned plain-value IPC envelopes, explicit bounded encoding/decoding, a matching contract fingerprint, little-endian/UTF-8 contracts and cross-language golden fixtures.
- Minimize duplication through shared schemas or code generation, never shared memory layout: process isolation and language/ABI differences make it unsafe.

**PROC-003 — Explicit lifecycle and bounded work (MUST).**
- Model startup, connected/reconnecting, stopping and stopped states explicitly, with lifecycle-safe cancellation, teardown, resource ownership and callback ordering.
- Game/render-thread callbacks stay bounded and nonblocking.
- Queue capacities, backpressure, stale work cancellation, host crash/restart and shutdown behavior need concrete contracts and tests.
- Platform loader-lock restrictions take precedence over RAII destructor cleanup during DLL detach.

**PROC-004 — Evidence before replacing a transport (MUST).**
- Replace an IPC or socket transport only when a measured connection/shutdown prototype shows that a maintained library or platform API is better than the current implementation.
- Evaluate cancellation semantics, complexity, code size, reliability, CPU/latency, testability and packaging.
- A transport library does not eliminate IPC or serialization.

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

These represent semantic ownership; create only actual useful layers. Pure platform mechanics remain adapters. If a standalone C# host is involved, apply its own profile separately.
