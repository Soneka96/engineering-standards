# Verification standards

**TEST-001 — Behavior first (MUST).** Assert observable requirements and meaningful failure cases; do not use implementation snapshots as a substitute.

**TEST-002 — Correct level (MUST).** Unit tests verify pure rules, integration tests verify boundaries, and real runtime tests verify framework-specific behavior. Passing tests at one level do not imply validation of others.

**TEST-003 — Deterministic fixtures (MUST).** Fix seeds, clocks, input order and environment as appropriate. Do not make flaky assertions about probabilistic distributions or live services.

**TEST-004 — Negative paths (MUST).** Test invalid input, authorization failures, missing dependencies, recovery, cancellation and restart where within scope.

**TEST-005 — Verification report (MUST).** Name commands, environment and outcomes. Describe unrun tests and unverified assumptions. Never present simulated observations as measured performance.

**TEST-006 — Performance (MUST).** Performance measurements cover meaningful endpoint or user-visible latency and resource usage, not only isolated helper timings. Compare equivalent workloads and avoid unsupported projections.
