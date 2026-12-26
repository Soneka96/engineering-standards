# ADR-0171: What counts as a feature

**Status:** Accepted by owner, 2026-12-26.

| Topic | Decision | Why |
|---|---|---|
| Test | A feature is described in one sentence that names no other feature. | Without a test, any mechanism or single file could become a feature folder. |
| Support code | Code that serves or extends one feature goes inside it. | One behaviour stays in one place. |
| New folder | The owner approves it. | A definition can be argued around; a question to the owner cannot be skipped. |

## Related

`FEAT-006`. Extends `FEAT-001` and `FEAT-002`.
