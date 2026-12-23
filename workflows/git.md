# Git branches, tasks, commits and pull requests

**GIT-001 — Cohesive task identity (MUST).** A task is one functional outcome or closely related feature, delivered in one or more complete vertical slices. Assign each task a four-digit sequential **project-local task ID** (`0001`, `0002`, `0003`, …), independent of GitHub issue numbers, release numbers or other trackers. Do not inflate one task to cover unrelated capabilities, and do not split one small capability into dozens of mechanical tasks.

**GIT-002 — Branch and PR sequence (MUST).** Use `<type>/<task-id>-<pr-sequence>-<short-kebab-description>`, e.g. `feature/0001-01-configurable-landmarks`. The two-digit sequence starts at `01` for the first PR belonging to that task and advances for later **separate PRs**, such as `fix/0001-02-correct-landmark-placement`. A task number does not change when a fix or extension needs a new PR. A new task gets the next project-local ID. Choose the prefix (`feature`, `fix`, `refactor`, `chore`, `test`) by what that PR actually does.

**GIT-003 — Pull request titles (MUST).** A PR title begins with the **four-digit project task ID and two-digit PR sequence**, using `[0001-01]` for the first PR of task `0001`, `[0001-02]` for a later distinct PR, etc. Example: `[0001-01] Implement configurable landmarks`. The PR body links the task record and any related GitHub issues, but GitHub issue numbers do not replace the internal ID. Do not abbreviate task IDs (`1` or `01`): fixed-width four-digit IDs are the default, and sequences use two digits (`01`, `02`, etc.).

**GIT-004 — Vertical PR boundaries (MUST).** Each PR should deliver a cohesive, independently reviewable and working vertical slice: its behavior, dependencies/wiring, tests and relevant documentation. Multiple PRs for one task are appropriate when they divide substantial implementation or follow-up work into meaningful outcomes; do not make a separate PR per file, layer, method or routine correction. While a PR is open, apply review corrections to its **existing branch**; do not increment its sequence for every fix commit. Use `-02`, `-03`, etc. for new PRs after an earlier PR is completed or for distinct approved slices.

**GIT-005 — Tracking (MUST).** Project task IDs are assigned and tracked in that project's task register or equivalent approved task documentation. A GitHub issue may describe a task, but its GitHub issue number never determines the task ID. Record the internal task ID and link its PRs, follow-up fixes and relevant issues in the task's documentation. Avoid silently reusing IDs or renumbering historical tasks. Existing repositories may retain assigned task IDs on adoption.

**GIT-006 — Meaningful commits (SHOULD).** Prefer the fewest coherent commits that preserve useful review/history checkpoints. Do not create ten commits for tiny wording changes. In shared standards development, batch approved changes into one commit per decision round where practical, rather than one commit per line or file.

**GIT-007 — Permissions (MUST).** Owner approval governs pushes, PR creation, merging, release tags and deployment according to the consumer's local workflow. Do not infer publication authorization from permission to write code.

**GIT-008 — Merge safety (MUST).** Review diff, CI, status, target branch and side effects before merge. Never force-push shared integration branches without explicit approval.

**GIT-009 — Releases (MUST).** Version changes and tags belong to release preparation unless explicitly approved otherwise. Tag the exact tested release commit and verify published assets.

A consumer may formally override branch naming when it has a documented reason. The naming default must not trigger renaming an in-progress branch without checking its remote and PR state.
