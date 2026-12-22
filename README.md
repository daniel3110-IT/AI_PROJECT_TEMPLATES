# Enterprise AI Project Template — v1.12.0

> A **universal, cost-optimized, AI-driven engineering, infrastructure & automation blueprint** new and existing projects — from a Tier 1 weekend MVP to a Tier 4 distributed enterprise system.
> Built from the hard-won lessons of AI_CINEHAUS_Cinemasystem_SASS (Rev. 11→45), generalized so no
> project relearns them. **License: MIT · Language: English only.**

This is a **GitHub template repository**, not a runnable app. It is the operating
system a human + AI team boots **before** the first line of product code: rules,
roles, tiers, workflows, cost controls and reusable architecture modules.

> **Environment boundary (binding).** This template governs **Dev & Test environments**,
> where AI agents assist. **Production remains strictly AI-free** — deployments, server
> provisioning, infrastructure automation and manual installations are executed by human
> DevOps engineers and system administrators using deterministic automation and reviewed
> runbooks (`AGENTS.md` §2e · `blueprints/infrastructure/prod-handover-protocol.md`).
> Dev/Test AI output leaves the session only as a checksummed **handover package**
> (`examples/prod_handover_template/`).

## 1. What problem this solves

AI assistants are fast but drift: they read too much, burn tokens, invent paths,
and — worst — **break working features while adding new ones**. This template
turns those failure modes into enforceable contracts.

| Failure mode | Guardrail |
|---|---|
| New module silently breaks an existing feature | `AGENTS.md` + `workflows/05-vertical-slice-protocol.md` |
| Frontend code grows business logic / backend emits HTML | `AGENTS.md` §2b + `blueprints/frontend/`, `blueprints/backend/`, `blueprints/api/` |
| Token budget blown on over-reading | `TEMPLATE_INDEX.md` §2 context budgets + `finops/llm-token-optimization.md` |
| 78 % of spend lands on 8 % of tokens (escalation sprawl) | `finops/FINOPS_MODEL_OPTIMIZATION_REPORT.md` + `finops/model-routing-table.md` |
| Wrong experts activated (or all of them) | `roles/_routing_matrix.md` |
| Over-engineering a simple app | `tiers/scaling_matrix.md` + `tiers/tier_selection_questionnaire.md` |
| Core breaks when an optional external integration (e.g., SSO/LDAP, mail, AI, payments, storage, webhooks) is down | `blueprints/architecture/decoupling-core-integrations.md` |
| An AI agent reaches production / ships an unverified build | `AGENTS.md` §2e + `blueprints/infrastructure/prod-handover-protocol.md` + `examples/prod_handover_template/` |
| Secrets leaked into git | `blueprints/security/secrets-and-crypto.md` |
| Agent loops endlessly on failing commands / rewrites whole files | `AGENTS.md` §2d (Anti-Drift & 3-Failure Circuit Breaker) |
| Manual boilerplate copying for different AI IDEs | `adapters/` + `scripts/project_init/init_project.py` |
| Model/infra choice made on a hunch — no cost visibility | `AGENTS.md` §2c Human-in-the-Loop Decision Gate + `scripts/audit/decision_advisor.py` |
| Leaked API key / private key committed | `scripts/audit/secret_scanner.py` + `.github/workflows/template-lint.yml` |
| Unhardened container stack or host | `blueprints/infrastructure/docker-compose-hardened.yml` + `blueprints/infrastructure/server-baseline-hardening.md` |
| Docs, links or role counts drift out of sync | `scripts/audit/verify_repo_integrity.py` + `.github/workflows/template-lint.yml` |
| Host exposed (`0.0.0.0` binds, open ports, weak SSH) | `roles/quality-docs/security-hardening-auditor.md` |
| Infra change locks out the host / destroys state | `roles/architecture/senior-principal-infrastructure-architect.md` + `roles/engineering/sre-disaster-recovery.md` (safety protocol: `roles/_routing_matrix.md` §5) |
| Context lost across fresh threads | `workflows/00-handoff-snapshot.md` + `adr/000-template.md` |
| Data model / state machine discovered after coding starts | `blueprints/analysis/data-and-state-modeling.md` + `roles/architecture/discovery-domain-analyst.md` |
| No verification before "done" | `workflows/03-testing-verification.md` |
| Agent activates a stack the project does not have, or calls a cloud LLM in a `local-only` project | `PROJECT_PROFILE.yaml` + `AGENTS.md` §2f + `roles/_routing_matrix.md` §5.1 |
| Credentials leak in an exported n8n / ComfyUI workflow JSON | `skills/workflow-json-handling/SKILL.md` + `scripts/audit/secret_scanner.py` |
| Operational script mutates state with no dry-run and no exit-code contract | `blueprints/language-stacks/scripting-standards.md` + `skills/cross-platform-scripting/SKILL.md` |
| Desktop client exposes Node/OS access to the renderer | `blueprints/desktop/standalone-app-architecture.md` + `skills/desktop-ipc-security/SKILL.md` |
| Demo rows ship to production or a clean install is impossible | `blueprints/initialization/two-mode-init.md` |
| Weak session cookies or a broken `secure` flag behind a TLS proxy | `blueprints/security/session-hardening.md` + `blueprints/security/audit-trail.md` |
| Repeating the source project's legacy mistakes | `docs/lessons-learned-and-pitfalls.md` + `docs/legacy-migration-playbook.md` |
| Agent over-engineers / adds abstractions for one call site | `docs/anti-over-engineering-rules.md` |
| The 85/12/3 policy looks like a guess | `docs/finops-empirical-report.md` (measured proof) |
| Slow / throttled Docker dev environment | split `blueprints/infrastructure/docker-compose.dev.yml` (unthrottled host CPU/RAM, core services only, optional tools via Docker `profiles`) from `blueprints/infrastructure/docker-compose-hardened.yml` (Prod limits) |
| Sluggish page loads (PHP file parsing / blocking external services) | PHP Dev OPcache (`opcache.enable=1`, `revalidate_freq=2`) + optional services isolated via Docker profiles + short timeouts (< 2–3 s) (`blueprints/language-stacks/php-reference.md`) |
| Infinite redirect loops (`ERR_TOO_MANY_REDIRECTS`) in Docker or local LAMP VMs | point `DocumentRoot` at `app/` or `public/`, `FORCE_HTTPS=false` in Dev, `www-data` write access to session/cache dirs, clear browser HSTS cache (`blueprints/infrastructure/server-baseline-hardening.md`) |
| Escalating AI costs from PLAN ↔ ACT mode-hopping & bloated threads | **Stay-in-ACT** (fix bugs directly in the cheap ACT model without switching back to PLAN) + **New-Chat reset** after 15–20 turns via `workflows/00-handoff-snapshot.md` (`AGENTS.md` §2d, `finops/llm-token-optimization.md`) |
| Agent loads the full template tree / files for a stack the project does not use | `MANIFEST.md` context routing (Core + one matching dimension file per session, never the full tree) |
| PLAN → ACT handoff is incomplete, so ACT mode re-plans from scratch | `HANDOFF_CHECKLIST.md` + `02_models/plan_qwen36_plus.md` / `02_models/act_deepseek_v41_flash.md` |

## 2. Installation

**Option A — GitHub template (recommended).**
1. On GitHub: **"Use this template" → "Create a new repository"**, then `git clone`.
2. Pick your tier: `tiers/tier_selection_questionnaire.md` → `tiers/scaling_matrix.md`.
3. Copy `AGENTS.md` to your project root; fill only the `«…»` project slots.
4. Copy the `blueprints/`, `skills/`, `roles/` your tier activates (`scaling_matrix.md`).
5. Copy `finops/cost-tracking-template.md` to `docs/finops/ledger.md` and fill the budget header.
6. Start the decision log: copy `adr/000-template.md` to your project's `adr/0001-<decision>.md`.
7. Run the Phase 0 checklist in your tier file (`tiers/tier1-simple-mvp.md` … `tiers/tier4-enterprise-distributed.md`).
8. (Optional) enable CI lint: copy `.github/workflows/template-lint.yml` + `scripts/audit/` into your repository.

**Option B — Sibling reference library.**
```bash
git clone https://github.com/daniel3110-IT/AI_PROJECT_TEMPLATES.git ../AI_PROJECT_TEMPLATES
# load files on demand via TEMPLATE_INDEX.md — never the whole tree
```

**Option C — Absorb into an existing project (brownfield, non-destructive).** Adopt
incrementally from the outside in — never a full-repo rewrite:
1. **Anti-regression shield (5 min, zero code changes):** copy `AGENTS.md` +
   `workflows/05-vertical-slice-protocol.md` + one adapter (`adapters/CLAUDE.md`,
   `.cursorrules`, `.clinerules` or `copilot-instructions.md`).
2. **FinOps & decision gate (10 min):** `finops/cost-tracking-template.md` →
   `docs/finops/ledger.md` + `TEMPLATE_INDEX.md` — budget ceiling, 85/12/3, human
   decision gate, grep-first / line-range reading.
3. **Role & blueprint overlay (per task):** pick your tier
   (`tiers/tier_selection_questionnaire.md`), then copy only the `roles/` + `blueprints/`
   the next task needs; record legacy quirks as `ADR-001` (`adr/000-template.md`).
4. **Automated guardrails:** copy `scripts/audit/secret_scanner.py` +
   `scripts/audit/verify_repo_integrity.py` and scan the existing tree — zero LLM tokens.

Full playbook (safe `cp` commands, manual vs. CLI notes, the copy-paste onboarding prompt,
brownfield checklist): [`USAGE_GUIDE.md` → Adopting Into an Existing Project](USAGE_GUIDE.md#6-adopting-into-an-existing-project-brownfield-integration).

**Option D — Interactive bootstrap CLI (fastest path for a new project).**
```bash
python3 scripts/project_init/init_project.py --interactive
```
Asks three scoping questions (complexity, hosting, multi-language UI), presents a
comparison table of **Tier (1–4) + estimated monthly infra & AI-token cost**, and
**waits for your decision** before copying a single file (`AGENTS.md` §2c). Only the
chosen tier/domain artifacts are copied, the matching IDE adapter is installed,
`docs/finops/ledger.md` is pre-filled with the tier's budget cap, and a "Next Steps"
checklist is printed.

Non-interactive (CI / agents):
```bash
python3 scripts/project_init/init_project.py --name MY_PROJECT --domain software \
  --tier 2 --ide claude --target /path/to/new/project
```
Flags: `--domain software|design|infra`, `--tier 1-4`,
`--ide claude|cursor|cline|copilot|all|none`, `--dry-run`, `--force`.

## 3. Folder structure

| Path | Purpose |
|---|---|
| `AGENTS.md` | Universal AI-agent contract (anti-regression, vertical-slice, context hygiene, Plan-before-Act, FE/BE boundary, Dev/Test-only AI, capability & tool binding §2f) |
| `PROJECT_PROFILE.yaml` | **v1.7.0 — project capability & tool binding**: `project` (name, tier, `security_mode`), `capabilities` (scripting · local_ai · automation · desktop_client), `local_endpoints` (Ollama 11434, LM Studio 1234, n8n 5678, ComfyUI 8188), extensible `custom_tools` list (`check_cmd`/`endpoint`, `adapter_path`, `required_in_dev`), `setup` (`os_targets: [windows, macos, linux]`, dry-run, prerequisites) and `constraints` — read at session start (`AGENTS.md` §2f) |
| `EXPERT_ROLES.md` | Roster of **31** expert personas + dynamic routing |
| `TEMPLATE_INDEX.md` | One-screen task → file map (keep open) |
| `MANIFEST.md` | **v1.10.0 — Context Routing Map**: lightweight 5-dimension lookup router (App Type · Language/Framework · Database · Architecture · Infra/OS) — load `00_core/` + one matching dimension file + the active model file per session, never the full tree (Loading Protocol · Common Recipes · Token Budget Rules) |
| `00_core/` | Context-routing baseline loaded every session: `engineering_standards.md` (SOLID · DRY · KISS · YAGNI, modularity, error-handling contract, security-by-default) + `token_economy.md` (lazy loading, diff-only edits, ~300-line file limit, zero-ping-pong, context-pruning triggers) |
| `01_roles/` | `roles_matrix.md` — the routing layer's core persona matrix (System & SaaS Architect · Full-Stack Web Engineer · Desktop & Systems Engineer · DevOps & IaC Engineer; one primary persona per task) — distinct from the 31-persona `roles/` roster |
| `02_models/` | Model operating instructions: `plan_qwen36_plus.md` (PLAN MODE — deep reasoning, produces `PLAN.md`/`TASKS.md`/`HANDOFF_CHECKLIST.md`, no code) · `act_deepseek_v41_flash.md` (ACT MODE — deterministic `TASKS.md` execution with a self-healing loop) |
| `03_architectures/` | Architecture blueprints: `multi_tenancy.md` · `microservices_modular.md` · `app_desktop_systems.md` · `single_instance_systems.md` · `single_multi_tenant_blueprints.md` (5 app types × 2 tenancy modes matrix) |
| `04_languages_frameworks/` | Stack references: `web_frontend.md` · `backend_enterprise.md` · `desktop_native.md` · `desktop_web_native.md` · `systems_lowlevel.md` · `automation_scripting.md` · `database_systems.md` |
| `05_infrastructure_os/` | Infra/OS references: `os_and_targets.md` (Target Matrix) · `containers_orchestration.md` · `iac_terraform_opentofu.md` · `virtualization_hypervisors.md` |
| `06_performance_optimization/` | Conditional performance overlays: `database_caching.md` (queries, caching, pooling, SQLite offline) · `compute_memory_ui.md` (CPU/memory budgets, UI frame rate, bundle size, CDN, container footprint) |
| `07_skills_workflows/` | `sop_workflows.md` — reusable execution procedures (root-cause debugging, safe refactoring, security hardening, API versioning, packaging, testing) |
| `HANDOFF_CHECKLIST.md` | PLAN MODE → ACT MODE transition contract: exit gate, handoff artifacts (`PLAN.md`, `TASKS.md`), Handoff Block format, acceptance-criteria + verification-command standards, sign-off checklist |
| `BUG_FIX_LOG.md` | ACT-mode micro-planning & bug-fix log — binding entry format `date · step · symptom · root cause · fix · prevention rule` for every bug/ambiguity fixed during a run |
| `agent_workflow_prompt.md` · `agent_workflow_prompt.txt` · `chat_ai_prompt.txt` | Copy-ready PLAN↔ACT task prompts (project-path + template-library slots, strict no-mode-switch FinOps rule) |
| `USAGE_GUIDE.md` | Operational handbook for **new & existing (brownfield) projects**: Quick Decision Matrix · manual setup · automated CLI bootstrap · agent-driven lifecycle · IDE/CLI integration (Claude Code, Cursor, Cline, Copilot, OpenCode, Hermes, VS Code) · 4-stage brownfield adoption path + copy-paste onboarding prompt · Dev/Test (AI) → Production (AI-free) handover workflow (§7) |
| `SYSTEM_INVENTORY.md` | **Public Dev/Test example blueprint** — sanitized workstation OS/hardware/runtimes/network-ports/security-boundaries/project-handover paths (single source of truth — replace with your own or symlink; never duplicate) |
| `PROVENANCE.md` | Provenance, versioning strategy (`MAJOR.MINOR.PATCH` rules), full release history (v1.0.0 → v1.12.0) and license & attribution — extracted from `README.md` §9 |
| `CONTRIBUTING.md` | How to extend the template: add or change a role, skill, blueprint, workflow, tier, adapter or governance doc; validation + PR checklist |
| `SECURITY.md` | Security policy: supported versions, vulnerability reporting, automated security gates, secret policy |
| `MAINTAINERS.md` | Maintenance & release process: `MAJOR.MINOR.PATCH` rules, release checklist, review + audit gates |
| `environments/` | Per-project Dev/Test environment documentation: `ENV_SETUP_TEMPLATE.md` (metadata · OS & container runtime · language/runtime versions · software stack & dependencies · env vars & secrets · setup/build/verify commands · hardware/resource constraints) + `README.md` (instantiation, naming, cross-links) |
| `DOMAIN_EXTENSIONS.md` | Index of the domain-agnostic layer (3-Tier pipeline, domain examples, asset generators, project initializer) |
| `adr/` | `000-template.md` — Architecture Decision Records: binding governance overrides + persistent architectural memory across threads |
| `adapters/` | 4 thin entry-point wrappers (<35 lines each) for AI coding tools: `CLAUDE.md` (Claude Code) · `.cursorrules` (Cursor) · `.clinerules` (Cline / Roo Code) · `copilot-instructions.md` (→ `.github/`) — read `AGENTS.md` first, route via `TEMPLATE_INDEX.md`, obey §2c + §2d |
| `roles/` | 31 personas in 5 category folders (`architecture/`, `engineering/`, `design-ux/`, `strategy-management/`, `quality-docs/`) + `_routing_matrix.md` — task→persona, tier→persona, domain-aware routing (`01_software_engineering`, `02_design_and_media`, `03_infrastructure_and_sysadmin`, `04_universal_and_local_stack`), conflict order, infrastructure safety protocol |
| `tiers/` | Tier 1–4 files, selection questionnaire, scaling matrix |
| `workflows/` | 00 handoff-snapshot · 01 discovery · 02 architecture-incremental · 03 testing-verification · 04 debugging-postmortem · 05 vertical-slice-protocol · 06 open-topics-tracker |
| `finops/` | `llm-token-optimization.md` · `model-routing-table.md` · `infrastructure-cost-control.md` · `cost-tracking-template.md` · `FINOPS_MODEL_OPTIMIZATION_REPORT.md` · `openrouter_*.md` · `2026-12-14_*.md` (research notes) · `reference/` |
| `blueprints/` | `_manifest.md` · analysis/ (data-and-state-modeling) · architecture/ (rbac-auth, database-migrations, contract-first, decoupling) · **api/** (api-contract) · **frontend/** (frontend-architecture, opendesign-integration) · **backend/** · testing/ (pyramid, layout-regression, integration-environments) · security/ (headers, secrets-and-crypto, session-hardening, audit-trail) · infrastructure/ (docker-compose.dev.yml, docker-compose-hardened.yml, server-baseline-hardening.md, prod-handover-protocol.md) · cicd/ · language-stacks/ (stack-agnostic-core, php-reference, **scripting-standards**) · **universal/** (universal-tool-and-setup-adapter) · **ai-local/** (local-llm-adapter) · **automation/** (node-workflow-integration) · **desktop/** (standalone-app-architecture) · **initialization/** (two-mode-init) · **quality/** (quality-gate-sweep) · reference/php-templates (21 copy-ready files incl. `core/` skeleton) |
| `docs/` | Source-project knowledge carried over: `lessons-learned-and-pitfalls.md` (symptom → root cause → prevention) · `legacy-migration-playbook.md` (15 error→solution mappings) · `finops-empirical-report.md` (measured $73.91 vs $16.88, 77 % savings) · `anti-over-engineering-rules.md` · **`guidelines/`** — binding project-level engineering guidelines (`README.md` index + `coding-guidelines.md` · `engineering-guidelines.md` · `security-guidelines.md` · `operational-guidelines.md` · `ui-ux-guidelines.md`; load one per task) |
| `EXECUTION_PLAN.md` | Self-contained ACT-mode execution blueprint for the CINEHAUS-derived template update (steps · verification criteria · bug-fix loop · stay-in-ACT protocol) |
| `PROJECT_KNOWLEDGE/` | **v1.11.0 — reusable engineering knowledge base (copy-carry modules)**: `README.md` + `01_ARCHITECTURE_AND_STRUCTURE.md` · `02_TECH_STACK_AND_INFRA.md` · `03_SECURITY_NETWORK_SOCKETS.md` · `04_REUSABLE_PATTERNS_AND_LESSONS.md` — populate with verified facts and copy forward into a successor project (`AGENTS.md` §2h) |
| `skills/` | `SKILL.md` operator skills: spec-writing, report-audit, refactor, testing, debugging, finops, localization-i18n (**conditional** — Design/Media + frontend UI only, never infrastructure), **local-inference-routing**, **workflow-json-handling**, **cross-platform-scripting**, **desktop-ipc-security**, **universal-tool-onboarding** + `_manifest.md`; OpenSkills-compatible `SKILL.md` frontmatter (`name`, `description`) — reference or symlink `skills/` directly, never copy |
| `rules/` | `3TIER_PIPELINE.md` — canonical 3-Tier Asset & AI Escalation Pipeline (Tier 1 code-first → Tier 2 local AI → Tier 3 cost-optimized cloud) |
| `examples/` | Domain examples: `01_software_engineering/` · `02_design_and_media/` (storyboards/, assets/, Blender template) · `03_infrastructure_and_sysadmin/` (kvm/, lxc/, docker/, virtualbox/) — each with `AGENT.md` + `PROJECT_CHARTER.md` + `reference_run/` one-shot examples (`ADR-001-example.md`, `00-handoff-snapshot-example.md`, `ledger-example.md`) · **`prod_handover_template/`** — copy-ready Dev/Test → Production (AI-free) handover package (`artifacts/`, `migrations/`, `runbooks/`, `checksums.sha256`, `RELEASE_CHECKLIST.md`) |
| `scripts/` | Deterministic, stdlib-only helpers: `project_init/init_project.py` (**interactive + CLI bootstrapper**: recommends tier + est. monthly cost, human decides, copies only tier/domain artifacts, installs the IDE adapter, pre-fills the ledger) + `audit/` (verify_repo_integrity · secret_scanner · token_budget_estimator · decision_advisor) + `asset_generator/` (icon/audio/diagram/3D → SVG, PNG, WAV, OBJ) |
| `.github/` | `workflows/template-lint.yml` — CI on push / PR / manual dispatch: repository integrity (`--strict`) + secret scan on Python 3.12 |
| `LICENSE` | MIT |

## 4. How to use the roles

1. **Route, don't activate all:** `roles/_routing_matrix.md` §1 maps task type → primary
   persona (+ supporting personas to load only when the task touches their area).
2. **Tier default set:** `roles/_routing_matrix.md` §2 defines the active personas per
   tier — **T1: 3 · T2: 8 · T3: 21 · T4: all 31** (plus `opt` specialists, loaded only
   when the task touches their area: +8 / +10 / +5 / 0).
3. **Domain-based persona filter:** `roles/_routing_matrix.md` §5 adapts the set per
   domain. `03_infrastructure_and_sysadmin` excludes UI/design/localization roles and
   enforces the mandatory safety gate — **read-only discovery → snapshot/rollback plan →
   execute → update `SYSTEM_INVENTORY.md`**. `02_design_and_media` activates the
   visual/asset roles (`roles/design-ux/lead-designer.md`,
   `roles/design-ux/senior-ui-ux-designer.md`) and enables `skills/localization-i18n/`
   only when multi-language UI/media is required.
4. **Every persona file** defines responsibilities, mental model, decision framework,
   quality gates and activation triggers — read its file, don't guess.
5. **Conflicts:** Architect (quality gate) → Audit (compliance) → Engineer (feasibility)
   → PM (scope/time); PM overrides only via a recorded ADR (`adr/000-template.md`).
6. **Human-in-the-Loop Decision Gate:** model tiers, local-vs-cloud, infra/cost profiles
   and optional integrations are never auto-selected — present options + cost +
   recommendation, then the human chooses (`AGENTS.md` §2c; `scripts/audit/decision_advisor.py`).

## 5. FinOps guidelines (cost is a first-class NFR)

- **85 / 12 / 3 distribution:** ~85 % of work on cheap/fast models, ≤12 % on medium/reasoning,
  ≤3 % on frontier — and only with a written Yes/No justification per task
  (`finops/model-routing-table.md`, `finops/FINOPS_MODEL_OPTIMIZATION_REPORT.md` §5 decision matrix).
- **No automatic escalation:** stop and ask before switching upward — escalation approvals
  are gated by `roles/strategy-management/finops-controller.md`.
- **Prompt caching on + prefix-stable prompts; line-range reads; grep first; fresh thread per task.**
- **Budget ledger:** copy `finops/cost-tracking-template.md` → `docs/finops/ledger.md`;
  cap + alert thresholds 50/80/100 % + per-phase checkpoints; record actuals after every phase.
- **Empirical warning (KI_CINEHAUS, Dec 2026):** $73.91 actual vs $16.88 counterfactual when
  the cheap tier had done the escalation-tier tokens → up to **77 % savings** by strict routing
  (`finops/FINOPS_MODEL_OPTIMIZATION_REPORT.md` §4).
- **Infra:** explicit CPU/RAM limits on every staging/production container + worst-case
  sum check; local dev stays unthrottled with optional tools behind Docker profiles
  (`finops/infrastructure-cost-control.md`).
- **Estimate before spending:** `scripts/audit/token_budget_estimator.py --tier <N> --cost`
  estimates context tokens and USD per tier; >2× budget = stop and narrow the scope.

## 6. Reading order (new team / new agent)

1. `AGENTS.md` — rules of engagement.
2. `tiers/tier_selection_questionnaire.md` — pick your tier.
3. `tiers/scaling_matrix.md` — which artifacts your tier activates.
4. `workflows/01-discovery-specification.md` — idea → spec.
5. `workflows/05-vertical-slice-protocol.md` — the loop for *every* feature.
6. Your tier's active artifacts only.

**Resuming an active project in a fresh thread:** start with
`workflows/00-handoff-snapshot.md` — it replaces a repo re-read; decisions that bind
across threads live in `adr/` (`adr/000-template.md`).

**Before the first vertical slice (data-heavy work):**
`blueprints/analysis/data-and-state-modeling.md` (+ `roles/architecture/discovery-domain-analyst.md`)
for the ERD, state machines and edge-case matrix.

**Using the context-routing layer (v1.10.0):** open `MANIFEST.md`, load `00_core/` +
exactly one matching dimension file per active stack, and hand PLAN → ACT over via
`HANDOFF_CHECKLIST.md`.

Do **not** read the whole repo. Load only what the current task and tier require —
that is the point of the routing design (`TEMPLATE_INDEX.md` §2 context budgets).

## 7. Tiers at a glance

| Tier | Scope | Gate |
|---|---|---|
| **1 — Simple / MVP** | 1 app, 1 DB, few screens | lint + smoke |
| **2 — Standard full-stack** | API, auth, migrations, CI | unit + API contract |
| **3 — Multi-service** | services, workers, cache, SLAs | + containerized integration + layout regression |
| **4 — Enterprise / distributed** | microservices, orchestration, observability, zero-downtime | + staging parity + canary + rollback |

Details: `tiers/tier1-simple-mvp.md` … `tiers/tier4-enterprise-distributed.md`.

## 8. Principles carried over from KI_CINEHAUS

1. **Core first, integrations optional** — app + DB always run alone; the rest behind a flag, default OFF.
2. **Vertical slices only** — analyze → spec → plan → implement → unit → integration → layout-verify, then next slice.
3. **Server-side truth** — prices, permissions, state recomputed server-side.
4. **One language** — English identifiers/comments/commits from line one.
5. **No framework dogma** — but never forbid dev-only tooling (tests, static analysis).
6. **Secrets only from env or an encrypted store** — proven by an automated scan.
7. **Cost is a first-class NFR** — model routing + budget ledgers are part of design.
8. **FE ↔ BE boundary** — contract-first API; frontend never holds business logic, backend never emits presentation.
9. **Anti-drift & circuit breaker** — files stay under ~350 lines, edits are targeted diffs, and after 3 consecutive failures the agent stops, logs the root cause and asks the human (`AGENTS.md` §2d).
10. **Dev/Test AI, Production AI-free** — AI agents operate only in Dev & Test; production is changed by humans with deterministic automation and checksummed handover packages (`AGENTS.md` §2e, `blueprints/infrastructure/prod-handover-protocol.md`).


