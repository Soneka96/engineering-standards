# ADR-0036–0039: Flutter test naming, meaningful scope, setup and widget contracts

**Status:** Accepted by owner, 2026-12-23.
**Scope:** Canonical Dart + Flutter application architecture.

## 036 — FleetQR exact naming (option A)

Use FleetQR's detailed naming format for method, ViewModel, action/middleware/reducer and widget composition/interactions/accessibility test groups. Behavioral group labels end with "behaves correctly"; include the literal tested method/action and independently meaningful result in test descriptions. Use "with the correct parameters" for verifying relevant exact arguments/payloads. Keep no nested groups, as previously approved.

## 037 — Directly test only meaningful behavior (option B)

Test independently owned logic, useful transformations, and contract boundaries; don't demand isolated test files for trivial entities, Params, getters, equality or mechanical copying. JSON model conversions still warrant meaningful round-trip/boundary tests, notably with inherited model properties. Existing source-mirroring applies when a test exists.

## 038 — Share test setup when genuinely common (option B)

Keep setup common to all groups at `main()` scope and group-specific setup inside its group. Tear down real resources appropriately. Use minimal file-local widget pump/build helpers where needed; avoid speculative centralized test harnesses.

## 039 — Observable widget behavior and important contracts (option B)

Cover meaningful interactions, visibility, states, accessibility and custom composition when it protects real behavior. Do not test incidental framework wrappers/boilerplate. Pixel golden snapshots are optional for specific stable visual contracts, not the default.

## Implementation

Binding conventions live in `profiles/flutter.md`. This is a standards-only change; no consumer repositories were modified. Remaining fine-grained FleetQR or another codebase testing rules are not adopted without individual approval.
