# ADR-0080–0089 — Flutter finalization

**Status:** Accepted by owner, 2026-12-23.

- 080B: Generated JSON defaults; annotate real contract differences.
- 081B: Mandatory baseline and relevant integration tests; automatic formatting and analysis through reusable per-language commit hooks, independently verified in CI.
- 082B: Pure selectors; simple justified memoization only; rethink complex caching.
- 083B: Normalize collections when relationships/access justify it.
- 084A: Native Flutter components first.
- 085A: One responsive implementation by default.
- 086A: Check existing projects and internal packages before adding dependencies; extract reusable packages when justified; use mature external packages for complex commodity needs.
- 087A: Split profile by responsibility, central index, preserve rule IDs.
- 088A: Standard lints first; improve enforced_lints only for actual valuable gaps, not mandatory adoption today.
- 089A: Incremental adoption with explicit exceptions.

Binding rules: [Flutter profile](../../profiles/flutter.md). Shared hook requirements: [commit hooks](../../workflows/commit-hooks.md). Hook implementation and consumer rollout remain separate verification work.
