# Agent instructions — engineering-standards

Read README.md and GOVERNANCE.md before modifying rules. This repository defines *shared* defaults, not any project's product architecture. Treat local consumer architecture and explicitly approved exceptions as distinct layers.

- Follow [Writing rules](workflows/writing-rules.md) for every rule change.
- Batch approved changes into one commit per decision round, not one commit per line or file.
- Keep framework-specific details in profiles, and product decisions in consumer repositories.
- Do not silently strengthen a preference into a universal requirement.
- A change to a shared contract must explain affected consumers, compatibility, verification and rollout.
- Do not copy proprietary implementation or private customer details from source repositories.
- Test sync/validation behavior before changing tooling. Never rewrite a consumer's root agent instructions automatically.
- Use one task/branch/PR; do not merge, publish a tag or modify consumers without owner approval.
