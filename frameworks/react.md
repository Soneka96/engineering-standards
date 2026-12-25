# React

Only what React forces.

<!-- standards-requires: languages/typescript.md, architectures/redux.md, generic/ui.md -->

**REACT-001 — Redux Toolkit (MUST).**
- Application state uses Redux Toolkit. RTK Query and TanStack Query are not the default request architecture.
- Redux Toolkit supplies infrastructure and does not replace the layers.

**REACT-002 — Dependency injection container (MUST).**
- Use OOP business layers, functional React components and a mandatory dependency injection container.
- Register infrastructure at root, feature dependencies in feature-owned modules.
- Maintain one registered middleware per feature; it calls injected use cases directly and processes their results.
- Never resolve dependencies from the container inside action handling or business operations.
- Repositories, datasources and use cases use constructor injection.
- Widgets, ViewModels and selectors do not resolve business dependencies.
- Use runtime tokens or class identifiers for typed resolution; TypeScript generic types are erased at runtime.

**REACT-003 — Behavior tests (MUST).**
- Use Testing Library and targeted browser tests.

**REACT-004 — Internal packages first (MUST).**
- Evaluate the existing Soneka packages (@soneka/foundation, @soneka/theme, @soneka/ui) before external ones.
- Inspect exports, tests, compatibility, security, accessibility and maintenance. Internal use does not prove maturity.
- Improve or extract an internal package only with a clear, justified benefit.
