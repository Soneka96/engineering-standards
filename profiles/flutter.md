# Dart + Flutter application architecture — canonical Redux foundation

**Status:** Decisions 003–089 approved. Organized by responsibility; final example consistency and consumer pilot verification remain outstanding.

Applies to opted-in Flutter applications on mobile, web and desktop, not Dart backends. All linked normative modules form one profile; select every module in the consumer manifest. Rule IDs remain stable.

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
