# blueprints/_manifest.md — Machine-readable artifact index

> Format: `path | tier | deps | load-when | acceptance`
> `tier` uses T1..T4 / `opt` / `all`. `deps` are other blueprint paths. Keep in sync
> with `README.md` and `tiers/scaling_matrix.md`. A missing file for an active tier
> is a defect — validate with the check at the bottom.

```
analysis/data-and-state-modeling.md          | opt,T2,T3,T4 | -                          | ERD / state machine / edge cases before first slice | every entity keyed+cardinality; legal-transition table; edge-case matrix filled
infrastructure/docker-compose-hardened.yml   | opt,T2,T3,T4 | security/secrets-and-crypto.md | any container deployment           | no root user; cap_drop ALL; read_only+tmpfs; loopback binds; limits+healthcheck per service
infrastructure/docker-compose.dev.yml        | opt,T2,T3,T4 | security/secrets-and-crypto.md | local development stack (fast, unthrottled) | core-only up (app+db) healthy; NO deploy.resources.limits in dev; optional services behind profiles; dev OPcache ini mounted; db healthcheck 5s
infrastructure/server-baseline-hardening.md  | opt,T2,T3,T4 | security/secrets-and-crypto.md | new host / SSH / firewall hardening | rollback timer armed; key-only SSH verified; default-deny firewall active; SYSTEM_INVENTORY.md updated
infrastructure/prod-handover-protocol.md     | opt,T2,T3,T4 | security/secrets-and-crypto.md, infrastructure/server-baseline-hardening.md | a verified Dev/Test build is handed to production | handover package complete; SHA-256 checksums verified by a human; rollback plan present; no AI access to production
architecture/decoupling-core-integrations.md | opt,T2,T3,T4 | -                          | app has optional external services | core-only gate passes with integrations OFF
architecture/contract-first-design.md        | -,-,T3,T4   | -                          | boundary / API / module change     | contract test green; caller builds against contract
frontend/frontend-architecture.md            | opt,T2,T3,T4 | api/api-contract.md        | any UI work                        | FE consumes versioned API only; no business logic/DB in FE; UI tests vs mock
frontend/opendesign-integration.md           | opt         | frontend/frontend-architecture.md | UI/design-system work only (Design/Media + frontend; never backend/infra) | activated for UI/design-system tasks only; DESIGN.md tokens reused before generation; escalations approved; MCP install recorded
backend/backend-architecture.md              | opt,T2,T3,T4 | api/api-contract.md        | any backend/business-logic work    | domain logic unit-tested without UI; server-side truth; contract owned
api/api-contract.md                          | opt,T2,T3,T4 | backend/backend-architecture.md | any FE<->BE boundary / API change  | versioned contract stored; contract test green; FE builds against mock
architecture/database-migrations.md          | opt,T2,T3,T4 | security/secrets-and-crypto.md | any schema change              | forward+revert applied on clean DB; schema_migrations updated
architecture/rbac-auth.md                    | opt,T2,T3,T4 | security/secrets-and-crypto.md | auth/roles/permissions         | RBAC matrix test green; unauthorized access denied
security/secrets-and-crypto.md               | all         | -                          | always                             | secret-scan exit 0; no secret outside store; AEAD only
security/security-headers.md                 | opt,T2,T3,T4 | -                          | web-facing app                     | headers present once, CSP without unsafe-inline
testing/test-pyramid.md                      | opt,T2,T3,T4 | -                          | writing tests                      | unit+contract green (integration at T3+)
testing/integration-environments.md          | -,-,T3,T4   | -                          | Tier 3+ / multi-service            | integration env reproducible; suite green in container
testing/layout-regression.md                 | opt,T2,T3,T4 | design tokens            | any UI                             | layout verified vs spec; evidence attached
cicd/pipeline-and-gates.md                   | opt,T2,T3,T4 | -                          | CI/CD setup                        | all blocking gates run on push
cicd/commit-conventions.md                   | opt,T2,T3,T4 | -                          | repo with history                  | commit-msg hook enforces format; changelog generated
language-stacks/stack-agnostic-core.md       | all         | -                          | choosing/structuring stack         | decisions recorded as ADR
language-stacks/php-reference.md             | opt         | -                          | PHP / reference                    | templates copied + validated
universal/universal-tool-and-setup-adapter.md | all        | -                          | attaching any custom/unknown tool or setup script | every custom tool declared in PROJECT_PROFILE.yaml; pre-flight check green; adapter isolated; dry-run + rollback documented
ai-local/local-llm-adapter.md                | opt,T2,T3,T4 | universal/universal-tool-and-setup-adapter.md | local LLM (Ollama / LM Studio / llama.cpp) integration | health_check() + generate() implemented; local-first routing honours security_mode; token/latency logging on
automation/node-workflow-integration.md      | opt,T2,T3,T4 | -                          | n8n / ComfyUI workflow integration | workflows_external/ layout used; async 202 + polling; Error Trigger present; exported JSON free of credentials
language-stacks/scripting-standards.md       | all         | -                          | writing PowerShell / Bash / Python CLI scripts | fail-fast header; --dry-run / -WhatIf honoured; exit codes 0/1/2 deterministic; idempotent re-run
desktop/standalone-app-architecture.md       | opt,T2,T3,T4 | security/secrets-and-crypto.md | Electron / Tauri / Python GUI desktop client | contextIsolation on; nodeIntegration off; sandbox on; typed IPC whitelist; OS-standard user data paths; children cleaned up
initialization/two-mode-init.md              | opt,T2,T3,T4 | architecture/database-migrations.md, security/secrets-and-crypto.md | clean production install + separate dev/test seed bundle | mode A creates schema + one admin only; mode B bundle excluded from production; idempotent seeds with ID bands
quality/quality-gate-sweep.md                | all          | -                          | before every commit / CI gate setup | syntax sweep exit 0; audit sweep exit 0; exit codes 0/1/2
security/session-hardening.md                | opt,T2,T3,T4 | architecture/rbac-auth.md  | implementing or reviewing session auth | httponly+SameSite+secure; proxy-aware TLS; idle timeout; id regenerated; login throttling
security/audit-trail.md                      | opt,T2,T3,T4 | architecture/rbac-auth.md  | state-changing actions need traceability | every write calls audit(); append-only; no secrets logged
```

## Validate coverage (bash)

```bash
# For each non-"-" tier entry, assert the file exists.
T="_ai_project_templates/blueprints"
while IFS='|' read -r path tiers deps load accept; do
  case "$path" in \#*|"") continue;; esac
  p="$T/$(echo "$path" | xargs)"
  [ -f "$p" ] || echo "MISSING: $p"
done < <(grep '^[a-z]' "$T/_manifest.md")
echo "manifest check done"
```

Expected output: `manifest check done` with no `MISSING:` lines.
