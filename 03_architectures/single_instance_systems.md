# Single-Instance & Standalone Systems Blueprint

## Purpose
Abstract rules for single-user, single-team, or single-instance projects: standalone software, apps, websites, self-hosted web apps, and self-hosted systems — with NO multi-tenancy layer.

Per-app-type profiles (Single vs Multi-Tenant, all 5 app types): see `single_multi_tenant_blueprints.md`.

## When to Choose Single vs. Multi-Tenant
| Criterion | Single-Instance | Multi-Tenant (see `multi_tenancy.md`) |
|---|---|---|
| Users | One person or one team | Many independent customers |
| Deployment | One instance per customer/site | One shared deployment |
| Data isolation | Not needed | Mandatory |
| Billing/metering | Not needed | Required |
| Complexity budget | Low | High |
| Default choice | Yes, until a second customer demands isolation | Only when selling to many orgs |

## Core Rules
- No tenant identifiers, no row-level security, no tenant context propagation — do not build tenancy scaffolding "for later".
- Simplicity is the feature: fewer moving parts, fewer dependencies, fewer services.
- Single process + single database where feasible; prefer SQLite or one small DB over distributed stores.
- Configuration via environment variables or one config file; document every key.
- Scaling path to SaaS documented only as a migration note, not pre-built.

## Authentication & Users (still required)
- Single-user mode: one admin account with a strong hashed password; no user management UI unless needed.
- Small-team mode: simple user table, roles only if the team genuinely needs them.
- Sessions secured with modern practices (secure cookies, expiry, rotation on privilege change).
- Local/desktop apps: OS user session is the boundary; lock screen and secure local storage apply.
- Never skip password hashing or transport encryption just because it is "only for me".

## Data & Storage
- One authoritative data store; schema versioned with simple forward migrations.
- Backup and restore documented and tested: one command/script to export, one to import.
- Data export path (JSON/CSV dump) exists so the owner is never locked in.
- Soft deletes only where recovery genuinely matters; otherwise keep it simple.
- File uploads stored on local disk under a defined data directory, not in the database.

## Deployment (Web App / System)
- Single instance behind a reverse proxy; TLS via automated certificates (ACME).
- Containerized with one compose file OR installed as one OS service; both documented.
- Statelessness not required — in-process sessions and local caches are acceptable at this scale.
- Health endpoint and restart-on-failure policy; log rotation configured.
- Updates: documented procedure, backup-before-upgrade step, rollback path.
- Secrets in a permission-restricted env file or OS keychain; never committed.

## Single Website
- Static-first: pre-rendered or generated pages; CDN/hosting cache in front.
- Minimal dependencies: no backend unless a real requirement exists; lightweight CMS only if non-technical editing is required.
- SEO and accessibility gates still apply (see `web_frontend.md`).
- Contact/forms via a hosted form endpoint or one small serverless function; no bespoke backend.

## Single Software / App (Desktop)
- Local-first by definition: all data on the machine unless sync is a requirement.
- Local database in WAL mode (see `database_caching.md`); atomic writes for crash safety.
- Export/backup feature in the product itself.
- Signed installers per OS; simple update check against a release feed.
- No server dependency where possible; if a license check exists, it must fail open for offline use.

## Single System (Self-Hosted Service / Homelab)
- Documented inventory: what runs where, ports, data directories, backup policy.
- Least-privilege service user per service; no service runs as root.
- Reverse proxy + TLS in front of every exposed service; nothing exposed directly on management networks.
- Monitoring minimal but real: uptime check, disk space, backup success.
- Restore drill performed at least once; a backup that was never restored is not a backup.
- Firewall default-deny inbound; only intended ports open.

## Security Baseline (unchanged)
- All rules in `engineering_standards.md` still apply: input validation, no hardcoded secrets, parameterized queries, dependency audit.
- Patch cadence defined; automated updates where safe, documented manual steps otherwise.
- Single-instance does NOT mean lower security — it means less complexity.

## Graduation Path to SaaS
- Trigger: a second independent customer requires isolation.
- Migration steps: introduce tenant identifier column + RLS, scope all queries, tenant-scoped cache keys, then follow `multi_tenancy.md`.
- Keep domain logic tenancy-agnostic from day one so this migration stays mechanical.

## Checklist
- [ ] No tenancy scaffolding built speculatively
- [ ] Single data store, versioned migrations
- [ ] Backup/restore documented AND tested
- [ ] TLS + reverse proxy for anything web-exposed
- [ ] Secrets in restricted env/keychain
- [ ] Signed artifacts for desktop software
- [ ] Security baseline applied in full
