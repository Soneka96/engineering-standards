# ADR-0020–0023: Flutter mocks, widget keys, dependency injection and test placement

**Status:** Accepted by owner, 2026-12-23.
**Scope:** Canonical Dart + Flutter application architecture.

## 020 — Mocktail as the standard (option A)

Use Mocktail for dependency mocking. Define `Mock` implementations of interfaces and `Fake` for required typed fallback values. Avoid manual stubs as the alternative to Mocktail. Simple deterministic values or fixtures need not be mocked. Keep tests focused on meaningful observable behavior.

## 021 — Keys for every interactive element (option A)

All authored interactive widgets receive stable, meaningful keys, including buttons, inputs, switches, selection controls and interactive list entries. Prefer descriptive kebab-case and stable item IDs, not volatile indices. A non-interactive widget can also receive a key when test selection requires stable identity. Keys complement, rather than replace, accessibility semantics.

## 022 — Constructor injection for logic, limited GetIt in widgets (option B)

Constructor-inject use cases, repositories, middleware and other business collaborators. Restrict in-widget GetIt lookup to explicitly appropriate, stateless, UI-owned/lifecycle support helpers, as seen in the external Flutter architecture. Widgets and ViewModels do not retrieve data-layer objects or use cases from GetIt; route business effects through Redux.

## 023 — Mirrored unit tests and separate integration suites (option B)

Mirror production source paths under `test/`, retaining explicit source suffixes and adding `_test.dart`. Put integration/E2E flows in clearly separate integration-oriented suites, e.g. `integration_test/`, to avoid confusion about what each test proves. General test safety requirements still apply.

## Status and migration

The central Flutter profile defines the binding rules. No consumer repository or source code is changed by this standards decision. Remaining detailed test choices still require owner review.
