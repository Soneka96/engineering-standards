# ADR-0024–0027: Flutter data sources, failures, local types and use-case boundaries

**Status:** Accepted by owner, 2026-12-23.
**Scope:** Canonical Dart + Flutter application architecture.

## 024 — Create only needed datasources (option B)

Create local and remote datasource implementations only when the feature actually uses them. Do not scaffold placeholders just for symmetry. Preserve repository-mediated datasource access and the domain/data separation.

## 025 — Either for expected failures, exceptions for bugs (option C)

Use `Either<Failure, T>` in domain use-case outcomes for expected, recoverable failures, and map them to Redux failure/success actions at middleware. Unexpected programming bugs remain exceptional rather than converted to ordinary domain failure. Repositories translate expected source/transport errors into domain failures at their boundary where appropriate.

## 026 — Explicit local types with final where possible (option B)

Author local variables with explicit types and `final` by default, using reassignable typed declarations only when actual reassignment is needed. This is intentionally different from another codebase's documented ban on local `final` and from inference-first Dart style.

## 027 — One use case per data-backed business operation (option A)

Every feature-owned, data-backed business operation—including thin CRUD—uses a dedicated domain use-case class with `execute()` and repository-interface dependencies. Redux middleware calls the use case, not a repository. No use-case classes are fabricated for navigation, widget-only UI actions or pure local state transitions. This Flutter-specific requirement specializes the cross-stack simplification advice in `ARCH-011`.

## Consequences and migration

Documented in `profiles/flutter.md`. These decisions do not alter any consuming application's implementation. Specific error taxonomy, repository return signatures, DTO mapping and domain use-case parameter classes remain separately reviewable.
