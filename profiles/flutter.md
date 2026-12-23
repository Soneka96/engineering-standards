# Dart + Flutter application architecture — canonical Redux foundation

**Status:** Decisions 003–007 approved; **detailed convention reconciliation still in progress**. This architecture applies to every opted-in Flutter app (mobile, web, desktop). A Dart backend is a distinct stack and does not inherit Flutter state conventions.

## Approved architectural contract

**FLUTTER-001 — Redux and dependency injection (MUST).** Flutter application-wide and feature state uses Redux, with one application `Store<AppState>` composed at the root. Use Redux middleware, pure reducers, typed actions, selectors, feature state and presentation ViewModels. Use GetIt for dependency registration/injection, consistent with the FleetQR architecture. Do not silently introduce Bloc, Riverpod, Provider as an alternative global state system, or a parallel store.

**FLUTTER-002 — Feature ownership (MUST).** Organize by feature then responsibility, with each Redux feature owning a single immutable `<Feature>State` within `AppState`, its actions, reducer, middleware and selectors as applicable. A feature must not invent independently authoritative list/detail/mutation state stores for the same feature. Cross-feature composition has explicit ownership.

**FLUTTER-003 — State updates (MUST).** Reducers are pure and synchronous; typed actions represent state transitions. Middleware owns asynchronous effects and calls injected *domain use cases*, not repositories, datasources, HTTP clients or platform APIs directly. For a use-case-backed asynchronous operation, use operation-specific request, success and failure actions. Pure local Redux transitions do not need middleware.

**FLUTTER-004 — Reading state (MUST).** Selectors are the authoritative read/derivation boundary from Redux. A Redux-connected widget owns a dedicated typed ViewModel built from selectors and dispatch callbacks, with its own StoreConnector. Pure presentational children receive values and callbacks instead of store access. No widget or ViewModel performs domain/data I/O.

**FLUTTER-005 — Feature boundaries (MUST).** For real data-backed business operations, use feature-owned presentation -> domain use case -> repository contract -> data repository -> datasource. The **domain entity** is the typed representation consumed by domain logic, Redux state and the presentation layer; it must not require JSON serialization. The **data model** extends its corresponding domain entity and owns `fromJson()`/`toJson()` and source-specific representations. Datasources return models; repositories map/return entities; use cases return entities. Inheritance here is an approved Flutter data contract, **not a blanket preference for inheritance across all types or languages**. A UI-only action does not need invented data layers or a use case.

```dart
class UserEntity {
  const UserEntity({required this.id});
  final int id;
}

// Data-layer file:
class UserModel extends UserEntity {
  const UserModel({required super.id});

  factory UserModel.fromJson(Map<String, dynamic> json) =>
      UserModel(id: json['id'] as int);

  Map<String, dynamic> toJson() => {'id': id};
}
```

**FLUTTER-006 — Minimal state (MUST).** Store durable/cross-screen feature state and operation status centrally; keep transient focus, drafts, animation and similar widget-only state local. Do not mirror request lifecycle flags across widget and Redux state. State must be immutable, have explicit equality/copy semantics and avoid duplicate sources of truth.

**FLUTTER-007 — Dependency ownership (MUST).** Register collaborators through GetIt at application/feature composition boundaries, and use explicit dependencies in application/domain code. Do not resolve a service locator inside a business operation. Maintain one canonical dependency/feature implementation.

**FLUTTER-008 — Shared feature ownership (MUST).** General reusable capabilities with their own feature-like behavior may be organized under `shared/features/`, separately from product features, e.g. `shared/features/search_filter/`. A shared capability is independent of product-specific business models and could be package-extracted without depending on the host product. Do not extract packages merely for the sake of an abstraction. `shared/` also holds appropriately reusable smaller widgets/services. Product-specific business behavior remains feature-owned even if reused.

**FLUTTER-009 — Middleware handler collaboration (MUST).** A middleware handler **must not directly invoke another middleware handler**. If it needs that handler's action-specific behavior, dispatch the handler's typed Redux action so Redux owns routing, guards and the action lifecycle. Do **not** invent actions for general utility code, domain computations, validation, formatting or reusable business operations. Such reuse belongs in an appropriately owned class, domain use case or shared capability. Private helpers may exist for non-action-specific local implementation details, subject to normal cohesion and reuse rules.

```dart
// Correct: another middleware operation is reached through its action.
void _onSave(Store<AppState> store, SaveAction action) {
  store.dispatch(RefreshItemsAction());
}

// Incorrect: one middleware handler calls another handler directly.
// _onSave(...) { _refreshItems(store, RefreshItemsAction()); }
```

## Review still required before broad adoption

FleetQR's full `ai/conventions/FLUTTER.md` also specifies exact reducer handler naming, `copyWith` Optional usage, navigation middleware/GoRouter, screen/section/widget ownership, file suffixes, test structures and UI requirements. We must compare those against the existing detailed TEKT, Flutter Clean Architecture Starter and another codebase rules and bring **each useful, approved shared convention** into this profile or a focused Flutter subdocument.

The choice to inherit domain entities in data models is approved, but the **serialization tooling** (generated vs manual), field naming and object equality details remain to be decided. Likewise, handler naming and action forwarding syntax remain under review.

Source of candidate architecture: FleetQR conventions and another codebase technical rules, inspected 2026-12-23. Do not depend on these private or external repositories at consumer runtime; final shared rules must be self-contained in this repository.
