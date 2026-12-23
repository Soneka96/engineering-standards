# Shared automatic commit verification

**HOOK-001 — Shared, version-pinned hooks (MUST).** Provide reusable, version-pinned commit-hook configurations per supported language/stack from this standards repository. Consumers opt in explicitly; hooks automatically format relevant source and run static analysis before commit. CI independently checks the same contracts; hooks are not a security boundary.

**HOOK-002 — Safe handling of staged work (MUST).** Preserve unstaged changes and partial staging. Never silently stage unrelated files, create recursive commits or overwrite consumer hooks. If safe automatic formatting cannot be performed, block the commit with actionable instructions. Analysis failures block commits; missing required tooling must be reported.

**HOOK-003 — Language adapters separate from the runner (MUST).** Keep language-specific commands and configuration separate from the shared runner. Flutter uses Dart formatting and Flutter analysis; TypeScript uses Prettier, ESLint and strict type checking; C# / ASP.NET Core uses dotnet format and analyzers/build checks; Java / NeoForge uses one centrally selected Gradle-compatible formatter and Java analysis/test checks. Other stack adapters require their approved tooling. No adapter invokes git commit automatically. Tests and integration checks remain risk-based CI gates.

**HOOK-004 — Verified installation only (MUST).** Markdown synchronization does not install hooks. Executable hook distribution needs its own tested, explicit mechanism. Do not claim hooks are active in a consumer until they are installed and verified there.
