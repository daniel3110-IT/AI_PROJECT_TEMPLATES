# Infrastructure as Code — Terraform & OpenTofu

## Purpose
Abstract rules for safe, reproducible, modular infrastructure management.

## State Management
- Remote state with locking (no local state in shared environments).
- One state per environment and per blast-radius boundary; smaller states = smaller blast radius.
- State backends versioned and access-controlled; encryption at rest.
- No manual edits to state; import and move operations via tooling only.

## Module Design
- Modules are single-purpose with explicit input/output contracts.
- Version-pinned module references; no floating latest.
- No environment conditionals inside modules; environment differences injected via inputs.
- Root modules per environment compose reusable child modules.
- Outputs expose only what downstream consumers need.

## Environment Separation
- Separate workspaces or directories per environment; prod isolated from non-prod.
- Identical module composition across environments; only inputs differ.
- No cross-environment references in production paths.

## Drift & Change Safety
- Drift detection scheduled; alerts on divergence.
- Plan output reviewed before apply in shared environments; CI-enforced plan review.
- Protect stateful resources from accidental deletion (prevent-destroy guards).
- Immutable infrastructure: replace over mutate where feasible; recreate rather than patch.

## Secrets
- No secrets in code or state where avoidable; inject from secret managers at apply/runtime.
- Sensitive outputs marked; state encryption enabled.
- Credentials short-lived and least-privilege.

## Provider & Version Hygiene
- Provider versions pinned; lock file committed.
- Upgrade providers in dedicated changes with plan review.

## Checklist
- [ ] Remote state + locking
- [ ] State boundaries = blast radius
- [ ] Modules pinned and contract-driven
- [ ] Plan review in CI
- [ ] Secrets injected, not embedded
- [ ] Drift detection active
