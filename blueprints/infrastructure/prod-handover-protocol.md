<!-- tier: opt,T2,T3,T4 | deps: security/secrets-and-crypto.md, infrastructure/server-baseline-hardening.md | load-when: a verified Dev/Test build is handed to production | acceptance: handover package complete; SHA-256 checksums verified by a human; rollback plan present; no AI access to production -->

# Blueprint — Production Handover Protocol (Dev/Test AI → Production AI-Free)

> **Problem it solves:** an AI agent that is fast and useful in Dev/Test becomes an
> uncontrolled risk the moment it can reach production. **Rule:** AI agents run **only**
> in Dev and Test environments. Production — deployments, server provisioning,
> infrastructure automation, manual installations — is executed **strictly without AI**
> by human DevOps engineers and system administrators.
> Dev/Test AI output leaves the session as a frozen, checksummed **handover package**
> that a human reviews and executes step by step.
> Owner: `roles/engineering/senior-devops-engineer.md` + `roles/engineering/senior-system-engineer.md` ·
> rollback discipline: `roles/engineering/sre-disaster-recovery.md` · binding rule: `AGENTS.md` §2e.

## 1. The hard boundary

| Aspect | Dev / Test — AI-assisted | Production — AI-free |
|---|---|---|
| Executor | AI agent + human developer | human DevOps engineer / sysadmin only |
| AI role | read, draft, refactor, test, package | **none** — no agent session, no prompt, no live model call |
| Network reach | loopback / private lab, test data | production network, production data |
| Credentials | local/test secrets only (`SYSTEM_INVENTORY.md` §5) | production secrets in the production vault only |
| Deliverable | verified handover package | executed runbook + signed release record |

Boundary rules:
1. **No AI session may reach a production host** — no SSH, no API token, no database
   connection, no infrastructure token, no production-scope CI deploy credential in the
   agent's environment.
2. **No production credential is stored on the Dev/Test workstation** (`SYSTEM_INVENTORY.md` §5).
3. **The only path from Dev/Test to Production is the handover package** (§4) handed to a human.
4. A human operator always reads, verifies and executes; the AI is not in the loop at execution time.

## 2. What AI may produce in Dev/Test

| Artefact | Requirement |
|---|---|
| Hardened Compose / IaC files | `infrastructure/docker-compose-hardened.yml` rules: non-root, read-only, `cap_drop`, loopback binds, CPU/RAM limits, healthchecks |
| Image / package pins | explicit version or digest — never `:latest`, never an unpinned tag |
| Database migrations | idempotent, forward + rollback, re-runnable on a clean DB copy, numbered (`architecture/database-migrations.md`) |
| Rollback plan | trigger conditions, exact reverse steps, time-box, data-restore reference |
| Human runbook | one copy-paste command per step, expected output, stop condition |
| Checksums | SHA-256 over every artefact, written to `checksums.sha256` |
| Release manifest | version, commit, artefact list, migration list, rollback reference |
| Test evidence | unit + integration + core-only gate green on the Dev/Test build |

## 3. Strictly forbidden

- Connecting to production (SSH, DB, API, cloud console, orchestrator) from an AI session.
- Executing live production commands, "quick fixes", or exploratory queries on prod data.
- Handing over an unverified script, an untested migration or an unpinned image.
- Asking AI to "apply this to production", or to drive production-scope CI/CD credentials.
- Storing production secrets, keys or dumps on the Dev/Test workstation, in git, or in a prompt.
- Copying production data (PII, customer records) into a Dev/Test AI context.
- Presenting a handover package without checksums, rollback plan and runbook.

## 4. The handover package — standard layout

Copy `examples/prod_handover_template/` into the Dev/Test handover staging path
(`SYSTEM_INVENTORY.md` §6) and fill it:

```
<project>-<version>/
├── artifacts/            # frozen deployable artefacts (compose/IaC/config/env.example)
├── migrations/           # idempotent SQL/DSL migrations + rollback snippets
├── runbooks/             # human step-by-step runbooks (deploy, migrate, rollback)
├── checksums.sha256      # SHA-256 of every artefact, verified before execution
├── RELEASE_CHECKLIST.md  # copy-ready human release checklist
└── README.md             # one-screen package overview + owner + version
```

| Folder / file | Holds | Must not contain |
|---|---|---|
| `artifacts/` | Compose/IaC, proxy config, systemd units, `env.example`, `release-manifest.yml` | real secrets, `.env`, `:latest`, test data |
| `migrations/` | numbered migrations + rollback snippet per file | destructive steps without rollback |
| `runbooks/` | deploy / migrate / rollback runbooks | vague phrasing, commands without expected output |
| `checksums.sha256` | `sha256sum` output, relative paths | hashes produced before the last edit |
| `RELEASE_CHECKLIST.md` | the human gate, ticked and signed during execution | pre-ticked boxes |

## 5. Determinism requirements (freeze before handover)

1. **Pin everything** — image digests, package versions, base OS version, migration numbers.
2. **Idempotent migrations** — safe to re-run (guarded statements), tested on a clean DB copy,
   rollback snippet included.
3. **Checksums first** — regenerate `checksums.sha256` as the last step; any edit invalidates it.
4. **No secrets in the package** — `scripts/audit/secret_scanner.py` exits 0 before handover.
5. **Runbook realism** — every command ran in Dev/Test, with the observed output recorded.
6. **Rollback proven** — the reverse path was exercised in Dev/Test (or a staging clone), not assumed.
7. **Test evidence attached** — unit, integration and core-only gate green (`tiers/scaling_matrix.md`).

## 6. Execution model in production (human operator)

| Step | Human action | Stop condition |
|---|---|---|
| 1 — Receive | transfer the package over the approved channel; never through an AI session | package incomplete or unsigned |
| 2 — Verify | `sha256sum -c checksums.sha256` in the package root | any mismatch → reject and request a new package |
| 3 — Review | read `README.md` + runbook + rollback plan; confirm window and approval | open question or unread step |
| 4 — Snapshot | backup/snapshot data and config; arm the rollback timer for host changes (`infrastructure/server-baseline-hardening.md`) | snapshot failed |
| 5 — Execute | run the runbook steps manually, one step at a time, comparing each output | output differs from the expected output |
| 6 — Verify | health check + smoke test + log scan | any red check → roll back |
| 7 — Record | sign `RELEASE_CHECKLIST.md`, record the release, update the inventory/release log | — |

## 7. Production Release Checklist (copy-ready)

```markdown
## Pre-release
- [ ] Change approved and maintenance window confirmed
- [ ] Handover package received; `sha256sum -c checksums.sha256` → all lines OK
- [ ] Secrets injected from the production vault (never from the package)
- [ ] Backup/snapshot taken; restore path known; rollback timer armed if the host changes

## Verification
- [ ] Artefacts pinned (digest/version), no `:latest`
- [ ] Migrations reviewed: idempotent, rollback snippet present
- [ ] Rollback plan read and understood by the operator on duty
- [ ] Runbook steps and expected outputs match this release

## Execution (manual, AI-free)
- [ ] Runbook executed step by step; each expected output confirmed
- [ ] No AI agent, prompt or model call involved in the execution

## Post-release
- [ ] Health checks and smoke test green
- [ ] Logs clean (no new errors or warnings)
- [ ] Release recorded (version, time, operator, package checksum)
- [ ] `SYSTEM_INVENTORY.md` / release log updated

## Rollback (if any step fails)
- [ ] Stop execution · execute the rollback runbook · verify service restoration
- [ ] Record the incident and root cause (`workflows/04-debugging-postmortem.md`)
```

## 8. Acceptance

- [ ] Dev/Test and Production responsibilities are separated (§1); no AI access to production.
- [ ] Handover package follows the standard layout (§4), built from `examples/prod_handover_template/`.
- [ ] `checksums.sha256` verified by a human before execution.
- [ ] Migrations idempotent with rollback; the rollback path was exercised in Dev/Test.
- [ ] Runbook is human-readable: copy-paste commands, expected output, stop conditions.
- [ ] Release checklist signed by the human operator.

