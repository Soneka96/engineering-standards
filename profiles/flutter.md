# Dart + Flutter application architecture profile — provisional

**Scope:** Flutter applications on mobile, web and desktop. Platform-specific implementations may specialize the core Flutter architecture; target platform alone does not justify a separate incompatible architecture.

**Status:** Consolidation pending. This document records observed shared patterns but is **not yet the approved detailed canonical Flutter architecture**. TEKT, FleetQR and Flutter Clean Architecture Starter contain concrete differences that require owner decisions before a migration.

- Preserve each existing project's approved architecture during the transition; do not infer that the first repo migrated wins.
- Review feature-owned domain entities, repositories/use cases, presentation state and views as the candidate common dependency direction.
- Candidate Redux pattern in existing projects: middleware/application workflows own effects, reducers stay pure, selectors and ViewModels derive presentation state. Whether Redux/GetIt is mandatory for *all* Flutter apps is an **open conflict**, not silently approved.
- Review shared constructor/dependency registration patterns; avoid resolving global service locators deep inside business methods.
- Review navigation, theming, localization, screen/section/widget ownership and exact file naming as a single cross-repository architectural decision set.
- Test pure domain logic, asynchronous state transitions and user-facing widget behavior.
- Exact application architecture must be decided centrally before this profile is considered adoption-ready. Local product features and integrations remain project-owned.
