# ADR-0161: Java rules, review rules and mod errors

**Status:** Accepted by owner, 2026-12-24.
**Supersedes:** for NeoForge only, rethrowing every unexpected error in ARCH-022.

| Topic | Decision | Why |
|---|---|---|
| Java | Style and testing rules live in `languages/java.md`. | They apply to any Java code, not only to mods. |
| Review | Review rules live in `generic/review.md` and every profile lists them. | Every project reviews changes the same way. |
| Mod errors | A NeoForge mod logs errors from other mods and pack content, and keeps running. | One broken entity must not stop a server. |
| Published API | An API package keeps its name when a mod moves to feature folders. | Renaming it breaks mods compiled against it. |
