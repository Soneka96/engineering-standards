# Dart + Flutter application architecture — canonical Redux foundation

**Status:** Decisions 003–079 approved; **detailed convention reconciliation still in progress**. This architecture applies to every opted-in Flutter app (mobile, web, desktop). A Dart backend is a distinct stack and does not inherit Flutter state conventions.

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

**FLUTTER-014 — Redux-backed navigation through a service (MUST).** A connected ViewModel dispatches a typed `NavigateToAction` (such as `NavigateToAction.go(routeName)`). A single `NavigationMiddleware` handles navigation actions and delegates routing to an injected `NavigatorService`. That service wraps `GoRouter` and owns router-specific invocation and context/key concerns; Views and ViewModels do not navigate directly. Navigation itself needs no domain use case or feature reducer. Central route registration and access policy stay separate from UI and middleware. This deliberately combines the existing FleetQR navigation actions with the NavigatorService abstraction already used in other Flutter projects. This middle-layer abstraction is a new approved shared standard.

```dart
// ViewModel callback:
store.dispatch(NavigateToAction.go(AppRoutes.settings));

// Shared navigation middleware, conceptually:
_navigationService.go(action.name);
```

**FLUTTER-015 — typed middleware and reducer handlers (MUST).** Feature middleware action handlers use the named, private `Future<void> _operation(Store store, XxxAction action)` contract for asynchronous handling; take the relevant typed action and store, not an arbitrary list of raw business parameters or `BuildContext`. Handler names remove the `Action` suffix and lowercase the first letter. Synchronous handlers with no asynchronous work use `void` instead of pointless `async`. Each feature reducer uses a typed `FeatureState _operationReducer(FeatureState state, XxxAction action)` function registered through `TypedReducer`/`combineReducers`; follow another codebase's method-signature and naming convention for reducers rather than silently changing the existing action semantics. Every `TypedReducer` registration and its handler have **two `///` comment lines**, the first describing the handled action/condition, the second listing the state fields updated. Reducers remain pure and should generally return one `copyWith()`. Keep rule 007: a middleware operation invokes another middleware operation by dispatching its action, not calling the other handler directly. Framework-level navigation middleware's `call()` is a Redux interface method, not a feature-operation handler and does not have the same `Future<void>` signature.

```dart
Future<void> _getUsers(Store store, GetUsersAction action) async {
  // Call the injected use case and dispatch terminal result/failure.
}

/// Handles a successful user request.
/// Updates UserState.users.
UserState _getUsersSuccessReducer(
  UserState state,
  GetUsersSuccessAction action,
) => state.copyWith(users: action.users);
```

**FLUTTER-016 — Central constants and enums (MUST).** Manually authored ordinary application constants are declared in one central `core/constants/constants.dart` file, and enums in `core/constants/enums.dart`, rather than having feature-local duplicate files. Name and scope exceptions for genuinely cohesive structured configuration (e.g. route configuration and theme tokens) must remain with their owning configuration: don't flatten routes or theme definitions into unrelated constants. Generated code is not moved. This file-location convention applies to the canonical Flutter stack; other language stacks require their own explicit decisions.

**FLUTTER-017 — Approved Flutter testing direction (MUST).** Consolidate FleetQR's source-mirrored, behavior-oriented, single-subject testing with **individually approved** useful details from another codebase (Decision 015C). Do not bulk adopt every external testing prescription. Until those testing subrules are reviewed, rely on the already-approved general rules in `testing/verification.md` and the established FleetQR testing baseline; present conflicts such as mandatory grouping, double primitive assertions, widget keys and mock style separately for approval.

**FLUTTER-018 — Screens and widgets, without mandatory sections (MUST).** A `Screen` is a coherent top-level presentation destination or screen-sized content owner; a `Widget` is a focused part of a screen, whether it is small, substantial, reusable, or independently Redux-connected. Do not prescribe a separate `Section` class/category or `sections/` directory. When a screen needs substantial composition, use descriptive widgets and meaningful nested widget folders. A screen can use widgets directly and can itself own its `StoreConnector` and ViewModel when appropriate; independently Redux-connected child widgets still own their own ViewModels as previously approved.

**FLUTTER-019 — Explicit Dart source suffixes (MUST).** Name authored Dart files by their architectural responsibility so they remain recognizable outside their containing folder: `user.entity.dart`, `user.model.dart`, `get_user.usecase.dart`, `user.state.dart`, `user.actions.dart`, `user.reducer.dart`, `user.middleware.dart`, `user.selectors.dart`, `profile.viewmodel.dart`, `settings.screen.dart`, `profile.widget.dart`, `user.repository.dart`, `user_remote.datasource.dart`. Preserve the central `constants.dart`/`enums.dart` and cohesive configuration conventions previously approved; generated `.g.dart`/framework files retain their generated names. Exact special-case suffixes for DTOs, abstract interfaces and tests are reviewed with their owning layer rather than guessed. No `.section.dart` requirement: Decision 016 explicitly rejected Sections as a separate presentation class type.

**FLUTTER-020 — Group tests by method/behavior (MUST).** Put every Dart unit/widget test inside one meaningful `group()` describing its subject method, action or observable behavior, including a test file with only one test. Prefer flat groups rather than adding nested levels for ordinary suites. Name tests for the actual condition and outcome, not vague formulations such as "works". Keep source-to-test mirroring and the existing behavior-first verification contract; avoid testing the same framework mechanics repeatedly.

```dart
group('GetUsersUseCase.execute', () {
  test('returns users when the repository succeeds', () {
    // Arrange, act and verify the outcome.
  });
});
```

**FLUTTER-021 — Runtime type assertions only when meaningful (MUST).** In tests of statically typed Dart values, assert the observed outcome once; do not require a separate `isA<bool>()` or `isA<int>()` assertion simply because the expected value is primitive. Assert runtime types when they are part of the observable contract, such as untrusted `dynamic` JSON data, polymorphic results, serialization contracts or typed exception variants.

```dart
expect(viewModel.isEnabled, true); // No redundant isA<bool>().
// But a dynamic JSON boundary can warrant:
// expect(json['enabled'], isA<bool>());
```

**FLUTTER-022 — Mocktail test doubles (MUST).** Use `mocktail` for collaborator mocks in Flutter unit and widget tests. Declare explicit `Mock` implementations for meaningful dependency seams; use `Fake` implementations where Mocktail requires typed fallback values via `registerFallbackValue`. Do not create manual stub implementations simply as an alternative mocking framework, and do not mock the subject under test. Avoid speculative mocks and unnecessary interaction assertions. Deterministic fixtures and real/simple value objects do not require mocking.

```dart
class MockUserRepository extends Mock implements IUserRepository {}
class FakeUserParams extends Fake implements UserParams {}
```

**FLUTTER-023 — Stable widget keys for interaction (MUST).** Give every authored interactive UI element a stable, meaningful `Key`: actions such as buttons, inputs, toggles, selectable list items, and interactive controls. Use predictable kebab-case `ValueKey` / `Key` identifiers (with stable item identity where repeated). Also key non-interactive containers when tests need to target their specific appearance or geometry. Do not assign arbitrary index-based keys for reordered lists or require keys on purely decorative UI. Keys support tests and identity, but do not replace Flutter semantics and accessible labels.

```dart
ElevatedButton(
  key: const Key('save-user'),
  onPressed: save,
  child: const Text('Save'),
)
```

**FLUTTER-024 — Dependency injection by responsibility (MUST).** Register dependencies with GetIt at application/feature composition boundaries. Business logic, middleware, repositories, use cases and state collaborators receive dependencies explicitly (constructor injection); they do not call the service locator inside their operations. A widget may resolve an approved, stateless UI/lifecycle support service (for example a logger or formatting adapter) with `sl<T>()` at its owning use site. Widgets and ViewModels MUST NOT resolve repositories, use cases, HTTP clients or other data-access dependencies directly. Do not use a widget's GetIt exemption to bypass Redux side-effect ownership.

```dart
class UserMiddleware {
  UserMiddleware(this.getUsersUseCase);
  final GetUsersUseCase getUsersUseCase;
}

// Allowed in a widget for a UI-owned helper only:
final ILoggerService logger = sl<ILoggerService>();
```

**FLUTTER-025 — Source-mirrored unit tests, separate integrations (MUST).** Dart unit tests mirror the path and responsibility of the production subject under `test/`, using `_test.dart` on the source's basename; existing explicit filename suffixes are retained. Runtime integration, multi-layer and true end-to-end flows live in their own clearly named `integration_test/` suite or integration-specific locations and are not disguised as unit tests for an individual class. These suites may test cross-boundary behavior but must still use isolated data and respect the general verification rules.

```text
lib/features/user/domain/get_user.usecase.dart
test/features/user/domain/get_user.usecase_test.dart

integration_test/user_login_flow_test.dart
```

**FLUTTER-026 — Only necessary datasources (MUST).** A feature's data repository accesses concrete external sources through its appropriate data-layer datasource contract(s). Create remote, local or other datasource implementations **only when the feature actually uses those sources**: a remote-only feature does not need an empty local datasource, and a local-only feature does not need a remote placeholder. The repository still owns source coordination, model-to-entity conversion and domain failure translation. Do not have middleware, ViewModels, widgets or domain use cases call a datasource directly.

```text
features/user/data/
  datasources/user_remote.datasource.dart
  repositories/user.repository.dart
# Add user_local.datasource.dart only when persistent local data is required.
```

**FLUTTER-027 — Expected failures are explicit (MUST).** Use cases return `Either<Failure, T>` (asynchronously `Future<Either<Failure, T>>` where needed) for recoverable, expected domain/operation failures. Middleware folds success/failure into the approved typed Redux success/fail actions. Do not convert programming defects (e.g. invalid state invariants or implementation bugs) into a normal `Left` merely to make them disappear; allow unexpected exceptions to surface to an appropriate exception/logging boundary. Transport exceptions can be translated at the repository boundary into meaningful expected domain failures when genuinely recoverable. Failure types belong to domain/shared failure vocabulary; transport exception types do not leak into presentation.

```dart
Future<Either<Failure, UserEntity>> execute(GetUserParams params);
// Expected: Left(UserNotFoundFailure()) or Right(user).
// A programming bug is not disguised as UserNotFoundFailure.
```

**FLUTTER-028 — Explicit local types and final by default (MUST).** Declare local variables with an explicit Dart type. Use `final` for locals that are not reassigned; omit `final` only when reassignment is genuinely needed. Avoid `var` and inferred `final name = ...` for authored local declarations. This reconciles another codebase's preference for explicit types with reference immutability; it **does not adopt** its ban on local `final`. Standard Dart formatting and existing lint constraints still apply. This is a local-variable policy; it does not demand redundant type annotations on unrelated contexts where Dart syntax already defines a type.

```dart
final UserEntity user = result;
final List<UserEntity> users = <UserEntity>[];
int retries = 0; // Reassigned in a retry loop.
```

**FLUTTER-029 — One use case per data-backed business operation (MUST).** Each data-backed business operation has its own operation-specific domain use-case class, exposing `execute()`, even for initially thin CRUD; it depends on repository *interfaces*, not data implementations. Middleware invokes the use case, not the repository or datasource. Group related behavior through domain collaborators where there is genuinely shared logic, rather than a single giant `UserUseCase` with unrelated methods. Pure UI-only selections, navigation, reducers, formatters and other non-data-backed local operations do not require artificial use cases. This deliberately specializes the cross-stack `ARCH-011` simplification default for the approved Flutter architecture.

```text
GetUserUseCase.execute(params) → IUserRepository.getUser(id)
UpdateUserUseCase.execute(params) → IUserRepository.updateUser(user)
```

**FLUTTER-030 — Dedicated Params for use cases (MUST).** Every use-case `execute()` operation receives a dedicated typed `<Operation>Params` object, even for an operation with one primitive argument. Params belong to the domain contract and must not expose Flutter or data/transport dependencies. A genuinely parameterless operation uses the shared established no-parameters contract rather than inventing arbitrary fake inputs. Reuse an existing semantically identical Params type only when it is truly the same operation contract, not simply because fields happen to match.

```dart
final GetUserParams params = GetUserParams(userId: 42);
final Either<Failure, UserEntity> result = await getUser.execute(params);
```

**FLUTTER-031 — One central Failure hierarchy (MUST).** Expected failure types are defined and maintained in the application's single central domain-safe failure hierarchy under `core/errors/` (or its canonical equivalent). Use a common `Failure` base with meaningfully typed variants, including business-specific variants when justified. Do not scatter independent `Failure` class definitions across feature directories or duplicate equivalent failures. A feature can refer to an existing central failure type without owning a parallel class. The central hierarchy remains independent of Flutter widgets, transport DTOs, platform networking and repository implementations. This is a deliberate decision to centralize *failure type definitions*; where errors are detected, caught and translated remains with the responsible layer (Decision 025).

```text
core/errors/
  failure.dart             # Failure base and canonical variants
# Example variants: NetworkFailure, ValidationFailure, UserNotFoundFailure
# features/user/domain/ imports the shared failure vocabulary
```

**FLUTTER-032 — Minimal async correctness safeguards (MUST).** Preserve existing typed request/success/fail actions and per-operation state. Prevent older request results from replacing a newer selected/page-specific result, reject duplicate pending writes when they would repeat a mutation, and clear private feature snapshots immediately when session authority is lost or switches. Guard acceptance and result dispatch at the smallest feature-owned middleware/reducer boundary with actual relevant identity/request information. Do not introduce generic request coordinators, generation counters, correlation-ID frameworks or global queues unless a concrete problem and added mechanism have separately been approved. A successful write remains completed even if a subsequent refresh fails.

```text
Request user 1 → Request user 2 → response user 2 → show user 2
→ late response user 1 → ignore for current selection
```

**FLUTTER-033 — Routes for destinations, local state for in-page views (MUST).** Register a canonical GoRouter destination for each independently navigable page/screen. Use `NavigateToAction → NavigationMiddleware → NavigatorService` for page transitions, and preserve direct entry, refresh and browser Back/Forward on supported web targets. Use widget-local state or the appropriate feature Redux fields for transient or in-page tabs, filters and panels that are *not* distinct navigation destinations. Do not switch entire independent pages using only widget `setState` or Redux-selected-page flags, and do not invent routes for ordinary form controls or modals purely for consistency. Keep page identity in the route and any genuinely shared selection in the owning feature state without duplicate sources of truth.

```text
/users/42        # User details destination → registered route
/users/42?tab=... # Optional in-page state when useful for deep links
Expanded details panel → local widget state, no mandatory route
```

**FLUTTER-034 — Composition-only root reducer (MUST).** The application `appReducer` composes feature reducer outputs into `AppState` and preserves original state identity on no-ops; it does not perform authorization decisions, clear individual feature data, call selectors or implement feature policy. Features respond to shared actions through their own reducers in the same dispatch. Application composition and registration are not a second source of business logic.

```dart
AppState appReducer(AppState state, dynamic action) {
  final UserState user = userReducer(state.user, action);
  final ChatState chat = chatReducer(state.chat, action);
  return state.copyWith(user: user, chat: chat);
}
```

**FLUTTER-035 — Per-operation status authority (MUST).** A feature's single Redux state owns each independently observable async operation's status and necessary result/error. Loading, successful completion and failure transitions are driven by that operation's request/success/fail actions and reducer. Do not combine independent operations into a single global `isBusy` that blocks unrelated work; do not duplicate authoritative request status in widget-local booleans. A new form must not inherit stale status from a previous unrelated submission; reset lifecycle status at its actual owning boundary when required. Transient input drafts and focus may remain widget-local.

```dart
UserState(
  loadStatus: OperationStatus.loading,
  saveStatus: OperationStatus.idle,
)
```

**FLUTTER-036 — Focused ViewModels (MUST).** A Redux-connected widget owns a dedicated typed ViewModel that exposes only the selected, presentation-ready values and typed dispatch callbacks needed by that widget. Use approved feature selectors to read/derive state; do not expose `Store<AppState>`, full `AppState` or raw feature state objects as a shortcut. Keep independently connected children responsible for their own ViewModels; pure children receive props and callbacks.

```dart
ProfileViewModel(
  name: UserSelectors.displayName(state),
  isLoading: UserSelectors.isLoading(state),
  onRefresh: () => store.dispatch(GetUserAction()),
)
```

**FLUTTER-037 — Feature-owned logout invalidation (MUST).** The session/logout action reaches all applicable feature reducers in the same Redux dispatch. Every feature that owns private, user-scoped state clears its own private snapshots and relevant operation state immediately; the root reducer remains composition-only. Do not defer private-data cleanup to successive middleware-dispatched `ClearFeatureAction` operations or reset unrelated public/application preferences merely because a session changes. Middleware rejects stale requests/results from the former session as required by the previously approved async-safety rule.

```dart
ChatState chatReducer(ChatState state, dynamic action) {
  if (action is LogoutAction) {
    return ChatState.initial();
  }
  return combinedChatReducer(state, action);
}
```

**FLUTTER-038 — FleetQR exact test naming (MUST).** Apply FleetQR's subject-specific naming scheme for authored Flutter unit and widget tests, not loose free-form labels. Behavioral method groups use `Method <method>() behaves correctly`; test cases include the named method, action and observable result. ViewModel groups use `Class <Name> behaves correctly` and action/reducer groups name their action. Widget groups use the category names `<Widget> composition`, `<Widget> interactions`, `<Widget> accessibility`. Preserve the exact use of `with the correct parameters` when testing relevant argument/payload equality, and keep group/test names independently informative rather than vague claims like "works as expected". Do not introduce nested groups, consistent with the previously approved test-grouping policy.

```dart
group('Method getUser() behaves correctly', () {
  test('Method getUser() returns UserEntity', () {
    // Verify meaningful behavior.
  });
});
```

**FLUTTER-039 — Only meaningful behavior warrants a direct test (MUST).** Do not create a test file merely because a production class exists. Test application-owned logic, transformations and contracts that can regress; plain entities, data-only Params, trivial getters and mechanical `Equatable.props` or `copyWith()` implementations do not require isolated test files. Validate model JSON serialization—including inherited model/entity fields—through meaningful `fromJson()`/`toJson()` boundary tests, and validate use-case outcomes through the operation's tests. This rule controls *test existence*, not the separately approved source-mirroring rule for tests that do exist.

**FLUTTER-040 — Local test setup where genuinely shared (MUST).** Arrange per-file minimal mocks and fixtures before `main()` as appropriate; place `setUp()` in `main()` only for state/resources needed by all groups, and within a particular `group()` for group-specific setup. Use `tearDown()`/`addTearDown()` for real resource cleanup. Prefer small file-local `pump<Widget>()` or build helpers to repeated expensive widget harness wiring; do not build a generic shared test infrastructure solely to avoid a few obvious setup lines.

```dart
setUp(() => store = createTestStore());
group('Method getUser() behaves correctly', () {
  setUp(() => repository = MockUserRepository());
  test('Method getUser() returns UserEntity', () {});
});
```

**FLUTTER-041 — Widget tests target observable contracts (MUST).** Test application-owned interactions, visible loading/success/error states, accessibility and materially important custom layout/composition contracts. Do not assert incidental Flutter framework wrappers, static default properties or every constructor parameter merely to boost test counts. Use already-approved stable keys and user-visible semantics for identification; verify mock callback/dispatch effects when relevant. Golden/image snapshots are optional only for stable visual contracts with a demonstrated regression risk, not the default for every widget.

```dart
await tester.tap(find.byKey(const Key('save-user')));
verify(() => onSave()).called(1);
```

**FLUTTER-042 — Entities first, DTOs only when semantically necessary (MUST).** Use the established `Entity` + extending serializable `Model` boundary for ordinary domain data. Introduce a separate DTO contract or DTO model only when a distinct transfer/operation payload has different semantics or shape from the entity and model; do not generate parallel DTO classes as boilerplate. Data-only request/response representations may stay in the data layer; domain-visible DTO contracts must be domain-safe and have explicit mapping at the appropriate boundary. This does not bypass the separately approved operation-specific domain `Params` types or generated serialization for JSON-backed data models.

```text
UserModel extends UserEntity              # Default domain-data mapping.
CreateUserRequestDtoModel                 # Only if the create payload has
                                          # a genuinely distinct contract.
```

**FLUTTER-043 — Enum absence only when meaningful (MUST).** Keep the approved Flutter enum definitions in the central `core/constants/enums.dart`, but do not insert `none`, `unknown`, or any other synthetic fallback as a mandatory first case. Include an absent/unknown case only when the domain or integration contract can genuinely represent it. Handle invalid external values explicitly rather than automatically mapping them to a misleading state.

```dart
enum UserStatus { active, inactive }
enum SyncStatus { unknown, synced, failed }
```

**FLUTTER-044 — Automated import sorting (MUST).** Use one standardized, configured Dart import-sorting tool per canonical Flutter profile, with `import_sorter` (or its centrally approved successor) as the sorting authority for authored source. Run the standard import-sorting command before committing touched Dart files, with CI or formatter checks where available. Do not separately require manually maintained category groupings or alphabetical rewriting that conflicts with the configured sorter. Keep `dart format` for formatting; it does not replace import sorting. Tool version and exact command should be pinned/documented in consumer project tooling when adopted.

```sh
dart run import_sorter:main --no-comments
dart format .
```

**FLUTTER-045 — Constructor fields first, then constructor, then behavior-grouped members (MUST).** Declare fields used or initialized by a constructor **before that constructor** so its dependencies and state are visible first. Keep other members and related methods grouped by cohesion, responsibility and behavior; do not impose an unrelated public-first/private-first ordering or scatter related methods just to match visibility. Avoid gratuitous member shuffling unrelated to a code change. Narrow framework/generated requirements may override this ordering only through an explicitly applicable contract.

```dart
class UserService {
  final IUserRepository repository;
  UserService(this.repository);

  Future<UserEntity> fetch(int id) => repository.fetch(id);
  void _validateId(int id) { /* validation */ }
}
```

**FLUTTER-046 — One authored production class per file, with narrow exceptions (MUST).** A Dart production source file has one primary class. Group the feature's typed Redux action classes in its established `<feature>.actions.dart` file; an interface and its directly related implementation may share their service or datasource file when genuinely cohesive and consistent with approved layer boundaries. Test-only Mocktail mocks/fakes live in their owning test source. Do not mix unrelated entities, models, use cases or repositories in a single large file to avoid normal source suffixes. Generated declarations retain their generated ownership.

```text
user.entity.dart           → UserEntity
user.model.dart            → UserModel
user.actions.dart          → GetUserAction, GetUserSuccessAction, GetUserFailAction
```

**FLUTTER-047 — Guard nullability; justify `!` and `late` (MUST).** Prefer constructor initialization, type promotion, explicit null checks and safe fallback handling over forced `!` unwrapping or `late` state. Use `!` only with a documented, provable local invariant (not convenience or wishful thinking); use `late` only when initialization cannot occur normally and the lifecycle guarantees initialization before reading. An otherwise avoidable uninitialized read is a correctness bug. Framework lifecycle cases such as `late final AnimationController` are permitted when properly initialized/disposed.

```dart
if (user == null) return;
print(user.name);

// May be justified with an explicit initState()/dispose() lifecycle:
late final AnimationController controller;
```

**FLUTTER-048 — Document every public declaration (MUST).** Authored public Dart classes, enums, extensions, typedefs, public constructors, public fields, getters, setters, and methods must have `///` documentation describing their purpose or API contract. Follow another codebase's public-declaration documentation policy but **do not weaken the owner's approved requirement** simply because a member looks obvious. Brief factual docs are sufficient for simple members; include invariants, units, errors, side effects and parameter semantics when relevant. Avoid misleading boilerplate, duplicated narratives or documentation of generated code. The previously approved mandatory two-line Redux reducer comments remain in force even for private reducer handlers and registrations.

```dart
/// A user profile that can be displayed in the application.
class UserEntity {
  /// The stable identifier of the user.
  final int id;

  /// Creates a user profile with the specified [id].
  const UserEntity(this.id);

  /// Returns whether this user has a valid identifier.
  bool get hasValidId => id > 0;
}
```

**FLUTTER-049 — Named parameters for larger calls and booleans (MUST).** Use named parameters whenever an authored Dart function or constructor has **more than two input parameters**, keeping meaningful required arguments explicit via `required`. All boolean arguments must be **named**, even when a method has only one or two inputs; avoid positional flags such as `updateUser(42, true)`. Existing framework callback signatures and language-required override interfaces retain their prescribed parameter shapes. Do not misuse optional positional arguments or create a wrapper object solely to circumvent this naming rule; use the approved Params class contract for domain use cases.

```dart
void updateUser(
  int id, {
  required String name,
  required bool notify,
}) {}

updateUser(42, name: 'Ana', notify: true);
```

**FLUTTER-050 — Typed exception handling with an explicit boundary fallback (MUST).** Catch known, recoverable runtime/transport exceptions by type at the layer authorized to translate them into a central `Failure` when appropriate. Do not blanket-convert unknown errors into `Left(UnknownFailure())`; an unexpected implementation bug remains exceptional. A broad `catch (error, stackTrace)` may be used at a genuine application boundary to log bounded, non-sensitive diagnostic context and `rethrow` while preserving the original stack. Handle asynchronous errors; do not silently swallow exceptions or use `throw error` when `rethrow` is possible. This refines, rather than replaces, decisions 025 and 029.

```dart
try {
  return await remote.fetchUser();
} on DioException catch (error) {
  return Left(NetworkFailure());
} catch (error, stackTrace) {
  logger.error(error, stackTrace);
  rethrow;
}
```

**FLUTTER-051 — Clear asynchronous control flow (MUST).** Prefer `async`/`await` for operations with sequential asynchronous steps, error handling or resource lifecycles. Do not mark a forwarding method `async` when it simply returns an existing `Future` and needs no `await`; prefer direct Future return in that case. Use `Future<void>` for asynchronous no-result work, and reserve `Completer` for genuine callback-to-Future bridging or another justified need. `.then()` and Future combinators remain valid when they express actual composition more clearly than imperative await; avoid needless nested chains.

```dart
Future<UserEntity> load() async {
  final UserEntity user = await fetch();
  return user;
}

Future<UserEntity> forward() => fetch();
```

**FLUTTER-052 — Const whenever eligible (MUST).** Mark authored constructors `const` whenever Dart permits an immutable construction contract, and use `const` for eligible widget/value instantiation sites (including const collections where appropriate). Do not manufacture artificial immutability or change lifecycle ownership just to force a constructor to be const; respect framework-managed mutable state. Prefer analyzer/lint enforcement for mechanical const opportunities when available.

```dart
class UserBadge extends StatelessWidget {
  /// Creates the user badge.
  const UserBadge({super.key});

  // Other documented public members as applicable.
}

// Where a widget instance is stable:
const UserBadge();
```

**FLUTTER-053 — Empty versus absent collections (MUST).** A successfully evaluated collection result with zero elements returns an appropriately typed empty collection, not `null`. A nullable collection is permitted only when `null` communicates a materially different state such as not loaded, unavailable or not provided, and the contract documents that distinction. Do not make `null` and `[]` interchangeable. Maintain the separately approved Redux operation status as the authority for loading/error lifecycle when that operation is Redux-backed.

```dart
List<UserEntity> users = <UserEntity>[]; // Loaded with no users.
List<UserEntity>? cachedUsers;          // Null means cache not loaded.
```

**FLUTTER-054 — Equatable for domain and presentation value types (MUST).** Domain entities, domain value objects, Redux states and presentation ViewModels use `Equatable` for meaningful value-based equality. Include every equality-relevant value in `props`; exclude ViewModel callback/function fields from `props` because callback identity is not display-value equality. This extends the already approved immutable Redux-state `Equatable` contract without introducing a different value-equality code generator. Respect nullable fields with `List<Object?>` where necessary; never use equality to hide mutable state.

```dart
/// A user identified by a stable identifier.
class UserEntity extends Equatable {
  /// The identifier for this user.
  final int id;

  /// Creates a user with [id].
  const UserEntity(this.id);

  /// The values used for equality.
  @override
  List<Object> get props => <Object>[id];
}
```

**FLUTTER-055 — Central injected ILoggerService for production diagnostics (MUST).** Application and Flutter-feature logging uses one canonical `ILoggerService` interface and its configured concrete logger. Inject it into middleware, repositories, use cases and other business collaborators as appropriate; widgets may access the explicitly approved UI-only logger via limited GetIt lookup. Do not retain `print()`, `debugPrint()` or competing loggers in application-owned production diagnostics. Use appropriate log levels, and keep messages/exception context bounded and free of private tokens, user identifiers and sensitive payloads. Runtime-specific framework logging performed by third-party packages is not rewritten solely for this policy.

```dart
logger.info('User list loaded');
logger.error('User request failed', error);
```

**FLUTTER-056 — Document each enum value (MUST).** Every authored enum case has its own meaningful one-line `///` comment explaining what that value represents, even for simple values; the enum itself is separately documented under the approved public-declaration documentation rule. The documentation policy does not require adding meaningless `none` cases: follow the earlier rule to represent absence only when real.

```dart
/// Current synchronization lifecycle.
enum SyncStatus {
  /// No synchronization has started.
  idle,

  /// Synchronization finished successfully.
  synced,
}
```

**FLUTTER-057 — Central JSON fixtures by feature (MUST).** Authored reusable JSON test fixtures live under `test/files/<feature>/`, rather than in test-adjacent fixture directories. Tests that require a fixture load it through a single reusable test-only reader, with deterministic inputs and no dependency on live services. Meaningfully distinct JSON data may be inlined in a test when a file adds no value; this exception does not authorize parallel fixture-file directory conventions. Do not create large fixture libraries speculatively: add a file when the test genuinely needs representative payload data.

```text
test/files/user/user_success.json
test/files/chat/chat_history.json
test/files/files_reader.dart
```

**FLUTTER-058 — FleetQR action forwarding (MUST).** A Redux middleware dispatch path forwards each **accepted** action with `next(action)` **exactly once and before side effects**. An action rejected by a valid operation guard (for example an already-pending duplicate write) must neither forward nor perform side effects. Actions not handled by that middleware pass through via `next(action)`. The Redux interface `call()` remains responsible for forwarding and for dispatching the approved typed private operation handlers; do not make handlers call `next` again or forward after launching asynchronous work. This ensures reducers see the accepted request/loading transition before its async operation starts. Keep guards minimal and consistent with Decisions 030 and 033.

```dart
@override
dynamic call(Store<AppState> store, dynamic action, NextDispatcher next) {
  if (action is SaveUserAction) {
    if (store.state.user.saveStatus == OperationStatus.loading) {
      return; // Rejected: no forward, no write.
    }
    final dynamic result = next(action); // Exactly once, before effects.
    _saveUser(store, action); // Operation handler, async.
    return result;
  }
  return next(action); // Unhandled action still forwarded once.
}
```

**FLUTTER-059 — Test meaningful dependency graphs (MUST).** Test GetIt registrations/composition at meaningful feature/application boundaries where incorrect resolution, scope, disposal or collaborator wiring could break real behavior. Verify that representative entry points can be resolved and, when needed, have correct lifetime/scope—not mechanically every individual `sl.register*` call just to achieve a registration count. Favor isolated test scopes and relevant Mocktail collaborators. Do not rely solely on manual application startup to discover broken critical dependency graphs, and do not test framework GetIt internals.

```dart
final UserMiddleware middleware = sl<UserMiddleware>();
expect(middleware, isA<UserMiddleware>());
// Also verify actual wiring/lifetime when it matters.
```

**FLUTTER-060 — `getX()` names are allowed (MUST NOT ban).** Dart application code may use `getUser()`, `getSelectedUser()` or other `getX()` method names when clear for the codebase; unlike another codebase's local style, do **not** ban `get`-prefixed methods or enforce mandatory `fetch`/`load` renaming. Normal API clarity, responsibility and naming consistency still apply. Getters remain appropriate for property-like synchronous access, and async methods must expose their `Future` types. Method names are not required to encode whether I/O happens.

```dart
Future<UserEntity> getUser(int id);
UserEntity? getSelectedUser();
```

**FLUTTER-061 — Theme-first styling with justified local styles (MUST).** Use Flutter `ThemeData` and `TextTheme` as the primary design-system source for typography, color and component treatment; use `ThemeExtension` or centrally owned tokens where needed for app-specific semantics. Local `TextStyle` or color overrides are allowed for genuine exceptional presentation requirements, rather than banned in favor of a separate `TextStyles.*` library. Reuse existing theme values and `copyWith()` for small adjustments, and avoid repeated arbitrary hardcoded styles across screens. This applies to every opted-in Flutter app, not only Material-oriented management UIs.

```dart
Text(
  'Profile',
  style: Theme.of(context).textTheme.titleLarge,
);
```

**FLUTTER-062 — Mandatory Store-only ViewModel factory (MUST).** Every independently Redux-connected widget's typed immutable ViewModel exposes `factory <Widget>ViewModel.fromStore(Store<AppState> store)` as its canonical Redux converter. The factory reads state through approved feature selectors and creates only its widget's needed typed dispatch callbacks. It accepts the Store as its **only argument**; do not introduce additional route IDs, local widget inputs or direct use cases/repositories into this signature. Route identity and in-page inputs are owned at their appropriate navigation/feature or widget boundary, without inventing parallel state or leaking full Redux state. Plain presentational widgets that do not connect to Redux do not require a ViewModel or factory. Preserve the previously approved constructor-fields-before-constructors order and `Equatable` equality excluding callbacks.

```dart
/// Immutable presentation values for the profile widget.
class ProfileViewModel extends Equatable {
  /// Displayed profile name.
  final String name;
  /// Reloads the profile.
  final void Function() onRefresh;

  /// Creates profile presentation values and callbacks.
  const ProfileViewModel({required this.name, required this.onRefresh});

  /// Builds the presentation contract from the application store.
  factory ProfileViewModel.fromStore(Store<AppState> store) =>
      ProfileViewModel(
        name: UserSelectors.name(store.state),
        onRefresh: () => store.dispatch(GetUserAction()),
      );

  /// Equality-relevant presentation values, excluding callbacks.
  @override
  List<Object> get props => <Object>[name];
}
```

**FLUTTER-063 — Domain repository I-prefix and separate Data implementation (MUST).** Declare each domain repository interface as `I<Resource>Repository` under `domain/repositories/i_<resource>.repository.dart`; implement it in Data as `<Resource>Repository` under `data/repositories/<resource>.repository.dart`. Do not use an `Impl` suffix, place the domain interface in Data, or co-locate a domain repository interface with its Data implementation: cross-layer separation takes precedence over the earlier narrow allowance to co-locate an interface with a same-layer service/datasource. Domain use cases depend on the `I` interface, with GetIt composition wiring concrete implementations.

```text
features/user/domain/repositories/i_user.repository.dart
    → abstract class IUserRepository
features/user/data/repositories/user.repository.dart
    → class UserRepository implements IUserRepository
```

**FLUTTER-064 — Extract widgets by cohesive responsibility (MUST).** Keep the approved `Screen` and `Widget` categories, **without** an obligatory Section category. Extract a named Widget when it owns substantial presentation composition, its own state/interaction (such as a form's draft/validation), an independent Redux connection or a genuinely reusable contract. Do not generate trivial wrappers for each label, padding element or visual row. Keep related controllers, validation, focus and widget-local draft state together unless a child has an independent interaction responsibility. Parent widgets pass only needed typed values/callbacks—not another widget's full ViewModel.

```text
ProfileScreen
  ├─ ProfileFormWidget (draft/validation ownership)
  ├─ AvatarWidget (reusable)
  └─ title Text (inline; no pointless wrapper)
```

**FLUTTER-065 — Full navigation contract verification (MUST).** For every registered independently navigable page destination, verify its canonical named route/path, actual navigation from applicable UI entry points and correct selected destination. Cover direct URL/deep-link entry, valid/invalid path and query handling, missing destinations and access/role/session guards as relevant. On Flutter web, cover refresh and browser Back/Forward at the appropriate integration/runtime level; do not pretend a unit/widget test proves browser runtime behavior. Test single-store/shell continuity where route changes must preserve it. Security and authorization remain enforced by the backend, not merely hidden via route guards. Prefer representative shared test helpers over repetitive tests of framework internals, but do not omit individual destination contract coverage.

```text
/settings/account → registered destination, valid deep link
/unknown         → not-found fallback
Restricted page  → rejected/redirected for invalid session
Web history      → Back/Forward and refresh integration checks
```

**FLUTTER-066 — Route inputs synchronize through the owning Redux action (MUST).** A canonical GoRouter destination's parameters that affect Redux-owned data, selection or presentation are validated and synchronized through the owning feature's typed Redux action before its connected ViewModel reads them through selectors. Do not pass an additional route ID or query parameter to the approved `ViewModel.fromStore(Store<AppState>)` factory, and do not create an alternate globally mutable route context service. Inputs used only by pure presentational widgets may remain widget arguments or local UI state. Route changes must update selection and protect against late results for the previous resource, consistent with Decisions 030 and 031; navigation and state synchronization must not create redundant fetches on rebuild.

```text
/users/42 → parse and validate id=42 → dispatch(SelectUserAction(42))
→ UserSelectors.selectedUserId(state) → ProfileViewModel.fromStore(store)
```

**FLUTTER-067 — Static UI copy stays outside ViewModels (MUST).** Redux-connected ViewModels expose only application-state projections and action callbacks needed by their owning widget. Fixed titles, headings, action labels, icons' accessible labels and other authored static UI copy are obtained from the approved Flutter localization catalog in the widget, not stored as arbitrary ViewModel fields. State-derived display values and formatted domain values may still be exposed through selectors/ViewModels; presentation formatting that depends on local `BuildContext` or locale remains at the correct presentation boundary. Do not hardcode a static English label merely because it is not in the ViewModel.

```dart
Text(AppLocalizations.of(context)!.profileTitle);
// ProfileViewModel exposes state-derived name and onSave, not profileTitle.
```

**FLUTTER-068 — Root infrastructure and feature-owned DI containers (MUST).** Register cross-cutting infrastructure (e.g. `ILoggerService`, HTTP client and root routing dependencies) at the root application composition boundary. Each implemented business feature owns a feature-level injection-container module registering its datasource(s), data repository, domain use cases and feature middleware as needed. The root composition invokes those feature registrations in a controlled order. Avoid empty containers for UI-only future placeholders, avoid moving feature-specific registrations into root, and maintain approved constructor injection and meaningful graph tests. All features use the same application GetIt instance rather than independent competing registries.

```dart
/// Registers application infrastructure and its implemented features.
void configureDependencies() {
  registerCoreInfrastructure();
  registerUserFeature();
  registerChatFeature();
}
```

**FLUTTER-069 — ARB localization for all visible application text (MUST).** Every opted-in Flutter app uses centralized authored ARB catalogs and generated Flutter localization APIs for **all user-visible application text**, including headers, labels, buttons, visible error strings, empty/loading states, and accessibility announcements. Do not exempt internal tools, prototypes or single-language production experiences from this catalog requirement; a single-language app can still have one ARB locale. Keep static copy in widget/localization rather than Redux ViewModels, and supply interpolated values with typed placeholders. Do not put user-visible strings in Redux actions or domain classes merely to localize them; map typed failures/state to localized presentation text at the UI boundary. Test localized meaningful UI contracts without mechanically asserting every string in every locale.

```json
{"saveUser": "Save user", "@saveUser": {"description": "Label for saving a user"}}
```
```dart
Text(AppLocalizations.of(context)!.saveUser)
```

**FLUTTER-070 — Mandatory ARB locale parity (MUST).** Every supported application locale must have the same complete set of authored ARB translation keys and compatible ICU placeholder names, types and interpolation contracts. The canonical template locale defines the contract; adding, modifying or removing a key must update every supported locale in the same complete change. Verify parity through a deterministic CI/test check, failing verification for missing/mismatched keys and placeholders. A single-locale application still uses ARB per Decision 067, with parity checks applying when more locales are enabled. Platform-native localization resources (such as permissions/notifications) must remain consistent with each platform's actual localization mechanisms and supported locale set.

```text
lib/l10n/app_en.arb  → saveUser, confirmDelete
lib/l10n/app_pt.arb  → saveUser, confirmDelete
CI parity check     → fail if a key or placeholder is missing/mismatched
```

**FLUTTER-071 — Semantic camelCase ARB keys (MUST).** Name authored Flutter ARB message keys with descriptive semantic `lowerCamelCase` identifiers that communicate user-facing meaning and context, for example `forgotPasswordTitle`, `invalidEmailError`, `confirmDeleteDialogTitle`. Do not impose another codebase's local category prefixes, PascalCase segments or arbitrary numbered suffixes (`msg_...`, `err_..._1`). Avoid duplicate keys for identical shared text merely to encode feature ownership; qualify ambiguous keys contextually. Keep `@<key>` ARB metadata, descriptions and placeholder specifications consistent across locales and compatible with Flutter's generator. This specializes the already-approved centralized ARB contract.

```json
{
  "invalidEmailError": "Enter a valid email address.",
  "@invalidEmailError": {"description": "Email validation error"}
}
```

**FLUTTER-072 — Equality-safe StoreConnector distinct optimization (MUST).** Use `StoreConnector(distinct: true)` when the immutable widget-specific ViewModel's `Equatable.props` covers every state-derived value that changes rendering **or callback behavior**. Callback function identity remains excluded from equality (Decision 052), but state values/IDs captured by callbacks must participate in props so distinct does not preserve semantically stale callbacks. When callback meaning can change without reflected equality, do **not** enable distinct until the contract is corrected; ordinary rebuilds are safer than stale dispatch behavior. Do not blanket-enable distinct on every connected widget, and do not require profiling as a prerequisite where the equality contract is already complete.

```dart
StoreConnector<AppState, ProfileViewModel>(
  distinct: true, // Only if props cover render and callback semantics.
  converter: ProfileViewModel.fromStore,
  builder: (context, viewModel) => ProfileWidget(viewModel: viewModel),
)
```

**FLUTTER-073 — Centralized AppRouteAccess policy (MUST).** Maintain a centrally auditable route-access policy that explicitly covers each independently navigable registered destination (for example `AppRouteAccess` alongside `AppRoutes`). GoRouter redirect/guard composition checks verified Redux session/role/authority against that policy; do not scatter duplicate, inconsistent access decisions across individual route builders or widgets. Distinguish anonymous, unverified, authenticated and role-restricted routes where the product genuinely requires those states, with deterministic denial/redirect and deep-link restoration behavior. Feature-owned authentication/authorization state remains authoritative for UI decisions; server-side resource authorization is **still mandatory** and cannot be replaced by router guards. Keep all previously approved full-route contract tests.

```text
AppRoutes.profile → AppRouteAccess.authenticated
AppRoutes.admin   → AppRouteAccess.admin
GoRouter guard    → checks verified session and required access policy
Backend endpoint  → independently enforces actual resource permissions
```

**FLUTTER-074 — Datasources throw typed external exceptions (MUST).** A datasource returns the source's data-layer model on success and throws an appropriate typed external/transport/storage exception for an expected source failure. It does **not** return `Either<Failure, Model>`, reference application-domain `Failure` types or translate external errors to final domain semantics itself. Its owning repository catches recognized exceptions, maps them into the centralized Failure hierarchy and returns `Either<Failure, Entity>`; a domain use case carries that contract to middleware. Unexpected implementation errors must continue to surface as exceptions rather than being converted to normal business outcomes. Applies consistently to remote and local datasources.

```text
UserRemoteDatasource.getUser() → UserModel or throws NotFoundException
UserRepository.getUser() → Right(UserEntity) or Left(Failure)
GetUserUseCase.execute(params) → Either<Failure, UserEntity>
```

**FLUTTER-075 — Shared injected IExceptionMapper (MUST).** Maintain exactly one shared `IExceptionMapper` domain-safe exception-to-Failure mapping contract with a concrete implementation composed through GetIt. Repositories use this central mapper, injected through their constructors, for recognized expected datasource exceptions rather than independently recreating common mapping tables. The mapping remains capable of expressing meaningful typed domain failures; pass operation context where necessary without making the mapper depend on widget or network layers. Typed catches remain preferred, and an unexpected defect is logged/rethrown only at a legitimate boundary, not blindly mapped to a recoverable `Failure`. Do **not** acquire the mapper via `sl<IExceptionMapper>()` within a repository method, preserving Decision 022.

```dart
/// Repository for user data.
class UserRepository implements IUserRepository {
  final IUserRemoteDatasource datasource;
  final IExceptionMapper exceptionMapper;

  /// Creates the user repository with its required collaborators.
  UserRepository(this.datasource, this.exceptionMapper);

  /// Returns a user or an expected failure.
  Future<Either<Failure, UserEntity>> getUser(int id) async {
    try {
      final UserModel model = await datasource.getUser(id);
      return Right(model);
    } on NotFoundException catch (error) {
      return Left(exceptionMapper.mapExceptionToFailure(error));
    }
  }
}
```

**FLUTTER-076 — ARB parity plus meaningful UI translation tests (MUST).** Keep the mandatory all-locale ARB key/ICU-placeholder parity gate and generated localization checks. Widget tests verify observable localized rendering, substitutions, error text and accessibility strings **when the owning widget has meaningful localization behavior**; do not mechanically test every translated key in every locale for every widget solely because ARB exists. Test distinct locale-specific behavior or layout differences when they are materially relevant. Align localized widget group names with the approved FleetQR test naming scheme, using a flat `<Widget> translations` group when needed.

```text
CI → ARB key and ICU placeholder parity for every supported locale.
ProfileWidget translations → verifies meaningful interpolated profile message.
ErrorWidget translations → verifies localized error presentation.
```

**FLUTTER-077 — Complete Redux behavior tests per handled action (MUST).** Test middleware through the public action-handling/dispatch contract, grouped by each handled action using the approved FleetQR names. Verify `next(action)` forwarding exactly once **before side effects** on accepted requests, no forwarding or effect for validly rejected requests, exact materially relevant use-case arguments, and the correct typed terminal Success/Fail action and payloads. Test reducer action groups against complete meaningful transitions—data, per-operation status, error and retained fields **together in each scenario**—including session invalidation, stale request protection and no-op identity when contractually relevant. Do not directly test private middleware handlers or duplicate framework combineReducers logic. Tests cover relevant guard and failure branches, not gratuitous permutations.

```text
SaveUserAction middleware group:
  accepted → next(action) then use case, terminal Success/Fail
  duplicate pending write → no next, no use case
SaveUserSuccessAction reducer group:
  saved data + saveStatus + error + retained unrelated fields
```

**FLUTTER-078 — Small typed NavigatorService API (MUST).** Navigation actions are dispatched from widget-specific ViewModel callbacks and handled as side effects by `NavigationMiddleware`, which delegates to an injected `NavigatorService`. The service exposes the small typed operations `go`, `push`, `replace` and `pop`, translating to the corresponding GoRouter operations; it does not duplicate router registration, redirect policies or GoRouter internals. Keep canonical destinations, path/query parameter encoding and access policies in the approved routing configuration. The service must not import Redux actions or own feature/domain data; callers request typed destinations with required parameters. Testing mocks this narrow service at the middleware boundary.

```dart
/// Navigates between registered app destinations.
abstract class INavigatorService {
  /// Navigates to [route] with optional path parameters.
  void go(String route, {Map<String, String> pathParameters = const {}});

  /// Pushes [route] with optional path parameters.
  void push(String route, {Map<String, String> pathParameters = const {}});

  /// Replaces the current route with [route].
  void replace(String route, {Map<String, String> pathParameters = const {}});

  /// Returns to the previous route.
  void pop();
}
```

**FLUTTER-079 — Complete localized ICU messages (MUST).** Author complete user-visible utterances—including sentence structure, punctuation, plural/select branches and dynamic placeholders—in semantic-camelCase ARB messages. Widgets pass properly typed values to generated localization methods; they do not concatenate independently translated words, add question marks or build grammatical sentences using string interpolation. Keep ICU placeholder metadata and message grammar valid for every supported locale under the mandatory ARB parity check. Use separate complete keys when a sentence's linguistic context differs; ordinary nonlinguistic visual layout remains widget-owned.

```json
{
  "deleteUserConfirmation": "Delete {name}?",
  "@deleteUserConfirmation": {
    "description": "Confirms deletion of the named user.",
    "placeholders": {"name": {"type": "String"}}
  }
}
```
```dart
Text(AppLocalizations.of(context)!.deleteUserConfirmation(user.name))
```

**FLUTTER-080 — Central routing ownership with per-feature route files (MUST).** Keep one application-owned `app/routing/` module with canonical `AppRoutes` route identities/paths, centralized `AppRouteAccess` policy and one root GoRouter registration/composition graph. **Route definitions may be split into one file per feature inside the central routing folder**, such as `user_routes.dart` and `chat_routes.dart`; the root `app_router.dart` composes those lists. This is organizational separation, not independent per-feature routing systems: do not scatter GoRoute registrations, duplicate path constants or route access policies under feature code. Screens and feature-owned route-input actions remain in their corresponding business features; routing files reference their screens and compose guards, shells and parameter parsing/encoding. Avoid placeholder route files when a feature has no navigable destinations.

```text
app/routing/
  app_routes.dart        # Canonical paths and route names
  app_route_access.dart  # Central policy for all destinations
  app_router.dart        # Composes one GoRouter graph
  user_routes.dart       # User page route definitions
  chat_routes.dart       # Chat page route definitions
```

**FLUTTER-081 — Platform-native strings with synchronized locale coverage (MUST).** Flutter-rendered text continues to use generated ARB localization, while Android/iOS OS-facing permission, notification, entitlement and similar native-resource strings use the platform's supported localization files (`strings.xml`, `InfoPlist.strings`, `Localizable.strings` as applicable). For the locale set supported by each shipped platform, maintain corresponding native localizations whenever that platform presents those strings, and verify updates to existing/native keys across supported locales alongside ARB changes where applicable. Do not attempt to replace OS-required native resources with ARB-only strings. Keep technical identifiers out of translated display text.

```text
Flutter → lib/l10n/app_en.arb, app_pt.arb, ...
Android → res/values*/strings.xml
iOS → *.lproj/InfoPlist.strings or Localizable.strings
```

## Review still required before broad adoption

FleetQR, TEKT, Flutter Starter and another codebase contain additional presentation, source-layout, test and UI details to reconcile. Screens/widgets (without mandatory sections), common source suffixes, test grouping and meaningful type assertions are now settled; other rules must be reviewed before adoption.

The data-model inheritance contract, generated JSON serialization, Redux `copyWith` Optional semantics and feature-scoped static selector classes are now approved. Detailed serializer annotations, state/selector naming refinements, remaining testing subrules (such as framework setup and test-scope edge cases) remain under review; the middleware routing and handler structure are approved.

Source of candidate architecture: FleetQR conventions and another codebase technical rules, inspected 2026-12-23. Do not depend on these private or external repositories at consumer runtime; final shared rules must be self-contained in this repository.
