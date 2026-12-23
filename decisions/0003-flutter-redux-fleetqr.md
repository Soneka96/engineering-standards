# ADR-0003: Flutter uses the FleetQR Redux architecture

**Status:** Accepted by owner, 2026-12-23
**Scope:** All Flutter apps adopting the standards, regardless of desktop, mobile or web target.

## Context

FleetQR, TEKT and Flutter Clean Architecture Starter have overlapping Flutter conventions. Without one chosen canonical architecture, feature state, Redux operations, use-case boundaries and naming conventions can drift between repositories. The owner has direct experience with FleetQR's Redux approach and prefers standards grounded in technology already used in real projects.

## Decision

- FleetQR's established **Redux architectural pattern** is the shared starting point, not just a generic preference for Redux.
- Adopt one AppState/Store, feature-owned immutable state, typed actions, reducer, middleware, selectors and widget-specific ViewModels, as detailed in `profiles/flutter.md`.
- Middleware invokes injected domain use cases, not data-layer implementations. GetIt is the established composition mechanism.
- Transient widget state remains local.
- Do not maintain alternative Flutter global-state architectures or add options that the owner has not used simply for choice's sake.
- Consolidate the *detailed* FleetQR conventions against TEKT and Flutter Starter; raise genuine conflicts and do not silently make conflicting detailed rules binding.
- Dart backend architecture is separate from Dart/Flutter application architecture.

## Alternatives considered

- Multiple Flutter Redux/Riverpod/Bloc profiles: rejected for now because they add unneeded maintenance and divergence.
- Shared layers but free choice of global state architecture: rejected because it permits the architectural drift the standards are meant to prevent.

## Consequences

The Flutter profile is canonical in its approved core but not yet **migration-ready** until its detailed naming, navigation, testing, copying and presentation conventions are reconciled and documented. Existing projects are not automatically changed.
