# ADR-0167: Task register and task files

**Status:** Accepted by owner, 2026-12-25.

| Topic | Decision | Why |
|---|---|---|
| Register | `docs/tasks.md` lists every task with one of five statuses. | Where things stand is visible at a glance. |
| Task files | Every task gets one, however small. | Nobody has to guess whether one exists. |
| When written | Before the code, with what counts as done. | A misunderstanding costs less before it is built. |
| Developer checks | Open boxes keep a task from being done. | Checks by hand are easy to forget. |
| Performance | Results live in the task file, replacing `docs/performance.md`. | The numbers stay with the work that produced them. |
| Enforcement | `tooling/check_tasks.py`, run in the project's CI. | Bookkeeping rules are otherwise forgotten. |

## Consequences

- Projects add the `Status` column when they update their pinned version.
- Older finished tasks need no file.
- A project that tracks tasks elsewhere records an exception.
