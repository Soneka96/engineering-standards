# ADR-0171: Entry points load themselves

**Status:** Accepted by owner, 2026-12-26.

| Topic | Decision | Why |
|---|---|---|
| Entry points | `CLAUDE.md` imports `AGENTS.md`, which imports the answer rules. | A link loads nothing, so agents did not follow the rules. |
| Scope | Only the answer rules are imported. | They apply to every message; the rest depends on the task. |
| Enforcement | `check_docs.py` fails without the imports. | Projects already run it in CI. |

## Related

`DOC-001`, `DOC-008`.
