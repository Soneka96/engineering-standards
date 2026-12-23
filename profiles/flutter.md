# Dart + Flutter application architecture — canonical Redux foundation

**Status:** Decisions 003–011 approved; **detailed convention reconciliation still in progress**. This architecture applies to every opted-in Flutter app (mobile, web, desktop). A Dart backend is a distinct stack and does not inherit Flutter state conventions.

## Approved architectural contract

**FLUTTER-001 — Redux and dependency injection (MUST).** Flutter application-wide and feature state uses Redux, with one application `Store<AppState>` composed at the root. Use Redux middleware, pure reducers, typed actions, selectors, feature state and presentation ViewModels. Use GetIt for dependency registration/injection, consistent with the FleetQR architecture. Do not silently introduce Bloc, Riverpod, Provider as an alternative global state system, or a parallel store.

**FLUTTER-002 — Feature ownership (MUST).** Organize by feature then responsibility, with each Redux feature owning a single immutable `<Feature>State` within `AppState`, its actions, reducer, middleware and selectors as applicable. A feature must not invent independently authoritative list/detail/mutation state stores for the same feature. Cross-feature composition has explicit ownership.

**FLUTTER-003 — State updates (MUST).** Reducers are pure and synchronous; typed actions represent state transitions. Middleware owns asynchronous effects and calls injected *domain use cases*, not repositories, datasources, HTTP clients or platform APIs directly. For a use-case-backed asynchronous operation, use operation-specific request, success and failure actions. Pure local Redux transitions do not need middleware.

**FLUTTER-004 — Reading state (MUST).** Selectors are the authoritative read/derivation boundary from Redux. A Redux-connected widget owns a dedicated typed ViewModel built from selectors and dispatch callbacks, with its own StoreConnector. Pure presentational children receive values and callbacks instead of store access. No widget or ViewModel performs domain/data I/O.

**FLUTTER-005 — Feature boundaries (MUST).** For real data-backed business operations, use feature-owned presentation -> domain use case -> repository contract -> data repository -> datasource. The **domain entity** is the typed representation consumed by domain logic, Redux state and the presentation layer; it must not require JSON serialization. The **data model** extends its corresponding domain entity and owns `fromJson()`/`toJson()` and source-specific representations. Datasources return models; repositories map/return entities; use cases return entities. Inheritance here is an approved Flutter data contract, **not a blanket preference for inheritance across all types or languages**. A UI-only action does not need invented data layers or a use case.

**FLUTTER-010 — Generated JSON serialization (MUST).** A new JSON-backed data model extending a domain entity uses `json_serializable` with `build_runner` and generated `fromJson()`/`toJson()` implementations. Do not write manual JSON mapping for a new model where this generated convention applies. Keep generated files alongside their owning model via Dart's `part` mechanism. Explicitly verify that fields inherited from the entity are included in round-trip serialization; the inheritance contract is not an excuse for silently missing inherited fields. Non-JSON data representations are not required to invent JSON methods.

**FLUTTER-011 — Redux copyWith and nullable fields (MUST).** Each immutable feature state and `AppState` provides a field-independent `copyWith()`. Supplying one property must not implicitly change another. For non-nullable properties, use nullable parameters and `value ?? this.value`. For nullable properties that must support both retaining and clearing, use `Optional<T>?` from Dart's `optional` package: omitted/null wrapper means unchanged, `Optional.ofNullable(value)` provides or clears, and `.orElseNull` reads. Do not introduce `clearX` flags, sentinel objects, or homemade `Optional` variants. A copy returning equal state returns `this` (preserving reducer no-op identity); `copyWith` contains neither business logic nor side effects. Include state fields relevant to equality in `Equatable.props`.

```dart
UserState copyWith({Optional<UserEntity>? selectedUser}) {
  final UserState next = UserState(
    selectedUser: selectedUser == null
        ? this.selectedUser
        : selectedUser.orElseNull,
    // Preserve every other field in the real state constructor.
  );
  return next == this ? this : next;
}
// copyWith() preserves selectedUser;
// copyWith(selectedUser: Optional.ofNullable(null)) clears it.
```

**FLUTTER-012 — One selector class per feature (MUST).** Place all feature selectors as typed static methods on one non-instantiable `abstract final class <Feature>Selectors` in `<feature>.selectors.dart`. They are pure and perform no I/O, DI, dispatch, or mutable caching. Do not introduce stray top-level selector functions. ViewModels consume these selectors rather than reading raw Redux structures directly.

```dart
abstract final class UserSelectors {
  static UserEntity? selectedUser(AppState state) =>
      state.user.selectedUser;
}
```

**FLUTTER-013 — Shared method conventions with explicit layer contracts (MUST).** General Dart method naming, documentation and signature conventions live in one authoritative language-style home. Do not duplicate generic method rules across the domain, data, shared and presentation layers. Each layer documents only its real additional contract; for example, a domain use case's public entry method follows its approved `execute()` contract, whereas a domain-independent service may use a behavior-specific method such as `fetchUser()`. Exact naming/signature rules for future layers are reviewed individually before becoming mandatory; this decision does not invent a universal `execute()` requirement for every class.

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

FleetQR's full `ai/conventions/FLUTTER.md` also specifies exact reducer handler naming, navigation middleware/GoRouter, screen/section/widget ownership, file suffixes, test structures and UI requirements. We must compare those against the existing detailed TEKT, Flutter Clean Architecture Starter and another codebase rules and bring **each useful, approved shared convention** into this profile or a focused Flutter subdocument.

The data-model inheritance contract, generated JSON serialization, Redux `copyWith` Optional semantics and feature-scoped static selector classes are now approved. Detailed serializer annotations, state/selector naming refinements, handler naming, navigation and test conventions remain under review.

Source of candidate architecture: FleetQR conventions and another codebase technical rules, inspected 2026-12-23. Do not depend on these private or external repositories at consumer runtime; final shared rules must be self-contained in this repository.
