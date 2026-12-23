# Shared automatic commit verification

**HOOK-001 (MUST).** Provide reusable, version-pinned commit-hook configurations per supported language/stack from this standards repository. Consumers opt in explicitly; hooks automatically format relevant source and run static analysis before commit. CI independently checks the same contracts; hooks are not a security boundary.

**HOOK-002 (MUST).** Preserve unstaged changes and partial staging. Never silently stage unrelated files, create recursive commits or overwrite consumer hooks. If safe automatic formatting cannot be performed, block the commit with actionable instructions. Analysis failures block commits; missing required tooling must be reported.

**HOOK-003 (MUST).** Keep language-specific commands and configuration separate from the shared runner. Flutter uses Dart formatting and Flutter analysis; TypeScript uses Prettier, ESLint and strict type checking; C# / ASP.NET Core uses dotnet format and analyzers/build checks; Java / NeoForge uses one centrally selected Gradle-compatible formatter and Java analysis/test checks; C++ uses CMake, clang-format and clang-tidy or suitable platform analysis. Other stack adapters require their approved tooling. No adapter invokes git commit automatically. Tests and integration checks remain risk-based CI gates.

**Implementation status:** Contract approved; reusable runner, installer, adapters and tests are pending. Existing sync distributes Markdown only; executable hook distribution needs a separately tested explicit mechanism. Do not claim hooks are active in consumers until installed and verified.
