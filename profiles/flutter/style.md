# Flutter — style

[Profile index](../flutter.md) · Language rules: [Dart](../dart.md)

**FLUTTER-016 — Central constants and enums (MUST).**
- Declare manually authored ordinary constants in one central `core/constants/constants.dart`, and enums in `core/constants/enums.dart`, not in feature-local files.
- Genuinely cohesive structured configuration (such as route configuration and theme tokens) keeps its names and scope with its owning configuration; do not flatten routes or themes into unrelated constants.
- A capability owns its constants and enums only once extracted into a package.
- Do not move generated code.
- This convention applies to the Flutter stack; other stacks need their own decisions.

**FLUTTER-019 — Explicit Dart source suffixes (MUST).**
- Name authored Dart files by architectural responsibility, so they are recognizable outside their folder:
  - `user.entity.dart`, `user.model.dart`, `get_user.usecase.dart`
  - `user.state.dart`, `user.actions.dart`, `user.reducer.dart`, `user.middleware.dart`, `user.selectors.dart`
  - `profile.viewmodel.dart`, `settings.screen.dart`, `profile.widget.dart`
  - `user.repository.dart`, `user_remote.datasource.dart`
- Keep the central `constants.dart`/`enums.dart` and cohesive configuration conventions (FLUTTER-016).
- Generated `.g.dart`/framework files keep their generated names.
- Suffixes for DTOs, abstract interfaces and tests follow the owning layer's rules; where no rule names one, ask rather than guess.
- There is no `.section.dart` suffix (FLUTTER-018).

**FLUTTER-043 — Enum absence only when meaningful (MUST).**
- Keep Flutter enums in the central `core/constants/enums.dart`.
- Do not insert `none`, `unknown` or another synthetic fallback as a mandatory first case.
- Include an absent/unknown case only when the domain or integration contract can genuinely represent it.
- Handle invalid external values explicitly; do not map them to a misleading state.

```dart
enum UserStatus { active, inactive }
enum SyncStatus { unknown, synced, failed }
```

**FLUTTER-044 — Automated import sorting (MUST).**
- Use one standardized, configured import-sorting tool per canonical Flutter profile; `import_sorter` (or its centrally designated successor) is the sorting authority for authored source.
- Run the import-sorting command before committing touched Dart files, with CI or formatter checks where available.
- Do not separately require manual grouping or alphabetizing that conflicts with the sorter.
- Keep `dart format` for formatting; it does not replace import sorting.
- When adopted, the tool version and exact command should be pinned/documented in project tooling.

```sh
dart run import_sorter:main --no-comments
dart format .
```

**FLUTTER-046 — Feature actions and test doubles (MUST).** In addition to DART-003: a feature's typed Redux action classes are grouped in its `<feature>.actions.dart` file, and test-only Mocktail mocks/fakes live in their owning test source.

```text
user.actions.dart → GetUserAction, GetUserSuccessAction, GetUserFailAction
```

**FLUTTER-055 — Central injected ILoggerService for production diagnostics (MUST).**
- Application and feature logging uses one canonical `ILoggerService` interface and its configured logger.
- Inject it into middleware, repositories, use cases and other business collaborators as appropriate.
- Widgets may get the UI-only logger through limited GetIt lookup.
- No `print()`, `debugPrint()` or competing loggers in application-owned production diagnostics.
- Use appropriate log levels.
- Keep messages and exception context bounded and free of private tokens, user identifiers and sensitive payloads.
- Logging done by third-party packages is not rewritten for this rule.

```dart
logger.info('User list loaded');
logger.error('User request failed', error);
```

**FLUTTER-089 — Standard lints first (MUST).**
- Use standard analyzer/lint tooling before custom rules.
- Add or upgrade enforced_lints only for valuable uncovered conventions.
- Existing package quality is not a reason to require adoption.
