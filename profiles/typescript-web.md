# TypeScript, React and web backend profile

- Use strict TypeScript and typed I/O boundaries; avoid `any`, hidden casts and generic response dictionaries where domain contracts are known.
- React presentation owns rendering, accessibility and ephemeral view state. API/data effects and business policy live in their proper application/domain boundaries.
- For global state, follow the project's single established state solution; selectors derive read models rather than exposing store internals.
- HTTP/Cloudflare handlers parse input and enforce server-side authentication/authorization. They must not treat a route, UI flag or caller-supplied tenant ID as authority.
- Keep persistence adapters and deployment/runtime-specific bindings out of framework-independent domain logic. Avoid mutable request identity in Worker globals.
- Respect static versus runtime rendering choices, framework loading semantics, and server/browser separation. Framework-specific routes, build configuration and data isolation are consumer-owned.
