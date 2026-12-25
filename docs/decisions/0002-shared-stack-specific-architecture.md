# ADR-0002: Shared architecture per stack and application kind

**Status:** Accepted by owner, 2026-12-23
**Scope:** All projects adopting shared standards

## Context

Project architecture diverged as different code agents and repositories independently designed similar features. Universal OOP principles alone are too weak to prevent divergence; mandating the same concrete Clean Architecture layout across incompatible runtimes is too rigid.

## Decision

1. Share universal engineering/architecture principles across all projects.
2. Maintain **one canonical, sufficiently detailed architecture for each selected language + framework/runtime + application kind**. Adopted projects using that combination MUST follow it by default. Example: Dart/Flutter apps share one architecture even across mobile, desktop and web; Dart backend applications may use another. TypeScript/React frontend and TypeScript backend likewise use different canonical contracts.
3. The canonical profile, not each consuming project, owns default feature organization, dependency direction, state, responsibilities, naming conventions and verification approach.
4. Local project documents add actual features, product constraints, integration details and justified extensions. Any conflict with the shared profile is surfaced to the owner for an explicit exception or a centrally approved change.
5. Do not decide unresolved concrete framework choices (such as Redux/GetIt everywhere or backend layer ordering) silently. Compare current repositories and present only genuine conflicts to the owner before finalizing each canonical profile.

## Consequences

- Profiles must become detailed and enforceable, rather than high-level suggestions.
- Different app kinds in the same language need separate profile files.
- Existing projects are not automatically migrated or rewritten. Each adoption PR compares approved local rules with the finalized canonical profile and records differences.
- A beneficial project discovery should be proposed upstream rather than creating silent divergence.
