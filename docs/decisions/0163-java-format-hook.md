# ADR-0163: Java format hook

**Status:** Accepted by owner, 2026-12-24.

| Topic | Decision | Why |
|---|---|---|
| Formatter | `google-java-format`, AOSP mode, run by Spotless. | No style settings to keep, and it indents with four spaces. |
| Hook | It formats the staged files and blocks a commit when a staged file also has unstaged changes. | Partial staging is never changed. |
| Analysis | The hook compiles. Tests stay in CI. | A commit stays quick. |
