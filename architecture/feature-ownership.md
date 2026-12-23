# Feature ownership

**ARCH-001 — Feature-first ownership (MUST).** Group implementation by cohesive business or system capability, then by responsibility. A feature owns its data rules, domain contracts and behavior. Framework registration and entry points compose features; they do not absorb feature logic.

**ARCH-002 — Shared versus feature-owned (MUST).** Location follows **semantic ownership and feature independence**, not a rigid number of consumers. Feature-specific business rules remain in their owning feature even when another feature calls them. Reusable, domain-independent technical/UI capabilities may belong in shared immediately. Avoid speculative abstractions, circular feature imports and duplicated feature ownership.

**ARCH-003 — Cross-feature composition (SHOULD).** Cross-capability workflows belong to an explicit application-level orchestrator or another clearly named owner, using typed public contracts. A feature must not reach into another feature's implementation internals.

**ARCH-004 — Repository organization (SHOULD).** Name directories for capabilities and responsibilities, not arbitrary package sizes or hypothetical future layers. Introduce folders when actual code exists. One primary top-level declaration per file is a reasonable language-specific default, not an absolute cross-language rule.

**ARCH-005 — Shared independent capabilities (MUST).** A reusable capability with its own coherent behavior and no product-specific domain dependencies may be a **shared feature**, not merely a helper. In a Flutter app, `shared/features/` can contain self-contained reusable UI/technical capabilities that could potentially become packages. Package-readiness is a design property, **not an obligation to extract or publish a package**. A feature-specific capability stays with its owning feature regardless of how many other features consume its public contract.

Example: `shared/features/search_filter/` can own a reusable search/filter experience without importing a product's patient or vehicle feature; `features/patient/` still owns patient-specific filtering rules. A generic date picker can be shared from its first use.

**Architecture review questions:** Who owns the business rule? What other capability may call it? Does a shared abstraction have stable semantics? Can it work without the product? Does the proposed dependency create a cycle or duplicated source of truth?
