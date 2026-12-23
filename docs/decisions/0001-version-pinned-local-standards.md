# ADR-0001: Version-pinned local standards

**Status:** Accepted (initial baseline, 2026-12-23)

## Context

Several repositories maintain overlapping engineering instructions in incompatible directory layouts. Agents may lack cross-repository access, and unpinned references risk changes during an active task.

## Decision

Maintain canonical standards here. Consumers opt in via a manifest pinned to a full commit SHA. A sync tool writes selected modules to `ai/standards/` and a lockfile; committed agent entry points in each project explicitly point to the local copies.

Project-owned architecture, permissions, framework choices and exceptions remain in the consumer repository. Local additions are never auto-overwritten. A tool update does not silently modify existing consumers.

## Alternatives

- Git submodules: reproducible but operationally awkward across heterogeneous AI tools.
- Remote-only links: easy to maintain but unreliable without network access or credentials.
- Manually copied files: self-contained but difficult to audit and update.

## Consequences

Updates require explicit sync/PR. The source commit and hashes are auditable. Generated files may add some repository size. Consumers must verify that agent tools actually read the entry points.
