# CONTRIBUTING.md — Extending This Template

> How to add or change artifacts in this repository without breaking the agent
> contract. The binding rules stay in [`AGENTS.md`](AGENTS.md); this file is the
> step-by-step contributor checklist. **Language: English only · ≤350 lines per file.**

## 1. Ground rules

1. **One change = one artifact family** (a role, a skill, a blueprint, …). Do not bundle
   unrelated edits (`AGENTS.md` §1 rule 3).
2. **Register in the same change** — a new artifact is added to its `_manifest.md` /
   `README.md` index and to [`TEMPLATE_INDEX.md`](TEMPLATE_INDEX.md) before the PR.
3. **English only** — identifiers, comments, docs, commits (`PROVENANCE.md` §2.1).
4. **≤350 lines per file** — split single-responsibility modules before growing one
   (`AGENTS.md` §2d).
5. **No secrets, no personal data** — variable names only; never real credentials or
   customer data (see [`SECURITY.md`](SECURITY.md)).
6. **A move is its own slice** — whenever a file moves, fix every reference and run
   the integrity audit in the same change.
7. **Never invent paths** — reference existing files; put illustrative paths in
   inline code (`AGENTS.md` §4 rule 5).

## 2. Add a role persona

1. Create `roles/<category>/<persona-name>.md` in one of the five folders
   (`architecture/`, `engineering/`, `design-ux/`, `strategy-management/`,
   `quality-docs/`) — see [`roles/README.md`](roles/README.md).
2. Use the six-section persona contract: Mission · Responsibilities · Mental model ·
   Decision framework · Quality gates · Activation triggers. Keep it ≤90 lines; move
   depth to `blueprints/` or `skills/` and link it.
3. Register the persona in `roles/_routing_matrix.md` — §1 (task table), §2 (tier
   table) and §5 (domain override) where relevant.
4. Add it to `EXPERT_ROLES.md` §1 under the matching category.
5. **Role-count claims must match the persona file count.** The integrity audit checks
   `EXPERT_ROLES.md` ("roster of N domain experts", "**N personas**"), `README.md`
   ("Roster of **N** expert personas", "T4: all N"), `TEMPLATE_INDEX.md`
   (`roles/*` … "all N") and `roles/_routing_matrix.md` §2 rows. Run
   `python3 scripts/audit/verify_repo_integrity.py --interactive` to auto-sync.
6. Check `EXPERT_ROLES.md` §5 first — a merged alias extends the owning persona
   instead of creating a new file.

## 3. Add a skill

1. Create `skills/<name>/SKILL.md` with YAML frontmatter (`name`, `description`) and
   the metadata header (`tier`, `trigger`, `inputs`, `outputs`, `acceptance`).
2. Keep it single-purpose and self-contained; link other skills instead of inlining.
3. Register it in `skills/_manifest.md` (path · tier · trigger · outputs · acceptance)
   and in the catalog table of [`skills/README.md`](skills/README.md).
4. Run the manifest check printed at the bottom of `skills/_manifest.md`.

## 4. Add a blueprint

1. Create `blueprints/<category>/<name>.md` (or a `.yml` config where appropriate).
2. Add its metadata header: tier, deps, load-when, acceptance.
3. Register the file in `blueprints/_manifest.md`
   (`path | tier | deps | load-when | acceptance`).
4. Add a row to the catalog table in [`blueprints/README.md`](blueprints/README.md).
5. Add a task row to [`TEMPLATE_INDEX.md`](TEMPLATE_INDEX.md) §1 when the blueprint
   introduces a new class of task.
6. Run the manifest check printed in `blueprints/_manifest.md` — every active-tier
   blueprint must exist.

## 5. Add a workflow, tier, adapter or root governance doc

| Artifact | Where | Registration |
|---|---|---|
| Workflow | `workflows/NN-<name>.md` | [`workflows/README.md`](workflows/README.md) + [`TEMPLATE_INDEX.md`](TEMPLATE_INDEX.md) §1 |
| Tier file | `tiers/tierN-<name>.md` | [`tiers/README.md`](tiers/README.md), `tiers/scaling_matrix.md`, `TEMPLATE_INDEX.md` §4 |
| Adapter | `adapters/<tool>.<ext>` (≤35 lines, thin wrapper) | `README.md` §2 installation — must point at `AGENTS.md` |
| Governance doc (root) | `*.md` at the repository root | `README.md` §3 folder table + `TEMPLATE_INDEX.md` §1 |

Every file under `workflows/`, `tiers/`, `adapters/`, `skills/*/SKILL.md`, `adr/`,
`scripts/audit/`, `.github/workflows/` and `blueprints/**` must be referenced in
`TEMPLATE_INDEX.md` — the `[index]` audit fails otherwise.

## 6. Release a version

Follow [`MAINTAINERS.md`](MAINTAINERS.md) and the versioning rules in
[`PROVENANCE.md`](PROVENANCE.md) §2: bump the `README.md` badge, append the release
history entry, and update every index the change touches in the same commit.

## 7. Validation before a PR

```bash
python3 scripts/audit/verify_repo_integrity.py --strict   # links · counts · English · index
python3 scripts/audit/secret_scanner.py                   # no leaked secrets
```

- [ ] Both audits exit `0` (`--strict` turns warnings into errors).
- [ ] Roles / skills / blueprints manifests validated (see §2–§4).
- [ ] New/changed files ≤350 lines, English only, no secrets.
- [ ] Every new artifact registered in `TEMPLATE_INDEX.md` and its manifest.
- [ ] `BUG_FIX_LOG.md` / `EXECUTION_PLAN.md` updated when this run fixed a bug or
      completed a planned delta.

CI runs the same gates on push / pull request via `.github/workflows/template-lint.yml`.

## 8. Related documents

| Document | Role |
|---|---|
| [`AGENTS.md`](AGENTS.md) | Binding behaviour contract (precedence 1) |
| [`TEMPLATE_INDEX.md`](TEMPLATE_INDEX.md) | One-screen navigation + context budgets |
| [`PROVENANCE.md`](PROVENANCE.md) | Versioning rules + release history + license |
| [`MAINTAINERS.md`](MAINTAINERS.md) | Release + review process |
| [`SECURITY.md`](SECURITY.md) | Security policy + automated gates |
| [`LICENSE`](LICENSE) | MIT |
