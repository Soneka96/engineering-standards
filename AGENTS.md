# Agent instructions

For AI agents changing this repository. It holds shared defaults, not any project's product architecture.

@generic/answers.md

Read [README.md](README.md) and [GOVERNANCE.md](GOVERNANCE.md) before changing rules.

- Follow [Answers](generic/answers.md) for every message to the owner.
- Follow [Writing rules](generic/writing-rules.md) for every rule change.
- Follow [Documentation](generic/documentation.md) for every other document and the changelog.
- Write each rule once, in the highest [layer](profiles/README.md) where it is true. Product decisions stay in consumer repositories.
- Do not silently strengthen a preference into a universal requirement.
- A change to a shared contract explains affected projects, compatibility, verification and rollout.
- Do not copy proprietary code or private customer details from source repositories.
- Test sync behaviour before changing tooling. Never rewrite a project's agent instructions automatically.
- Do not assume a project follows a standard until its manifest and local instructions say so.
- Batch approved changes into one commit per decision round.
- Use one task, branch and PR. Do not merge, tag or change other projects without the owner's approval.
