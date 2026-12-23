# ADR-0090–0103 — TypeScript frontend

**Status:** Partial acceptance by owner, 2026-12-23.

Accepted: 090B (separate application/content profiles; React can serve either), 091A (Redux Toolkit), 092A (OOP business layers, functional components), 093A (mandatory DI container), 096A (central theme and scoped styles), 097A (responsibility suffixes), 098A (typed entities and schema validation), 099A (central routing/access), 100A (central typed translations), 101A (Vitest, Testing Library, targeted browser tests), 102A (Prettier, ESLint, strict TS, automatic pre-commit formatting and analysis).

Pending: 094 request/state architecture; 095 UI library selection (review existing Soneka packages); 103 package manager. Owner questions about middleware dependency counts and Dart-like serialization are refinements requiring clarification, not additional mandates. Flutter DI remains unchanged.

Evidence: Elite Jet branch refactor/0001-01-soneka-libraries-integration at a97bf07 references @soneka/foundation, @soneka/theme and @soneka/ui 0.1.0, plus Zod. Package integration is evidence of use, not proof of package maturity.
