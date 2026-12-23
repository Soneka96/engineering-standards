# ADR-0064–0067: Flutter route inputs, ViewModel copy, feature DI and localization

**Status:** Accepted by owner, 2026-12-23.
**Scope:** Canonical Dart + Flutter application architecture.

## 064 — Synchronize Redux-owned route inputs through an action (option A)

Validate route parameters that affect Redux-owned data/selection, dispatch a typed action to their owning feature and derive the relevant ViewModel state through selectors. Keep the approved `fromStore(Store<AppState>)` signature Store-only. Pure child/widget-local route inputs need no Redux duplication. Handle route changes and stale results safely without repeated loading on rebuild.

## 065 — No static UI text in ViewModels (option A)

Fixed headings, labels, button copy and accessibility labels stay with Flutter widget/localization composition, not Redux-connected ViewModels. ViewModels expose state-derived presentation values and dispatch callbacks. Locale-dependent formatting remains with the appropriate presentation boundary.

## 066 — Root infrastructure + feature-owned containers (option A)

Root application composition registers cross-cutting infrastructure and calls a registration module per implemented business feature. Each feature owns registration for its actual data sources, repository implementation, use cases and middleware. No fake feature containers for unused features. Keep a single GetIt registry and explicit constructor injection.

## 067 — Centralized ARB for all visible text (option A)

Every opted-in Flutter app, including single-language/internal tools, centralizes all authored user-visible text in ARB localization resources with generated Flutter localization APIs. This includes errors, empty/loading copy and accessibility announcements. Do not hardcode production UI text or populate ViewModels with static labels; map typed failures to localized copy in presentation.

## Consequences

The binding Flutter conventions are maintained in `profiles/flutter.md`. This is a standards-only change on PR #1; no consumer repositories were modified or PRs merged. Exact ARB naming and code-generation settings remain separately reviewable.
