# Contracts, validation and errors

**ARCH-030 — Typed boundaries (MUST).** Define meaningful public inputs/outputs, validation and nullability. Validate untrusted data at ingress and authorize resource scope at the server boundary, not from UI visibility.

**ARCH-031 — Error ownership (MUST).**
- Handle failures at the boundary that can recover or translate them.
- Do not broadly swallow errors.
- Distinguish expected validation failures from unexpected bugs.
- Log actionable, bounded, non-sensitive context.

**ARCH-032 — Integration contracts (MUST).** Document compatibility obligations, versioning, permissions, idempotency/retry semantics and consistency behavior for externally observable operations. Do not promise exactly-once behavior without a proven mechanism.

**ARCH-033 — Persistence boundaries (MUST).** Persist what must survive restart, at the correct lifecycle point; keep transactions and concurrent updates explicit. Never infer safe schema/data migration solely from pre-release status.

**ARCH-034 — Public extension APIs (MUST).** Expose the smallest stable contract needed by actual callers. Do not add general-purpose plugin registries, dynamic configuration engines or compatibility adapters without demonstrated use.
