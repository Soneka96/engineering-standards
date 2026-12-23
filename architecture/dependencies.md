# Dependencies and layering

**ARCH-010 — Domain isolation (MUST where a domain exists).** Business rules must not depend on UI widgets, transport handlers, database SDKs or platform entry points. Keep external mechanisms behind a meaningful boundary when their behavior requires separation. Do not invent a domain layer for a simple adapter with no domain logic.

**ARCH-011 — Application orchestration (SHOULD).** Use application/use-case services to coordinate meaningful multi-step workflows and enforce application rules. Thin handlers/controllers present inputs, authorization context and outputs; they must not duplicate business policy. Do not require a use-case class for every trivial function **unless the chosen stack profile explicitly requires operation-specific use cases for data-backed behavior (as the approved Flutter profile does)**.

**ARCH-012 — Infrastructure ownership (MUST).** Persistence, HTTP clients, filesystems, game-engine callbacks, IPC, and event registries own their platform access. Translate between external formats and internal contracts at the responsible boundary **except where a specific approved stack architecture defines an inherited data model/typed domain entity contract** (see Flutter). In all cases, persistence/JSON operations remain the data layer's responsibility.

**ARCH-013 — Explicit dependency construction (SHOULD).** Dependencies are composed at stable entry points and explicitly passed to domain/application collaborators. Service location inside business operations or hidden mutable globals need justification. Native framework registries and pure stateless functions are valid exceptions.

**ARCH-014 — Boundary-aware design (MUST).** Identify concurrency, process, network, authorization and persistence boundaries explicitly. Do not cross a boundary with assumptions about lifetime, identity, retry or atomicity.

Possible layered flow: presentation/transport -> application -> domain; infrastructure implements contracts consumed by application/domain. This is a conceptual map, not mandatory directory names or a fixed number of classes.
