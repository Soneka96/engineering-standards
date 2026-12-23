# Agent instructions

For AI agents changing this repository. It holds shared defaults, not any project's product architecture.

Read [README.md](README.md) and [GOVERNANCE.md](GOVERNANCE.md) before changing rules.

- Follow [Writing rules](workflows/writing-rules.md) for every rule change.
- Follow [Documentation](workflows/documentation.md) for every other document and the changelog.
- Keep framework details in profiles and product decisions in consumer repositories.
- Do not silently strengthen a preference into a universal requirement.
- A change to a shared contract explains affected projects, compatibility, verification and rollout.
- Do not copy proprietary code or private customer details from source repositories.
- Test sync behaviour before changing tooling. Never rewrite a project's agent instructions automatically.
- Do not assume a project follows a standard until its manifest and local instructions say so.
- Batch approved changes into one commit per decision round.
- Use one task, branch and PR. Do not merge, tag or change other projects without the owner's approval.
