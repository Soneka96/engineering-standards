# Dart + Flutter application architecture — canonical Redux foundation

Applies to opted-in Flutter applications on mobile, web and desktop, not Dart backends. All linked modules form one profile. Selecting this profile root in a consumer manifest includes them automatically.

Examples are abbreviated: they may omit imports, documentation comments and unrelated members. The rules still require them.

<!-- standards-requires: profiles/base.md, profiles/dart.md, profiles/flutter/architecture.md, profiles/flutter/redux.md, profiles/flutter/data.md, profiles/flutter/style.md, profiles/flutter/presentation.md, profiles/flutter/routing.md, profiles/flutter/localization.md, profiles/flutter/testing.md, architecture/feature-ownership.md, architecture/dependencies.md, testing/verification.md, workflows/commit-hooks.md -->

- [Dart conventions](dart.md)
- [Architecture](flutter/architecture.md)
- [Redux](flutter/redux.md)
- [Data](flutter/data.md)
- [Style](flutter/style.md)
- [Presentation](flutter/presentation.md)
- [Routing](flutter/routing.md)
- [Localization](flutter/localization.md)
- [Testing](flutter/testing.md)

**FLUTTER-090 — Modular documentation (MUST).**
- Maintain one authoritative rule per responsibility, with stable IDs and this central index.
- Load the relevant modules for a task.
- Cross-reference related rules rather than duplicating them.

**FLUTTER-091 — Incremental adoption (MUST).** Apply these conventions to new and materially changed code; track existing deviations and narrowly scoped approved exceptions. Do not require unrelated mass refactors.
