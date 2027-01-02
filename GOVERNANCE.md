# Rule authority and governance

## Precedence and scope

1. Safety, legal, privacy and system-specific security invariants cannot be relaxed by an ordinary override.
2. The consumer's explicitly approved product and system contracts determine *what* the system must do.
3. Shared standards determine default engineering *how*, within their declared scope.
4. A more specific rule overrides a more general one: framework over architecture, over language, over generic. It names the rule it overrides. A domain rule governs the design of content and overrides no code rule.
5. A project may add local requirements and documented exceptions to **overridable** shared rules. A local exception must identify rule ID, owner, reason and scope.

If a conflict remains, do not guess a winner: document it and obtain maintainer approval. Existing code, passing tests or AI preference are not approval to change a rule.

## Rule vocabulary

- **MUST**: required within the standard's stated scope.
- Every shared rule is **MUST**. A project deviates only through a written, approved exception (see Exceptions).
- Judgement words such as "prefer" and "relevant" are defined in ENG-012.
- Stable IDs are a document's prefix plus a number, such as `ENG-001` or `FLUTTER-015`.
- Rule files follow [Writing rules](generic/writing-rules.md); history goes in `docs/decisions/`.

## Exceptions

A consumer stores its exceptions at `ai/project/exceptions.md` or a linked local ADR. Each exception records:

- Rule ID and exact changed behavior.
- Why the default does not fit this project.
- Affected code and environments.
- The maintainer's approval, quoted, and its date.
- Revisit condition, if any.

No blanket `ignore all` policy; exceptions must be specific.

## Changes and releases

- Propose changes with evidence from one or more real projects.
- Deduplicate rules; put shared behavior in one home and refer to it elsewhere.
- Review implications for every applicable profile.
- Use a pull request with documentation, tooling tests and migration notes.
- Publish immutable releases/tags only after review. Version tags are discovery labels.
- A consumer's manifest names a commit or a branch. Its lockfile records the exact commit synced, and CI verifies against that commit.
- Changing a rule does not retroactively change consumers. Consumer updates are explicit PRs.

## Decision records

Shared ADRs capture generally reusable decisions and alternatives. Local ADRs record product-specific choices. An experiment in one project does not become a universal policy until accepted centrally.
