# ADR-0148–0157 — Approved cross-stack consistency corrections

**Status:** Accepted by owner, 2026-12-23. Supersedes any conflicting earlier rules; keep earlier ADRs as historical evidence.

| Decision | Approved policy |
|---|---|
| 148A | Pure Flutter selectors with only small deterministic, input-keyed memoization; no global mutable caching. |
| 149C | Exactly one **registered** middleware per Redux feature coordinating multiple typed operation-handler classes, injected at composition time; each handler invokes its dedicated domain use case. Supersedes React 093/104 runtime service-location exception. |
| 150A | One typed use-case class for every application business operation, including thin CRUD. UI-only and native low-level mechanics exempt. |
| 151A | Four .NET Clean Architecture projects, each internally feature-first. |
| 152A | Separate domain repository interface, data repository and datasource for each *actual* external source in every data-backed application feature. Supersedes TSBACK-005 optional datasource exemption. |
| 153A | Evaluate Soneka packages first, verify maturity, compare external alternatives and select best fit, not automatically internal. |
| 154A | Manifest profile roots resolve mandatory linked normative modules transitively, rejecting unsafe paths/cycles and hashing resolved files. Informational hyperlinks are not implicit dependencies. |
| 155A | Shared typed Failures/Result/Either for expected backend outcomes and centralized safe HTTP translation to native status/error envelope. |
| 156A | Package-bound DovahLink host↔adapter IPC, with **matching explicit contract fingerprint** prior to application traffic. Existing ownership proof is insufficient. |
| 157A | Hook contract frozen; executable automatic pre-commit runner, installer, adapters and tests deferred to a **later Claude model/session**. |

Preserve strict discoverable OOP, clear source/repository layers and consistent operation-specific use cases even when initially thin. Avoid hidden dependency lookup and duplicated authority rather than counting classes.

Only standards changes and sync policy are authorized in this round: no edits to consumer code, no executable pre-commit hooks, and no PR merge.
