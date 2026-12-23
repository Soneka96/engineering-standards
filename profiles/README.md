# Language and framework architecture profiles

## Mandatory selection rule

**PROF-001 — Same stack, same architecture (MUST).** A language + framework/runtime + application-kind combination has one centrally owned canonical architecture. Every consuming project using that combination follows the same default contracts for feature organization, dependency direction, state, responsibilities, naming, and testing. One project's accidental layout or an agent's preferences do not constitute a new architecture.

**PROF-002 — Distinct application kinds (MUST).** Language alone is insufficient to identify an architecture: Dart + Flutter application is distinct from Dart backend; TypeScript + React frontend is distinct from TypeScript backend. Shared language style may apply to both, but their architectural profiles differ.

**PROF-003 — Stack specificity and exceptions (MUST).** Consumers select all applicable profiles in the standards manifest. Project-specific constraints may add rules, not silently replace the common stack architecture. An incompatible need requires an approved, narrowly scoped exception or a new centrally reviewed profile.

**PROF-004 — No arbitrary framework conversions (MUST).** An agent must not introduce a new application architecture or switch a framework, state solution, or layering standard without approved architecture changes. Shared profiles must be detailed enough to guide actual implementation; placeholder guidance is not considered migration-ready.

## Initial profiles

These are in different stages of review; do not assume any is ready for automated migration:

- [Dart + Flutter application](flutter.md): **Redux/GetIt architecture and decisions 003–089 approved**; modular profile, pending final example audit and consumer pilot. Applies to mobile/web/desktop Flutter apps.
- [Shared Dart conventions](dart.md): apply to all Dart code.
- Dart backend: **to be specified** when a real backend target is reviewed.
- [TypeScript web profiles](typescript-web.md): React/application and content-site architecture decisions approved through 105; [TypeScript backend](typescript-backend.md) decisions 106–117 approved, runtime pilot pending.
- [Java + NeoForge mod](java-neoforge.md): decisions 128–137 approved, feature-first Clean Architecture; runtime pilot pending.
- [C# / ASP.NET Core](dotnet-aspnetcore.md): decisions 118–127 approved; implementation pilot pending.
- [C++ / native integration](cpp-native.md): provisional, separate host/runtime profile.

Language-wide style rules, where needed, will be separated from these application profiles during consolidation. Do not treat different profiles as contradictory merely because their application kinds differ.

See [Decision 0002](../decisions/0002-shared-stack-specific-architecture.md) and [Decision 0003](../decisions/0003-flutter-redux-fleetqr.md).
