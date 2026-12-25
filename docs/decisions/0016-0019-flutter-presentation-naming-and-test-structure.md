# ADR-0016–0019: Flutter presentation categories, naming and testing

**Status:** Accepted by owner, 2026-12-23.
**Scope:** Canonical Dart + Flutter application architecture.

## 016 — Screens and Widgets only (option B)

Use `Screen` for top-level presentation content and `Widget` for focused child composition, reusable or otherwise. Do not mandate a third `Section` category or `sections/` folder. Use descriptive widgets for substantial related content rather than splitting solely for naming.

## 017 — Explicit suffixes by type (option A)

Use recognizable architectural suffixes for manually authored Dart files (`.screen.dart`, `.widget.dart`, `.entity.dart`, `.model.dart`, `.usecase.dart`, `.state.dart`, `.reducer.dart`, `.middleware.dart`, `.actions.dart`, `.selectors.dart`, `.viewmodel.dart`, `.repository.dart`, `.datasource.dart`). Do not introduce `.section.dart`; respect generated source filenames, structured configuration and approved central constant/enum ownership.

## 018 — Group tests by method or behavior (option A)

Every Dart test appears inside a descriptive `group()`, even if a test file has one test. Group by method, action or coherent behavior. Avoid pointless nested groups; source mirroring and outcome-first tests remain in force.

## 019 — Check types when they matter (option C)

Assert runtime types only when they materially protect a runtime contract, dynamic boundary, serializable representation or polymorphic behavior. Do not add a redundant primitive-type assertion alongside a statically typed equality assertion.

## Consequences

These are approved Flutter-specific requirements. Existing consuming repositories are not modified; test key, mocking, mocking style and other detailed test policies remain subject to individual owner decisions.
