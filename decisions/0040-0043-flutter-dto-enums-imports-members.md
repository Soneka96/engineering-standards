# ADR-0040–0043: Flutter DTOs, enums, import sorting and member ordering

**Status:** Accepted by owner, 2026-12-23.
**Scope:** Canonical Dart + Flutter application architecture.

## 040 — Use entities unless a DTO is genuinely needed (option B)

Default to the already approved domain Entity/data Model inheritance contract. Introduce an additional DTO only when a transfer or operation boundary materially differs, and keep data-only DTOs in data. No speculative doubling of Entity, Model and DTO for one contract. Domain Params and JSON generation decisions continue to apply.

## 041 — Enum absence only when valid (option B)

Do not add `none` to every enum automatically, despite another codebase's local convention. Include `none`/`unknown` only if it represents valid domain/integration semantics. Enums remain centrally located under the previously approved rule.

## 042 — Standard import sorter (option B)

Use the canonical import-sorting tool as authority, rather than imposing a separate manual import grouping standard. `import_sorter` is the current nominated Flutter sorter; tool versions/commands must be pinned in consuming repositories. Keep `dart format` for formatting, but do not assume it sorts imports. Replacement tooling requires shared approval.

## 043 — Group class members by responsibility/behavior (option C)

**Constructor fields must appear before the constructor** that uses or initializes them. Arrange remaining class members so related data and methods are cohesive and readable; do not require a separate visibility-first ordering. Narrow framework-specific constraints still apply if separately approved.

```dart
class UserService {
  final IUserRepository repository;
  UserService(this.repository);

  Future<UserEntity> fetch(int id) => repository.fetch(id);
}
```

## Consequences

Binding conventions live in `profiles/flutter.md`. This is a standards-only change; no application repositories, consumer manifests or existing PR merge state were modified.
