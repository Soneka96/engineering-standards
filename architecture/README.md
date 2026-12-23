# Shared architecture

These are **behavioral architectural contracts**, not a requirement to clone one framework's directory layout.

1. [Feature ownership](feature-ownership.md): one owning capability and explicit composition.
2. [Dependencies and layers](dependencies.md): isolate domain decisions from external mechanisms.
3. [State and lifecycle](state.md): one authoritative owner for each state transition.
4. [Contracts and errors](contracts.md): validation, failure and integration boundaries.
5. [Architecture decisions](../decisions/README.md): record deliberate exceptions and improvements.

Adopt applicable framework profiles in [profiles](../profiles/README.md). Project-specific documents still define actual modules, routes, public APIs, persistence and security.
