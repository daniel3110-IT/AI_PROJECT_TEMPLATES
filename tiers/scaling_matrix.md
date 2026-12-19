# Scaling Matrix — Artifact Activation per Tier

> **Authoritative table.** `✅` active · `–` not needed · `opt` load only if the task
> touches that area. Loading an inactive artifact is a token-waste defect.

## 1. Workflows

| Artifact | T1 | T2 | T3 | T4 |
|---|:--:|:--:|:--:|:--:|
| `workflows/00-handoff-snapshot.md` | opt | opt | opt | opt |
| `workflows/01-discovery-specification.md` | ✅ | ✅ | ✅ | ✅ |
| `workflows/02-architecture-incremental.md` | – | ✅ | ✅ | ✅ |
| `workflows/03-testing-verification.md` | ✅ (basic) | ✅ | ✅ | ✅ (full) |
| `workflows/04-debugging-postmortem.md` | ✅ | ✅ | ✅ | ✅ |
| `workflows/05-vertical-slice-protocol.md` | ✅ | ✅ | ✅ | ✅ |

`opt` for `workflows/00-handoff-snapshot.md` means only when resuming an active project in
a fresh thread.

## 2. Blueprints

| Artifact | T1 | T2 | T3 | T4 |
|---|:--:|:--:|:--:|:--:|
| `blueprints/analysis/data-and-state-modeling.md` | opt | ✅ | ✅ | ✅ |
| `blueprints/infrastructure/docker-compose-hardened.yml` | opt | ✅ | ✅ | ✅ |
| `blueprints/infrastructure/server-baseline-hardening.md` | opt | ✅ | ✅ | ✅ |
| `blueprints/infrastructure/prod-handover-protocol.md` | opt | ✅ | ✅ | ✅ |
| `blueprints/architecture/decoupling-core-integrations.md` | opt | ✅ | ✅ | ✅ |
| `blueprints/architecture/contract-first-design.md` | – | ✅ | ✅ | ✅ |
| `blueprints/architecture/database-migrations.md` | opt | ✅ | ✅ | ✅ |
| `blueprints/architecture/rbac-auth.md` | opt | ✅ | ✅ | ✅ |
| `blueprints/frontend/frontend-architecture.md` | opt | ✅ | ✅ | ✅ |
| `blueprints/backend/backend-architecture.md` | opt | ✅ | ✅ | ✅ |
| `blueprints/api/api-contract.md` | opt | ✅ | ✅ | ✅ |
| `blueprints/security/secrets-and-crypto.md` | ✅ | ✅ | ✅ | ✅ |
| `blueprints/security/security-headers.md` | opt | ✅ | ✅ | ✅ |
| `blueprints/testing/test-pyramid.md` | opt | ✅ | ✅ | ✅ |
| `blueprints/testing/integration-environments.md` | – | – | ✅ | ✅ |
| `blueprints/testing/layout-regression.md` | opt | ✅ | ✅ | ✅ |
| `blueprints/cicd/pipeline-and-gates.md` | opt | ✅ | ✅ | ✅ |
| `blueprints/cicd/commit-conventions.md` | opt | ✅ | ✅ | ✅ |
| `blueprints/language-stacks/*` | as needed | as needed | as needed | as needed |
| `blueprints/universal/universal-tool-and-setup-adapter.md` | opt | ✅ | ✅ | ✅ |
| `blueprints/ai-local/local-llm-adapter.md` | opt | opt | ✅ | ✅ |
| `blueprints/automation/node-workflow-integration.md` | opt | opt | ✅ | ✅ |
| `blueprints/language-stacks/scripting-standards.md` | ✅ | ✅ | ✅ | ✅ |
| `blueprints/desktop/standalone-app-architecture.md` | opt | opt | ✅ | ✅ |

`opt` for `blueprints/infrastructure/prod-handover-protocol.md` at T1 means: only when a build
is handed over to production. At T2–T4 the Dev/Test (AI) → Production (AI-free) boundary is
mandatory for every release.

## 3. FinOps

| Artifact | T1 | T2 | T3 | T4 |
|---|:--:|:--:|:--:|:--:|
| `finops/llm-token-optimization.md` | ✅ | ✅ | ✅ | ✅ |
| `finops/model-routing-table.md` | opt | ✅ | ✅ | ✅ |
| `finops/infrastructure-cost-control.md` | opt | opt | ✅ | ✅ |
| `finops/cost-tracking-template.md` | opt | ✅ | ✅ | ✅ |

## 4. Skills

| Artifact | T1 | T2 | T3 | T4 |
|---|:--:|:--:|:--:|:--:|
| `skills/spec-writing/` | ✅ | ✅ | ✅ | ✅ |
| `skills/report-audit/` | opt | ✅ | ✅ | ✅ |
| `skills/refactor/` | opt | ✅ | ✅ | ✅ |
| `skills/testing/` | opt | ✅ | ✅ | ✅ |
| `skills/debugging/` | ✅ | ✅ | ✅ | ✅ |
| `skills/finops/` | opt | ✅ | ✅ | ✅ |
| `skills/localization-i18n/` | – | opt | opt | opt |
| `skills/local-inference-routing/` | – | opt | opt | opt |
| `skills/workflow-json-handling/` | – | opt | opt | opt |
| `skills/cross-platform-scripting/` | ✅ | ✅ | ✅ | ✅ |
| `skills/desktop-ipc-security/` | – | opt | opt | opt |
| `skills/universal-tool-onboarding/` | ✅ | ✅ | ✅ | ✅ |

`opt` for `skills/localization-i18n/` means **Design/Media (`02_…`) or frontend UI only** —
never `03_infrastructure_and_sysadmin` (infrastructure stays English-only).

## 5. Roles

See `roles/_routing_matrix.md` §2 for the per-tier persona activation table.

## 6. Governance, audit & CI

| Artifact | T1 | T2 | T3 | T4 |
|---|:--:|:--:|:--:|:--:|
| `adr/000-template.md` | opt | ✅ | ✅ | ✅ |
| `scripts/audit/verify_repo_integrity.py` | ✅ | ✅ | ✅ | ✅ |
| `scripts/audit/secret_scanner.py` | ✅ | ✅ | ✅ | ✅ |
| `scripts/audit/token_budget_estimator.py` | ✅ | ✅ | ✅ | ✅ |
| `scripts/audit/decision_advisor.py` | ✅ | ✅ | ✅ | ✅ |
| `.github/workflows/template-lint.yml` | opt | ✅ | ✅ | ✅ |

## 7. Escalation triggers — move up a tier when…

| Signal | From → To |
|---|---|
| A second deployable service/worker appears | T2 → T3 |
| A p95/SLA is contractually required | T2 → T3 |
| Container orchestration / multiple hosts needed | T3 → T4 |
| 24/7 zero-downtime or DR required | T3 → T4 |
| Compliance regime (e.g. regulated data) applies | → apply T4 security gates |
| Audit surface >1 team | T3 → T4 |

Escalation is recorded in the project `AGENTS.md` + an ADR. Never downgrade silently.

## 8. Bootstrap, adapters & reference examples

| Artifact | T1 | T2 | T3 | T4 |
|---|:--:|:--:|:--:|:--:|
| `adapters/*` | ✅ | ✅ | ✅ | ✅ |
| `scripts/project_init/init_project.py` | ✅ | ✅ | ✅ | ✅ |
| `examples/*/reference_run/*` | opt | opt | opt | opt |
| `examples/prod_handover_template/` | opt | ✅ | ✅ | ✅ |

## 9. Universal & local stack (v1.7.0 — `PROJECT_PROFILE.yaml` binding)

`PROJECT_PROFILE.yaml` is **active at every tier**: it is the binding declaration of
capabilities, local endpoints, `security_mode` and `custom_tools` (`AGENTS.md` §2f).
A module below is only loaded when its capability is declared — activation is task-driven,
not tier-driven.

| Artifact | T1 | T2 | T3 | T4 |
|---|:--:|:--:|:--:|:--:|
| `PROJECT_PROFILE.yaml` | ✅ | ✅ | ✅ | ✅ |
| `AGENTS.md` §2f (capability & tool binding) | ✅ | ✅ | ✅ | ✅ |
| `blueprints/universal/universal-tool-and-setup-adapter.md` | opt | ✅ | ✅ | ✅ |
| `blueprints/ai-local/local-llm-adapter.md` | opt | opt | ✅ | ✅ |
| `blueprints/automation/node-workflow-integration.md` | opt | opt | ✅ | ✅ |
| `blueprints/desktop/standalone-app-architecture.md` | opt | opt | ✅ | ✅ |
| `roles/engineering/system-scripting-specialist.md` | opt | ✅ | ✅ | ✅ |
| `roles/engineering/local-ai-runtime-engineer.md` | opt | opt | ✅ | ✅ |
| `roles/engineering/automation-workflow-architect.md` | opt | opt | ✅ | ✅ |
| `roles/engineering/desktop-client-architect.md` | opt | opt | ✅ | ✅ |

Conditional skills (`local-inference-routing`, `workflow-json-handling`,
`desktop-ipc-security`) activate only when the task touches their area; the always-available
skills are `cross-platform-scripting` and `universal-tool-onboarding` (see §4).

`security_mode: local-only` is a hard block on external LLM hosts at every tier — it is never
relaxed by a higher tier (`AGENTS.md` §2f).
