# ADR-0165: Entity shapes, pin verification, Java analysis and answers

**Status:** Accepted by owner, 2026-12-25.

| Topic | Decision | Why |
|---|---|---|
| Model inheritance | FLUTTER-042 holds it. CLEAN-009 only separates entities from serialization. | A Java record cannot extend a class. |
| Sync check | `--check --source` also compares the lockfile with the pinned commit. | Editing the copies and the lockfile together passed. |
| Agent answers | One shared rule file, in every profile. | The same answer shape in every project, not on one machine. |
| Java analysis | Error Prone, in a shared Gradle file that runs while compiling. | HOOK-005 requires analysis and none was named. |
