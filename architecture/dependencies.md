# Dependencies and layering

**ARCH-010 — Domain isolation (MUST where a domain exists).**
- Business rules do not depend on UI widgets, transport handlers, database SDKs or platform entry points.
- Keep external mechanisms behind a meaningful boundary when their behavior requires separation.
- Do not invent a domain layer for a simple adapter with no domain logic.

**ARCH-011 — Operation-specific use cases (MUST for business operations).**
- Each business operation, in every stack, has one discoverable typed domain/application use-case class, even initially thin CRUD. Predictable use-case boundaries are deliberate.
- Controllers, feature API services and Redux middleware invoke use cases, not data repositories.
- Domain use cases depend on repository interfaces.
- Exempt: pure UI transitions, formatters, and calls to a package, helper or platform API that carry no business operation.
- Follow stricter stack-specific Params and DTO contracts.
- A stack profile may narrow when an operation needs its own use case, in a rule that says so.

**ARCH-012 — Infrastructure ownership (MUST).**
- Persistence, HTTP clients, filesystems, game-engine callbacks, IPC and event registries own their platform access.
- Translate between external formats and internal contracts at the responsible boundary, except where the selected stack profile defines an inherited data model/typed domain entity contract (see Flutter).
- In all cases, persistence/JSON operations are the data layer's responsibility.

**ARCH-013 — Explicit dependency construction (MUST).**
- Compose dependencies at stable entry points and pass them explicitly to domain/application collaborators.
- No service location inside business operations and no hidden mutable globals.
- Native framework registries and pure stateless functions are outside this rule.

**ARCH-014 — Boundary-aware design (MUST).** Identify concurrency, process, network, authorization and persistence boundaries explicitly. Do not cross a boundary with assumptions about lifetime, identity, retry or atomicity.

Possible layered flow: presentation/transport -> application -> domain; infrastructure implements contracts consumed by application/domain. This is a conceptual map, not mandatory directory names or a fixed number of classes.
