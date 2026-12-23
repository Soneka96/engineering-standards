# ADR-0004–0007: Rule ownership, shared features, Flutter models and Redux collaboration

**Status:** Accepted by owner, 2026-12-23

## Decision 004 — One authoritative rule per responsibility

A general method/class/naming rule is recorded once in its appropriate general or language document. Domain/data/presentation documents define only meaningful differences from it. Avoid tiny files such as `methods.md` simply because a subject can be named. Link instead of duplicating.

## Decision 005 — Semantic ownership, including shared features

A reusable, product-independent capability can belong to `shared/` before it has two consumers. `shared/features/` is appropriate for complete self-contained generic capabilities (potential standalone packages), not only simple helpers. Package extraction is optional. Product-domain functionality belongs to its owning feature even when other features consume it.

## Decision 006 — Data model extends domain entity (Flutter)

In the agreed Flutter architecture, a data-layer model extends its domain entity and owns serialization methods such as `fromJson()`/`toJson()`. Datasources produce models; repositories expose entities to domain use cases; Redux and UI consume entities. This is a deliberate exception to a general preference for composition, scoped to the Dart/Flutter domain/data contract. Generated versus handwritten serializers is not resolved by this decision.

## Decision 007 — Dispatch actions rather than invoke another middleware handler

A middleware handler must not call another middleware handler directly. To trigger that other middleware operation, dispatch its typed action. This **does not mean all reusable code becomes actions**. Shared domain logic, generic capabilities and local helpers remain methods/classes/use cases under their proper owners; only an operation whose semantics are represented by another middleware action is reached by dispatch.

## Implications

Update canonical Flutter and general architecture rules accordingly, and inspect implementation in prospective consumers during migration. Do not silently carry these Flutter-specific contracts into TypeScript, Java or C# stacks.
