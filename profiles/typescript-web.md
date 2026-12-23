# TypeScript web architecture — provisional, pending split

**Status:** Initial candidate notes only. React frontend and TypeScript backend must have **different architecture profiles**, even if they share strict TypeScript language conventions. This combined document must be split during the next consolidation round; it is not migration-ready.

## Common TypeScript concerns

- Use strict TypeScript and typed I/O boundaries; avoid `any`, hidden casts and generic response dictionaries where domain contracts are known.
- Keep meaningful domain behavior independent from view rendering and external storage/transport mechanisms.

## Candidate React frontend concerns (requires a dedicated canonical profile)

- React presentation owns rendering, accessibility and ephemeral view state.
- State/effects follow one agreed application-wide contract; Redux Toolkit and other patterns seen in existing projects must be compared before choosing.
- Routes, static rendering and visual systems remain framework/runtime-specific rather than backend concerns.

## Candidate TypeScript backend concerns (requires a dedicated canonical profile)

- HTTP handlers validate input and enforce server-side authorization; UI visibility never grants authority.
- Controllers/handlers, application operations and persistence adapters have explicit responsibility boundaries.
- Cloudflare Worker-specific identity, lifecycle and storage constraints apply only where appropriate.

Do not use this combined document as a final architecture contract. See [Decision 0002](../decisions/0002-shared-stack-specific-architecture.md).
