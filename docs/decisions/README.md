# Architecture decision records

Shared ADRs record decisions that are cross-project in scope. Use [the ADR template](../../templates/adr.md). A project-specific decision belongs in that project's own documentation and may reference a shared ADR.

Accepted ADRs:
- [0001: Version-pinned local standards](0001-version-pinned-local-standards.md)
- [0002: Shared architecture per stack and application kind](0002-shared-stack-specific-architecture.md)
- [0003: Flutter Redux architecture based on FleetQR](0003-flutter-redux-fleetqr.md)
- [0004–0007: Rule ownership, shared features, Flutter models and Redux collaboration](0004-0007-ownership-and-flutter-data.md)
- [0008–0011: Flutter serialization, state copying, selectors and method contracts](0008-0011-flutter-serialization-state-and-methods.md)
- [0012–0015: Flutter navigation, handlers, constants and tests](0012-0015-flutter-navigation-handlers-constants-testing.md)
- [0016–0019: Flutter UI categories, naming and test structure](0016-0019-flutter-presentation-naming-and-test-structure.md)
- [0020–0023: Flutter mocks, widget keys, DI and test placement](0020-0023-flutter-test-and-dependency-conventions.md)
- [0024–0027: Flutter datasources, failures, locals and use cases](0024-0027-flutter-data-domain-and-style.md)
- [0028–0031: Flutter Params, central failures, async safeguards and routes](0028-0031-flutter-params-failures-async-and-routes.md)
- [0032–0035: Flutter root reducer, operation status, ViewModels and logout](0032-0035-flutter-redux-ownership-and-logout.md)
- [0036–0039: Flutter test naming, meaningful scope, setup and widget contracts](0036-0039-flutter-testing-conventions.md)
- [0040–0043: Flutter DTOs, enums, imports and class members](0040-0043-flutter-dto-enums-imports-members.md)
- [0044–0047: Flutter file classes, null safety, docs and parameter signatures](0044-0047-flutter-file-null-docs-parameters.md)
- [0048–0051: Flutter exceptions, async flow, const and collection contracts](0048-0051-flutter-errors-async-const-collections.md)
- [0052–0055: Flutter Equatable, logger, enum docs and JSON fixtures](0052-0055-flutter-equatable-logging-enums-fixtures.md)
- [0056–0059: Flutter middleware forwarding, DI verification, getter naming and themes](0056-0059-flutter-middleware-di-naming-themes.md)
- [0060–0063: Flutter ViewModel factories, repositories, widget boundaries and routes](0060-0063-flutter-viewmodels-repositories-widgets-routes.md)
- [0064–0067: Flutter route inputs, ViewModel copy, feature DI and localization](0064-0067-flutter-routes-viewmodels-di-l10n.md)
- [0068–0071: Flutter ARB parity, semantic keys, connector equality and route access](0068-0071-flutter-i18n-connectors-route-access.md)
- [0072–0075: Flutter datasource exceptions, shared mapping, i18n tests and Redux verification](0072-0075-flutter-exceptions-mapping-and-tests.md)
- [0076–0079: Flutter navigation service, ICU messages, centralized routes and native locales](0076-0079-flutter-navigation-icu-routes-native-locales.md)

- [0080–0089: Flutter final conventions, tooling and adoption](0080-0089-flutter-finalization.md)

- [0090–0103: TypeScript frontend](0090-0103-typescript-frontend.md)

- [0104–0105: TypeScript frontend resolution and middleware boundary](0104-0105-typescript-frontend-resolution.md)

- [0106–0117: TypeScript backend — reconciled against existing codebases](0106-0117-typescript-backend.md)

- [0118–0127: C# ASP.NET Core conventions and automatic verification](0118-0127-dotnet-aspnetcore.md)

- [0128–0137: Java / NeoForge feature-first architecture and verification](0128-0137-java-neoforge.md)

- [0138–0147: C++ native process boundaries, ownership and IPC safety](0138-0147-cpp-native.md)

- [0148–0157: Approved cross-stack audit corrections](0148-0157-cross-stack-corrections.md)

An ADR records context, options, decision, consequences and status. Revisions supersede rather than silently erase old decisions.

- [0158: Direct middleware, unsilenced checks and required layers](0158-middleware-checks-and-layers.md)
- [0159: Documentation and changelog rules](0159-documentation-and-changelog-rules.md)
- [0160: NeoForge use cases and a shared base](0160-neoforge-use-cases-and-shared-base.md)
- [0161: Java rules, review rules and mod errors](0161-java-review-and-mod-errors.md)
- [0162: Four rule layers](0162-four-rule-layers.md)
- [0163: Java format hook](0163-java-format-hook.md)
- [0164: Java values, failures and use cases](0164-java-values-failures-and-use-cases.md)
- [0165: Entity shapes, pin verification, Java analysis and answers](0165-review-corrections.md)
- [0166: Performance conventions](0166-performance-conventions.md)
- [0167: Task register and task files](0167-task-files.md)
- [0168: What a task may require](0168-task-conditions.md)
- [0169: Minecraft modpack profile and Python rules](0169-minecraft-modpack-profile.md)
- [0170: Follow a branch and record the commit](0170-follow-a-branch.md)
- [0171: What counts as a feature](0171-what-counts-as-a-feature.md)
- [0172: Product features and type names](0172-product-features-and-type-names.md)
- [0174: Domain layer and modpack lessons](0174-domain-layer.md)
- [Rule to decision map](rule-map.md)

## Profile status (2026-12-23)

| Profile | Status |
|---|---|
| Flutter | Decisions 003–089 approved; final example review and consumer pilot pending. |
| TypeScript React | Decisions 090–105 approved; pilot and detailed consistency audit pending. |
| TypeScript content sites | Detailed architecture not written yet. |
| TypeScript backend | Decisions 106–117 approved; runtime pilot pending. |
| C# / ASP.NET Core | Decisions 118–127 approved; pilot pending. |
| Java / NeoForge | Decisions 128–137 approved; runtime pilot pending. |
| C++ / native | Decisions 138–147 accepted. |
| Minecraft modpack | Decision 169 approved; pilot pending. |
| Dart backend | Not specified. |
| Commit hooks | Contract approved; runner, installer, adapters and tests not implemented. |

No profile is verified as ready for automated migration.

