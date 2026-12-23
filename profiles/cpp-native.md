# C++ / native host integration — provisional

This profile is separate from the [canonical C# / ASP.NET Core profile](dotnet-aspnetcore.md). Its detailed rules remain under review.

- Keep application/domain behavior independent of process-specific transport, UI and native host callbacks.
- Explicitly own IPC and network identity, serialization, bounds, authentication, retries, ordering and disconnect behavior.
- Native event/game-thread code should be bounded and nonblocking. Perform expensive work in an appropriate host process or worker with a validated handoff.
- Prefer typed contracts across C# and C++ boundaries, with fixtures testing cross-language compatibility.
- Do not expose mutable internals or acquire collaborating services ad hoc inside business operations; use clear composition and lifecycle ownership.
- Project architecture defines whether code runs in-proc/out-of-proc, protocol versions and platform compatibility. Never transplant one project's native topology into another.
