# User interfaces

Rules for any code that has a user interface.

<!-- standards-requires: generic/engineering.md -->

**UI-001 — All visible text is translated (MUST).**
- Every user-visible text comes from a central translation catalog, also in a single-language app.
- Every supported locale has the same keys and placeholders.
- Author complete sentences in the catalog. Do not build them by joining pieces in code.

**UI-002 — Theme first (MUST).**
- Colors, typography and component styles come from one central theme.
- Override locally only for an exceptional presentation need.
- Do not duplicate visual tokens.

**UI-003 — Central routes and access policy (MUST).**
- Declare routes and access rules in one central place.
- A client route guard never replaces authorization on the server.

**UI-004 — Responsive by default (MUST).**
- Share screen behavior and adapt the layout to the space available.
- Separate platform layouts only when requirements differ materially.

**UI-005 — Native components first (MUST).**
- Prefer the framework's components and theming.
- Extract a custom component for reusable behavior or a visual contract, not as a blanket wrapper.
