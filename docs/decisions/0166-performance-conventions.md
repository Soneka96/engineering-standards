# ADR-0166: Performance conventions

**Status:** Accepted by owner, 2026-12-25. [ADR-0167](0167-task-files.md) replaces the Records row.

| Topic | Decision | Why |
|---|---|---|
| When to measure | Only when the developer asks. | A measurement takes the developer's machine and time. |
| Checks | Limits and counts are tests that always run. | They need no quiet machine and give the same answer everywhere. |
| Writing and review | Obvious waste is avoided and reviewed without measuring. | Reading code finds waste, not how slow it is. |
| Comparing | Same machine, settings and scenario, several runs. | Power source and performance mode change results. |
| Records | A baseline in `docs/performance.md`; before and after in the pull request. | The task register stays a short index. |
| Containers | Not used to make machines comparable. | A limit on cores does not make processors equal. |
| Skipping a pull request | Only on the developer's word for that change. | One permission does not become a habit. |

## Consequences

- Projects get the rules when they update their pinned version.
- No tooling changes. Each project writes its own measurement script.
- A baseline can be older than the code; its commit says so.
