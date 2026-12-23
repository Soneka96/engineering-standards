# TypeScript + React application

**Status:** Decisions 090–105 approved; implementation pilot and detailed consistency audit pending.

**REACT-001 (090B, 091A).** Stateful React applications use Redux Toolkit for application-wide state. Distinguish application architecture from content-site architecture even when both use React.

**REACT-002 (092A, 093A).** Use OOP business layers with functional React components and a mandatory dependency injection container. Register infrastructure at root and feature dependencies in feature-owned registration modules. Maintain one middleware per feature. Typed service-locator resolution is permitted at the middleware boundary (093/104); repositories and use cases retain explicit constructor injection. Widgets, ViewModels and selectors must not resolve business dependencies. Use runtime tokens or class identifiers for typed resolution; TypeScript generic types alone are erased at runtime.

**REACT-003 (096A).** Central theme and scoped component styles. Avoid duplicate visual tokens.

**REACT-004 (099A).** Central route definitions and access policies. Client guards do not replace backend authorization.

**REACT-005 (100A).** Central typed translation catalogs for all authored visible text.

**REACT-006 (101A).** Vitest, Testing Library and targeted browser tests for meaningful observable behavior.

**REACT-007 (094, 104).** Mirror Flutter's feature organization and operation flow: Screen/Widget → ViewModel → typed Redux action → feature middleware → domain use case → repository interface/implementation → datasource. Keep feature state, actions, reducer, middleware and selectors in presentation/state, with separate viewmodels, screens and widgets. Root reducer composes feature reducers; use operation-specific request/success/failure actions, pure reducers/selectors and explicit operation status. Redux Toolkit supplies infrastructure, not a replacement for these boundaries. RTK Query and TanStack Query are not the default request architecture.

**REACT-008 (095).** Prefer existing Soneka packages (@soneka/foundation, @soneka/theme, @soneka/ui) where suitable; improve them when justified before introducing competing dependencies. Do not mandate an unsuitable package or claim unverified capabilities.

See [shared TypeScript rules](typescript.md).
