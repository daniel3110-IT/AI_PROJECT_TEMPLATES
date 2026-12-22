# blueprints/ — Reusable Architecture Modules

Copy-ready architecture guidance. Each file has a **metadata header**
(`tier`, `deps`, `load-when`, `acceptance`) so an agent knows when to load it and how
to verify the work. Load only what `tiers/scaling_matrix.md` marks active.

## Catalog

| File | What it gives you | Load when |
|---|---|---|
| `analysis/data-and-state-modeling.md` | ERD, state machines, edge-case matrix before code | greenfield / complex data / entity with >2 states |
| `infrastructure/docker-compose-hardened.yml` | hardened two-tier compose (non-root, read-only, limits, profiles A/B/C) | any container deployment (staging/production) |
| `infrastructure/docker-compose.dev.yml` | unthrottled local dev stack (app + db core only, optional tools via Docker profiles, dev OPcache, fast healthchecks) | local development of any containerized app |
| `infrastructure/server-baseline-hardening.md` | host/SSH/firewall baseline + `at` rollback + hosting cost matrix | new host / SSH / firewall hardening |
| `infrastructure/prod-handover-protocol.md` | Dev/Test (AI) → Production (AI-free) boundary, handover package layout, human execution model + release checklist | a verified build is handed to human DevOps/Sysadmin |
| `architecture/decoupling-core-integrations.md` | core runs alone; integrations behind flags | any app with optional external services |
| `architecture/contract-first-design.md` | define interfaces before implementing | any boundary/API/module change |
| `frontend/frontend-architecture.md` | presentation layer; consumes versioned APIs, no business logic/DB | any UI work |
| `backend/backend-architecture.md` | domain logic, persistence, authn/z, owns the contract | any backend / business-logic work |
| `api/api-contract.md` | versioned FE↔BE contract (REST/GraphQL/WS + JSON schema) | any FE↔BE boundary / API change |
| `architecture/database-migrations.md` | numbered forward migrations + rollback | any schema change |
| `architecture/rbac-auth.md` | sessions, roles, permissions, audit | auth/roles/permissions |
| `security/secrets-and-crypto.md` | env/encrypted-store secrets, AEAD, scans | always |
| `security/security-headers.md` | CSP, HSTS, frame/nosniff policies | web-facing apps |
| `testing/test-pyramid.md` | unit → contract → integration → e2e | writing tests |
| `testing/integration-environments.md` | containerized, isolated test envs | Tier 3+ |
| `testing/layout-regression.md` | UI/layout verification procedure | any UI |
| `cicd/pipeline-and-gates.md` | blocking gates + artifact flow | setting up CI/CD |
| `cicd/commit-conventions.md` | conventional commits + changelog | any repo with history |
| `language-stacks/stack-agnostic-core.md` | decisions independent of language | choosing/structuring a stack |
| `language-stacks/php-reference.md` | proven PHP portal reference | PHP / point-of-reference |
| `language-stacks/scripting-standards.md` | fail-fast + `--dry-run` starter templates for PowerShell / Bash / Python | writing any operational script |
| `universal/universal-tool-and-setup-adapter.md` | 4-Step Universal Integration Contract + standard `setup/` layout (`custom_tools`) | onboarding any custom/unknown tool |
| `ai-local/local-llm-adapter.md` | unified `health_check()` / `generate()` interface, local-first routing, FinOps logging | integrating Ollama / LM Studio / llama.cpp |
| `automation/node-workflow-integration.md` | `workflows_external/` layout, webhook contracts, `202 Accepted` + polling, Error Trigger | n8n / ComfyUI workflow integration |
| `desktop/standalone-app-architecture.md` | typed IPC topology, `webPreferences` baseline, OS-standard data paths, child-process lifecycle | Electron / Tauri / Python GUI clients |
| `initialization/two-mode-init.md` | clean install (schema + admin only) vs. Dev/Test seed bundle with manifest and ID bands | project needs production baseline + demo dataset |
| `quality/quality-gate-sweep.md` | one-command multi-language syntax + audit gate with exit-code contract | before every commit / CI gate setup |
| `security/session-hardening.md` | httponly/SameSite/secure cookies, proxy-aware TLS, idle timeout, id rotation, login throttling | implementing or reviewing session auth |
| `security/audit-trail.md` | one `audit()` helper, append-only log table, what never to log | state-changing actions need traceability |

`reference/` holds carried-over assets from the source project:
`php-templates/` (copy-ready PHP/Compose/CI files) and `agent-md-full-template.md`.

## `_manifest.md`
Machine-readable index (tier, deps, load-when). Use it to programmatically check
that every active artifact for a tier exists.

## Rules
- A blueprint is a **default**, not a law: deviate only with an ADR.
- Each blueprint states its own acceptance check — run it, don't assume.
- Keep blueprints stack-agnostic; put language details in `language-stacks/`.
