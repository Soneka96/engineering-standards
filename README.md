# Engineering Standards

Versioned engineering architecture, conventions, workflows, and AI-agent instructions shared across projects.

**Status:** Initial baseline. Adoption is opt-in and version-pinned; no consumer repository is automatically modified.

## Why this repository exists

Projects should reuse deliberate architecture and engineering decisions, not independently reinvent them or quietly drift. The shared baseline defines general principles, feature and dependency boundaries, language/framework profiles, development workflows, and verification standards. Product-specific requirements, exact directory layout, security contracts, and approved exceptions stay in each project.

## Read the rules

| Area | Entry point |
| --- | --- |
| Architecture | [Architecture](architecture/README.md) |
| Engineering principles | [Principles](principles/engineering.md) |
| Language/framework profiles | [Profiles](profiles/README.md) |
| Branches and PRs | [Git workflow](workflows/git.md) |
| Implementation and review | [Implementation](workflows/implementation.md) |
| Testing | [Verification](testing/verification.md) |
| Rule authority and exceptions | [Governance](GOVERNANCE.md) |
| Documentation and changelogs | [Documentation](workflows/documentation.md) |
| Writing rules | [Writing rules](workflows/writing-rules.md) |
| Why a rule exists, and profile status | [Decisions](decisions/README.md) |
| Existing-project rollout | [Adoption](docs/adoption.md) |

## Rule model

- **Shared invariant:** Generally applicable engineering requirement, with a stable rule ID.
- **Profile:** A stack-specific default; adopt only relevant profiles.
- **Project rule:** Local product, infrastructure, build, and system architecture decisions.
- **Exception:** An explicit, documented deviation from an overridable shared rule, with an owner and rationale.
- **Decision record:** An accepted choice (or trade-off) that prevents rediscovery of the same architecture question.

No universal architecture should require every repository to use Redux, Clean Architecture folders, a service layer, a particular ORM, or the same build tools.

## Adopting in a repository

1. Read [docs/adoption.md](docs/adoption.md) and select the needed modules.
2. Add a `.engineering-standards.json` manifest pinned to a stable version/commit.
3. Run `python tooling/sync.py --repo /path/to/consumer --source /path/to/engineering-standards` (or omit `--source` to fetch the pinned public ref with Git).
4. Keep local `AGENTS.md`, `CLAUDE.md`, product architecture and exceptions in that consumer; make agent entry points explicitly reference synced files.
5. Commit generated `ai/standards/` files and run `python tooling/sync.py --repo /path/to/consumer --check` in CI.

The sync tool does not silently edit existing agent entry points, application architecture, or code. Every migration requires review.

## Origins and confidentiality

The initial baseline was synthesized from engineering practices observed in real projects. It is not a verbatim copy of proprietary project rules. It intentionally excludes customer data, business details, secrets, and project-specific infrastructure.

## Licensing

MIT; see [LICENSE](LICENSE). Contributions to shared standards require a reviewed decision and testable rationale.
