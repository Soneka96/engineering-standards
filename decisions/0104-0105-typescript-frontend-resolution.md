# ADR-0104–0105 — TypeScript frontend resolution

**Status:** Accepted by owner, 2026-12-23.

093/104: One middleware per feature; typed service locator permitted at middleware boundaries, explicit constructor injection elsewhere in business layers. 094: Mirror Flutter's middleware → use case → repository → datasource architecture and feature state organization. 095: Prefer existing Soneka packages and improve them when justified. 103: npm by default. 105: Model fromJson/toJson API with Zod validation at external boundaries.

The approved exception to constructor-only middleware resolution is recorded for React. Whether to apply it to Flutter's existing stricter rule is a separate explicit reconciliation decision; no Flutter rule is silently superseded. Concrete DI implementation and package capability verification remain pending.
