# ADR-0118–0127 — C# and ASP.NET Core

**Status:** Accepted by owner, 2026-12-23.

| Decision | Approved |
|---|---|
| 118A | Clean Architecture API → Application → Core, Infrastructure implements contracts. |
| 119A | A dedicated request DTO and response DTO for every business use case. |
| 120A | EF Core through repository interfaces. |
| 121B | Built-in ASP.NET Core DI and constructor injection. |
| 122A | Declarative attributes/policies plus resource authorization. |
| 123A | One API service per implemented feature. |
| 124B | Underscore camelCase private fields (`_repository`). |
| 125A | Chronological class sections, with **new members appended to the end of their own section**. |
| 126A | xUnit + Moq and meaningful source-mirrored behavioral tests. |
| 127 custom | Automatic pre-commit formatting plus static analysis/build verification, with independent CI. **No automatic git commits**. |

See the [canonical ASP.NET Core profile](../../profiles/dotnet-aspnetcore.md) and [shared hook requirements](../../workflows/commit-hooks.md).

Existing codebases are sources of examples, not a requirement to copy project-specific names, security endpoints or historical implementation details. Implementation of executable cross-language pre-commit hooks, real runtime checks and consumer adoption remain separate work. PR #1 stays unmerged.
