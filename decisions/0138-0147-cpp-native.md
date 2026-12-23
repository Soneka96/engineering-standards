# ADR-0138–0147 — C++ and native integration

**Status:** Accepted by owner, 2026-12-23.

| Decision | Accepted |
|---|---|
| 138A | Process boundaries first, features inside each runtime. |
| 139A | RAII, explicit ownership, interfaces at real seams. |
| 140B | Compare Asio against existing private IPC before selecting transport changes. |
| 141A | Explicit lifecycle states and bounded queues. |
| 142B | Use cases for application operations; adapters for native mechanics. |
| 143A | std::expected for recoverable failures where available. |
| 144B, conditional | Owner asked whether reusing internal model types directly on wire was better, explicitly permitting reversal. **Resolved to distinct validated IPC DTO/wire contracts (144A semantics), while reusing schema definitions/codegen to minimize duplication**; raw in-memory internal struct serialization is unsafe across C++↔C# process/ABI boundaries. |
| 145A | SDK and standard library first, external packages when beneficial. |
| 146A | Unit, concurrency, IPC integration and real-game smoke tests. |
| 147A | CMake, clang-format, clang-tidy and verified CI/hook checks. |

## Rationale for 144

DovahLink `adapter/ipc/ipc_message.hpp` holds owned `std::variant` message alternatives with no borrowed game pointers; `ipc_frame_codec.hpp` encodes/decodes bounded frames. IPC is needed because Skyrim's native adapter and .NET host run as independent processes. Reusing the **same schema**, or generating C++ and C# DTOs from one source, minimizes duplication while preserving independent memory layouts and safe validation. Asio or another socket library changes the transport implementation, not cross-process serialization.

ADR 156 resolves the required policy: package-bound lockstep with explicit identical contract fingerprint before application data, rather than independently negotiated protocol versions. Existing DovahLink IPC has ownership/lifetime proof but **not** the required fingerprint. Implementation and mismatch tests remain outstanding.

See [C++ profile](../profiles/cpp-native.md) and [cross-stack audit](../docs/audits/2026-12-23-cross-stack-review.md). No consumer refactoring or PR merge in this commit.
