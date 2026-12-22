# Single & Multi-Tenant Blueprints — 5 App Types × 2 Modes

## Purpose
Complete template matrix: for each app type (Software, App, Website, Web App, Systems) BOTH tenancy modes (Single-Instance, Multi-Tenant). Pick the profile that matches the project.

## How to Use
1. Find the app type section (1–5).
2. Pick the mode: **Single** (one user/team/org per deployment) or **Multi-Tenant** (many independent customers on one deployment).
3. Load the profile's files via `MANIFEST.md`.
4. Mode rule files: Single → `single_instance_systems.md`; Multi-Tenant → `multi_tenancy.md`.

## Mode Decision Rule
- Single: one org/team/user per install or deployment; no isolation required.
- Multi-Tenant: two or more independent customers share one deployment; isolation mandatory.
- Unsure? Start Single; graduation path documented in `single_instance_systems.md`.

## Matrix Overview
| App Type | Single Mode | Multi-Tenant Mode |
|---|---|---|
| 1. Software (desktop/CLI install) | Local data, single user | Synced accounts, per-org data on server |
| 2. App (desktop/mobile/lightweight) | No backend or local backend | Backend with accounts + per-tenant data |
| 3. Website | One site, static-first | Multi-site platform / builder |
| 4. Web App | Self-hosted, single user/team | SaaS product |
| 5. Systems (self-hosted services) | One org's internal platform | Platform serving multiple orgs |

## 1. Software (installable desktop/CLI)
### 1a. Single Software
- Definition: installable program for one user; all state local.
- Isolation: OS user boundary only.
- Auth: none or OS session; optional local lock.
- Data: local DB/files, WAL, atomic writes; export/backup built in.
- Deployment: signed installers per OS; simple update check.
- Key rules: no server dependency; offline by default; crash-safe.
- Load: `single_instance_systems.md`, `desktop_native.md` or `desktop_web_native.md`, `os_and_targets.md`.
- Risks: data loss without backup; unsigned updates.

### 1b. Multi-Tenant Software
- Definition: installable client that syncs with a multi-tenant backend (accounts, orgs, shared data).
- Isolation: server-side tenant isolation; client sees only its tenant's data.
- Auth: account login + token; offline grace with local cache scoped to the account.
- Data: local cache + server sync; tenant-scoped cache keys; conflict strategy per entity.
- Deployment: client updates independent of server; API versioning between client and server.
- Key rules: `multi_tenancy.md` + offline-first rules from `app_desktop_systems.md`; client never trusted for authorization.
- Load: `multi_tenancy.md`, `app_desktop_systems.md`, `desktop_native.md` or `desktop_web_native.md`, `backend_enterprise.md`, `os_and_targets.md`.
- Risks: stale offline data across tenant switches; client-side authz.

## 2. App (single-purpose application)
### 2a. Single App
- Definition: single-instance app (desktop/mobile/lightweight) with no server or a local server.
- Isolation: device/user boundary.
- Auth: none, device lock, or local credentials.
- Data: local store; export/import path.
- Deployment: signed artifacts; simple distribution.
- Load: `single_instance_systems.md`, platform file per runtime, `os_and_targets.md`.
- Risks: no backup; platform drift.

### 2b. Multi-Tenant App
- Definition: app backed by a multi-tenant service (accounts, orgs).
- Isolation: server-side; device caches scoped to the account.
- Auth: account + token; secure storage on device; logout wipes local caches.
- Data: API-first; offline cache with sync queue; tenant-scoped.
- Deployment: app stores + backend versioned independently; API compatibility window.
- Load: `multi_tenancy.md`, platform file per runtime, `backend_enterprise.md`, `os_and_targets.md`.
- Risks: token leakage on device; cache bleed between accounts.

## 3. Website
### 3a. Single Website
- Definition: one site for one org/person (static/marketing/brochure).
- Isolation: none needed.
- Auth: none, or CMS admin only.
- Data: static content; optional lightweight CMS.
- Deployment: static host/CDN; no bespoke backend.
- Load: `web_frontend.md`, `os_and_targets.md` (Target Matrix).
- Risks: SEO/accessibility neglect; over-engineered CMS.

### 3b. Multi-Tenant Website
- Definition: platform hosting multiple sites/customers (builder, per-tenant sites, custom domains).
- Isolation: per-tenant content + domain routing; strict tenant scoping on content APIs.
- Auth: publisher accounts per tenant; roles within tenant.
- Data: tenant-scoped content store; cache keys per tenant/domain.
- Deployment: shared app + per-domain TLS (automated); tenant onboarding/offboarding flows.
- Key rules: `multi_tenancy.md` applies fully; rendering must never leak content across tenants.
- Load: `multi_tenancy.md`, `web_frontend.md`, `backend_enterprise.md`, `os_and_targets.md`.
- Risks: cross-tenant content leaks; domain/TLS sprawl; cache poisoning across tenants.

## 4. Web App
### 4a. Single Web App
- Definition: self-hosted interactive web app for one user/team; no tenancy.
- Isolation: none needed; simple auth.
- Auth: one admin or small team; hashed passwords; secure sessions.
- Data: single database; documented backup/restore.
- Deployment: one instance behind reverse proxy + TLS; one compose file or one OS service.
- Load: `single_instance_systems.md`, `web_frontend.md`, `backend_enterprise.md`, `os_and_targets.md`, `database_caching.md`.
- Risks: exposed instance without updates; missing backups.

### 4b. Multi-Tenant Web App (SaaS)
- Definition: classic SaaS product; many customers on one deployment.
- Isolation: per `multi_tenancy.md` (default shared DB + RLS).
- Auth: account + org membership; role-based authorization server-side.
- Data: tenant identifier everywhere; tenant-scoped cache keys; metering events.
- Deployment: stateless app tier; background workers with tenant context; per-tenant quotas.
- Load: `multi_tenancy.md`, `web_frontend.md`, `backend_enterprise.md`, `os_and_targets.md`, `database_caching.md`.
- Risks: RLS gaps; noisy neighbors; metering double-counts.

## 5. Systems (self-hosted services / internal platforms)
### 5a. Single System
- Definition: self-hosted service stack for one org (internal tool, homelab, admin system).
- Isolation: network boundary; least-privilege service users.
- Auth: internal accounts or org SSO; no tenant context.
- Data: single datastore per service; documented restore.
- Deployment: reverse proxy + TLS, health checks, log rotation, firewall default-deny.
- Load: `single_instance_systems.md`, `backend_enterprise.md`, `os_and_targets.md`.
- Risks: exposed management planes; untested restores.

### 5b. Multi-Tenant System
- Definition: platform service serving multiple orgs (control plane, shared APIs, multi-org admin).
- Isolation: per `multi_tenancy.md`; tenant context in every request/event/job.
- Auth: org membership + service credentials; RBAC per org; audited admin paths.
- Data: tenant-scoped everywhere; metering; fair scheduling for queues.
- Deployment: stateless services; tenant-aware workers; per-tenant rate limits.
- Load: `multi_tenancy.md`, `microservices_modular.md`, `backend_enterprise.md`, `containers_orchestration.md`, `os_and_targets.md`.
- Risks: cross-tenant admin paths; unfair scheduling; contract drift between services.

## Cross-Mode Upgrade Path
- Single → Multi-Tenant: follow "Graduation Path to SaaS" in `single_instance_systems.md`; keep domain logic tenancy-agnostic from day one.
- Never bolt tenancy on ad hoc; migrate mechanically (tenant column + RLS + scoped caches).

## Checklist (per project)
- [ ] App type and tenancy mode explicitly chosen and recorded in `PLAN.md`
- [ ] Correct profile files loaded per matrix
- [ ] Single: no speculative tenancy code; Multi-Tenant: isolation at data layer
- [ ] Risks of the chosen profile addressed in `PLAN.md`
