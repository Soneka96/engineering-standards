# Language and framework architecture profiles

## Mandatory selection rule

**PROF-001 — Same stack, same architecture (MUST).**
- A language + framework/runtime + application-kind combination has one centrally owned canonical architecture.
- Every project using that combination follows the same default contracts for feature organization, dependency direction, state, responsibilities, naming and testing.
- One project's accidental layout or an agent's preferences are not a new architecture.

**PROF-002 — Distinct application kinds (MUST).** Language alone is insufficient to identify an architecture: Dart + Flutter application is distinct from Dart backend; TypeScript + React frontend is distinct from TypeScript backend. Shared language style may apply to both, but their architectural profiles differ.

**PROF-003 — Stack specificity and exceptions (MUST).**
- Consumers select all applicable profiles in the standards manifest.
- Project-specific constraints may add rules, not silently replace the common stack architecture.
- An incompatible need requires an approved, narrowly scoped exception or a new centrally reviewed profile.

**PROF-004 — No arbitrary framework conversions (MUST).**
- Without approved architecture changes, an agent does not introduce a new application architecture or switch framework, state solution or layering standard.
- Do not adopt a profile that holds only placeholder guidance.

## Profiles

Choose one profile for each kind of code. It brings the [shared base](base.md) with it.

- [Dart + Flutter application](flutter.md): mobile, web and desktop Flutter apps.
- [Shared Dart conventions](dart.md): all Dart code.
- [TypeScript web profiles](typescript-web.md): React applications and content sites.
- [TypeScript backend](typescript-backend.md).
- [Java + NeoForge mod](java-neoforge.md).
- [C# / ASP.NET Core](dotnet-aspnetcore.md).
- [C++ / native integration](cpp-native.md): separate host/runtime profile.

A stack with no profile here, such as a Dart backend, has no shared architecture yet; its profile is written when a real target is reviewed.

Language-wide style rules live apart from application profiles. Different profiles are not contradictory merely because their application kinds differ.
