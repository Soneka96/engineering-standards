# ADR-0168: What a task may require

**Status:** Accepted by owner, 2026-12-25.

| Topic | Decision | Why |
|---|---|---|
| Task conditions | Only what can be met before the last pull request merges. | A task that waits on a later step can never be finished by its pull request. |
| Releases | A release task covers preparing the release, not the tag or publishing. | Those start from the merged commit. |

## Consequences

- Projects correct open task files when they update their pinned version.
- Release steps stay in each project's development document.
