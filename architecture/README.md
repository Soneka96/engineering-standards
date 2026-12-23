# Shared architecture

These are **behavioral architectural contracts** shared across technologies. Concrete architecture is defined at the **language + framework/runtime + application-kind** level, not independently invented by every project.

1. [Feature ownership](feature-ownership.md): one owning capability and explicit composition.
2. [Dependencies and layers](dependencies.md): isolate domain decisions from external mechanisms.
3. [State and lifecycle](state.md): one authoritative owner for each state transition.
4. [Contracts and errors](contracts.md): validation, failure and integration boundaries.
5. [Architecture decisions](../decisions/README.md): record deliberate exceptions and improvements.
6. [Decision 0002](../decisions/0002-shared-stack-specific-architecture.md): shared stack-specific architecture must be consistent across consuming projects.

**The same stack gets the same default architectural contract.** Dart + Flutter apps use the same selected Flutter architecture; Dart backend services may have a different contract. TypeScript + React UI and TypeScript backend services have different contracts. Platform and application kind matter; language alone does not determine architecture.

Adopt the exact applicable profile(s) in [profiles](../profiles/README.md). Local project documentation describes specific modules, routes, persistence and security, and may add requirements or seek explicitly approved exceptions. A project does not silently choose its own architecture in place of its selected stack standard.
