# Domain-Agnostic Extensions (2026-12-17)

This file indexes the domain-agnostic additions layered on top of the existing
Enterprise AI Project Template (v1.1.0, software-engineering focused). It does
**not** modify any existing curated file (README.md, AGENTS.md, TEMPLATE_INDEX.md).

## Single source of truth
| File | Purpose |
|---|---|
| `SYSTEM_INVENTORY.md` | **Dev/Test example blueprint** — sanitized workstation OS/hardware/runtimes/network-ports/security-boundaries/project-handover paths. Reference or symlink everywhere; never duplicate. |
| `rules/3TIER_PIPELINE.md` | Canonical **3-Tier Asset & AI Escalation Pipeline** (Tier 1 code-first → Tier 2 local AI → Tier 3 cost-optimized cloud). |

## Domain examples (`examples/`)
| Domain | Folder | Contents |
|---|---|---|
| Software engineering | `examples/01_software_engineering/` | AGENT.md, PROJECT_CHARTER.md, docker-compose.example.yml, Makefile |
| Design & media | `examples/02_design_and_media/` | AGENT.md, PROJECT_CHARTER.md, storyboards/, assets/, blender_scene_template.py |
| Infrastructure & sysadmin | `examples/03_infrastructure_and_sysadmin/` | AGENT.md, PROJECT_CHARTER.md, kvm/, lxc/, docker/ (+networking), virtualbox/ |

Every example `AGENT.md` embeds the 3-Tier pipeline and points to
`SYSTEM_INVENTORY.md`.

## Deterministic asset generators (`scripts/asset_generator/`)
Stdlib-only (no Pillow/numpy required), zero external APIs, Tier-1 by design:
- `generate_icon.py` — SVG placeholder (text label) + PNG placeholder (colour tile)
- `generate_audio.py` — WAV cues (tone / sweep / noise / chime / click / pad)
- `generate_diagram.py` — SVG block/flow diagram from JSON spec (or `--demo`)
- `generate_3d_placeholder.py` — Wavefront `.obj` mesh (cube / pyramid / prism)

## Project initializer (`scripts/project_init/init_project.py`)
```bash
python3 scripts/project_init/init_project.py --interactive   # wizard: recommends tier + monthly cost, human decides
python3 scripts/project_init/init_project.py \
  --name MY_PROJECT --domain software|design|infra --tier 2 --ide claude --target /path/to/new/project
```
Copies ONLY the chosen tier/domain artifacts, substitutes `{{PROJECT_NAME}}`, installs the
selected IDE adapter(s) from `adapters/`, pre-fills `docs/finops/ledger.md`, and symlinks
`docs/SYSTEM_INVENTORY.md` to the central inventory.
Flags: `--tier 1-4`, `--domain software|design|infra` (media = legacy alias),
`--ide claude|cursor|cline|copilot|all|none`, `--dry-run`, `--force`.

## Domain-specialized roles & conditional skills (2026-12-19, v1.3.0)

Roster grew **21 → 27** personas. Three proposed specializations were merged into existing
owners instead of creating duplicates (see `EXPERT_ROLES.md` §5).

| Addition | Kind | Domain / tier |
|---|---|---|
| `roles/architecture/discovery-domain-analyst.md` | new persona | all tiers (greenfield, `workflows/01`; T1 opt) |
| `roles/strategy-management/finops-controller.md` | new persona | all tiers — escalation gate, 85/12/3, budgets (T1/T2 opt) |
| `roles/engineering/ai-prompt-eval-engineer.md` | new persona | software + AI (T2 opt, T3/T4) |
| `roles/engineering/sre-disaster-recovery.md` | new persona | infrastructure + T3/T4 software (T2 opt) |
| `roles/engineering/network-edge-specialist.md` | new persona | infrastructure, **T3–T4 only** (T3 opt) |
| `roles/quality-docs/security-hardening-auditor.md` | new persona | any exposure surface (T1/T2 opt, T3/T4) |
| `skills/localization-i18n/SKILL.md` | **conditional skill** | `02_design_and_media` + frontend UI only — **never** `03_infrastructure_and_sysadmin` |
| `adr/000-template.md` | governance template | binding decisions + persistent memory across threads |
| `workflows/00-handoff-snapshot.md` | workflow | resume an active project in a fresh thread (`opt`, all tiers) |
| `blueprints/analysis/data-and-state-modeling.md` | analysis blueprint | ERD/state machines/edge cases before the first slice (T1 opt, ✅ T2+) |

Merged aliases: Technical Writer & Knowledge Curator → `quality-docs/senior-documentation-specialist.md` ·
Infrastructure & Systems Architect → `architecture/senior-principal-infrastructure-architect.md` ·
Platform & IaC Automation Engineer → `engineering/senior-infrastructure-engineer.md`.

Infrastructure-domain personas enforce the safety protocol defined in
`roles/_routing_matrix.md` §5: **read-only discovery → snapshot/rollback plan → execute →
update `SYSTEM_INVENTORY.md`**. Domain routing overrides for `02_…` / `03_…` are in the
same file (§5).

## Audit suite, hardened infra blueprints, CI & human decision gate (2026-12-19, v1.4.0)

| Addition | Kind | Domain / tier |
|---|---|---|
| `adr/000-template.md` (rewritten) | governance template | conflict order · FinOps impact · options table · rollback plan |
| `workflows/00-handoff-snapshot.md` (rewritten) | workflow | tier/domain/persona · verified slices · inventory/ledger · blockers/ADRs · next slice + budget |
| `blueprints/analysis/data-and-state-modeling.md` (rewritten) | analysis blueprint | Mermaid `erDiagram` + `stateDiagram-v2`, server-side validation, edge-case matrix, exit gate |
| `blueprints/infrastructure/docker-compose-hardened.yml` | hardened blueprint | non-root, read-only, `cap_drop: ALL`, loopback binds, internal network, profiles A/B/C |
| `blueprints/infrastructure/server-baseline-hardening.md` | hardened blueprint | read-only discovery, `at` rollback timer, Ed25519 SSH, ufw/nftables, hosting cost matrix |
| `scripts/audit/verify_repo_integrity.py` | audit CLI | links · role counts · English-only · index coverage (`--strict`, `--interactive`) |
| `scripts/audit/secret_scanner.py` | audit CLI | API keys / PEM keys / hardcoded secrets (`--staged`, `--interactive`) |
| `scripts/audit/token_budget_estimator.py` | audit CLI | chars/words/tokens + USD cost vs budgets (`--tier`, `--cost`, `--interactive`) |
| `scripts/audit/decision_advisor.py` | decision CLI | human-in-the-loop menus for `ai` / `infra` / `tier` (`--json`, `--choice`) |
| `.github/workflows/template-lint.yml` | CI | push / PR / `workflow_dispatch` with `strict_mode` on Python 3.12 |

The **Human-in-the-Loop Decision Gate** (`AGENTS.md` §2c) is enforced in
`rules/3TIER_PIPELINE.md` and `finops/model-routing-table.md` §6.

## Adapters, bootstrap CLI & one-shot examples (2026-12-19, v1.5.0)

| Addition | Kind | Purpose |
|---|---|---|
| `adapters/CLAUDE.md` · `adapters/.cursorrules` · `adapters/.clinerules` · `adapters/copilot-instructions.md` | AI-tool adapters (<35 lines each) | read `AGENTS.md` first · route via `TEMPLATE_INDEX.md` · obey the §2c decision gate and §2d anti-drift rules |
| `scripts/project_init/init_project.py` (upgraded) | bootstrap CLI | interactive wizard + `--tier/--domain/--ide`; recommends tier + est. monthly cost; selective copy; adapter install; ledger pre-fill |
| `examples/*/reference_run/` (9 files) | one-shot references | filled `ADR-001-example.md`, `00-handoff-snapshot-example.md`, `ledger-example.md` per domain |

Anti-drift rules live in `AGENTS.md` §2d: 350-line file cap · diff-only edits ·
stop-after-3-failures circuit breaker.

## Dev/Test-only AI, handover protocol & generalized integrations (2026-12-19, v1.6.0)

| Addition | Kind | Purpose |
|---|---|---|
| `AGENTS.md` §2e | binding rule | AI agents operate **only** in Dev/Test; no AI session touches production |
| `blueprints/infrastructure/prod-handover-protocol.md` | blueprint | Dev/Test (AI) → Production (AI-free) boundary · handover package layout · deterministic requirements · human execution model · copy-ready Production Release Checklist |
| `examples/prod_handover_template/` | example skeleton | copy-ready handover package (`artifacts/`, `migrations/`, `runbooks/`, `checksums.sha256`, `RELEASE_CHECKLIST.md`) |
| `SYSTEM_INVENTORY.md` (rebuilt) | reference example | 6 Dev/Test sections + template example notice + sanitized placeholders |
| `blueprints/architecture/decoupling-core-integrations.md` (generalized) | blueprint | any optional external integration (identity/SSO, email/notifications, AI/LLM, payments, storage/groupware, webhooks); LDAP/Mail/AI kept as reference example |
| `USAGE_GUIDE.md` §7 | operational handbook | Dev/Test (AI) → Production (AI-free) handover workflow |

Production deployments, server provisioning, infrastructure automation and manual
installations are executed **without AI** by human DevOps engineers and system
administrators, using deterministic automation and reviewed runbooks.

## Universal capability binding & local stack (2026-12-19, v1.7.0)

Roster grew **27 → 31** personas; a new routing domain `04_universal_and_local_stack` binds
project capabilities to roles, skills and blueprints (`roles/_routing_matrix.md` §5.1).

| Addition | Kind | Purpose |
|---|---|---|
| `PROJECT_PROFILE.yaml` | binding profile | tier, `security_mode` (local-only / hybrid / cloud-enabled), `capabilities`, `local_endpoints`, extensible `custom_tools` (incl. `required_in_dev`), `setup` (`os_targets: [windows, macos, linux]`, dry-run, prerequisites), `constraints` |
| `AGENTS.md` §2f | binding rule | read the profile at session start; activate only declared capabilities; block cloud LLM calls in `local-only`; custom tools via the universal contract |
| `roles/engineering/local-ai-runtime-engineer.md` | new persona | Ollama / LM Studio / llama.cpp, quantization, VRAM/RAM budget, `/api/tags` + `/v1/models` health checks |
| `roles/engineering/automation-workflow-architect.md` | new persona | n8n / ComfyUI flows, webhook contracts, async queues, idempotency, loop protection, JSON sanitisation |
| `roles/engineering/system-scripting-specialist.md` | new persona | PowerShell / Bash / Python tooling, fail-fast headers, `--dry-run` / `-WhatIf`, portable paths |
| `roles/engineering/desktop-client-architect.md` | new persona | Electron / Tauri / Python GUIs, typed IPC isolation, OS-standard data paths, child-process lifecycle |
| `skills/local-inference-routing/` · `skills/workflow-json-handling/` · `skills/cross-platform-scripting/` · `skills/desktop-ipc-security/` · `skills/universal-tool-onboarding/` | operator skills | endpoint routing · controlled JSON exemption · dry-run scripting · renderer isolation · arbitrary tool onboarding |
| `blueprints/universal/universal-tool-and-setup-adapter.md` | blueprint | 4-Step Universal Integration Contract + standard `setup/` layout (`check_prerequisites`, `install_dev`, `run_local`, `adapters/`) |
| `blueprints/ai-local/local-llm-adapter.md` | blueprint | unified `health_check()` / `generate()`, local-first routing chain, FinOps token/latency logging |
| `blueprints/automation/node-workflow-integration.md` | blueprint | `workflows_external/` layout (n8n + ComfyUI UI/API JSON), `202 Accepted` + polling, Error Trigger |
| `blueprints/language-stacks/scripting-standards.md` | blueprint | copy-ready PowerShell / Bash / Python starter templates |
| `blueprints/desktop/standalone-app-architecture.md` | blueprint | typed IPC topology, OS-standard data paths, child-process lifecycle |
| `SYSTEM_INVENTORY.md` §4.6 | reference | Dev/Test local ports: `11434` Ollama · `1234` LM Studio · `5678` n8n · `8188` ComfyUI |

`security_mode: local-only` is a hard block on external LLM hosts; every local endpoint is a
loopback Dev/Test service (`AGENTS.md` §2e, §2f).

## Documentation modularization & Dev/Test environment layer (2026-12-20, v1.8.0)

| Addition | Kind | Purpose |
|---|---|---|
| `PROVENANCE.md` (new) | root document | provenance · versioning strategy (`MAJOR.MINOR.PATCH` rules, verification gate, append-only history) · full release history v1.0.0 → v1.8.0 · license & attribution — extracted from `README.md` §9, which keeps a summary + link |
| `environments/ENV_SETUP_TEMPLATE.md` (new) | template | per-project Dev/Test environment document: project & environment metadata · OS & container runtime · core language & runtime versions · software stack & dependencies (datastores, brokers, vector stores, local AI runners, apt/flatpak) · environment variables & secrets management · setup/build/verification commands · hardware/resource constraints · instantiation checklist |
| `environments/README.md` (new) | folder index | instantiate per project (`cp … <project>/docs/ENV_SETUP.md`), naming per environment type (`ENV_SETUP.md` · `.test.md` · `.staging.md`), single-source-of-truth map, guardrails |
| `SYSTEM_INVENTORY.md` §2.4 / §3.5 / §3.9 (extended) | host inventory | GPU/driver notes (Radeon 680M `gfx1035`, Vulkan vs. ROCm override, `/dev/kfd`, vLLM not sensible), Flatpak editor-sandbox note, Ubuntu base-install baseline |
| `rules/3TIER_PIPELINE.md` · `examples/*/AGENT.md` · `examples/03_infrastructure_and_sysadmin/PROJECT_CHARTER.md` (deduplicated) | reference cleanup | hardware/path duplicates replaced by references to `SYSTEM_INVENTORY.md` §2.2/§2.4/§3.4 |

Host facts have exactly one home (`SYSTEM_INVENTORY.md`); project stacks have exactly one
template (`environments/ENV_SETUP_TEMPLATE.md`); release history has exactly one home
(`PROVENANCE.md`). `README.md` §9 is a summary + link only.

## Relationship to the existing template
- The existing `AGENTS.md` / `tiers/` / `workflows/` remain the software-engineering
  contract. The 3-Tier pipeline (`rules/3TIER_PIPELINE.md`) is the canonical
  asset/AI escalation rule reused by all three domains.
- See also `examples/README.md` and `scripts/README.md`.
