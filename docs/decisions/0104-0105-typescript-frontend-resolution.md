# ADR-0104–0105 — TypeScript frontend resolution

**Status:** Accepted by owner, 2026-12-23.

093/104: One middleware per feature; typed service locator historically permitted at middleware boundaries (**superseded by ADR 149**, composition-time handler injection), explicit constructor injection elsewhere in business layers. 094: Mirror Flutter's middleware → use case → repository → datasource architecture and feature state organization. 095: Prefer existing Soneka packages and improve them when justified. 103: npm by default. 105: Model fromJson/toJson API with Zod validation at external boundaries.

Historical 093/104 exception was superseded by ADR 149. React and Flutter use one registered middleware per feature with typed operation-handler collaborators wired at composition time; no business-time service lookups. Concrete DI implementation and package capability verification remain pending.
