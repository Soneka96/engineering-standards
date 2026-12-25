# C#

Only what C# does differently.

<!-- standards-requires: generic/style.md, generic/testing.md, generic/commit-checks.md -->

**CS-001 — Naming (MUST).**
- Private fields use underscore + camelCase, e.g. `_repository`, `_logger`.
- Public types and properties use ordinary .NET PascalCase.
- Async methods end in `Async`.
- Project naming that predates adoption can be recorded as an exception.
- An interface is named `I<Name>`.

**CS-002 — Use case input (MUST).**
- A use case takes a request DTO, returns a response DTO and exposes `ExecuteAsync(request)`.
- DTOs are validated contracts without business rules.
- One use case owns one primary operation.

**CS-003 — xUnit and Moq (MUST).**
- Use xUnit and Moq, in `<Subject>Tests.cs` files.
- Test repository persistence with a real provider when it matters, not only mocked EF Core.
- Test controllers, use cases and repositories, including negative paths.

**CS-004 — Format and analyzers (MUST).**
- The hook runs `dotnet format` on staged C# files, then analyzers and build checks.
- Use cross-platform tooling.
