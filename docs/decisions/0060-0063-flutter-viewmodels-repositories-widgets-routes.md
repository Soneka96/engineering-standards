# ADR-0060–0063: Flutter ViewModel factories, repository naming, widget extraction and routes

**Status:** Accepted by owner, 2026-12-23.
**Scope:** Canonical Dart + Flutter application architecture.

## 060 — Mandatory fromStore factory (option A)

Every independently Redux-connected widget has one immutable widget-specific ViewModel with `factory <Widget>ViewModel.fromStore(Store<AppState> store)`. Only the Store is accepted; use approved selectors and typed dispatch callbacks, never additional route IDs or local input parameters. Pure presentational widgets do not invent factories. Retain the constructor-field ordering and Equatable callback-exclusion requirements.

## 061 — I-prefix repository interfaces, separate Domain/Data files (option A)

Domain repository interfaces use `I<Resource>Repository`, at `domain/repositories/i_<resource>.repository.dart`; concrete Data implementations use `<Resource>Repository` at `data/repositories/<resource>.repository.dart`. Never use `Impl` or co-locate the cross-layer interface and implementation. Same-layer service/datasource interface co-location remains the limited exception from Decision 044.

## 062 — Extract widgets by responsibility or independent state (option B)

Extract widgets when they own cohesive interaction, meaningful content, independently connected Redux state or real reuse. Keep tiny labels/formatting and pass-through wrappers inline. Do not mandate a separate Section category: Decision 016B remains authoritative.

## 063 — Full navigation contract coverage (option A)

Verify every distinct page destination's route registration, actual navigation and applicable authorization constraints. Include relevant direct/deep-link entry, path/query validation and fallback behavior. On web, test refresh and Back/Forward at an appropriate runtime/integration level, distinguishing measured runtime behavior from ordinary widget unit tests. Do not test underlying Flutter routing internals merely for extra coverage.

## Consequences

The binding Flutter conventions are maintained in `profiles/flutter.md`. These decisions alter only the standards repo on PR #1; consumer code is unchanged and the PR remains unmerged.
