# Adopting standards in an existing repository

## Migration is not a blind overwrite

Before opting in, inventory local `AGENTS.md`, `CLAUDE.md`, workflow and architecture docs. Compare each relevant rule with shared rules, classify it as equivalent, project-specific, contradictory or obsolete, and record decisions. Do not remove local rules during initial synchronization.

## Pilot workflow

1. Select the profile for your code (it lists every layer you need) and name a branch or a full commit SHA as `ref` in a local `.engineering-standards.json`.
2. Run sync (requires Python 3.11+ and Git when fetching the source remotely).
3. Review generated `ai/standards/` files and `ai/standards.lock.json`.
4. Update the project's `AGENTS.md` and `CLAUDE.md` manually to reference the selected local files. Keep local architecture under its own name (e.g. `docs/ARCHITECTURE.md`).
5. Record specific exceptions in `ai/project/exceptions.md` or local ADRs. Never delete conflicting rules silently.
6. Run `python tooling/sync.py --repo PATH --check` and add it to CI before merging the adoption PR.
7. Run `python tooling/check_docs.py --repo PATH` to check changelog shape (DOC-005, DOC-006).
8. Run `python tooling/check_tasks.py --repo PATH` to check the task register and files (GIT-005, GIT-010).

## Running the checks in CI

The sync copies rules, not tools. CI checks out this repository at the commit recorded in `ai/standards.lock.json` and runs the tools from there:

```yaml
- uses: actions/checkout@v4
- id: standards
  run: echo "commit=$(python3 -c 'import json; print(json.load(open("ai/standards.lock.json"))["commit"])')" >> "$GITHUB_OUTPUT"
- uses: actions/checkout@v4
  with:
    repository: Soneka96/engineering-standards
    ref: ${{ steps.standards.outputs.commit }}
    path: .standards-tool
- uses: actions/setup-python@v5
  with:
    python-version: '3.11'
- run: python .standards-tool/tooling/sync.py --repo . --check --source .standards-tool
- run: python .standards-tool/tooling/check_docs.py --repo .
- run: python .standards-tool/tooling/check_tasks.py --repo .
```

## Running the synchronization tool

From a clone of this repository:

```bash
python tooling/sync.py --repo ../my-project --source .
python tooling/sync.py --repo ../my-project --check
```

From a consumer, use `--source /path/to/engineering-standards` or omit `--source` to fetch via Git. With a local clone, fetch it first: a branch is read from what the clone has.

## Following a branch

With `"ref": "main"`, sync takes the head of `main` and records that commit in the lockfile. CI keeps verifying against the recorded commit, so a change to the standards reaches a project only when it runs sync again.

Sync reads the files of the recorded commit, not the working files of the source clone. Line-ending conversion by Git does not count as a modification.

With `--source`, pointing at a clone checked out at the recorded commit, the check also compares the lockfile with that commit. Use it in CI.

The check option is offline and checks that every managed local copy matches the lockfile and the **full resolved mandatory module set**. It does **not** check if a newer upstream version exists, run tests, or validate semantic compliance with rules.

## Updating older lockfiles

The lockfile schema is 3, which records the synced commit. Older lockfiles are **not accepted by `--check`**: move `ref` to a commit that writes schema 3, run sync and use the same commit in CI. Sync refuses an older commit.

## Java commit hook

The hook formats the staged Java files and compiles with Error Prone before each commit. It needs a Gradle project.

1. Add the Spotless and `net.ltgt.errorprone` plugins to `build.gradle`, then apply `java-format.gradle` and `java-analysis.gradle` from `gradle/standards/`.
2. Run `python tooling/hooks/install.py --repo PATH` from a clone of this repository. Each developer runs it once.
3. Format the whole code base once with `./gradlew spotlessApply`, in its own commit.
4. Commit `gradle/standards/`.
5. In CI, run `python .standards-tool/tooling/hooks/install.py --repo . --source .standards-tool --check`. `./gradlew build` already checks the formatting.

## Python commit hook

The hook formats the staged Python files with `ruff`, then runs `ruff check`, `mypy` and the comment check. It uses the project's `.venv`, or else the Python that runs the hook.

The style check uses Git's ignore rules. It checks tracked files and visible untracked files. Outside a Git checkout it scans the directory.

1. Select a Python profile in the manifest and run sync.
2. Install `ruff` and `mypy` into that Python, with pinned versions in `pyproject.toml`.
3. Run `python tooling/hooks/install.py --repo PATH` from a clone of this repository. Each developer runs it once.
4. Commit `.standards-hooks/`.
5. In CI, after installing the tools, run:

```bash
python .standards-tool/tooling/hooks/install.py --repo . --source .standards-tool --check
python .standards-hooks/pre_commit.py --all
```

`--all` checks every tracked file and changes none. `mypy` checks the targets in your settings, or `.` when they name none.

A project with both a Java and a Python profile gets both hooks.

## Version update

Change the ref if it is a commit and run sync. A project with a commit hook also runs `install.py` again and commits `.standards-hooks/` or `gradle/standards/`, or its CI check fails. Then review changed files, classify rule conflicts and open a consumer PR. Do not automatically roll out a standards change to all projects.

## Supported limitations

- Local project-specific rule overrides are documented and reviewed, not dynamically interpreted or merged into Markdown.
- No automatic rewriting of `AGENTS.md`/`CLAUDE.md` and no automatic code refactoring.
- Normative profile dependencies use explicit `<!-- standards-requires: path.md, ... -->` markers, resolved transitively from manifest roots. The resolver validates allowed paths, rejects dependency cycles, and hashes all resolved files. Ordinary informational Markdown links are not implicit dependencies.
- Standard updates are controlled by an explicit adoption PR; do not overwrite staged work or files outside `ai/standards/`.

## Profiles and commit hooks

- Select a root profile once, such as `profiles/flutter.md`. Everything it requires comes with it.
- `generic/commit-checks.md` describes what hooks must do. Sync copies that description and does not install hooks.
- Apply the rules to new work and record existing differences as approved exceptions.
