# TypeScript + React application

**Status:** Decisions 090–105 approved; implementation pilot and detailed consistency audit pending.

<!-- standards-requires: profiles/typescript.md -->

**REACT-001 (090B, 091A).** Stateful React applications use Redux Toolkit for application-wide state. Distinguish application architecture from content-site architecture even when both use React.

**REACT-002 (092A, 093A).** Use OOP business layers with functional React components and a mandatory dependency injection container. Register infrastructure at root and feature dependencies in feature-owned registration modules. Maintain one registered middleware per feature, coordinating typed operation-handler collaborators injected at composition time. ADR 149 supersedes the former service-locator-at-middleware-boundary permission: never resolve dependencies from the container inside action handling or business operations. Repositories, datasources and use cases use constructor injection. Widgets, ViewModels and selectors must not resolve business dependencies. Use runtime tokens or class identifiers for typed resolution; TypeScript generic types alone are erased at runtime.

**REACT-003 (096A).** Central theme and scoped component styles. Avoid duplicate visual tokens.

**REACT-004 (099A).** Central route definitions and access policies. Client guards do not replace backend authorization.

**REACT-005 (100A).** Central typed translation catalogs for all authored visible text.

**REACT-006 (101A).** Vitest, Testing Library and targeted browser tests for meaningful observable behavior.

**REACT-007 (094, 104).** Mirror Flutter's feature organization and operation flow: Screen/Widget → ViewModel → typed Redux action → feature middleware → typed operation handler → domain use case → repository interface/implementation → datasource. Keep feature state, actions, reducer, middleware and selectors in presentation/state, with separate viewmodels, screens and widgets. Root reducer composes feature reducers; use operation-specific request/success/failure actions, pure reducers/selectors and explicit operation status. Redux Toolkit supplies infrastructure, not a replacement for these boundaries. RTK Query and TanStack Query are not the default request architecture.

**REACT-008 (095, refined by ADR 153).** Evaluate existing Soneka packages (@soneka/foundation, @soneka/theme, @soneka/ui) first, inspect exports/tests/compatibility/security/accessibility/maintenance, then compare mature external options. Choose whichever best meets real requirements; internal use does not prove maturity. Improve or extract internal packages only with clear justified benefits.

See [shared TypeScript rules](typescript.md).

**REACT-009 (149–152).** One registered feature middleware owns Redux action forwarding and delegates to typed injected operation-handler classes. Each business operation has its own typed use case. Each data-backed feature explicitly separates domain repository interface, data repository and actual source-specific datasources; no unused placeholders. No service-locator calls at execution time.
