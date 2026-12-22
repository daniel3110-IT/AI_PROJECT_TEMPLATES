# USAGE_GUIDE.md — Operational Handbook

> How to use this template in practice: manual setup, the automated CLI bootstrap,
> agent-driven execution, IDE/terminal tool integration — and **adopting it into an
> already existing (brownfield) project** without a rewrite. The binding contract is
> `AGENTS.md`; this guide is the how-to. **English only · stdlib-only scripts.**

## 1. Quick Decision Matrix

| Your situation | Recommended path | Start here |
|---|---|---|
| Brand-new project, fastest correct setup | **Automated CLI Bootstrap** (interactive) | §3 — `python3 scripts/project_init/init_project.py --interactive` |
| Brand-new project, full manual control | **Manual Setup** | §2 · README Option A |
| **Existing project in production (brownfield)** | **Incremental adoption — 4 stages, non-destructive** | §6 · *Adopting Into an Existing Project* |
| Only want the knowledge base next to another repo | **Sibling reference mode** | §6.3 · clone beside the project, load one `TEMPLATE_INDEX.md` row per task |
| One task mid-project, no setup | **Agent-Driven Lifecycle** | §4 · `TEMPLATE_INDEX.md` → one row → vertical slice |
| Install/configure an AI coding tool | **Tool Integration** | §5 · adapters + copy-paste snippets |
| Hand a verified Dev/Test build to **AI-free Production** | **Production Handover** | §7 · `blueprints/infrastructure/prod-handover-protocol.md` |
| Prove this template repository is intact | **Self-Verification** | §8 · `verify_repo_integrity.py --strict` |

## 2. Manual Setup (new project)

1. Pick the tier: `tiers/tier_selection_questionnaire.md` → `tiers/scaling_matrix.md`.
2. Copy `AGENTS.md` to the project root and fill only the `«…»` project slots.
3. Copy the tier's active artifacts (`tiers/scaling_matrix.md`): `workflows/`,
   `blueprints/`, `roles/`, `skills/` — never the whole tree.
4. Create `docs/finops/ledger.md` from `finops/cost-tracking-template.md`; fill the header.
5. Create `adr/` from `adr/000-template.md` (first decision → `adr/0001-*.md`).
6. Create `docs/ENV_SETUP.md` from `environments/ENV_SETUP_TEMPLATE.md` — pin the project
   stack, `.env.example`, setup/verification commands and resource limits
   (`environments/README.md` §2); host facts stay in `SYSTEM_INVENTORY.md`.
7. Install one IDE adapter from `adapters/` (§5).
8. Run the Phase 0 checklist in your tier file, then start with
   `workflows/01-discovery-specification.md` → `workflows/05-vertical-slice-protocol.md`.

## 3. Automated CLI Bootstrap (`scripts/project_init/init_project.py`)

```bash
python3 scripts/project_init/init_project.py --interactive
```

Interactive wizard (default on a TTY when args are missing): asks three scoping questions
(complexity · hosting · multi-language UI), shows a comparison table of **Tier 1–4 +
estimated monthly infra/AI-token cost** with one `[RECOMMENDED]` option, and **waits for
your confirmation or override** before copying a single file (`AGENTS.md` §2c).

Non-interactive (CI / agents):

```bash
python3 scripts/project_init/init_project.py --name MY_PROJECT --domain software \
  --tier 2 --ide claude --target /path/to/new/project [--dry-run] [--force]
```

| Flag | Values | Meaning |
|---|---|---|
| `--name` | text | replaces `{{PROJECT_NAME}}` in copied files |
| `--domain` | `software` · `design` · `infra` (`media` = legacy alias) | domain example + domain role filter |
| `--tier` | `1` … `4` | how many artifacts/roles are copied (cumulative) |
| `--ide` | `claude` · `cursor` · `cline` · `copilot` · `all` · `none` | installs the matching adapter(s) |
| `--target` | path | destination; refuses a non-empty dir unless `--force` |
| `--dry-run` | flag | prints the copy plan; writes nothing |

What it does: copies only the tier/domain artifacts, substitutes the project name,
installs the adapter(s), pre-fills `docs/finops/ledger.md` with the tier's ceilings,
symlinks `docs/SYSTEM_INVENTORY.md`, prints a **Next Steps** checklist.
**It is for NEW projects.** For an existing project use §6 instead (never `--force` over legacy code).

## 4. Agent-Driven Lifecycle (every task after setup)

1. **Boot:** the agent reads `AGENTS.md` first, then `TEMPLATE_INDEX.md` — one row for the
   task, never the whole repo.
2. **Guidelines:** before writing code or docs, load the **one** matching file from
   `docs/guidelines/` (binding project-level conventions — `AGENTS.md` §2g; never the
   whole directory).
3. **Route:** `roles/_routing_matrix.md` §1 (task → persona), §2 (tier set), §5 (domain filter).
4. **Slice:** `workflows/05-vertical-slice-protocol.md` is the loop for **every** feature —
   no new slice while a gate is red.
5. **Hand off:** fresh thread → `workflows/00-handoff-snapshot.md` (≤ 40 lines; replaces a repo re-read).
6. **Cost & safety:** budgets `TEMPLATE_INDEX.md` §2 · human decision gate `AGENTS.md` §2c ·
   anti-drift `AGENTS.md` §2d (incl. Stay-in-ACT + new-chat reset) · 85/12/3 routing `finops/model-routing-table.md`.
7. **Gate:** run the quality gate sweep (`blueprints/quality/quality-gate-sweep.md`) before the slice closes.
## 5. Tool Integration (copy-paste)

All adapters live in `adapters/`; each is a thin wrapper (<35 lines) that tells the tool
to read `AGENTS.md` first, route via `TEMPLATE_INDEX.md`, and obey §2c/§2d.

| Tool | Install (from the template repo) | Target path |
|---|---|---|
| Claude Code / Anthropic CLI | `cp adapters/CLAUDE.md <repo>/CLAUDE.md` (or `~/.claude/CLAUDE.md`) | repo root or user scope |
| Cursor | `cp adapters/.cursorrules <repo>/.cursorrules` | repo root |
| Cline / Roo Code | `cp adapters/.clinerules <repo>/.clinerules` | repo root |
| GitHub Copilot | `cp adapters/copilot-instructions.md <repo>/.github/copilot-instructions.md` | `.github/` |
| OpenCode | create `opencode.json` (snippet below) | repo root |
| Hermes CLI | create `hermes-agent.md` (snippet below) | repo root |
| VS Code (any AI extension) | keep `AGENTS.md` + `TEMPLATE_INDEX.md` in the workspace root and add both to the extension's instructions | workspace root |
| OpenDesign MCP (`od mcp`) | `od mcp install <ide>` — UI/design-system tasks only, human-approved (`AGENTS.md` §2c) | see `blueprints/frontend/opendesign-integration.md` |

**OpenCode (`opencode.json` in the project root):**

```json
{
  "$schema": "https://opencode.ai/config.json",
  "instructions": ["AGENTS.md", "TEMPLATE_INDEX.md"]
}
```

Check the `instructions` key against your OpenCode version (`--help` / docs); the intent is
fixed: load `AGENTS.md` first, then route through `TEMPLATE_INDEX.md` — nothing else.

**Hermes CLI (`hermes-agent.md` in the project root):**

```markdown
Read AGENTS.md before any action. Route every task through TEMPLATE_INDEX.md (one row).
Decision gate (AGENTS.md §2c): options + cost + recommendation, then stop and ask.
Anti-drift (AGENTS.md §2d): <350-line files, diff-only edits, stop after 3 failures.
English only. Precedence: AGENTS.md -> project AGENTS.md -> workflows/ -> blueprints/ -> rest.
```

**VS Code:** add to your AI extension's instructions (or workspace settings prompt):
`Read AGENTS.md first; use TEMPLATE_INDEX.md to pick one document; follow workflows/05.`

**Agent kickoff prompt (first message in any tool):**

```
Read AGENTS.md, then TEMPLATE_INDEX.md. For this task: pick the one row that matches,
load only that file, state the plan + acceptance command, wait for my go, then execute
one vertical slice (workflows/05). Ask before any cost/tier/infra decision (AGENTS.md §2c).
```

### 5.1 OpenSkills interoperability

`skills/` follows the open `SKILL.md` layout (one directory per skill, YAML frontmatter with
`name` + `description`). External agents and OpenSkills CLIs use the directory in place —
point at it or symlink it; never duplicate the skill files:

```bash
ln -s ../AI_PROJECT_TEMPLATES/skills ./skills-template
# then register ./skills-template with your OpenSkills CLI or agent
```

- Single source of truth: edit a skill here once; every consumer sees the update and nothing drifts.
- `skills/_manifest.md` stays the routing entry point; conditional guardrails travel with
  the skill (`localization-i18n`: Design/Media + frontend UI only, never infrastructure).

## 6. Adopting Into an Existing Project (Brownfield Integration)

> Existing production code is not a greenfield template. Adopt **incrementally, from the
> outside in**, starting with new changes and bugfixes — never a rewrite.

### 6.1 The Golden Rule for Existing Projects

**Never ask an AI agent to "read and refactor the whole existing repository."**
A full-repo read burns tokens (budgets: `TEMPLATE_INDEX.md` §2), trips the anti-drift
rules (`AGENTS.md` §2d) and invites unrequested rewrites of working code. Adopt from the
outside in — rules first, then cost control, then per-task overlays, then automated
audits. Every stage is **non-destructive**: existing source code, `README.md`, `.env`
and lockfiles are never overwritten. New behavior and bugfixes follow
`workflows/05-vertical-slice-protocol.md`; untouched legacy modules keep working until
a slice intentionally touches them.

### 6.2 The 4-Stage Incremental Adoption Path

| Stage | Time | What you add | What it buys you |
|---|---|---|---|
| **1 — Anti-Regression Shield** | 5 min, zero code changes | `AGENTS.md` · `workflows/05-vertical-slice-protocol.md` · one adapter | agents stop breaking working features while adding new ones |
| **2 — FinOps & Decision Gate** | 10 min | `docs/finops/ledger.md` · `TEMPLATE_INDEX.md` | budget ceiling, 85/12/3, human decision gate, grep-first / line-range reading |
| **3 — Role & Blueprint Overlay** | per feature | selected `roles/` + `blueprints/` · `adr/0001-legacy-architecture.md` | the right expert + guardrail for the next task only; legacy conventions recorded |
| **4 — Automated Guardrails** | 15 min | `scripts/audit/secret_scanner.py` · `scripts/audit/verify_repo_integrity.py` | leaked secrets and broken links found without LLM tokens |

#### Stage 1 — Immediate Anti-Regression Shield (5 minutes, zero code changes)

```bash
cd /path/to/existing-project
T=../AI_PROJECT_TEMPLATES
cp "$T/AGENTS.md" .                                   # new file: universal contract
mkdir -p workflows && cp "$T/workflows/05-vertical-slice-protocol.md" workflows/
# pick ONE adapter that matches your tool:
cp "$T/adapters/CLAUDE.md" ./CLAUDE.md
cp "$T/adapters/.cursorrules" ./.cursorrules
cp "$T/adapters/.clinerules" ./.clinerules
mkdir -p .github && cp "$T/adapters/copilot-instructions.md" ./.github/
# OpenCode / Hermes: create opencode.json / hermes-agent.md instead (§5 snippets)
```

- Immediately stops agents from breaking working features: every session reads
  `AGENTS.md` → plan-before-act, vertical-slice protocol, context hygiene, anti-drift.
- No existing file is modified. If the project already has an `AGENTS.md`, **merge** the
  sections instead of overwriting it.

#### Stage 2 — FinOps Cost Control & Decision Gate (10 minutes)

```bash
mkdir -p docs/finops
cp "$T/finops/cost-tracking-template.md" docs/finops/ledger.md
cp "$T/TEMPLATE_INDEX.md" .
cp "$T/finops/model-routing-table.md" docs/finops/         # optional reference
```

- Fill the budget header in `docs/finops/ledger.md`: monthly AI/token ceiling, monthly
  infra ceiling, alert thresholds 50 / 80 / 100 %, owner, start date.
- The **Human-in-the-Loop Decision Gate** (`AGENTS.md` §2c) now applies: model tiers,
  local vs. cloud, infra/cost profiles and optional integrations are presented as
  `Option | Best For | Est. Cost | Recommendation` — the human decides.
- Reading discipline: **grep first, then line ranges** (`TEMPLATE_INDEX.md` §2 context
  budgets). The agent stops scanning huge legacy files; 2× budget = narrow the scope.
- `TEMPLATE_INDEX.md` rows point at template paths — keep the template clone beside the
  repo (sibling mode) or map the rows to the files you copied in Stage 3.

#### Stage 3 — Selective Role & Blueprint Overlay (per next feature/task)

```bash
cp "$T/tiers/tier_selection_questionnaire.md" .           # answers: which tier?
mkdir -p adr
cp "$T/adr/000-template.md" adr/000-template.md
cp "$T/adr/000-template.md" adr/0001-legacy-architecture.md   # fill in via §6.4 prompt

# example A — security task on an existing Tier 2 web app:
mkdir -p blueprints/security roles/quality-docs
cp "$T/blueprints/security/secrets-and-crypto.md" blueprints/security/
cp "$T/roles/quality-docs/security-hardening-auditor.md" roles/quality-docs/

# example B — hardening the existing container stack:
mkdir -p blueprints/infrastructure
cp "$T/blueprints/infrastructure/docker-compose-hardened.yml" blueprints/infrastructure/
cp "$T/blueprints/infrastructure/server-baseline-hardening.md" blueprints/infrastructure/
```

- Roles are lenses, not checklists — copy only the persona for the current task
  (`roles/_routing_matrix.md` §1). Never copy the whole `roles/` or `blueprints/` tree
  into a legacy repo (token bloat + permission to refactor everything).
- Record legacy architectural quirks as **`ADR-001`** (`adr/000-template.md`) so the AI
  respects existing conventions instead of fighting them.

#### Stage 4 — Automated Guardrails (`scripts/audit/`)

```bash
mkdir -p scripts/audit
cp "$T/scripts/audit/secret_scanner.py" "$T/scripts/audit/verify_repo_integrity.py" scripts/audit/
python3 scripts/audit/secret_scanner.py --root .            # keys, PEM headers, hardcoded secrets
python3 scripts/audit/secret_scanner.py --staged --root .   # pre-commit equivalent
python3 scripts/audit/verify_repo_integrity.py --root .     # links / index / language checks
```

- Stdlib-only, exit `0`/`1` (CI-ready), `--interactive` on a TTY; **zero LLM tokens**.
- `verify_repo_integrity.py` expects the template layout (`roles/`, `TEMPLATE_INDEX.md`):
  on a legacy repo read the `[link]` and `[i18n]` findings first; template-specific
  `[count]`/`[index]` noise is expected until Stage 3 is complete.
### 6.3 Manual vs. Automated Brownfield Setup Commands

| Approach | Use when | Commands |
|---|---|---|
| **Manual selective copy** | full control, smallest footprint | the `cp` blocks in §6.2 with `T=../AI_PROJECT_TEMPLATES` |
| **Sibling reference mode** | read-only library, no copying | `git clone https://github.com/daniel3110-IT/AI_PROJECT_TEMPLATES.git ../AI_PROJECT_TEMPLATES` — load one `TEMPLATE_INDEX.md` row per task |
| **`init_project.py`** | **new** projects only | `python3 ../AI_PROJECT_TEMPLATES/scripts/project_init/init_project.py --interactive --target /path/new` |

**Never point `init_project.py --target` at an existing project.** It refuses a non-empty
directory unless `--force`, and `--force` may overwrite `AGENTS.md` or adapter files. For
brownfield adoption use the manual `cp` commands: they never touch source code,
`README.md`, `.env` or lockfiles.

Preview before copying (dry-run — writes nothing):

```bash
python3 ../AI_PROJECT_TEMPLATES/scripts/project_init/init_project.py \
  --name LEGACY_APP --domain software --tier 2 --ide claude \
  --dry-run --target /tmp/legacy-plan
# review the printed plan, then copy only what you need from ../AI_PROJECT_TEMPLATES
```

### 6.4 Copy-Paste "Existing Project Onboarding Prompt"

Paste at the start of the first brownfield session (Claude Code, Cursor, Cline, Copilot,
OpenCode, Hermes, VS Code AI extension):

```
You are onboarding an EXISTING project. Read AGENTS.md first and obey it.
1. Do NOT read the whole repository and do NOT dump large files.
   - Inventory: find . -maxdepth 3 -not -path './.git/*' -not -path './node_modules/*'
   - Locate manifests/entry points with grep -n (package.json, composer.json,
     pyproject.toml, go.mod, Makefile, docker-compose.yml); print only matching lines,
     then read at most 40-120 lines per file.
2. Write adr/0001-legacy-architecture.md using adr/000-template.md:
   - current stack, entry points, data stores, external integrations, known quirks;
   - conventions to KEEP (naming, folder layout, test command, build command);
   - explicit out-of-scope list: what will NOT be refactored now.
3. Do not modify existing code, README.md, .env or lockfiles in this session.
4. Every future task runs as a vertical slice (workflows/05-vertical-slice-protocol.md):
   analyze -> specify -> plan -> smallest diff -> test -> regression-check.
5. Before any model/infra/integration choice: present
   Option | Best For | Est. Cost | Recommendation and wait for my decision (AGENTS.md §2c).
6. After 3 consecutive failed commands: STOP, log the root cause
   (workflows/04-debugging-postmortem.md) and wait for approval (AGENTS.md §2d).
Report: stack summary, entry points, ADR-001 path, and the first slice you propose.
```

### 6.5 Brownfield Checklist

- [ ] `AGENTS.md` + `workflows/05-vertical-slice-protocol.md` copied; one adapter installed (Stage 1)
- [ ] `docs/finops/ledger.md` filled; `TEMPLATE_INDEX.md` present (Stage 2)
- [ ] `adr/0001-legacy-architecture.md` written; conventions recorded (Stage 3 + §6.4 prompt)
- [ ] `scripts/audit/secret_scanner.py` run on the existing tree (Stage 4)
- [ ] No existing source file, `README.md`, `.env` or lockfile overwritten
- [ ] First new task executed as a vertical slice

## 7. Dev/Test (AI) to Production (AI-Free) Handover

> AI agents work **only** in Dev and Test; Production is changed **only** by human DevOps
> engineers with deterministic automation and reviewed runbooks. Binding rule: `AGENTS.md` §2e ·
> protocol: `blueprints/infrastructure/prod-handover-protocol.md` · skeleton: `examples/prod_handover_template/`.

### 7.1 The boundary

| | Dev / Test (AI-assisted) | Production (AI-free) |
|---|---|---|
| Executor | AI agent + developer | human DevOps / sysadmin |
| AI | drafts, tests, packages | not in the loop |
| Credentials | local/test secrets only | production vault only |
| Output | checksummed handover package | executed runbook + signed release record |

### 7.2 Handover workflow

1. **Finish the slice in Dev/Test** — vertical-slice loop green, core-only gate green (`tiers/scaling_matrix.md`).
2. **Package** — copy `examples/prod_handover_template/` to the staging path (`SYSTEM_INVENTORY.md` §6) and fill `artifacts/`, `migrations/`, `runbooks/`, the release manifest and the package `README.md`.
3. **Freeze & checksum** — last edit, then regenerate `checksums.sha256`; the secret scan must exit 0:

   ```bash
   cd ~/handover/<project>/<version>
   find artifacts migrations runbooks -type f -print0 | sort -z | xargs -0 sha256sum > checksums.sha256
   sha256sum -c checksums.sha256 && python3 /path/to/AI_PROJECT_TEMPLATES/scripts/audit/secret_scanner.py --root .
   ```

4. **Hand over to a human** — transfer the package; the AI is out of the loop from here.
5. **Human executes** — verify checksums → read the runbook → snapshot/backup → execute the steps one by one → verify health/smoke → sign `RELEASE_CHECKLIST.md` → record the release.

**Never:** an AI agent connected to a production host, database, cloud console or orchestrator ·
production credentials on the Dev/Test workstation or in a prompt · production data (PII) copied out.

## 8. Self-Verification (template repo health)

```bash
python3 scripts/audit/verify_repo_integrity.py --strict   # links · role counts · English-only · index coverage
python3 scripts/audit/secret_scanner.py                   # leaked keys / PEM / hardcoded secrets
python3 scripts/audit/token_budget_estimator.py README.md --tier 2 --cost
```

## 9. Related Documents

| Document | Role |
|---|---|
| `AGENTS.md` | binding behaviour contract (§2c decision gate, §2d anti-drift, §2e Dev/Test-only AI) |
| `blueprints/infrastructure/prod-handover-protocol.md` | Dev/Test (AI) → Production (AI-free) boundary + release checklist (§7) |
| `examples/prod_handover_template/` | copy-ready handover package skeleton (`artifacts/`, `migrations/`, `runbooks/`, `checksums.sha256`, `RELEASE_CHECKLIST.md`) |
| `TEMPLATE_INDEX.md` | one-screen task → file map + context budgets |
| `README.md` | repository overview, installation options A–D, provenance summary |
| `PROVENANCE.md` | provenance, versioning strategy, full release history, license & attribution |
| `environments/ENV_SETUP_TEMPLATE.md` | per-project Dev/Test environment document (stack · runtimes · `.env` · setup/verify commands · resource limits) |
| `SYSTEM_INVENTORY.md` | host single source of truth (OS, hardware, GPU/driver notes, runtimes, ports, paths) |
| `workflows/05-vertical-slice-protocol.md` | the loop every task must complete |
| `finops/cost-tracking-template.md` | source for `docs/finops/ledger.md` |
| `examples/*/reference_run/` | filled ADR / handoff / ledger examples per domain |
| `docs/lessons-learned-and-pitfalls.md` | symptom → root cause → prevention catalog from the source project |
| `docs/legacy-migration-playbook.md` | legacy takeover assessment, 15 error→solution mappings, phase order |
| `docs/finops-empirical-report.md` | measured field data behind the 85/12/3 policy (77 % savings proof) |
| `docs/anti-over-engineering-rules.md` | what not to build — scope and size guardrails |
| `blueprints/initialization/two-mode-init.md` | clean install vs. Dev/Test seed bundle |
| `blueprints/quality/quality-gate-sweep.md` | one-command multi-language syntax + audit gate |
| `blueprints/security/session-hardening.md` | httponly/SameSite/secure cookies, proxy-aware TLS, idle timeout, login throttling |
| `blueprints/security/audit-trail.md` | one `audit()` helper, append-only log, never log secrets |
| `docs/guidelines/` | binding project-level engineering guidelines — load one file per task (coding · engineering · security · operational · ui-ux) |
| `blueprints/infrastructure/docker-compose.dev.yml` | unthrottled local dev stack (core only, optional tools behind Docker profiles, dev OPcache) |
