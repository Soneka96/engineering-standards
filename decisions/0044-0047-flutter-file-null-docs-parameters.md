# ADR-0044–0047: Flutter class files, null safety, public docs and parameters

**Status:** Accepted by owner, 2026-12-23.
**Scope:** Canonical Dart + Flutter application architecture.

## 044 — One class per file, with approved exceptions (option A)

One primary authored production class per Dart file. Typed actions for a feature share `<feature>.actions.dart`, and closely related interface plus implementation may share a service/datasource file when appropriate. Keep test mocks/fakes in the owning test file, and generated code in its generated source. Avoid aggregating unrelated implementation classes.

## 045 — Avoid `!` and `late` unless justified (option B)

Prefer null promotion, guards and normal constructor initialization. Use force-unwrapping only where a clear invariant proves the value present, and `late` only when lifecycle-based initialization is genuinely necessary and guaranteed. Do not impose an absolute ban that breaks legitimate Flutter lifecycle patterns.

## 046 — Document every public declaration (option A)

Every authored public Dart declaration, including public classes, constructors, properties, fields and methods, receives a concise `///` comment explaining its role or contract. Expand docs for important assumptions and side effects; avoid meaningless prose where possible while still honoring the required coverage. Generated code is outside authored documentation requirements. The separate mandatory two-line Redux reducer documentation convention remains.

## 047 — Named parameters for >2 arguments and all booleans (option A)

More-than-two-argument authored functions and constructors use named parameters for the additional inputs; every boolean argument is named. Flutter/framework callback signatures and imposed overrides are exceptions. Domain use-case inputs still follow their separately approved Params-class convention.

## Consequences

The binding Flutter conventions are maintained in `profiles/flutter.md`. This changes only the standards repository; no application source was migrated, and PR #1 remains unmerged.
