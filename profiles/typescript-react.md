# TypeScript + React application

**Status:** Approved partial profile; decisions 094, 095 and 103 pending.

**REACT-001 (090B, 091A).** Stateful React applications use Redux Toolkit for application-wide state. Distinguish application architecture from content-site architecture even when both use React.

**REACT-002 (092A, 093A).** Use OOP business layers with functional React components and a mandatory dependency injection container. Register collaborators at composition boundaries; use explicit constructor dependencies for business classes. Container selection and middleware decomposition remain implementation refinements; no change to the approved Flutter DI contract.

**REACT-003 (096A).** Central theme and scoped component styles. Avoid duplicate visual tokens.

**REACT-004 (099A).** Central route definitions and access policies. Client guards do not replace backend authorization.

**REACT-005 (100A).** Central typed translation catalogs for all authored visible text.

**REACT-006 (101A).** Vitest, Testing Library and targeted browser tests for meaningful observable behavior.

Server request architecture (094) and UI library policy (095) remain pending. See [shared TypeScript rules](typescript.md).
