# ADR-0068–0071: Flutter ARB parity, semantic keys, StoreConnector equality and route access

**Status:** Accepted by owner, 2026-12-23.
**Scope:** Canonical Dart + Flutter application architecture.

## 068 — Mandatory ARB parity (option A)

All supported locales must contain matching translation keys and compatible ICU placeholders; enforce via an automated parity test/CI check. Translation changes update all enabled locales together. Platform-native permission/notification strings continue to use their platform localization mechanisms.

## 069 — Semantic camelCase translation keys (option B)

Use clear semantic `lowerCamelCase` ARB names such as `forgotPasswordTitle` and `invalidEmailError`. Do not mandate another codebase's prefixes or numerical suffix conventions; choose stable meaning/context names and preserve correct `@key` metadata and placeholders.

## 070 — StoreConnector distinct when ViewModel equality is complete (option A)

Use `distinct: true` only if all rendering-relevant values and state inputs captured by action callbacks are part of ViewModel Equatable props. Callback instances themselves remain excluded. Disable distinct when callback behavior could change without equality changing.

## 071 — Centralized AppRouteAccess policy (option A)

Keep a centrally auditable per-destination AppRouteAccess policy used by GoRouter guards and backed by verified feature-owned session/role state. Avoid duplicated route-builder permission decisions. Backend enforcement remains independently authoritative; all routes retain the previously approved comprehensive route testing.

## Consequences

The binding Flutter conventions are maintained in `profiles/flutter.md`. This is a standards-only update to the existing PR; consuming application code is unchanged and no PR was merged.
