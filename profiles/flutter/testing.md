# Flutter — testing

[Profile index](../flutter.md)

**FLUTTER-017 — Flutter testing direction (MUST).** Tests are source-mirrored, behavior-oriented and single-subject, and follow the general rules in `testing/verification.md`.

**FLUTTER-020 — Group tests by method/behavior (MUST).**
- Put every Dart unit/widget test inside one meaningful `group()` naming its method, action or observable behavior, even a file with one test.
- Prefer flat groups over nested levels for ordinary suites.
- Name tests for the actual condition and outcome, not vague phrases such as "works".
- Keep source-to-test mirroring (FLUTTER-025) and behavior-first verification (TEST-001).
- Avoid testing the same framework mechanics repeatedly.

```dart
group('Method execute() behaves correctly', () {
  test('Method execute() returns users when the repository succeeds', () {
    // Arrange, act and verify the outcome.
  });
});
```

**FLUTTER-021 — Runtime type assertions only when meaningful (MUST).**
- For statically typed values, assert the observed outcome once; no separate `isA<bool>()` or `isA<int>()` just because the value is primitive.
- Assert runtime types when they are part of the observable contract: untrusted `dynamic` JSON, polymorphic results, serialization contracts or typed exception variants.

```dart
expect(viewModel.isEnabled, true); // No redundant isA<bool>().
// But a dynamic JSON boundary can warrant:
// expect(json['enabled'], isA<bool>());
```

**FLUTTER-022 — Mocktail test doubles (MUST).**
- Use `mocktail` for collaborator mocks in unit and widget tests.
- Declare explicit `Mock` implementations for meaningful dependency seams.
- Use `Fake` implementations where Mocktail needs typed fallback values via `registerFallbackValue`.
- Do not write manual stubs as an alternative mocking framework.
- Do not mock the subject under test.
- Avoid speculative mocks and unnecessary interaction assertions.
- Deterministic fixtures and real/simple value objects need no mocking.

```dart
class MockUserRepository extends Mock implements IUserRepository {}
class FakeUserParams extends Fake implements UserParams {}
```

**FLUTTER-025 — Source-mirrored unit tests, separate integrations (MUST).**
- Unit tests mirror the production subject's path and responsibility under `test/`, named `_test.dart` on the source basename, keeping explicit suffixes.
- Runtime integration, multi-layer and end-to-end flows live in their own clearly named `integration_test/` suite or integration-specific locations, not disguised as unit tests of one class.
- Those suites may test cross-boundary behavior, with isolated data and the general verification rules.

```text
lib/features/user/domain/get_user.usecase.dart
test/features/user/domain/get_user.usecase_test.dart

integration_test/user_login_flow_test.dart
```

**FLUTTER-038 — Exact test naming (MUST).**
- Name authored unit and widget tests by subject, not with loose free-form labels:

| Subject | Group name |
| --- | --- |
| Method | `Method <method>() behaves correctly` |
| ViewModel | `Class <Name> behaves correctly` |
| Middleware, one group per action | `<Action> is processed correctly by <Feature>Middleware` |
| Reducer | names its action |
| Widget | `<Widget> composition`, `<Widget> interactions`, `<Widget> accessibility` |

- Test cases include the named method, action and observable result.
- Use exactly `with the correct parameters` when testing relevant argument/payload equality.
- Group and test names are independently informative, not vague like "works as expected".
- No nested groups (FLUTTER-020).

```dart
group('Method getUser() behaves correctly', () {
  test('Method getUser() returns UserEntity', () {
    // Verify meaningful behavior.
  });
});
```

**FLUTTER-039 — Only meaningful behavior warrants a direct test (MUST).**
- Do not create a test file merely because a production class exists.
- Test application-owned logic, transformations and contracts that can regress.
- Plain entities, data-only Params, trivial getters and mechanical `Equatable.props` or `copyWith()` need no isolated test files.
- Validate model JSON serialization, including inherited fields, through meaningful `fromJson()`/`toJson()` boundary tests.
- Validate use-case outcomes through the operation's tests.
- This rule controls whether a test exists; FLUTTER-025 controls where existing tests go.

**FLUTTER-040 — Local test setup where genuinely shared (MUST).**
- Arrange minimal per-file mocks and fixtures before `main()` as appropriate.
- Put `setUp()` in `main()` only for state/resources all groups need; put group-specific setup inside its `group()`.
- Use `tearDown()`/`addTearDown()` for real resource cleanup.
- Prefer small file-local `pump<Widget>()` or build helpers over repeated widget harness wiring.
- Do not build generic shared test infrastructure just to avoid a few obvious setup lines.

```dart
setUp(() => store = createTestStore());
group('Method getUser() behaves correctly', () {
  setUp(() => repository = MockUserRepository());
  test('Method getUser() returns UserEntity', () {});
});
```

**FLUTTER-041 — Widget tests target observable contracts (MUST).**
- Test application-owned interactions, visible loading/success/error states, accessibility and materially important custom layout/composition contracts.
- Do not assert incidental framework wrappers, static default properties or every constructor parameter to boost test counts.
- Identify elements with stable keys (FLUTTER-023) and user-visible semantics.
- Verify mock callback/dispatch effects when relevant.
- Golden/image snapshots are optional, only for stable visual contracts with a demonstrated regression risk.

```dart
await tester.tap(find.byKey(const Key('save-user')));
verify(() => onSave()).called(1);
```

**FLUTTER-057 — Central JSON fixtures by feature (MUST).**
- Authored reusable JSON fixtures live under `test/files/<feature>/`, not in test-adjacent fixture directories.
- Tests load fixtures through one reusable test-only reader, with deterministic inputs and no live services.
- Meaningfully distinct JSON may be inlined in a test when a file adds no value; this does not allow parallel fixture-directory conventions.
- Do not create large fixture libraries speculatively.
- Add a fixture file only when a test genuinely needs representative payload data.

```text
test/files/user/user_success.json
test/files/chat/chat_history.json
test/files/files_reader.dart
```

**FLUTTER-076 — ARB parity plus meaningful UI translation tests (MUST).**
- Keep the mandatory all-locale ARB key/ICU-placeholder parity gate and generated localization checks.
- When a widget has meaningful localization behavior, its tests verify localized rendering, substitutions, error text and accessibility strings.
- Do not mechanically test every key in every locale for every widget.
- Test locale-specific behavior or layout differences when materially relevant.
- Name localized widget groups per FLUTTER-038, using a flat `<Widget> translations` group when needed.

```text
CI → ARB key and ICU placeholder parity for every supported locale.
ProfileWidget translations → verifies meaningful interpolated profile message.
ErrorWidget translations → verifies localized error presentation.
```

**FLUTTER-077 — Complete Redux behavior tests per handled action (MUST).**
- Test middleware through the public action-handling/dispatch contract, grouped by handled action with FLUTTER-038 names.
- For accepted requests, verify `next(action)` forwards exactly once before side effects.
- For validly rejected requests, verify no forwarding or effect.
- Verify materially relevant use-case arguments exactly, and the typed terminal Success/Fail action and payloads.
- Test reducer action groups as complete meaningful transitions, with data, operation status, error and retained fields together in each scenario.
- Include session invalidation, stale request protection and no-op identity when contractually relevant.
- Do not directly test private middleware methods or framework combineReducers logic.
- Cover relevant guard and failure branches, not gratuitous permutations.

```text
SaveUserAction is processed correctly by UserMiddleware:
  accepted → next(action) then use case, terminal Success/Fail
  duplicate pending write → no next, no use case
SaveUserSuccessAction reducer group:
  saved data + saveStatus + error + retained unrelated fields
```

**FLUTTER-083 — Automatic baseline and risk-based verification (MUST).**
- Run formatting and static analysis automatically through the shared, version-pinned commit hooks.
- CI independently checks formatting, analysis, unit/widget tests, localization parity and relevant generated contracts.
- Run affected integration tests for boundary changes and supported-platform verification for releases.
- See [shared hook contract](../../workflows/commit-hooks.md).
