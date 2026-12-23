# ADR-0008–0011: Flutter serialization, state copying, selectors and method contracts

**Status:** Accepted by owner, 2026-12-23
**Scope:** Dart + Flutter application architecture; common naming organization applies to other language profiles when reviewed.

## Decision 008 — Generated JSON serialization

New JSON-backed Flutter data models use `json_serializable` and `build_runner` rather than hand-authored `fromJson()`/`toJson()` logic. Models continue to extend entities as decided in 006. Verify round trips include inherited entity properties; do not assume the generator handles inherited fields without checking. No invented JSON serialization on unrelated non-JSON types.

## Decision 009 — FleetQR Redux state copyWith contract

Use field-independent immutable `copyWith` with `Optional<T>?` for nullable properties that need explicit clearing, ordinary nullable parameters for non-nullable properties, equality-based no-op identity, and no hidden coupled state mutation. Preserve all unchanged fields.

## Decision 010 — Static selector class per feature

Use a non-instantiable `abstract final class <Feature>Selectors` with typed pure static methods. All selectors for a feature live together in its selectors file. No top-level selector functions or stateful selector objects.

## Decision 011 — One common naming rule with layer-specific contracts

Method naming/style belongs once in the general language conventions. Layer documents add only genuine requirements (for example a use-case `execute()` signature), avoiding duplicate method rules in domain, data, presentation and shared. No standalone `methods.md` simply to create another document. Exact layer-level naming beyond established patterns still requires review.

## Implementation and adoption

Canonical requirements live in `profiles/flutter.md`, and this ADR records the decision context. A consumer's migration must reconcile existing detailed convention conflicts and verify generated JSON, nullable field clearing and selector behavior before claiming compliance. No consumer repository is modified by this decision.
