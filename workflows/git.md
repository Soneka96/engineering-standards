# Git branches, commits and pull requests

**GIT-001 — Task isolation (MUST).** One cohesive task uses one branch and one PR; fix review findings on that same branch. Larger releases may have several independently useful PRs. Do not create a new branch for each mechanical substep.

**GIT-002 — Naming (SHOULD).** When there is a tracked issue, use `<type>/<issue:04d>-<step:02d>-<short-kebab-description>`, e.g. `feature/0007-01-world-generation`. For tasks without an issue, use `<type>/<short-kebab-description>`. The issue number is stable; avoid binding a feature branch to a speculative release number.

**GIT-003 — Honest commits (SHOULD).** Prefer few coherent commits, each describing an actual cohesive change. Do not manufacture noisy commits to simulate progress. Follow any approved consumer message syntax.

**GIT-004 — Permissions (MUST).** Owner approval governs pushes, PR creation, merging, release tags and deployment according to the consumer's local workflow. Do not infer publication authorization from permission to write code.

**GIT-005 — Merge safety (MUST).** Review diff, CI, status, target branch and side effects before merge. Never force-push shared integration branches without explicit approval.

**GIT-006 — Releases (MUST).** Version changes and tags belong to release preparation unless explicitly approved otherwise. Tag the exact tested release commit and verify published assets.

A consumer may formally override branch naming when it has a documented reason. The naming default must not trigger renaming an in-progress branch without checking its remote and PR state.
