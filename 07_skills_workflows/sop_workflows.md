# SOP Workflows — Reusable Execution Procedures

## Root-Cause Debugging
1. Reproduce deterministically; capture exact steps and environment.
2. Minimize the repro until the trigger is isolated.
3. Form one hypothesis; test it with the cheapest discriminating observation.
4. Bisect history or inputs to localize the change.
5. Fix the cause, not the symptom; add a regression test.
6. Verify the fix against the original repro and the full affected path.
7. Log: symptom, root cause, fix, prevention.

## Safe Refactoring
1. Establish a green baseline (tests passing) before touching code.
2. Small steps: one refactor per change; commit-sized units.
3. Behavior-preserving moves: rename, extract, inline, move — never mix with feature changes.
4. Run tests after every step; revert immediately on red.
5. Update call sites exhaustively; compiler/type checks as the safety net.
6. Delete dead code; no commented-out remnants.

## OWASP Security Hardening
1. Map the attack surface: inputs, auth boundaries, secrets, dependencies.
2. Input validation at every trust boundary; allowlist over blocklist.
3. Authentication: modern hashing for passwords, MFA where feasible, secure session management.
4. Authorization: server-side checks on every request; deny by default.
5. Injection defense: parameterized queries, output encoding, safe deserialization.
6. Secrets: injected, rotated, never logged; least-privilege credentials.
7. Dependencies: audit, pin, patch cadence defined.
8. Headers/TLS: security headers, HSTS, modern TLS only.
9. Log security events; never log sensitive data.
10. Verify with automated scanning in CI.

## API Versioning
1. Version from day one (path or header strategy — one per API, documented).
2. Additive changes preferred; breaking changes require a new version.
3. Deprecation policy: announce, sunset window, migration guide.
4. Contract tests pin the public surface; CI fails on unintended breaks.
5. Document changelog per version.

## Cross-Platform Packaging & Auto-Updates
1. Deterministic builds; pinned toolchains.
2. Sign every artifact; verify signatures in CI and at install.
3. Auto-update: signed manifests, staged rollouts, rollback path.
4. Test on clean machines per OS; document prerequisites.
5. Version scheme consistent across platforms; release notes generated.

## Automated Testing
1. Test pyramid: many unit, fewer integration, few end-to-end.
2. Deterministic tests: no wall-clock, network, or order dependence without explicit marking.
3. Every bug fix ships with a regression test.
4. CI gates: lint, type check, tests, build — in that order, cheapest first.
5. Coverage is a signal, not a target; critical paths always covered.
6. Flaky tests are quarantined and fixed, never ignored.

## Incident Response (Lightweight)
1. Stabilize first (rollback/feature-flag), diagnose second.
2. Timeline log with timestamps and decisions.
3. Post-incident: root cause, prevention items with owners.
