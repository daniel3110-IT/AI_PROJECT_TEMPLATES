# Release Checklist — «PROJECT_NAME» «VERSION»

> Executed by a **human** DevOps engineer / system administrator. AI agents are not part
> of the execution (`AGENTS.md` §2e). Copy this file per release, tick the boxes while you
> work, and sign at the bottom.

| Field | Value |
|---|---|
| Project | «PROJECT_NAME» |
| Version | «VERSION» |
| Release window | «YYYY-MM-DD HH:MM–HH:MM TZ» |
| Operator (human) | «name / role» |
| Package checksum (`sha256sum checksums.sha256`) | «hash of the checksums file» |

## 1. Pre-release

- [ ] Change approved (ticket / ADR reference: «…»); maintenance window confirmed
- [ ] On-call / stakeholders informed
- [ ] Handover package received over the approved channel (not through an AI session)
- [ ] `sha256sum -c checksums.sha256` → every line `OK`
- [ ] Secrets injected from the production vault (never from the package)
- [ ] Backup/snapshot taken; restore path known and documented
- [ ] Rollback timer armed for host changes (`blueprints/infrastructure/server-baseline-hardening.md`)

## 2. Verification

- [ ] Artefacts pinned to a version or digest — no `:latest`
- [ ] Migrations reviewed: idempotent, forward + rollback snippet present
- [ ] Rollback plan read and understood by the operator on duty
- [ ] Runbook steps and expected outputs match this release
- [ ] Test evidence present: unit + integration + core-only gate green

## 3. Execution (manual, AI-free)

- [ ] Runbook executed step by step (`runbooks/01-deploy.md`); each expected output confirmed
- [ ] No AI agent, prompt or model call involved in the execution
- [ ] Deviations from an expected output → execution stopped, rollback run

## 4. Post-release

- [ ] Health checks green (`/healthz` and the smoke test)
- [ ] Logs clean — no new errors or warnings
- [ ] Release recorded: version, time, operator, package checksum
- [ ] `SYSTEM_INVENTORY.md` / release log updated

## 5. Rollback (if any step fails)

- [ ] Execution stopped
- [ ] Rollback runbook executed and service restoration verified
- [ ] Incident and root cause recorded (`workflows/04-debugging-postmortem.md`)

## 6. Sign-off

| Role | Name | Date / time | Result |
|---|---|---|---|
| Prepared in Dev/Test (AI-assisted) | «name» | «YYYY-MM-DD» | package frozen, checksums generated |
| Verified & executed in Production (human) | «name» | «YYYY-MM-DD HH:MM» | «success / rolled back» |
