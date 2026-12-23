# Engineering principles

**ENG-001 — Smallest complete correct solution (MUST).**
- Inspect the actual code, accepted requirements, tests and platform behavior first.
- Solve today's observable need.
- Do not add speculative layers, abstractions, dependencies or migrations.
- Simplicity never excuses missing security, reliability or meaningful tests.

**ENG-002 — Canonical capability ownership (MUST).** An operation has one authoritative implementation per actual semantic contract. Reuse typed parameters to vary role, scope or presentation rather than cloning business logic; separate operations when security, lifecycle or behavior differs.

**ENG-003 — Encapsulation and composition (MUST).**
- Use cohesive types with explicit dependencies, invariant-preserving operations and minimal mutable exposure.
- For behavioral reuse, use composition rather than inheritance.
- Inheritance for a data-model/domain-entity contract defined by a stack profile is valid and does not justify inheritance elsewhere.
- Interfaces exist for meaningful contracts, not only to mock a class.

**ENG-004 — No silent architecture drift (MUST).**
- Approved architecture and rule documents determine intent.
- Nonconforming existing code is not precedent.
- A materially different pattern requires an explicit design decision before implementation.
- Only a maintainer approves an exception to a rule. An agent may draft one but never marks it approved.

**ENG-005 — Appropriate change scope (MUST).** Each task includes complete production behavior, tests, wiring and docs. Remove newly orphaned code. Do not mix unrelated cleanup into a feature PR.

**ENG-006 — Honest evidence (MUST).** Differentiate inspection, unit tests, integration tests, actual runtime validation and production behavior. Do not claim checks that were not run.

**ENG-007 — Protect data (MUST).** Do not expose secrets, identity, customer data or private files. Destructive migrations and changes to real persisted state require explicit approval, even in pre-release software.

**ENG-008 — Compatibility policy (MUST).**
- The project documents supported versions and migration obligations.
- Pre-1.0 does not automatically authorize destruction of existing saved data.
- When an approved breaking change is permissible, remove superseded contracts instead of adding unneeded dual support.

**ENG-009 — Explicit semantics (MUST).** Use precise types, actionable errors, deterministic behavior where required and clear operation/lifecycle ownership. Do not create generic Utils/Common dumping grounds.

**ENG-010 — One rule per responsibility (MUST).**
- Keep common method, naming, formatting, documentation and general class conventions in the most relevant existing general or language-wide guide.
- A domain, data, presentation or framework guide adds rules only when that responsibility actually differs.
- Link to the shared rule; do not duplicate it or add a `methods.md` just to isolate a few lines.
- Do not proliferate documents for every method or class kind.

**ENG-011 — Never silence a failing check (MUST).**
- An agent does not skip, delete or weaken a test, suppress a lint, analyzer or compiler finding, or bypass a hook to make a check pass.
- When it cannot fix the problem, it reports the failure and what it knows about the cause, and asks the developer.
- Only the developer decides to suppress, after understanding why.

**ENG-012 — Judgement words (MUST).** These words mean the following in every rule.

| Word | Meaning |
| --- | --- |
| prefer, favor, avoid | Follow it. To do otherwise, state the reason in the change description; no approved exception is needed. |
| relevant, appropriate, when needed | Applies when the changed code has the thing the rule names. |
| meaningful test, behavior or contract | It can break, and a user or caller would notice. |
| meaningful name, key or comment | It says what the thing is or does, not only its type or position. |
| justified, proven | The change description names the reason or the evidence. |
| cohesive | Serves one responsibility. |
| material | Changes what a user or caller observes. |
| trivial | Has no branching, transformation or rule of its own. |
