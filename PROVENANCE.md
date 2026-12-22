# PROVENANCE.md — Provenance, Versions & License

> Standalone companion to `README.md` §9. Single source of truth for this repository's
> origin, release history and license terms — `README.md` keeps a one-paragraph summary
> and links here. **License: MIT · Language: English only.**
> Last updated: 2026-12-22

---

## 1. Provenance

| Field | Value |
|---|---|
| Repository | `AI_PROJECT_TEMPLATES` — Enterprise AI Project Template |
| Publisher | `daniel3110-IT/AI_PROJECT_TEMPLATES` (GitHub template repository) |
| Origin | Built from the hard-won lessons of `AI_CINEHAUS_Cinemasystem_SASS` (Rev. 11 → 45), generalized so no project relearns them |
| First release | v1.0.0 (Dec 2026) — initial suite derived from `KI_CINEHAUS` Rev. 39–44 (`docs/`, `AGENT.md`, after-action reports) |
| Current version | **v1.12.0** (2026-12-22) |
| Scope | **Dev & Test environments only** — Production stays AI-free (`AGENTS.md` §2e) |
| Nature | A GitHub template repository, not a runnable app: the operating system a human + AI team boots **before** the first line of product code |
| License | MIT (see [`LICENSE`](./LICENSE)) |

## 2. Versioning Strategy

### 2.1 Rules

- **Scheme:** `MAJOR.MINOR.PATCH`, dated `YYYY-MM-DD` in the entry.
- **MAJOR** — a change that invalidates artifacts already copied into a project (agent
  contract in `AGENTS.md`, file layout, `PROJECT_PROFILE.yaml` schema).
- **MINOR** — new artifacts: roles, skills, blueprints, workflows, tiers, adapters, scripts,
  documentation modules or index structures (existing curated files stay compatible).
- **PATCH** — wording, link, lint or typo fixes; no new artifacts.
- **Every release** updates, in the same change: the version badge in the `README.md` title,
  the summary in `README.md` §9, the release history below, and every index the change
  touches (`TEMPLATE_INDEX.md`, `tiers/scaling_matrix.md`, `DOMAIN_EXTENSIONS.md`,
  `USAGE_GUIDE.md`). Lower-precedence documents are fixed to match higher ones
  (`TEMPLATE_INDEX.md` §3).
- **Verification gate:** `python3 scripts/audit/verify_repo_integrity.py --strict` and
  `python3 scripts/audit/secret_scanner.py` must exit `0` before a release is tagged.
- **History is append-only** — entries are never rewritten; a correction is a new entry.
- **No secrets, no personal identifiers** — `.env` files stay gitignored (`.gitignore`);
  `PROJECT_PROFILE.yaml` carries `schema_version`, never credentials.

### 2.2 Release history (newest first)

- **v1.12.0** (2026-12-22): **governance documentation layer** — new `CONTRIBUTING.md`
  (how to add a role, skill, blueprint, workflow, tier, adapter or governance doc;
  validation + PR checklist), new `SECURITY.md` (supported versions, vulnerability
  reporting, automated security gates, inherited secret/AI-boundary rules) and new
  `MAINTAINERS.md` (release checklist, review gates, run-record locations);
  `README.md` (badge + folder rows), `TEMPLATE_INDEX.md`, `EXECUTION_PLAN.md`,
  `BUG_FIX_LOG.md` and a new `docs/handoff/2026-12-22-v1.12.0-delta.md` synchronized.
- **v1.11.0** (2026-12-22): **reusable knowledge base + multi-wave tracking + identity map** — new
  `PROJECT_KNOWLEDGE/` copy-carry knowledge base (`README.md` + 4 domain-agnostic module
  templates: `01_ARCHITECTURE_AND_STRUCTURE.md`, `02_TECH_STACK_AND_INFRA.md`,
  `03_SECURITY_NETWORK_SOCKETS.md`, `04_REUSABLE_PATTERNS_AND_LESSONS.md`; English only,
  ≤350 lines, no secrets) generalized from the source project's knowledge base; new
  `AGENTS.md` §2h (Reusable Knowledge Base) binding rule; new
  `workflows/06-open-topics-tracker.md` (multi-wave task register + per-topic slice detail +
  session verification evidence); new `docs/guidelines/language-identity-map.md` (rename-wave
  and deferred-legacy-name recording); `TEMPLATE_INDEX.md`, `MANIFEST.md`, `README.md`,
  `workflows/README.md` and `docs/guidelines/README.md` synchronized.
- **v1.10.0** (2026-12-22): **context-routing layer (lazy-loading router)** — new
  `MANIFEST.md` (5-dimension lookup router: App Type · Language/Framework · Database ·
  Architecture · Infra/OS; per-session load of `00_core/` + one matching dimension file +
  the active model file; Common Recipes; token-budget rules); new numbered documentation
  layer `00_core/` (`engineering_standards.md`, `token_economy.md`) · `01_roles/`
  (`roles_matrix.md` — 4 routing-layer personas) · `02_models/` (`plan_qwen36_plus.md`,
  `act_deepseek_v41_flash.md`) · `03_architectures/` (multi_tenancy, microservices_modular,
  app_desktop_systems, single_instance_systems, single_multi_tenant_blueprints) ·
  `04_languages_frameworks/` (web_frontend, backend_enterprise, desktop_native,
  desktop_web_native, systems_lowlevel, automation_scripting, database_systems) ·
  `05_infrastructure_os/` (os_and_targets, containers_orchestration,
  iac_terraform_opentofu, virtualization_hypervisors) · `06_performance_optimization/`
  (database_caching, compute_memory_ui) · `07_skills_workflows/` (`sop_workflows.md`);
  new `HANDOFF_CHECKLIST.md` (PLAN → ACT transition contract) and `BUG_FIX_LOG.md`
  (ACT-mode micro-planning & bug-fix log); prompt helpers `agent_workflow_prompt.md`/`.txt`
  and `chat_ai_prompt.txt`; `README.md` §1/§3/§6 document the layer.
- **v1.9.0** (2026-12-22): **guidelines layer + fast Dev stack + FinOps mode discipline** —
  new `docs/guidelines/` (`README.md` index + `coding-guidelines.md`,
  `engineering-guidelines.md`, `security-guidelines.md`, `operational-guidelines.md`,
  `ui-ux-guidelines.md`; binding project-level conventions, one file per task,
  `AGENTS.md` §2g); new unthrottled `blueprints/infrastructure/docker-compose.dev.yml`
  (no `deploy.resources.limits`, core `app` + `db` only, optional services behind Docker
  `profiles` — `tools`: phpmyadmin/mailpit, `full`: redis/ai-worker, dev OPcache ini
  mount, fast 5s DB healthcheck) split from `docker-compose-hardened.yml` (staging/prod
  limits); `reference/php-templates/opcache.ini` added and wired through `bootstrap.sh`
  + dev compose; `blueprints/language-stacks/php-reference.md` gains the Dev OPcache
  configuration (§5) and `< 2–3 s` timeout guidance (§6); redirect-prevention checklist
  in `server-baseline-hardening.md` §7 + `session-hardening.md` §7; `finops/` cost docs
  distinguish Local Dev (unthrottled, profiles) from Staging/Production (mandatory
  limits); `AGENTS.md` §2d rules 4–5 — Stay-in-ACT (no mode-hopping) + New-Chat reset at
  15–20 turns via `workflows/00-handoff-snapshot.md` (mirrored in `EXECUTION_PLAN.md` §3,
  `finops/llm-token-optimization.md` §2.7–2.8); 4 new failure-mode rows in `README.md` §1
  and `docs/lessons-learned-and-pitfalls.md`; indexes, manifest and catalogs
  synchronized; Docker/PHP performance pack — `reference/php-templates/dockerignore`
  (`.dockerignore`), BuildKit apt cache mounts in the Dockerfile, extended Dev OPcache
  tuning (`interned_strings_buffer=16`, `max_accelerated_files=10000`, JIT tracing
  `jit_buffer_size=64M`) and realpath cache (`realpath_cache_size=4096K`,
  `realpath_cache_ttl=600`).
- **v1.8.0** (2026-12-20): **documentation modularized + Dev/Test environment layer** —
  §9 extracted from `README.md` into this standalone `PROVENANCE.md` (provenance ·
  versioning strategy · release history · license & attribution) and replaced in
  `README.md` by a summary + link; new `environments/` folder with
  `environments/ENV_SETUP_TEMPLATE.md` (project & environment metadata · OS & container
  runtime · core language & runtime versions · software stack & dependencies · environment
  variables & secrets management · setup, build & verification commands ·
  hardware/resource constraints · instantiation checklist) and `environments/README.md`
  (per-project instantiation, naming, cross-links); `SYSTEM_INVENTORY.md` extended with the
  host GPU/driver notes (§2.4) and the Ubuntu base-install baseline (§3.9) consolidated
  from the scattered notes, and the duplicated hardware fragments in
  `rules/3TIER_PIPELINE.md`, `examples/*/AGENT.md` and
  `examples/03_infrastructure_and_sysadmin/PROJECT_CHARTER.md` replaced by references to the
  inventory; indexes (`TEMPLATE_INDEX.md`, `USAGE_GUIDE.md`, `DOMAIN_EXTENSIONS.md`)
  synchronized.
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

## 3. License & Attribution

- **License:** MIT — full text in [`LICENSE`](./LICENSE). Reuse freely; keep the copyright
  notice in every copy, derivative or redistribution.
- **Attribution (etiquette, not an obligation):** when a project boots from this template,
  keep a one-line reference in its `README.md` ("bootstrapped from `AI_PROJECT_TEMPLATES`
  vX.Y.Z") and keep the copyright notice intact.
- **Origin credit:** the rules, roles, tiers, workflows and FinOps guardrails generalize
  lessons from `AI_CINEHAUS_Cinemasystem_SASS` (Rev. 11 → 45); the project-specific code of
  that system is **not** part of this repository.
- **No third-party code bundled:** scripts under `scripts/` are stdlib-only and
  MIT-compatible; `skills/` follows the open `SKILL.md` convention (one directory per skill,
  YAML frontmatter with `name` + `description`); `blueprints/reference/php-templates/` is
  original template material.
- **Dependencies:** any package, image, model or API a project adds falls under that
  project's own license review — record it in the project `adr/` and in its
  `docs/ENV_SETUP.md` (`environments/ENV_SETUP_TEMPLATE.md` §4).
- **Content policy:** repository language is **English only** (enforced by
  `scripts/audit/verify_repo_integrity.py` — `[i18n]`); no personal identifiers, real
  credentials or production data in any file — `SYSTEM_INVENTORY.md` is a sanitized example
  blueprint using `«…»` placeholders for exactly this reason.
