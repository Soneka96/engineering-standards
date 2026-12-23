# Feature ownership

**ARCH-001 — Feature-first ownership (MUST).** Group implementation by cohesive business or system capability, then by responsibility. A feature owns its data rules, domain contracts and behavior. Framework registration and entry points compose features; they do not absorb feature logic.

**ARCH-002 — Shared versus feature-owned (MUST).** Move code to a shared technical module only when it has genuinely independent semantics or actual cross-feature reuse. A second consumer alone does not justify moving business ownership. Avoid circular feature imports and duplicated feature ownership.

**ARCH-003 — Cross-feature composition (SHOULD).** Cross-capability workflows belong to an explicit application-level orchestrator or another clearly named owner, using typed public contracts. A feature must not reach into another feature's implementation internals.

**ARCH-004 — Repository organization (SHOULD).** Name directories for capabilities and responsibilities, not arbitrary package sizes or hypothetical future layers. Introduce folders when actual code exists. One primary top-level declaration per file is a reasonable language-specific default, not an absolute cross-language rule.

**Architecture review questions:** Who owns the business rule? What other capability may call it? Does a shared abstraction have stable semantics? Does the proposed dependency create a cycle or duplicated source of truth?
