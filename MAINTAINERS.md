# MAINTAINERS.md — Maintenance & Release Process

> Who maintains this template, how releases are cut, and which gates must be green
> before a tag. Binding contract: [`AGENTS.md`](AGENTS.md); versioning rules:
> [`PROVENANCE.md`](PROVENANCE.md) §2.

## 1. Ownership

| Role | Scope |
|---|---|
| Publisher / maintainer | `daniel3110-IT/AI_PROJECT_TEMPLATES` (see [`PROVENANCE.md`](PROVENANCE.md) §1) |
| Second reviewer | Policy: every change to `AGENTS.md` requires a second reviewer before merge |
| Users | Propose changes via pull request; follow [`CONTRIBUTING.md`](CONTRIBUTING.md) |

## 2. Versioning (summary — full rules in `PROVENANCE.md` §2.1)

| Bump | When |
|---|---|
| **MAJOR** | The agent contract (`AGENTS.md`), file layout or `PROJECT_PROFILE.yaml` schema changes in a way that invalidates artifacts already copied into a project |
| **MINOR** | A new artifact lands: role, skill, blueprint, workflow, tier, adapter, script, doc module |
| **PATCH** | Wording, link, lint or typo fixes; no new artifacts |

## 3. Release checklist (run in order)

1. [ ] **Scope** — the change is one artifact family; no unrelated edits.
2. [ ] **Registrations** — every new artifact is in its manifest/README and in
       `TEMPLATE_INDEX.md`; role-count claims match the persona file count.
3. [ ] **Integrity audit** — `python3 scripts/audit/verify_repo_integrity.py --strict`
       exits `0` (links · counts · English-only · index).
4. [ ] **Secret scan** — `python3 scripts/audit/secret_scanner.py` exits `0`.
5. [ ] **Version bump** — `README.md` title badge, `README.md` §3 folder rows,
       `PROVENANCE.md` "Current version" + a new §2.2 history entry (append-only).
6. [ ] **Run records** — append to `BUG_FIX_LOG.md` (bugs/ambiguities fixed) and
       `EXECUTION_PLAN.md` (the planned delta), plus a handoff snapshot in
       `docs/handoff/` when a fresh thread resumes the work.
7. [ ] **Tag** — `git tag vX.Y.Z`, push the tag, publish the GitHub release.

Steps 3–4 are never skipped: `PROVENANCE.md` §2.1 makes both audits the release gate,
and CI (`.github/workflows/template-lint.yml`) runs the same checks on push and pull
request.

## 4. Review checklist (pull requests)

- [ ] English only, ≤350 lines per file, no secrets, no personal data.
- [ ] Artifact matches its contract: roles (6 sections, ≤90 lines), skills (frontmatter
      + metadata header + acceptance), blueprints (metadata header + manifest row).
- [ ] Links resolve to existing files (the integrity audit enforces this).
- [ ] ADR added when a binding convention deviates (`adr/000-template.md`).
- [ ] `AGENTS.md` changes: second reviewer sign-off recorded in the PR.

## 5. Where each record lives

| Record | File |
|---|---|
| Release history | `PROVENANCE.md` §2.2 (append-only, newest first) |
| Planned ACT-mode delta | `EXECUTION_PLAN.md` (numbered run section) |
| Bugs / ambiguities fixed in a run | `BUG_FIX_LOG.md` (binding entry format) |
| Cross-thread handoff snapshot | `docs/handoff/<date>-<scope>-delta.md` |
| Machine-readable artifact indexes | `roles/_routing_matrix.md` · `skills/_manifest.md` · `blueprints/_manifest.md` |

## 6. Related documents

| Document | Role |
|---|---|
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | How to add roles, skills, blueprints, adapters |
| [`SECURITY.md`](SECURITY.md) | Security policy + automated gates |
| [`PROVENANCE.md`](PROVENANCE.md) | Provenance, versioning rules, release history, license |
| [`README.md`](README.md) | Entry point, installation, folder structure |
