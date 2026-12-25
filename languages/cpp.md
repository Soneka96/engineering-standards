# C++

Only what C++ does differently.

<!-- standards-requires: generic/style.md, generic/testing.md, generic/commit-checks.md -->

**CPP-001 — RAII and explicit ownership (MUST).**
- Use RAII and explicit ownership by default: `std::unique_ptr` for unique heap ownership, stack/values for local lifetime, references/observers for borrowed dependencies.
- Use `std::shared_ptr` only when actual shared ownership is proven.
- Introduce interfaces at seams (transport, game adapter, time, persistence, runtime boundary, testing), not one per class.
- Where safety depends on them, document borrowing, callback capture, and initialization and shutdown ordering.

**CPP-002 — Typed recoverable errors (MUST).**
- Use `std::expected<T, Error>` for ordinary recoverable operations when the toolchain provides it; an equivalent typed error contract is acceptable for other toolchains.
- Do not mask programming errors with generic success/failure booleans.
- Use exceptions only where permitted and with a defined ownership boundary.
- Prevent them crossing game callback/C ABI boundaries unexpectedly.

**CPP-003 — Test codecs, IPC, lifecycle and runtime (MUST).**
- Test pure domain/use-case rules and codecs, IPC framing/versioning, two-process authentication and connection lifecycle, cancellation, bounded queues, reconnection, race/shutdown paths and cross-language fixtures.
- Add real-host/game smoke tests when relevant and disclose unavailable runtime coverage.
- Prefer deterministic targeted concurrency stress/sanitizer runs where supported.

**CPP-004 — CMake, clang-format and clang-tidy (MUST).**
- Build with CMake, format with clang-format and analyze with clang-tidy or a suitable analyzer.
- Use real MSVC, Windows and game SDK builds where the product needs them.
