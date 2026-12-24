# Content site

How a content website differs from an application.

**SITE-001 — Content sites have their own architecture (MUST).**
- Content websites have an architecture separate from stateful applications.
- React is permitted for static/content-first websites; using React does not make Redux mandatory.
- Do not require Astro or a framework migration.
- Choose rendering and deployment by actual content requirements.

Apply [shared TypeScript conventions](../languages/typescript.md).
