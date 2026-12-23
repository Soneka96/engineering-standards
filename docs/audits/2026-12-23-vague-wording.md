# Vague wording to decide

Sentences in shared rules where a vague word decides what is required. A reviewer cannot check them as written.

- 195 sentences in 125 rules.
- For each one: name the condition, keep the judgement on purpose, or delete the sentence.

| Word | Uses |
| --- | --- |
| meaningful | 31 |
| avoid | 28 |
| relevant | 25 |
| appropriate | 23 |
| prefer | 18 |
| genuinely | 15 |
| ordinary | 11 |
| cohesive | 10 |
| materially | 7 |
| genuine | 5 |
| justified | 5 |
| appropriately | 4 |
| trivial | 4 |
| where needed | 3 |
| useful | 3 |
| as needed | 3 |
| proven | 2 |
| suitable | 2 |
| gratuitous | 2 |
| when needed | 2 |
| favor | 2 |
| meaningfully | 2 |
| where necessary | 2 |
| preferred | 2 |
| material | 1 |
| gratuitously | 1 |
| generally | 1 |
| valuable | 1 |

## principles/engineering.md

| Rule | Word | Sentence |
| --- | --- | --- |
| ENG-001 | meaningful | Simplicity never excuses missing security, reliability or meaningful tests. |
| ENG-002 | genuinely | Reuse typed parameters to vary role, scope or presentation rather than cloning business logic; separate operations when security, lifecycle or behavior genuinely differs. |
| ENG-003 | cohesive | Use cohesive types with explicit dependencies, invariant-preserving operations and minimal mutable exposure. |
| ENG-003 | meaningful | Interfaces exist for meaningful contracts, not only to mock a class. |
| ENG-004 | materially | A materially different pattern requires an explicit design decision before implementation. |
| ENG-010 | relevant | Keep common method, naming, formatting, documentation and general class conventions in the most relevant existing general or language-wide guide. |

## architecture/contracts.md

| Rule | Word | Sentence |
| --- | --- | --- |
| ARCH-030 | meaningful | Define meaningful public inputs/outputs, validation and nullability. |
| ARCH-032 | proven | Do not promise exactly-once behavior without a proven mechanism. |

## architecture/dependencies.md

| Rule | Word | Sentence |
| --- | --- | --- |
| ARCH-010 | meaningful | Keep external mechanisms behind a meaningful boundary when their behavior requires separation. |

## architecture/feature-ownership.md

| Rule | Word | Sentence |
| --- | --- | --- |
| ARCH-001 | cohesive | Group implementation by cohesive business or system capability, then by responsibility. |
| ARCH-002 | avoid | Avoid speculative abstractions, circular feature imports and duplicated feature ownership. |

## architecture/state.md

| Rule | Word | Sentence |
| --- | --- | --- |
| ARCH-020 | where needed | Derive projections rather than maintaining unsynchronized duplicates; cache with explicit invalidation and expiry semantics where needed. |
| ARCH-021 | appropriate | Describe state ownership by instance, user, tenant, world, session or process as appropriate. |

## testing/verification.md

| Rule | Word | Sentence |
| --- | --- | --- |
| TEST-001 | meaningful | Assert observable requirements and meaningful failure cases; do not use implementation snapshots as a substitute. |
| TEST-003 | appropriate | Fix seeds, clocks, input order and environment as appropriate. |
| TEST-006 | meaningful | Performance measurements cover meaningful endpoint or user-visible latency and resource usage, not only isolated helper timings. |
| TEST-006 | avoid | Compare equivalent workloads and avoid unsupported projections. |

## workflows/commit-hooks.md

| Rule | Word | Sentence |
| --- | --- | --- |
| HOOK-001 | relevant | Consumers opt in explicitly; hooks automatically format relevant source and run static analysis before commit. |

## workflows/git.md

| Rule | Word | Sentence |
| --- | --- | --- |
| GIT-004 | cohesive, relevant | Each PR should deliver a cohesive, independently reviewable and working vertical slice: behavior, dependencies/wiring, tests and relevant documentation. |
| GIT-004 | appropriate, meaningful | Several PRs for one task are appropriate when they divide substantial implementation or follow-up work into meaningful outcomes. |
| GIT-005 | relevant | Record the internal task ID and link its PRs, follow-up fixes and relevant issues in the task's documentation. |
| GIT-005 | avoid | Avoid silently reusing IDs or renumbering historical tasks. |
| GIT-006 | useful | Use the fewest coherent commits that preserve useful review/history checkpoints. |

## workflows/implementation.md

| Rule | Word | Sentence |
| --- | --- | --- |
| IMP-001 | relevant | Read current branch and uncommitted changes, agent instructions, relevant shared/local architecture, source and tests. |
| IMP-002 | cohesive | Establish the task's cohesive functional outcome. |
| IMP-002 | useful | Divide it into only as many independently useful vertical PR slices as its complexity warrants. |
| IMP-002 | material | Seek owner approval for material changes to approved architecture or product contracts. |
| IMP-005 | relevant | Run relevant checks and integration/runtime tests when behavior depends on real frameworks or servers. |

## profiles/cpp-native.md

| Rule | Word | Sentence |
| --- | --- | --- |
| CPP-001 | meaningful | Do not scatter one product capability across technical folders without a meaningful reason. |
| CPP-002 | proven | Use `std::shared_ptr` only when actual shared ownership is proven. |
| CPP-002 | genuine | Introduce interfaces at genuine seams (transport, game adapter, time, persistence, runtime boundary, testing), not one per class. |
| CPP-004 | genuinely, prefer | Prefer an established, secure dependency over maintaining genuinely complex commodity infrastructure without justification. |
| CPP-006 | prefer | Prefer owned plain-value IPC envelopes, explicit bounded encoding/decoding, a matching contract fingerprint, little-endian/UTF-8 contracts and cross-language golden fixtures. |
| CPP-008 | ordinary | Use `std::expected<T, Error>` for ordinary recoverable operations when the toolchain provides it; an equivalent typed error contract is acceptable for other toolchains. |
| CPP-009 | relevant | Add real-host/game smoke tests when relevant and disclose unavailable runtime coverage. |
| CPP-009 | prefer | Prefer deterministic targeted concurrency stress/sanitizer runs where supported. |
| CPP-010 | suitable | Use CMake, clang-format and suitable clang-tidy/static-analysis checks in shared version-pinned pre-commit hooks that format and verify automatically, plus independent platform CI. |

## profiles/dart.md

| Rule | Word | Sentence |
| --- | --- | --- |
| DART-001 | genuinely | Use `final` for locals that are not reassigned; omit it only when reassignment is genuinely needed. |
| DART-001 | avoid | Avoid `var` and inferred `final name = ...` for authored local declarations. |
| DART-002 | avoid, gratuitous | Avoid gratuitous member shuffling unrelated to a code change. |
| DART-003 | cohesive, genuinely | An interface and its directly related implementation may share a file when genuinely cohesive and consistent with layer boundaries. |
| DART-003 | avoid | Do not mix unrelated entities, models, use cases or repositories in one large file to avoid normal source suffixes. |
| DART-004 | prefer | Prefer constructor initialization, type promotion, explicit null checks and safe fallbacks over forced `!` unwrapping or `late` state. |
| DART-005 | relevant | Brief factual docs suffice for simple members; include invariants, units, errors, side effects and parameter semantics when relevant. |
| DART-005 | avoid | Avoid misleading boilerplate, duplicated narratives and documentation of generated code. |
| DART-006 | meaningful | An authored function or constructor with more than two input parameters uses named parameters; mark meaningful required arguments with `required`. |
| DART-006 | avoid | Every boolean argument is named, even with only one or two inputs; avoid positional flags such as `updateUser(42, true)`. |
| DART-007 | prefer | Prefer `async`/`await` for sequential asynchronous steps, error handling or resource lifecycles. |
| DART-007 | genuine, justified | Reserve `Completer` for genuine callback-to-Future bridging or another justified need. |
| DART-007 | avoid | `.then()` and Future combinators are valid when they express composition more clearly than imperative await; avoid needless nested chains. |
| DART-008 | appropriate | Use `const` at eligible instantiation sites, including const collections where appropriate. |
| DART-008 | prefer | Prefer analyzer/lint enforcement for mechanical const opportunities when available. |
| DART-009 | meaningful | Every authored enum case has its own meaningful one-line `///` comment explaining what the value represents, even for simple values. |

## profiles/dotnet-aspnetcore.md

| Rule | Word | Sentence |
| --- | --- | --- |
| DOTNET-001 | appropriately | Root/shared cross-cutting infrastructure belongs in appropriately owned shared areas. |
| DOTNET-002 | avoid | Avoid duplicate business logic in controllers and API services. |
| DOTNET-003 | prefer | Prefer `AsNoTracking()` for read-only queries. |
| DOTNET-003 | avoid, justified | Avoid raw SQL unless justified by a real platform limitation or measured need; keep exceptions parameterized and behind infrastructure. |
| DOTNET-004 | useful | Validate useful DI graphs in tests. |
| DOTNET-005 | prefer | Prefer class-level `[Authorize]` when all endpoints are protected. |
| DOTNET-005 | genuinely | Make genuinely public endpoints explicit. |
| DOTNET-006 | cohesive | Each implemented API business feature has one cohesive `I<Feature>Service` / `<Feature>Service` API-layer boundary called by its controller. |
| DOTNET-006 | appropriate | It orchestrates appropriate operation-specific use cases, endpoint caching and API-specific coordination. |
| DOTNET-007 | ordinary | Public types and properties use ordinary .NET PascalCase. |
| DOTNET-008 | appropriate | Append new members at the end of their appropriate section (chronological); do not alphabetically resort or insert next to related members. |
| DOTNET-008 | gratuitously | When editing a class, do not gratuitously reorder existing methods. |
| DOTNET-009 | meaningful | Write meaningful source-mirrored `<Subject>Tests.cs` tests with behavior-based names. |
| DOTNET-009 | avoid | Avoid tests for DTO getters and entity boilerplate unless they enforce validation or mapping contracts. |
| DOTNET-010 | appropriate | Run `dotnet format` (or its supported IDE-independent equivalent) on appropriate staged C# files, then analyzers/build checks, before accepting the commit. |
| DOTNET-010 | meaningful | CI independently verifies formatting, analyzers, build and meaningful tests. |

## profiles/flutter/architecture.md

| Rule | Word | Sentence |
| --- | --- | --- |
| FLUTTER-008 | appropriately | `shared/` also holds appropriately reusable smaller widgets/services. |
| FLUTTER-029 | genuinely | Group genuinely shared logic through domain collaborators, not one giant `UserUseCase` with unrelated methods. |
| FLUTTER-030 | genuinely | A genuinely parameterless operation uses the application's single shared no-parameters type, not invented fake inputs. |
| FLUTTER-059 | meaningful | Test GetIt registrations/composition at meaningful feature/application boundaries where wrong resolution, scope, disposal or collaborator wiring could break real behavior. |
| FLUTTER-059 | when needed | Verify that representative entry points resolve and, when needed, have the correct lifetime/scope. |
| FLUTTER-059 | favor, relevant | Favor isolated test scopes and relevant Mocktail collaborators. |
| FLUTTER-068 | as needed | Each implemented business feature owns an injection-container module registering its actual datasources, data repository, domain use cases and one feature middleware as needed. |
| FLUTTER-068 | avoid | Avoid empty containers for UI-only future placeholders. |
| FLUTTER-068 | avoid | Avoid moving feature-specific registrations into root. |
| FLUTTER-068 | meaningful | Keep constructor injection and meaningful graph tests. |
| FLUTTER-088 | prefer | Prefer SDK/existing capabilities. |
| FLUTTER-088 | appropriate, genuinely, prefer | Prefer a mature maintained external package for genuinely complex commodity functionality (e.g. chat infrastructure) when appropriate. |

## profiles/flutter/data.md

| Rule | Word | Sentence |
| --- | --- | --- |
| FLUTTER-026 | appropriate | A feature's data repository accesses external sources through its appropriate data-layer datasource contracts. |
| FLUTTER-027 | where needed | Use cases return `Either<Failure, T>` (`Future<Either<Failure, T>>` where needed) for recoverable, expected domain/operation failures. |
| FLUTTER-027 | appropriate | Let unexpected exceptions surface to an appropriate exception/logging boundary. |
| FLUTTER-027 | genuinely, meaningful | The repository boundary can translate genuinely recoverable transport exceptions into meaningful expected domain failures. |
| FLUTTER-031 | justified, meaningfully | Use a common `Failure` base with meaningfully typed variants, including business-specific variants when justified. |
| FLUTTER-042 | ordinary | Use the `Entity` + extending serializable `Model` boundary for ordinary domain data. |
| FLUTTER-042 | appropriate | Domain-visible DTO contracts are domain-safe and have explicit mapping at the appropriate boundary. |
| FLUTTER-050 | appropriate | Catch known, recoverable runtime/transport exceptions by type at the layer authorized to translate them into a central `Failure` when appropriate. |
| FLUTTER-050 | genuine | A broad `catch (error, stackTrace)` may be used at a genuine application boundary to log bounded, non-sensitive context and `rethrow`, preserving the original stack. |
| FLUTTER-053 | appropriately | A successfully evaluated collection with zero elements is an appropriately typed empty collection, not `null`. |
| FLUTTER-053 | materially | A nullable collection is permitted only when `null` means something materially different, such as not loaded, unavailable or not provided, and the contract documents it. |
| FLUTTER-074 | appropriate | On an expected source failure it throws an appropriate typed external/transport/storage exception. |
| FLUTTER-075 | meaningful, where necessary | The mapping can express meaningful typed domain failures; pass operation context where necessary without making the mapper depend on widget or network layers. |
| FLUTTER-075 | preferred | Typed catches remain preferred. |
| FLUTTER-082 | ordinary | Use json_serializable defaults for matching field names and ordinary supported types. |

## profiles/flutter/localization.md

| Rule | Word | Sentence |
| --- | --- | --- |
| FLUTTER-069 | meaningful | Test meaningful localized UI contracts without mechanically asserting every string in every locale. |
| FLUTTER-071 | avoid | Avoid duplicate keys for identical shared text just to encode feature ownership; qualify ambiguous keys contextually. |
| FLUTTER-079 | ordinary | Ordinary nonlinguistic visual layout stays widget-owned. |

## profiles/flutter/presentation.md

| Rule | Word | Sentence |
| --- | --- | --- |
| FLUTTER-018 | meaningful | For substantial composition, use descriptive widgets and meaningful nested widget folders. |
| FLUTTER-018 | appropriate | A screen can use widgets directly and can own its `StoreConnector` and ViewModel when appropriate. |
| FLUTTER-023 | meaningful | Give every authored interactive element a stable, meaningful `Key`: buttons, inputs, toggles, selectable list items and controls. |
| FLUTTER-061 | where needed | Use `ThemeExtension` or centrally owned tokens where needed for app-specific semantics. |
| FLUTTER-061 | genuine | Local `TextStyle` or color overrides are allowed for genuine exceptional presentation requirements. |
| FLUTTER-061 | avoid | Avoid repeated arbitrary hardcoded styles across screens. |
| FLUTTER-064 | genuinely | Extract a named Widget when it owns substantial presentation composition, its own state/interaction (such as a form's draft/validation), an independent Redux connection or a genuinely reusable contract. |
| FLUTTER-064 | trivial | Do not generate trivial wrappers for each label, padding element or visual row. |
| FLUTTER-086 | prefer | Prefer Flutter components and theme configuration. |
| FLUTTER-086 | genuine | Extract custom widgets for genuine reusable behavior or visual contracts, not blanket wrappers. |
| FLUTTER-087 | materially | Share screen behavior and adapt layout to constraints; separate platform layouts only when materially different requirements justify it. |

## profiles/flutter/redux.md

| Rule | Word | Sentence |
| --- | --- | --- |
| FLUTTER-011 | relevant | Include state fields relevant to equality in `Equatable.props`. |
| FLUTTER-006 | avoid | State is immutable, has explicit equality/copy semantics; avoid duplicate sources of truth. |
| FLUTTER-009 | appropriately | Put such reuse in an appropriately owned class, domain use case or shared capability. |
| FLUTTER-015 | generally | Reducers remain pure and should generally return one `copyWith()`. |
| FLUTTER-032 | relevant | Guard acceptance and result dispatch at the smallest feature-owned middleware/reducer boundary with actual relevant identity/request information. |
| FLUTTER-037 | relevant | Each feature owning private, user-scoped state clears its private snapshots and relevant operation state immediately. |
| FLUTTER-054 | meaningful | Domain entities, value objects, Redux states and presentation ViewModels use `Equatable` for meaningful value equality. |
| FLUTTER-054 | relevant | Include every equality-relevant value in `props`. |
| FLUTTER-054 | where necessary | Respect nullable fields with `List<Object?>` where necessary. |
| FLUTTER-062 | appropriate | Route identity and in-page inputs are owned at their appropriate navigation/feature or widget boundary, without parallel state or leaked full Redux state. |
| FLUTTER-072 | ordinary | When callback meaning can change without reflected equality, do not enable distinct until the contract is corrected; ordinary rebuilds are safer than stale dispatch. |
| FLUTTER-084 | trivial | Do not memoize trivial reads or rely on global mutable application caches, TTL or ad hoc invalidation events. |
| FLUTTER-084 | prefer | Prefer better normalization/derivation when memoization becomes complicated. |
| FLUTTER-085 | suitable | Use typed immutable lists by default where suitable. |

## profiles/flutter/routing.md

| Rule | Word | Sentence |
| --- | --- | --- |
| FLUTTER-033 | appropriate | Use widget-local state or the appropriate feature Redux fields for transient or in-page tabs, filters and panels that are not distinct destinations. |
| FLUTTER-033 | ordinary | Do not invent routes for ordinary form controls or modals purely for consistency. |
| FLUTTER-033 | genuinely | Keep page identity in the route and genuinely shared selection in feature state, without duplicate sources of truth. |
| FLUTTER-065 | relevant | Cover direct URL/deep-link entry, valid/invalid path and query handling, missing destinations and access/role/session guards as relevant. |
| FLUTTER-065 | appropriate | On Flutter web, cover refresh and browser Back/Forward at the appropriate integration/runtime level; a unit/widget test does not prove browser runtime behavior. |
| FLUTTER-065 | prefer | Prefer representative shared test helpers over repeated tests of framework internals, but do not omit any destination's contract coverage. |
| FLUTTER-073 | genuinely | Distinguish anonymous, unverified, authenticated and role-restricted routes where the product genuinely requires those states, with deterministic denial/redirect and deep-link restoration. |
| FLUTTER-080 | avoid | Avoid placeholder route files for features with no destinations. |

## profiles/flutter/style.md

| Rule | Word | Sentence |
| --- | --- | --- |
| FLUTTER-016 | ordinary | Declare manually authored ordinary constants in one central `core/constants/constants.dart`, and enums in `core/constants/enums.dart`, not in feature-local files. |
| FLUTTER-016 | cohesive, genuinely | Genuinely cohesive structured configuration (such as route configuration and theme tokens) keeps its names and scope with its owning configuration; do not flatten routes or themes into unrelated constants. |
| FLUTTER-019 | cohesive | Keep the central `constants.dart`/`enums.dart` and cohesive configuration conventions (FLUTTER-016). |
| FLUTTER-043 | genuinely | Include an absent/unknown case only when the domain or integration contract can genuinely represent it. |
| FLUTTER-055 | appropriate | Inject it into middleware, repositories, use cases and other business collaborators as appropriate. |
| FLUTTER-055 | appropriate | Use appropriate log levels. |
| FLUTTER-089 | valuable | Add or upgrade enforced_lints only for valuable uncovered conventions. |

## profiles/flutter/testing.md

| Rule | Word | Sentence |
| --- | --- | --- |
| FLUTTER-020 | meaningful | Put every Dart unit/widget test inside one meaningful `group()` naming its method, action or observable behavior, even a file with one test. |
| FLUTTER-020 | ordinary, prefer | Prefer flat groups over nested levels for ordinary suites. |
| FLUTTER-020 | avoid | Avoid testing the same framework mechanics repeatedly. |
| FLUTTER-022 | meaningful | Declare explicit `Mock` implementations for meaningful dependency seams. |
| FLUTTER-022 | avoid | Avoid speculative mocks and unnecessary interaction assertions. |
| FLUTTER-038 | relevant | Use exactly `with the correct parameters` when testing relevant argument/payload equality. |
| FLUTTER-039 | trivial | Plain entities, data-only Params, trivial getters and mechanical `Equatable.props` or `copyWith()` need no isolated test files. |
| FLUTTER-039 | meaningful | Validate model JSON serialization, including inherited fields, through meaningful `fromJson()`/`toJson()` boundary tests. |
| FLUTTER-040 | appropriate | Arrange minimal per-file mocks and fixtures before `main()` as appropriate. |
| FLUTTER-040 | prefer | Prefer small file-local `pump<Widget>()` or build helpers over repeated widget harness wiring. |
| FLUTTER-040 | avoid | Do not build generic shared test infrastructure just to avoid a few obvious setup lines. |
| FLUTTER-041 | materially | Test application-owned interactions, visible loading/success/error states, accessibility and materially important custom layout/composition contracts. |
| FLUTTER-041 | relevant | Verify mock callback/dispatch effects when relevant. |
| FLUTTER-057 | meaningfully | Meaningfully distinct JSON may be inlined in a test when a file adds no value; this does not allow parallel fixture-directory conventions. |
| FLUTTER-057 | genuinely | Add a fixture file only when a test genuinely needs representative payload data. |
| FLUTTER-076 | meaningful | When a widget has meaningful localization behavior, its tests verify localized rendering, substitutions, error text and accessibility strings. |
| FLUTTER-076 | materially, relevant | Test locale-specific behavior or layout differences when materially relevant. |
| FLUTTER-076 | when needed | Name localized widget groups per FLUTTER-038, using a flat `<Widget> translations` group when needed. |
| FLUTTER-077 | materially, relevant | Verify materially relevant use-case arguments exactly, and the typed terminal Success/Fail action and payloads. |
| FLUTTER-077 | meaningful | Test reducer action groups as complete meaningful transitions, with data, operation status, error and retained fields together in each scenario. |
| FLUTTER-077 | relevant | Include session invalidation, stale request protection and no-op identity when contractually relevant. |
| FLUTTER-077 | gratuitous, relevant | Cover relevant guard and failure branches, not gratuitous permutations. |
| FLUTTER-083 | relevant | CI independently checks formatting, analysis, unit/widget tests, localization parity and relevant generated contracts. |

## profiles/flutter.md

| Rule | Word | Sentence |
| --- | --- | --- |
| FLUTTER-090 | relevant | Load the relevant modules for a task. |
| FLUTTER-091 | materially | Apply these conventions to new and materially changed code; track existing deviations and narrowly scoped approved exceptions. |

## profiles/java-neoforge.md

| Rule | Word | Sentence |
| --- | --- | --- |
| NEOFORGE-001 | as needed | Each implemented feature groups its domain rules, data/persistence adapters, platform integration or API only as needed. |
| NEOFORGE-001 | cohesive | A cohesive feature may group components by responsibility (domain/, data/, integration/) inside it, never at the top level. |
| NEOFORGE-001 | avoid | Avoid cyclic feature imports. |
| NEOFORGE-001 | trivial | Do not add empty layer folders or wrappers for trivial native APIs. |
| NEOFORGE-002 | appropriate | Keep lifecycle and client/server callbacks in appropriate adapters/composition modules, not in business/domain logic. |
| NEOFORGE-004 | relevant | When relevant, verify save/reload across restart, dimension changes and conversions. |
| NEOFORGE-004 | avoid, ordinary | Avoid ad hoc external files for ordinary world state. |
| NEOFORGE-006 | meaningful | Datapack and modpack definitions pass typed parsing and meaningful domain validation before registration/use. |
| NEOFORGE-007 | prefer | Prefer native configuration and data-driven extension points (JSON/SNBT/datapacks) to hardcoded modpack-specific integrations. |
| NEOFORGE-008 | avoid | Avoid eager chunk loading, unbounded scans and blocking operations on the game thread. |
| NEOFORGE-008 | favor | Favor event-driven updates, stable indexes and bounded/deferred processing with lifecycle-correct cleanup. |
| NEOFORGE-009 | meaningful | Use JUnit for meaningful pure domain, parser, codec and selection tests. |
| NEOFORGE-009 | relevant | When relevant, verify registration, world lifecycle, dedicated server compatibility, save/load and gameplay on a supported NeoForge runtime. |
| NEOFORGE-009 | preferred | Do not attempt to mock the whole engine; deterministic fixtures and targeted runtime smoke tests are preferred. |
| NEOFORGE-010 | appropriate | Select a supported formatter/Spotless and appropriate Java checks only once for the stack. |

## profiles/typescript-backend.md

| Rule | Word | Sentence |
| --- | --- | --- |
| TSBACK-002 | avoid | Avoid introducing NestJS/Express just to duplicate these capabilities. |
| TSBACK-003 | as needed | Organize feature-first, with `controllers/`, `services/`, `usecases/`, `entities/`, `interfaces/`, `repositories/`, `dtos/` and feature modules as needed. |
| TSBACK-003 | avoid | Avoid unused directories. |
| TSBACK-004 | cohesive | Each controller owns its cohesive resource endpoints, request validation, domain result translation and HTTP response mapping. |
| TSBACK-006 | appropriate | Unexpected programming bugs stay exceptional, logged safely at an appropriate boundary, not converted to business outcomes. |
| TSBACK-007 | meaningful, ordinary | A success envelope (`{data, meta}`) is allowed when it is a meaningful endpoint or published API contract, but is not mandatory: an ordinary `200 → UserResponse` is valid. |
| TSBACK-007 | avoid | Avoid sending internal exception/identity details to clients. |
| TSBACK-008 | prefer | Prefer typed policies such as `@RequireAdmin()`, `@UseGuards(...)` and explicit public designation over repeated token validation. |
| TSBACK-011 | prefer | Prefer database-native/ORM transaction support where available. |
| TSBACK-012 | meaningful | Use Vitest for meaningful source-mirrored unit tests. |
| TSBACK-012 | relevant | Add integration tests for HTTP contracts, real persistence, authorization, transactions and Worker/runtime boundaries where relevant. |

## profiles/typescript-react.md

| Rule | Word | Sentence |
| --- | --- | --- |
| REACT-003 | avoid | Avoid duplicate visual tokens. |
| REACT-006 | meaningful | Vitest, Testing Library and targeted browser tests for meaningful observable behavior. |
| REACT-008 | justified | Improve or extract internal packages only with clear justified benefits. |

## profiles/typescript.md

| Rule | Word | Sentence |
| --- | --- | --- |
| TS-002 | meaningful | Test meaningful round trips and invalid input. |
| TS-004 | justified | Workspaces are permitted when justified; alternative managers require an approved exception. |
