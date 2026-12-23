# TypeScript + React application

<!-- standards-requires: profiles/base.md, profiles/typescript.md -->

**REACT-001 — Redux Toolkit for application state (MUST).** Stateful React applications use Redux Toolkit for application-wide state. Distinguish application architecture from content-site architecture even when both use React.

**REACT-002 — OOP business layers and dependency injection (MUST).**
- Use OOP business layers, functional React components and a mandatory dependency injection container.
- Register infrastructure at root, feature dependencies in feature-owned modules.
- Maintain one registered middleware per feature; it calls injected use cases directly and processes their results.
- Never resolve dependencies from the container inside action handling or business operations.
- Repositories, datasources and use cases use constructor injection.
- Widgets, ViewModels and selectors do not resolve business dependencies.
- Use runtime tokens or class identifiers for typed resolution; TypeScript generic types are erased at runtime.

**REACT-003 — Central theme (MUST).** Central theme and scoped component styles. Avoid duplicate visual tokens.

**REACT-004 — Central routes and access policy (MUST).** Central route definitions and access policies. Client guards do not replace backend authorization.

**REACT-005 — Central translation catalogs (MUST).** Central typed translation catalogs for all authored visible text.

**REACT-006 — Behavior tests (MUST).** Vitest, Testing Library and targeted browser tests for meaningful observable behavior.

**REACT-007 — Feature organization and operation flow (MUST).**
- Mirror Flutter's feature organization and operation flow: Screen/Widget → ViewModel → typed Redux action → feature middleware → domain use case → repository interface/implementation → datasource.
- Keep feature state, actions, reducer, middleware and selectors in presentation/state, with separate viewmodels, screens and widgets.
- The root reducer composes feature reducers. Use operation-specific request/success/failure actions, pure reducers/selectors and explicit operation status.
- Redux Toolkit supplies infrastructure, not a replacement for these boundaries.
- RTK Query and TanStack Query are not the default request architecture.

**REACT-008 — Evaluate packages before choosing (MUST).**
- Evaluate existing Soneka packages (@soneka/foundation, @soneka/theme, @soneka/ui) first.
- Inspect exports, tests, compatibility, security, accessibility, maintenance; then compare mature external options.
- Choose whichever best meets real requirements; internal use does not prove maturity.
- Improve or extract internal packages only with clear justified benefits.

See [shared TypeScript rules](typescript.md).

**REACT-009 — One middleware, one use case per operation (MUST).** One registered feature middleware owns Redux action forwarding, calls each use case directly and processes its result. Each business operation has its own typed use case. Each data-backed feature explicitly separates domain repository interface, data repository and actual source-specific datasources; no unused placeholders. No service-locator calls at execution time.
