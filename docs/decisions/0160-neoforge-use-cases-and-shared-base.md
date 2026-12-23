# ADR-0160: NeoForge use cases and a shared base

**Status:** Accepted by owner, 2026-12-23.
**Supersedes:** for NeoForge only, the use case for every business operation in 0158.

| Topic | Decision | Why |
|---|---|---|
| NeoForge use cases | Only multi-step operations get their own class. State decisions live on the object. | In a mod, many operations are calls to the game, and a wrapper adds no test. |
| Shared base | Every stack profile includes `profiles/base.md`. | Choosing a profile must not leave out documentation, Git or testing rules. |
| Decision records | They live in `docs/decisions/`. | The repository follows its own layout rules. |
