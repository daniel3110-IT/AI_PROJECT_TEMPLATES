# Operational Guidelines — Scripts, Containers & Delivery

> Rules for operational tooling, CI/CD gates and container hygiene.
> Deep-dive blueprints: `blueprints/language-stacks/scripting-standards.md`,
> `blueprints/quality/quality-gate-sweep.md`, `blueprints/infrastructure/`.

## 1. Operational scripts

| Rule | Value |
|---|---|
| Shell header | `#!/usr/bin/env bash` + `set -euo pipefail` |
| Variables | quote every variable; no global `export` |
| `cd` | explicit exit guard (`cd … \|\| exit 1`) |
| Tool flags | global flags **before** the subcommand (`docker compose --profile tools up -d`) |
| Dry-run | every mutating script supports `--dry-run` (or `-WhatIf`) and prints the plan |
| Exit codes | 0 success · 1 failure · 2 usage — deterministic, documented |
| Idempotence | a re-run must be safe (check-then-act, `IF NOT EXISTS`, `--force` flags) |
| Secrets | read from env at execution time; never hardcoded, never echoed |

- A script that mutates state without a dry-run and an exit-code contract is a defect
  (`blueprints/language-stacks/scripting-standards.md`).
- Plain-language error lines: `[script-name] error: <what>` on stderr.

## 2. Container hygiene

| Rule | Value |
|---|---|
| Image tags | pinned (`image:1.2.3`) — never `:latest` |
| Ports | publish on `127.0.0.1` only; expose public traffic via a reverse proxy |
| Logging | `max-size` / `max-file` per service — no unbounded json-file logs |
| Fallback passwords | none — `${VAR:?must be set}` fails fast |
| Mount sources | preflight-check that bind-source files exist (Docker creates empty dirs otherwise) |
| Healthchecks | every long-running service has one; dependants use `condition: service_healthy` |
| Optional services | never in the core default stack — isolate them behind Docker `profiles` |

**Environment split (binding):**

| Environment | Limits | Services |
|---|---|---|
| **Local Dev** | **no CPU/RAM limits** (full host speed) | core only (`app` + `db`); tools behind `profiles` — see `blueprints/infrastructure/docker-compose.dev.yml` |
| **Staging / Production** | mandatory limits + worst-case sum check | hardened baseline — see `blueprints/infrastructure/docker-compose-hardened.yml` |

## 3. CI/CD gates

- All blocking gates run on push (`.github/workflows/template-lint.yml` in this repo):
  syntax sweep · unit + contract tests · secret scan · repository integrity.
- Gate order: syntax → lint → tests → secret scan → build → (integration at T3+).
- A red gate blocks the merge — no exceptions, no "fix later".
- One-command local equivalent: `blueprints/quality/quality-gate-sweep.md`.

## 4. Data operations

- Seeds are idempotent (`INSERT IGNORE`, fixed ID bands) and separated from the schema
  (two-mode init: `blueprints/initialization/two-mode-init.md`).
- No DDL from application code; one schema file + guarded portable ALTERs.
- Prune logs/metrics/history tables on a schedule; set retention explicitly.

## 5. Infra change safety protocol

Every host/container change follows the four-step protocol
(`roles/_routing_matrix.md` §5; `blueprints/infrastructure/server-baseline-hardening.md`):

```
read-only discovery → snapshot/rollback plan → execute → update SYSTEM_INVENTORY.md
```

- A rollback timer is armed **before** touching SSH or firewall rules.
- Verify changes in a second session before closing the first.
- Never bind a service to `0.0.0.0` without explicit human approval.

## 6. Environment hygiene

- One topic = one config file; `.env.example` documents every required variable.
- `APP_ENV=development` + `FORCE_HTTPS=false` on local HTTP environments (no SSL
  certificates) to prevent redirect loops.
- Web server `DocumentRoot` points at the public subdirectory — never the repository root.
- File-system permissions: the web server user owns or can write session/cache
  directories; otherwise session checks fail and login redirects loop
  (`blueprints/infrastructure/server-baseline-hardening.md` §7).

## 7. Quick checklist

- [ ] Scripts: fail-fast header, dry-run support, deterministic exit codes, idempotent.
- [ ] Containers: pinned tags, loopback binds, log rotation, healthchecks.
- [ ] Dev compose has no resource limits; staging/prod compose has limits + worst-case sum.
- [ ] Optional services isolated via Docker `profiles`.
- [ ] CI gates blocking on push; local quality gate sweep defined.
- [ ] Rollback plan + inventory update for every infra change.
