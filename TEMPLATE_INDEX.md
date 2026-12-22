# TEMPLATE_INDEX.md — One-screen navigation

> The map you keep open. **Task → which file to load.** Load one row, not the repo.
> Respect the context budgets. Enforced by `AGENTS.md` §3.

## 1. Task routing

| Task | Read (one) | Do NOT read |
|---|---|---|
| First contact / onboarding | `README.md` → `AGENTS.md` | everything else |
| Contribute / extend the template (role, skill, blueprint, adapter) | `CONTRIBUTING.md` | repo-wide re-read |
| Security policy / vulnerability report / security gates | `SECURITY.md` | everything else |
| Release, versioning & maintenance process | `MAINTAINERS.md` + `PROVENANCE.md` | repo-wide re-read |
| Bootstrap a new project (interactive wizard, recommends tier + monthly cost) | `scripts/project_init/init_project.py` | whole repo |
| Choose project complexity | `tiers/tier_selection_questionnaire.md` → `tiers/scaling_matrix.md` | tier detail docs |
| Plan a new feature | `workflows/01-discovery-specification.md` | blueprints |
| Resume an active project in a fresh thread | `workflows/00-handoff-snapshot.md` | repo re-read, entire `workflows/` |
| Model data & state before the first slice | `blueprints/analysis/data-and-state-modeling.md` + `roles/architecture/discovery-domain-analyst.md` | implementation blueprints |
| Record a binding decision / governance override | `adr/000-template.md` | – |
| Harden a container stack / server baseline | `blueprints/infrastructure/docker-compose-hardened.yml` + `blueprints/infrastructure/server-baseline-hardening.md` | app blueprints |
| Set up a fast local Docker dev stack (unthrottled, tools behind profiles) | `blueprints/infrastructure/docker-compose.dev.yml` | `docker-compose-hardened.yml` (staging/prod only), app blueprints |
| Load binding project engineering guidelines (one file per task) | `docs/guidelines/README.md` → the matching guideline (coding · engineering · security · operational · ui-ux) | other guideline files, whole `docs/` |
| Hand a verified Dev/Test build to AI-free production | `blueprints/infrastructure/prod-handover-protocol.md` + `examples/prod_handover_template/` | app internals, whole repo |
| Check the Dev/Test environment facts (OS, runtimes, ports, paths) | `SYSTEM_INVENTORY.md` (the example inventory — replace or symlink your own) | repo re-read |
| Document one project's Dev/Test environment (stack, runtimes, `.env`, setup, limits) | `environments/ENV_SETUP_TEMPLATE.md` (+ `environments/README.md` §2) | whole repo, `PROJECT_PROFILE.yaml` copy-paste |
| Check provenance, version history or license terms | `PROVENANCE.md` | repo re-read |
| Audit the repository (links, role counts, English-only, index) | `scripts/audit/verify_repo_integrity.py` | whole repo |
| Scan for leaked secrets | `scripts/audit/secret_scanner.py` | everything else |
| Estimate context tokens & USD cost | `scripts/audit/token_budget_estimator.py --cost` | unrelated docs |
| Human decision (AI tier / infra / project tier) | `scripts/audit/decision_advisor.py` | – |
| CI lint (GitHub Actions) | `.github/workflows/template-lint.yml` | – |
| Install an AI-tool adapter | `adapters/CLAUDE.md` · `adapters/.cursorrules` · `adapters/.clinerules` · `adapters/copilot-instructions.md` | other adapters until matched |
| See a filled-in one-shot example (ADR · handoff · ledger) | `examples/01_software_engineering/reference_run/` · `examples/02_design_and_media/reference_run/` · `examples/03_infrastructure_and_sysadmin/reference_run/` | – |
| Run an operator skill (spec / refactor / testing / debugging) | `skills/spec-writing/SKILL.md` · `skills/refactor/SKILL.md` · `skills/testing/SKILL.md` · `skills/debugging/SKILL.md` | other skills until matched |
| Expose local skills to OpenSkills / external agents | `skills/_manifest.md` (+ `USAGE_GUIDE.md` §5.1) | – |
| Open your tier's Phase 0 checklist | `tiers/tier1-simple-mvp.md` · `tiers/tier2-standard-fullstack.md` · `tiers/tier3-multi-service.md` · `tiers/tier4-enterprise-distributed.md` | other tier files |
| Implement a feature slice | `workflows/05-vertical-slice-protocol.md` + matching `blueprints/` | workflows 01–04 |
| Architecture decision | `roles/architecture/*` + `blueprints/architecture/*` | design/ux, finops |
| Frontend (UI) work | `blueprints/frontend/frontend-architecture.md` | backend internals |
| Frontend UI / design-system work (OpenDesign, `DESIGN.md` + `od mcp`) | `blueprints/frontend/opendesign-integration.md` | backend/infra docs |
| Backend / business logic | `blueprints/backend/backend-architecture.md` | frontend/UI |
| Design/spec an API boundary | `blueprints/api/api-contract.md` | implementation first |
| Add a DB migration | `blueprints/architecture/database-migrations.md` | full schema |
| Add auth/RBAC | `blueprints/architecture/rbac-auth.md` | legacy docs |
| Handle secrets / crypto | `blueprints/security/secrets-and-crypto.md` | everything else |
| Add security headers | `blueprints/security/security-headers.md` | – |
| Write tests | `workflows/03-testing-verification.md` + `blueprints/testing/*` | – |
| Set up CI/CD | `blueprints/cicd/*` | – |
| Debug a regression | `workflows/04-debugging-postmortem.md` | blueprints |
| Control token/API cost | `finops/llm-token-optimization.md` + `finops/model-routing-table.md` | infra cost doc |
| Approve an escalation / audit budgets | `roles/strategy-management/finops-controller.md` + `skills/finops/SKILL.md` | – |
| Control infra cost | `finops/infrastructure-cost-control.md` + `cost-tracking-template.md` | model routing |
| UI / layout regression check | `blueprints/testing/layout-regression.md` | – |
| Which expert do I need? | `roles/_routing_matrix.md` | individual roles until selected |
| Frame the domain before architecture | `roles/architecture/discovery-domain-analyst.md` | implementation blueprints |
| Change prompts / migrate a model | `roles/engineering/ai-prompt-eval-engineer.md` | – |
| Harden a host / gate an exposure | `roles/quality-docs/security-hardening-auditor.md` + `blueprints/security/*` | – |
| Backups, DR, rollback timers, incident | `roles/engineering/sre-disaster-recovery.md` + `workflows/04-debugging-postmortem.md` | – |
| Network edge (VPN, proxy, DNS, dual-stack) | `roles/engineering/network-edge-specialist.md` (T3–T4 only) | – |
| Curate docs / ADRs / runbooks / styleguides | `roles/quality-docs/senior-documentation-specialist.md` | – |
| Localize a UI (Design/Media + frontend only) | `skills/localization-i18n/SKILL.md` | infra docs — infra stays English-only |
| Audit the codebase | `skills/report-audit/SKILL.md` + `roles/quality-docs/lead-senior-audit-specialist.md` | – |
| Stack-specific reference | `blueprints/language-stacks/*` + `blueprints/reference/*` (incl. `blueprints/reference/php-templates/`) | – |
| Bind a project to the governance layer (tier, security_mode, capabilities, custom tools) | `PROJECT_PROFILE.yaml` + `AGENTS.md` §2f | whole repo, all blueprints |
| Run local AI (Ollama / LM Studio / llama.cpp) | `blueprints/ai-local/local-llm-adapter.md` + `skills/local-inference-routing/SKILL.md` | cloud provider docs |
| Build or patch an n8n / ComfyUI workflow | `blueprints/automation/node-workflow-integration.md` + `skills/workflow-json-handling/SKILL.md` | app internals |
| Write a PowerShell / Bash / Python operational script | `blueprints/language-stacks/scripting-standards.md` + `skills/cross-platform-scripting/SKILL.md` | – |
| Build an Electron / Tauri / Python desktop app | `blueprints/desktop/standalone-app-architecture.md` + `skills/desktop-ipc-security/SKILL.md` | web-only blueprints |
| Onboard an arbitrary custom tool or setup script | `blueprints/universal/universal-tool-and-setup-adapter.md` + `skills/universal-tool-onboarding/SKILL.md` | core template internals |
| Local-stack role routing (scripting / local_ai / automation / desktop_client) | `roles/_routing_matrix.md` §5.1 | individual roles until selected |
| Clean production install vs. demo/seed dataset | `blueprints/initialization/two-mode-init.md` | migration blueprint internals |
| Harden sessions / cookies / login throttling | `blueprints/security/session-hardening.md` | – |
| Add an audit trail on writes | `blueprints/security/audit-trail.md` | – |
| Run the pre-commit / CI quality gate | `blueprints/quality/quality-gate-sweep.md` | whole test pyramid |
| Avoid re-learning old failure patterns | `docs/lessons-learned-and-pitfalls.md` | repo re-read |
| Take over / migrate a legacy project | `docs/legacy-migration-playbook.md` | blueprints internals |
| See measured AI cost evidence (85/12/3 proof) | `docs/finops-empirical-report.md` | provider docs |
| Stop over-engineering / scope creep | `docs/anti-over-engineering-rules.md` | – |
| Capture / copy reusable project knowledge | `PROJECT_KNOWLEDGE/README.md` → the matching module (01–04) | whole repo |
| Track multi-wave tasks / open topics | `workflows/06-open-topics-tracker.md` | whole `workflows/` |
| Record a rename wave / deferred legacy names | `docs/guidelines/language-identity-map.md` | other guideline files |

## 2. Context budgets (enforce them)

| Task size | Input budget | Open | Output |
|---|---|---|---|
| Micro fix (typo, null check) | ≤ 3k tokens | 1 file, one range | diff ≤ 20 lines |
| Small change (1 function / route) | ≤ 8k tokens | 2 files | diff ≤ 80 lines |
| Feature slice | ≤ 20k tokens | 3–5 files | diff + 1 test |
| Review / audit | ≤ 30k tokens | 5–8 files | findings table |

Exceeding **2×** the budget → stop and request a narrower scope; do not read more.

## 3. Precedence on conflict (highest first)

1. `AGENTS.md` (this template's universal contract)
2. Project `AGENTS.md` (project-specific facts)
3. `workflows/`
4. `blueprints/`
5. `tiers/`, `roles/`, `skills/`, `finops/`
6. everything else

Lower-precedence documents must be fixed to match higher ones in the same change.

## 4. Tier → artifact activation (quick lookup)

The authoritative per-artifact table is `tiers/scaling_matrix.md`. Quick guide:

| Artifact family | T1 | T2 | T3 | T4 |
|---|---|---|---|---|
| `workflows/00-handoff-snapshot.md` | opt | opt | opt | opt |
| `workflows/05-vertical-slice-protocol.md` | ✅ | ✅ | ✅ | ✅ |
| `workflows/01-discovery-specification.md` | ✅ | ✅ | ✅ | ✅ |
| `workflows/03-testing-verification.md` | ✅ (basic) | ✅ | ✅ | ✅ |
| `workflows/02-architecture-incremental.md` | – | ✅ | ✅ | ✅ |
| `workflows/04-debugging-postmortem.md` | ✅ | ✅ | ✅ | ✅ |
| `blueprints/analysis/*` | opt | ✅ | ✅ | ✅ |
| `blueprints/architecture/*` | core only | ✅ | ✅ | ✅ |
| `blueprints/security/*` | secrets | ✅ | ✅ | ✅ |
| `blueprints/testing/*` | smoke | unit+contract | +integration | +staging parity |
| `blueprints/cicd/*` | minimal | ✅ | ✅ | ✅ |
| `finops/*` | token basics | +routing | +infra | full ledger |
| `blueprints/infrastructure/*` | opt | ✅ | ✅ | ✅ |
| `blueprints/infrastructure/prod-handover-protocol.md` | opt | ✅ | ✅ | ✅ |
| `examples/prod_handover_template/` | opt | ✅ | ✅ | ✅ |
| `adr/000-template.md` | opt | ✅ | ✅ | ✅ |
| `scripts/audit/*` | ✅ | ✅ | ✅ | ✅ |
| `.github/workflows/template-lint.yml` | opt | ✅ | ✅ | ✅ |
| `adapters/*` | ✅ | ✅ | ✅ | ✅ |
| `examples/*/reference_run/*` | opt | opt | opt | opt |
| `scripts/project_init/init_project.py` | ✅ | ✅ | ✅ | ✅ |
| `roles/*` | 3 (+8 opt) | 8 (+10 opt) | 21 (+5 opt) | all 31 |
| `PROJECT_PROFILE.yaml` | ✅ | ✅ | ✅ | ✅ |
| `blueprints/universal/universal-tool-and-setup-adapter.md` | opt | ✅ | ✅ | ✅ |
| `blueprints/ai-local/local-llm-adapter.md` | opt | opt | ✅ | ✅ |
| `blueprints/automation/node-workflow-integration.md` | opt | opt | ✅ | ✅ |
| `blueprints/language-stacks/scripting-standards.md` | ✅ | ✅ | ✅ | ✅ |
| `blueprints/desktop/standalone-app-architecture.md` | opt | opt | ✅ | ✅ |
| `skills/local-inference-routing/SKILL.md` | – | opt | opt | opt |
| `skills/workflow-json-handling/SKILL.md` | – | opt | opt | opt |
| `skills/cross-platform-scripting/SKILL.md` | ✅ | ✅ | ✅ | ✅ |
| `skills/desktop-ipc-security/SKILL.md` | – | opt | opt | opt |
| `skills/universal-tool-onboarding/SKILL.md` | ✅ | ✅ | ✅ | ✅ |
| `environments/ENV_SETUP_TEMPLATE.md` | ✅ | ✅ | ✅ | ✅ |
| `PROVENANCE.md` | ✅ | ✅ | ✅ | ✅ |
| `blueprints/initialization/*` | opt | ✅ | ✅ | ✅ |
| `blueprints/quality/*` | ✅ | ✅ | ✅ | ✅ |
| `docs/lessons-learned-and-pitfalls.md` · `docs/legacy-migration-playbook.md` · `docs/finops-empirical-report.md` · `docs/anti-over-engineering-rules.md` | ✅ | ✅ | ✅ | ✅ |
| `docs/guidelines/*` (one file per task) | ✅ | ✅ | ✅ | ✅ |
| `blueprints/infrastructure/docker-compose.dev.yml` | ✅ | ✅ | ✅ | ✅ |
| `workflows/06-open-topics-tracker.md` | opt | opt | ✅ | ✅ |
| `PROJECT_KNOWLEDGE/README.md` (+ modules 01–04) | opt | ✅ | ✅ | ✅ |
