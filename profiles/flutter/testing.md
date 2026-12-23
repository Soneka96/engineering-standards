# Flutter — testing

[Profile index](../flutter.md)

**FLUTTER-017 — Approved Flutter testing direction (MUST).** Consolidate FleetQR's source-mirrored, behavior-oriented, single-subject testing with **individually approved** useful details from another codebase (Decision 015C). Do not bulk adopt every external testing prescription. Until those testing subrules are reviewed, rely on the already-approved general rules in `testing/verification.md` and the established FleetQR testing baseline; present conflicts such as mandatory grouping, double primitive assertions, widget keys and mock style separately for approval.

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

**FLUTTER-025 — Source-mirrored unit tests, separate integrations (MUST).** Dart unit tests mirror the path and responsibility of the production subject under `test/`, using `_test.dart` on the source's basename; existing explicit filename suffixes are retained. Runtime integration, multi-layer and true end-to-end flows live in their own clearly named `integration_test/` suite or integration-specific locations and are not disguised as unit tests for an individual class. These suites may test cross-boundary behavior but must still use isolated data and respect the general verification rules.

```text
lib/features/user/domain/get_user.usecase.dart
test/features/user/domain/get_user.usecase_test.dart

integration_test/user_login_flow_test.dart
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

**FLUTTER-057 — Central JSON fixtures by feature (MUST).** Authored reusable JSON test fixtures live under `test/files/<feature>/`, rather than in test-adjacent fixture directories. Tests that require a fixture load it through a single reusable test-only reader, with deterministic inputs and no dependency on live services. Meaningfully distinct JSON data may be inlined in a test when a file adds no value; this exception does not authorize parallel fixture-file directory conventions. Do not create large fixture libraries speculatively: add a file when the test genuinely needs representative payload data.

```text
test/files/user/user_success.json
test/files/chat/chat_history.json
test/files/files_reader.dart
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

**FLUTTER-083 — Automatic baseline and risk-based verification (MUST).** Run formatting automatically and static analysis automatically through the shared, version-pinned commit-hook mechanism; CI independently checks formatting, analysis, unit/widget tests, localization parity and relevant generated contracts. Run affected integration tests for boundary changes and supported-platform verification for releases. See [shared hook contract](../../workflows/commit-hooks.md).
