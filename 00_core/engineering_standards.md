# Engineering Standards — Global Baseline

## Purpose
Language-agnostic baseline that every generated artifact must satisfy.

## Principles
- **SOLID** — single responsibility, open/closed, Liskov substitution, interface segregation, dependency inversion.
- **DRY** — one authoritative definition per concept; no copy-paste logic.
- **KISS** — simplest design that meets the acceptance criteria.
- **YAGNI** — no speculative abstraction for unrequested features.
- **Composition over inheritance** unless a domain model genuinely is-a.
- **Explicit over implicit** — no hidden side effects, no magic globals.

## Modularity
- One module = one responsibility; public surface is minimal.
- Dependencies point inward toward domain logic (hexagonal/clean boundaries).
- No cyclic dependencies between modules.
- Files under ~300 lines; split by cohesion, not by type.

## Error Handling Contract
- Every failure path is explicit: either returned, propagated, or handled — never swallowed.
- No silent catch-and-ignore; no empty handlers.
- Error messages include: what failed, where, and enough context to reproduce.
- Distinguish recoverable errors from programmer errors; recoverable errors return structured results, programmer errors fail fast.
- Never leak internal stack traces, file paths, or secrets to end users.

## Security by Default
- Validate and sanitize all external input at trust boundaries (forms, APIs, files, env).
- Never hardcode secrets; inject via environment or a secret manager.
- Least privilege for all credentials, service accounts, and filesystem access.
- Parameterized queries only; no string-built queries.
- Output encoding on every rendered external value (XSS defense).
- Authentication and authorization checked server-side on every request path.
- Sensitive data encrypted in transit and at rest; passwords hashed with a modern adaptive algorithm.
- Dependency audit before adding any third-party package; pin versions.

## API & Interface Discipline
- Contracts are explicit: types, schemas, error shapes.
- Backward compatibility unless a breaking change is approved in `PLAN.md`.
- Idempotent operations for anything that can be retried.
- Versioning strategy defined before the first public release.

## Observability
- Structured logs with correlation IDs across request/event paths.
- No secrets or personal data in logs.
- Health endpoints for long-running services.

## Testing Baseline
- New behavior ships with at least one automated test.
- Tests are deterministic; no reliance on wall-clock or network unless explicitly marked integration.
- Regression test added for every fixed bug.

## Documentation
- Public interfaces documented at the definition site.
- Architecture decisions recorded in `PLAN.md`, not buried in comments.
- No commented-out dead code; delete instead.

## Compliance Checklist (per deliverable)
- [ ] SOLID/DRY/KISS respected
- [ ] Explicit error paths
- [ ] Input validation at boundaries
- [ ] No hardcoded secrets
- [ ] Tests added or updated
- [ ] No file over the modular limit
