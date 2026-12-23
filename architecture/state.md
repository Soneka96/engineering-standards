# State, identity and lifecycle

**ARCH-020 — One source of truth (MUST).** Each mutable fact has an authoritative owner. Derive projections rather than maintaining unsynchronized duplicates; cache with explicit invalidation and expiry semantics where needed.

**ARCH-021 — Explicit identity (MUST).** Distinguish durable identities from runtime object handles, session IDs, UI indices and external references. Describe state ownership by instance, user, tenant, world, session or process as appropriate.

**ARCH-022 — Lifecycle and failure (MUST).** Model initialization, loading, shutdown, retries, restarts, conversions and partial failures that matter to observable behavior. Don't equate an unloaded resource with a deleted one.

**ARCH-023 — UI state (SHOULD where applicable).** Keep ephemeral view-only state local. Shared or persisted state has an explicit manager and typed selectors/projections. The stack profile chooses Redux, toolkit state or other mechanisms; the shared rule does not.

**ARCH-024 — Determinism (MUST when required).** Make ordering, randomness, timestamps and evaluation inputs explicit. Do not base stable outputs on accidental iteration order or previously observed asynchronous events.
