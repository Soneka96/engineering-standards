# Dart + Flutter application architecture — canonical Redux foundation

**Status:** Decisions 003–089 approved. Organized by responsibility; final example consistency and consumer pilot verification remain outstanding.

Applies to opted-in Flutter applications on mobile, web and desktop, not Dart backends. All linked normative modules form one profile. Selecting this profile root in a consumer manifest automatically includes its declared mandatory normative modules when using the updated standards sync tool. Rule IDs remain stable.

<!-- standards-requires: profiles/dart.md, profiles/flutter/architecture.md, profiles/flutter/redux.md, profiles/flutter/data.md, profiles/flutter/style.md, profiles/flutter/presentation.md, profiles/flutter/routing.md, profiles/flutter/localization.md, profiles/flutter/testing.md -->

- [Dart conventions](dart.md)
- [Architecture](flutter/architecture.md)
- [Redux](flutter/redux.md)
- [Data](flutter/data.md)
- [Style](flutter/style.md)
- [Presentation](flutter/presentation.md)
- [Routing](flutter/routing.md)
- [Localization](flutter/localization.md)
- [Testing](flutter/testing.md)

**FLUTTER-090 — Modular documentation (MUST).** Maintain one authoritative rule per responsibility, with stable IDs and this central index. Load the relevant modules for a task; cross-reference related rules rather than duplicating them.

**FLUTTER-091 — Incremental adoption (MUST).** Apply approved conventions to new and materially changed code; track existing deviations and narrowly scoped approved exceptions. Do not require unrelated mass refactors. See [adoption guide](../docs/adoption.md).
