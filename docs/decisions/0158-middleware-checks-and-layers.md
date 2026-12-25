# ADR-0158: Direct middleware, unsilenced checks and required layers

**Status:** Accepted by owner, 2026-12-23.
**Supersedes:** the operation-handler classes of 149, the optional TypeScript service of 0106, and the "meaningful behavior" condition for C++ use cases.

| Topic | Decision | Why |
|---|---|---|
| Redux middleware | It calls use cases directly and processes the result. No handler classes. | A separate handler added a layer that did nothing of its own. |
| Publishing | The task or skill decides how far an agent goes. | Small controlled work and large automated work need different limits. |
| Failing checks | An agent never silences one; it asks the developer. | The cause has to be understood first. |
| Exceptions | Only a maintainer approves them. | |
| Unexpected errors | The operation is marked failed, logged and rethrown. | Nothing may stay loading. |
| Middleware tests | One group per action. | |
| Use cases | Every business operation in every stack; package and helper calls need none. | Same shape as Flutter everywhere. |
| TypeScript service | Always present. | Predictable layers. |
