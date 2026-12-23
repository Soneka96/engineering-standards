# Flutter — style

[Profile index](../flutter.md) · Language rules: [Dart](../dart.md)

**FLUTTER-016 — Central constants and enums (MUST).** Manually authored ordinary application constants are declared in one central `core/constants/constants.dart` file, and enums in `core/constants/enums.dart`, rather than having feature-local duplicate files. Name and scope exceptions for genuinely cohesive structured configuration (e.g. route configuration and theme tokens) must remain with their owning configuration: don't flatten routes or theme definitions into unrelated constants. A capability owns its constants and enums only once it is extracted into a package. Generated code is not moved. This file-location convention applies to the canonical Flutter stack; other language stacks require their own explicit decisions.

**FLUTTER-019 — Explicit Dart source suffixes (MUST).** Name authored Dart files by their architectural responsibility so they remain recognizable outside their containing folder: `user.entity.dart`, `user.model.dart`, `get_user.usecase.dart`, `user.state.dart`, `user.actions.dart`, `user.reducer.dart`, `user.middleware.dart`, `user.selectors.dart`, `profile.viewmodel.dart`, `settings.screen.dart`, `profile.widget.dart`, `user.repository.dart`, `user_remote.datasource.dart`. Preserve the central `constants.dart`/`enums.dart` and cohesive configuration conventions previously approved; generated `.g.dart`/framework files retain their generated names. Exact special-case suffixes for DTOs, abstract interfaces and tests are reviewed with their owning layer rather than guessed. No `.section.dart` requirement: Decision 016 explicitly rejected Sections as a separate presentation class type.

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

**FLUTTER-046 — Feature actions and test doubles (MUST).** In addition to DART-003: a feature's typed Redux action classes are grouped in its `<feature>.actions.dart` file, and test-only Mocktail mocks/fakes live in their owning test source.

```text
user.actions.dart → GetUserAction, GetUserSuccessAction, GetUserFailAction
```

**FLUTTER-055 — Central injected ILoggerService for production diagnostics (MUST).** Application and Flutter-feature logging uses one canonical `ILoggerService` interface and its configured concrete logger. Inject it into middleware, repositories, use cases and other business collaborators as appropriate; widgets may access the explicitly approved UI-only logger via limited GetIt lookup. Do not retain `print()`, `debugPrint()` or competing loggers in application-owned production diagnostics. Use appropriate log levels, and keep messages/exception context bounded and free of private tokens, user identifiers and sensitive payloads. Runtime-specific framework logging performed by third-party packages is not rewritten solely for this policy.

```dart
logger.info('User list loaded');
logger.error('User request failed', error);
```

**FLUTTER-089 — Standard lints first (MUST).** Use standard analyzer/lint tooling before custom rules. Add or upgrade enforced_lints only for valuable uncovered conventions; existing package quality is not a reason to require adoption.
