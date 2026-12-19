# Enterprise AI Project Template — v1.7.0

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
| `USAGE_GUIDE.md` | Operational handbook for **new & existing (brownfield) projects**: Quick Decision Matrix · manual setup · automated CLI bootstrap · agent-driven lifecycle · IDE/CLI integration (Claude Code, Cursor, Cline, Copilot, OpenCode, Hermes, VS Code) · 4-stage brownfield adoption path + copy-paste onboarding prompt · Dev/Test (AI) → Production (AI-free) handover workflow (§7) |
| `SYSTEM_INVENTORY.md` | **Public Dev/Test example blueprint** — sanitized workstation OS/hardware/runtimes/network-ports/security-boundaries/project-handover paths (single source of truth — replace with your own or symlink; never duplicate) |
| `DOMAIN_EXTENSIONS.md` | Index of the domain-agnostic layer (3-Tier pipeline, domain examples, asset generators, project initializer) |
| `adr/` | `000-template.md` — Architecture Decision Records: binding governance overrides + persistent architectural memory across threads |
| `adapters/` | 4 thin entry-point wrappers (<35 lines each) for AI coding tools: `CLAUDE.md` (Claude Code) · `.cursorrules` (Cursor) · `.clinerules` (Cline / Roo Code) · `copilot-instructions.md` (→ `.github/`) — read `AGENTS.md` first, route via `TEMPLATE_INDEX.md`, obey §2c + §2d |
| `roles/` | 31 personas in 5 category folders (`architecture/`, `engineering/`, `design-ux/`, `strategy-management/`, `quality-docs/`) + `_routing_matrix.md` — task→persona, tier→persona, domain-aware routing (`01_software_engineering`, `02_design_and_media`, `03_infrastructure_and_sysadmin`, `04_universal_and_local_stack`), conflict order, infrastructure safety protocol |
| `tiers/` | Tier 1–4 files, selection questionnaire, scaling matrix |
| `workflows/` | 00 handoff-snapshot · 01 discovery · 02 architecture-incremental · 03 testing-verification · 04 debugging-postmortem · 05 vertical-slice-protocol |
| `finops/` | `llm-token-optimization.md` · `model-routing-table.md` · `infrastructure-cost-control.md` · `cost-tracking-template.md` · `FINOPS_MODEL_OPTIMIZATION_REPORT.md` · `openrouter_*.md` · `2026-12-14_*.md` (research notes) · `reference/` |
| `blueprints/` | `_manifest.md` · analysis/ (data-and-state-modeling) · architecture/ (rbac-auth, database-migrations, contract-first, decoupling) · **api/** (api-contract) · **frontend/** (frontend-architecture, opendesign-integration) · **backend/** · testing/ (pyramid, layout-regression, integration-environments) · security/ (headers, secrets-and-crypto) · infrastructure/ (docker-compose-hardened.yml, server-baseline-hardening.md, prod-handover-protocol.md) · cicd/ · language-stacks/ (stack-agnostic-core, php-reference, **scripting-standards**) · **universal/** (universal-tool-and-setup-adapter) · **ai-local/** (local-llm-adapter) · **automation/** (node-workflow-integration) · **desktop/** (standalone-app-architecture) · reference/php-templates (19 copy-ready files incl. `core/` skeleton) |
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
- **Infra:** explicit CPU/RAM limits on every container + worst-case sum check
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

## 9. Provenance, versions & license

- **v1.7.0** (19.12.2026): **universal capability & tool binding** —
  `PROJECT_PROFILE.yaml` (project tier, `security_mode` local-only/hybrid/cloud-enabled,
  `capabilities` scripting/local_ai/automation/desktop_client, `local_endpoints`,
  extensible `custom_tools`, `setup`, `constraints`); **`AGENTS.md` §2f — Project
  Capability & Tool Binding** (read the profile at session start, activate only declared
  capabilities, block cloud LLM calls in `local-only`, onboard custom tools via the
  universal contract); **cross-platform by design** — `setup.os_targets: [windows, macos,
  linux]`, Bash 3.2+ safe scripts (macOS default shell: no `declare -A`, no `mapfile`, no
  GNU-only `sed -i`), `pathlib.Path` + `shutil.which`, Python 3.10+ starters, `HMAC-SHA256`
  webhook auth, and OS-standard desktop data paths (`%APPDATA%` · `~/Library/Application
  Support/` · `~/.config/`); roster **27 → 31** with 4 new engineering personas
  (`local-ai-runtime-engineer`, `automation-workflow-architect`,
  `system-scripting-specialist`, `desktop-client-architect`) and routing domain
  `04_universal_and_local_stack` (`roles/_routing_matrix.md` §5.1); 5 new operator skills
  (`local-inference-routing`, `workflow-json-handling`, `cross-platform-scripting`,
  `desktop-ipc-security`, `universal-tool-onboarding`); 5 new blueprints
  (`blueprints/universal/universal-tool-and-setup-adapter.md` — the 4-Step Universal
  Integration Contract + standard `setup/` layout, `blueprints/ai-local/local-llm-adapter.md`,
  `blueprints/automation/node-workflow-integration.md`,
  `blueprints/language-stacks/scripting-standards.md`,
  `blueprints/desktop/standalone-app-architecture.md`); `SYSTEM_INVENTORY.md` §4.2/§4.3/§4.6
  register the Dev/Test local ports (`11434` Ollama, `1234` LM Studio, `5678` n8n,
  `8188` ComfyUI); indexes, manifests, scaling matrix and catalogs synchronized.
- **v1.6.0** (19.12.2026): **Dev/Test (AI) → Production (AI-free) boundary** —
  `AGENTS.md` §2e (Dev/Test-only AI execution), new
  `blueprints/infrastructure/prod-handover-protocol.md` (allowed/forbidden AI actions,
  deterministic handover package, human execution model, copy-ready Production Release
  Checklist) and `examples/prod_handover_template/` (copy-ready package skeleton:
  `artifacts/`, `migrations/`, `runbooks/`, `checksums.sha256`, `RELEASE_CHECKLIST.md`);
  `SYSTEM_INVENTORY.md` rebuilt as a **public Dev/Test example blueprint** (6 sections:
  environment scope · OS & hardware · runtimes & dependencies · network & port map ·
  security & access boundaries · project/test/handover paths) with a template example
  notice and sanitized placeholders; `blueprints/architecture/decoupling-core-integrations.md`
  generalized from LDAP/mail/AI to **any optional external integration** (identity/SSO,
  email/notifications, AI/LLM, payments, storage/groupware, webhooks — LDAP/Mail/AI kept as
  reference example); `USAGE_GUIDE.md` §7 handover workflow; indexes, manifest, scaling
  matrix and examples README synchronized.
- **v1.5.0** (19.12.2026): AI-tool **adapters** (`adapters/` — `CLAUDE.md`, `.cursorrules`,
  `.clinerules`, `copilot-instructions.md`; <35 lines each, read `AGENTS.md` first);
  **interactive cost-aware bootstrapper** `scripts/project_init/init_project.py`
  (`--interactive` wizard recommends tier + est. monthly cost, the human decides;
  `--tier/--domain/--ide`, selective tier/domain copy, adapter install, ledger pre-fill);
  **Agent Anti-Drift & Circuit-Breaker Rules** in `AGENTS.md` §2d (350-line file cap,
  diff-only edits, stop after 3 consecutive failures); **one-shot reference artifacts**
  `examples/*/reference_run/` (`ADR-001-example.md`, `00-handoff-snapshot-example.md`,
  `ledger-example.md` per domain); indexes, scaling matrix and `examples/README.md`
  synchronized; **brownfield adoption playbook** — `USAGE_GUIDE.md` operational handbook
  with the non-destructive 4-stage incremental path for existing projects (linked from
  Option C above).
- **v1.4.0** (19.12.2026): mandatory **Human-in-the-Loop Decision Gate** (`AGENTS.md` §2c;
  enforced in `rules/3TIER_PIPELINE.md` + `finops/model-routing-table.md` §6) — options +
  cost + recommendation, then the human decides; **dual-mode audit suite**
  `scripts/audit/` (`verify_repo_integrity.py`, `secret_scanner.py`,
  `token_budget_estimator.py`, `decision_advisor.py`; stdlib only, CI exit codes + human
  `--interactive` modes); **CI** `.github/workflows/template-lint.yml` (push / PR /
  `workflow_dispatch`); **hardened infrastructure blueprints**
  `blueprints/infrastructure/` (`docker-compose-hardened.yml` with cost profiles A/B/C,
  `server-baseline-hardening.md` with `at` rollback timer + hosting cost matrix);
  rewritten `adr/000-template.md`, `workflows/00-handoff-snapshot.md`,
  `blueprints/analysis/data-and-state-modeling.md` (Mermaid ERD + state diagrams);
  indexes, scaling matrix and catalogs synchronized.
- **v1.3.0** (19.12.2026): roster 21 → 27 — new specialist personas
  (`architecture/discovery-domain-analyst`, `strategy-management/finops-controller`,
  `engineering/ai-prompt-eval-engineer`, `engineering/sre-disaster-recovery`,
  `engineering/network-edge-specialist`, `quality-docs/security-hardening-auditor`);
  merged aliases — Technical Writer & Knowledge Curator →
  `quality-docs/senior-documentation-specialist.md`, Infrastructure & Systems Architect →
  `architecture/senior-principal-infrastructure-architect.md`, Platform & IaC Automation
  Engineer → `engineering/senior-infrastructure-engineer.md`; conditional
  `skills/localization-i18n/` (Design/Media + frontend only) and domain-aware routing
  (`roles/_routing_matrix.md` §5, infrastructure safety protocol); new governance &
  analysis templates `adr/000-template.md`, `workflows/00-handoff-snapshot.md`,
  `blueprints/analysis/data-and-state-modeling.md`; index/tier registries refreshed.
- **v1.2.0** (17.12.2026): documented the domain-agnostic layer already in the repo —
  `SYSTEM_INVENTORY.md`, `DOMAIN_EXTENSIONS.md`, `rules/3TIER_PIPELINE.md`, `examples/`
  (3 domain examples), `scripts/` (`asset_generator/`, `project_init/`); README folder
  table + provenance updated (no curated policy files changed).
- **v1.1.0** (16.12.2026): + `blueprints/api`, `blueprints/frontend`, `blueprints/backend`
  (FE↔BE separation), FE/BE boundary in `AGENTS.md` §2b + engineer role, FinOps optimization
  report + OpenRouter analyses, `TEMPLATE_INDEX.md` updates.
- **v1.0.0** (Dec 2026): initial suite derived from `KI_CINEHAUS` Rev. 39–44
  (`docs/`, `AGENT.md`, after-action reports).
- **License:** MIT (see `LICENSE`). Reuse freely; keep the copyright notice.
