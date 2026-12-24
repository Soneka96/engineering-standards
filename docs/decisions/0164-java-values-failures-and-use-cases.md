# ADR-0164: Java values, failures and use cases

**Status:** Accepted by owner, 2026-12-24.

| Topic | Decision | Why |
|---|---|---|
| `Optional` | Used wherever a value may be missing. | The type forces the empty case to be handled, where `null` would not. |
| Failures | A few general kinds, in every language. | Tests do not depend on wording. |
| Globals | Allowed where a framework gives no way to pass a value in. | Injected code cannot be handed collaborators. |
| Java use cases | `<Operation>UseCase`, `execute()` and `<Operation>Params`. | The same shape as the Dart rules. |
