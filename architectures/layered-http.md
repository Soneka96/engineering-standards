# Layered HTTP backend

How a backend that serves HTTP is layered.

<!-- standards-requires: generic/http.md, generic/style.md, architectures/clean.md -->

**HTTP-001 — Controller, service, use case, repository (MUST).**
- A request goes through controller → feature service → use case → repository interface → data repository → datasource.
- Each feature with an API has one service that its controller calls, even when it only forwards.
- The service owns orchestration, caching and composition, and does not repeat domain rules.
- Create no service for a feature without API behavior.

**HTTP-002 — Controllers only speak HTTP (MUST).**
- A controller owns its resource's endpoints, request validation, result translation and response mapping.
- It delegates business work to the feature service and never persists.
- Do not repeat business logic in controllers or services.
- Register routes centrally and document endpoints declaratively.

**HTTP-003 — Failures map to responses in one place (MUST).**
- Use cases return typed results and never return HTTP responses or status codes.
- One central mapping turns failures into responses and never exposes raw exception messages.
