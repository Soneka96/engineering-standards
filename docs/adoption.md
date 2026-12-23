# Adopting standards in an existing repository

## Migration is not a blind overwrite

Before opting in, inventory local `AGENTS.md`, `CLAUDE.md`, workflow and architecture docs. Compare each relevant rule with shared rules, classify it as equivalent, project-specific, contradictory or obsolete, and record decisions. Do not remove local rules during initial synchronization.

## Pilot workflow

1. Select relevant shared files, always including `workflows/documentation.md`, and pin the source's full commit SHA in a local `.engineering-standards.json`.
2. Run sync (requires Python 3.11+ and Git when fetching the source remotely).
3. Review generated `ai/standards/` files and `ai/standards.lock.json`.
4. Update the project's `AGENTS.md` and `CLAUDE.md` manually to reference the selected local files. Keep local architecture under its own name (e.g. `docs/ARCHITECTURE.md`).
5. Record specific exceptions in `ai/project/exceptions.md` or local ADRs. Never delete conflicting rules silently.
6. Run `python tooling/sync.py --repo PATH --check` and add it to CI before merging the adoption PR.

## Running the synchronization tool

From a clone of this repository:

```bash
python tooling/sync.py --repo ../my-project --source .
python tooling/sync.py --repo ../my-project --check
```

From a consumer with a pinned manifest, use `--source /path/to/engineering-standards` or omit `--source` to fetch the exact commit via Git.

The check option is offline and checks that every managed local copy matches the lockfile and the **full resolved mandatory module set**. It does **not** check if a newer upstream version exists, run tests, or validate semantic compliance with rules.

## Updating older lockfiles

The dependency resolver writes lockfile schema 2, which records manifest roots separately from the expanded resolved module set. Older schema-1 lockfiles are **not accepted by `--check`**; run the new sync command against the pinned source to regenerate and review the lock before CI verification.

## Version update

Change the pinned ref, run sync, review changed files, classify rule conflicts and open a consumer PR. Do not automatically roll out a standards change to all projects.

## Supported limitations

- Local project-specific rule overrides are documented and reviewed, not dynamically interpreted or merged into Markdown.
- No automatic rewriting of `AGENTS.md`/`CLAUDE.md` and no automatic code refactoring.
- Normative profile dependencies use explicit `<!-- standards-requires: path.md, ... -->` markers, resolved transitively from manifest roots. The resolver validates allowed paths, rejects dependency cycles, and hashes all resolved files. Ordinary informational Markdown links are not implicit dependencies.
- Standard updates are controlled by an explicit adoption PR; do not overwrite staged work or files outside `ai/standards/`.

## Modular Flutter and commit hooks

Select `profiles/flutter.md` once; its mandatory submodules resolve transitively. Select `workflows/commit-hooks.md` for its *documented contract*. Executable hook installation is not part of Markdown synchronization; it is assigned to a later Claude session. Adopt incrementally; record existing deviations and approved exceptions. Hook installation is explicit and pending tested executable distribution; Markdown sync alone does not install hooks.
