# Flutter testing

Widget, Redux and translation tests.

<!-- standards-requires: frameworks/flutter/app.md -->

**FLUTTER-031 — Widget and Redux group names (MUST).**

| Subject | Group name |
| --- | --- |
| Middleware, one group per action | `<Action> is processed correctly by <Feature>Middleware` |
| Reducer | names its action |
| Widget | `<Widget> composition`, `<Widget> interactions`, `<Widget> accessibility` |

- Every unit and widget test is inside one `group()`.

**FLUTTER-032 — Widget tests target observable contracts (MUST).**
- Test application-owned interactions, visible loading/success/error states, accessibility and materially important custom layout/composition contracts.
- Do not assert incidental framework wrappers, static default properties or every constructor parameter to boost test counts.
- Identify elements with stable keys (FLUTTER-006) and user-visible semantics.
- Verify mock callback/dispatch effects when relevant.
- Golden/image snapshots are optional, only for stable visual contracts with a demonstrated regression risk.

```dart
await tester.tap(find.byKey(const Key('save-user')));
verify(() => onSave()).called(1);
```

**FLUTTER-033 — Complete Redux behavior tests per handled action (MUST).**
- Test middleware through the public action-handling/dispatch contract, grouped by handled action with TEST-009 names.
- For accepted requests, verify `next(action)` forwards exactly once before side effects.
- For validly rejected requests, verify no forwarding or effect.
- Verify materially relevant use-case arguments exactly, and the typed terminal Success/Fail action and payloads.
- Test reducer action groups as complete meaningful transitions, with data, operation status, error and retained fields together in each scenario.
- Include session invalidation, stale request protection and no-op identity when contractually relevant.
- Do not directly test private middleware methods or framework combineReducers logic.
- Cover relevant guard and failure branches, not every permutation.

```text
SaveUserAction is processed correctly by UserMiddleware:
  accepted → next(action) then use case, terminal Success/Fail
  duplicate pending write → no next, no use case
SaveUserSuccessAction reducer group:
  saved data + saveStatus + error + retained unrelated fields
```

**FLUTTER-034 — ARB parity plus meaningful UI translation tests (MUST).**
- Keep the mandatory all-locale ARB key/ICU-placeholder parity gate and generated localization checks.
- When a widget has meaningful localization behavior, its tests verify localized rendering, substitutions, error text and accessibility strings.
- Do not mechanically test every key in every locale for every widget.
- Test locale-specific behavior or layout differences when materially relevant.
- Name localized widget groups per TEST-009, using a flat `<Widget> translations` group when needed.

```text
CI → ARB key and ICU placeholder parity for every supported locale.
ProfileWidget translations → verifies meaningful interpolated profile message.
ErrorWidget translations → verifies localized error presentation.
```
