# Cross-stack audit — consistency, strict OOP and real ownership

**Status:** Initial findings superseded by approved ADR 0148–0157; sync tooling, real IPC fingerprint and consumer verification remain to be completed. Executable pre-commit hooks are deliberately reserved for later Claude work. Inspected canonical profiles as of 2026-12-23, alongside source code and design notes from DovahLink, FleetQR and Elite Jet. Prefer explicit, discoverable responsibilities even when a use-case class is initially thin; verbosity alone is **not** evidence of overengineering.

## Original findings (policy changes approved in ADR 0148–0157)

### 1. Flutter memoization conflicts with selector contract — HIGH

`profiles/flutter/redux.md` FLUTTER-012 forbids selectors' **mutable caching**, while FLUTTER-084 approves justified, simple memoization. A scoped pure memoizer outside selector class internals may be compatible, but the wording is ambiguous. Explicitly specify that memoization is allowed only as an implementation detail preserving selector purity and correct invalidation; forbid global mutable application-state caches. Put a concrete illustrative selector example in the Redux module. Avoid silently deleting either accepted rule.

### 2. Flutter vs React middleware DI — HIGH

Flutter FLUTTER-024 mandates constructor-injected middleware, but React REACT-002 permits typed service-locator resolution at the middleware boundary. This **is a deliberate distinction pending decision**, not evidence that either is automatically superior. Respect the user's preference for one middleware owner per feature. Compare:
(a) one feature middleware with injected typed dependencies,
(b) DI-composed middleware with operation collaborators,
(c) locator calls inside handlers. Assess testability, object scopes, constructor growth, code discovery and risk of hidden dependencies. Do not change Flutter without explicit approval.

### 3. Global use-case policy is weaker than approved stack-specific contracts — MEDIUM

`architecture/dependencies.md` ARCH-011 says use cases are only generally recommended unless a stack requires them. Flutter, React and the C# profile intentionally demand operation-specific use cases; TypeScript backend already has use cases. Document **operation-specific use cases as the preferred default across application stacks**, with platform-only native actions exempt. The universal rule must not force artificial one-method use cases for every SKSE callback or low-level API.

### 4. Feature-first layout is inconsistent in .NET presentation — MEDIUM

Java/NeoForge and React are explicitly feature-first within their runtime. C# DOTNET-001 currently requires API/Application/Core/Infrastructure as top-level conceptual/assembly boundaries. The user values `features/`, `shared/` and feature-contained responsibilities. Clarify conceptual dependency layers vs physical folder/assembly layout; compare feature-first project structure with separate assemblies, avoid conflating them. No silent break to approved C# Clean Architecture project dependency rule.

### 5. Datasource separation versus deliberate layering — MEDIUM

Flutter FLUTTER-005 requires repository and datasource for data-backed operations; TypeScript backend TSBACK-005 permits a Prisma repository to be the datasource adapter without redundant forwarding class. The difference is intentional but should be reviewed as a consistency preference rather than calling a strict interface/data separation 'wasteful'. Keep explicit repository interfaces and use cases. Distinguish an operation boundary from a pointless pass-through that adds no testability.

### 6. Reuse and dependency maturity verification — MEDIUM

React REACT-008 prioritizes the existing `@soneka/foundation`, `@soneka/theme`, `@soneka/ui` packages. Evidence of dependency integration in Elite Jet **does not verify API stability, security or adequacy**. Verify current package exports and tests before mandating them or rejecting a mature external package.

### 7. Standards distribution and tooling are incomplete — HIGH

`tooling/sync.py` currently distributes chosen Markdown paths explicitly, not transitive linked modules or executable hook scripts. Flutter profile is modular; consumers must enumerate its submodules manually. Implement safe dependency/profile selection and lock hashing, with tests. The approved cross-language autoformat+analyze pre-commit hooks still lack a tested runner/installer; do not claim readiness until verified in at least representative consumer repositories.

### 8. Backend failures and web response mapping — MEDIUM

TypeScript TSBACK-006 mandates typed Result/Either for expected failures; older FleetQR and Elite Jet examples include discriminated result classes and exceptions. Preserve the approved standard but provide verified mapping samples to HTTP statuses with tested error envelopes and role/tenant redaction. Avoid claiming historical behavior matches newly approved policy.

### 9. DovahLink IPC protocol versioning — HIGH

The current private `IpcFrameCodec` uses **installation ownership/lifetime proof rather than negotiated protocol version or an explicit equal-contract fingerprint**. A normative requirement for a 'versioned' IPC contract needs explicit definition: package-bound lockstep compatibility may be appropriate, but passing raw internal C++ objects is not. Decide whether independent binary compatibility is required, then specify tests for mismatched versions.

## Preserve as deliberate design choices

- One use case per business operation when an application stack establishes that contract.
- Feature-owned Redux state, actions, reducers, middleware, selectors and ViewModels.
- Separate request/response DTOs in approved C# stack.
- Strict explicit OOP composition and boundaries, not class count minimization.
- Unified automated format/analyze checks with independently enforced CI.

## Recommended sequence

1. Resolve the high-impact policy contradictions (memoization, DI, IPC compatibility, feature-first .NET layout).
2. Build the **actual** verified shared hook runner/installer with partial staging safeguards and per-stack adapters.
3. Improve modular profile synchronization and its tests.
4. Perform one testable adoption pilot (e.g. Flutter + TypeScript/Java), run checks, then request owner review before merging.
