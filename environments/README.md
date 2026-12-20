# environments/ — Per-Project Dev/Test Environment Documentation

> **What this folder is:** one project = one environment document. Different projects need
> different software stacks, runtimes and configurations — this folder holds the *template*
> they are written from; the filled document lives in the project repo (`docs/ENV_SETUP.md`).
>
> **What this folder is NOT:** the host inventory. Host OS, hardware, drivers, runtimes,
> ports and paths are documented once in [`../SYSTEM_INVENTORY.md`](../SYSTEM_INVENTORY.md)
> and are **referenced, never copied**. Machine-readable binding of one project:
> [`../PROJECT_PROFILE.yaml`](../PROJECT_PROFILE.yaml).
>
> **English only · Dev/Test only — Production is AI-free** (`AGENTS.md` §2e).

## 1. Files

| File | Purpose |
|---|---|
| `ENV_SETUP_TEMPLATE.md` | Fill-in template — 7 blocks: project & environment metadata · OS & container runtime · core language & runtime versions · software stack & dependencies · environment variables & secrets management · setup, build & verification commands · hardware/resource constraints (+ instantiation checklist and change log) |
| `README.md` | This file — instantiation, naming convention, relationship to the governance layer, guardrails |

## 2. Instantiate (per project)

```bash
# from the template clone, for a new or existing project
mkdir -p <project>/docs
cp environments/ENV_SETUP_TEMPLATE.md <project>/docs/ENV_SETUP.md
```

1. Replace **every** `«…»` placeholder; delete rows that do not apply. A placeholder that
   survives is an unverified fact (`AGENTS.md` §6 — never invent paths, ports or versions).
2. One file per environment type when Dev / Test / Staging differ (§4 naming).
3. Reference host facts, never duplicate them: `SYSTEM_INVENTORY.md` §2 (OS, hardware,
   GPU/driver notes), §3 (runtimes, tooling), §4 (ports, endpoints), §5 (security boundaries).
4. Keep the machine-readable switches in `PROJECT_PROFILE.yaml` (`tier`, `security_mode`,
   `capabilities`, `local_endpoints`, `constraints`) — the environment document explains
   *how* they are run; it does not redefine them.
5. Setup scripts referenced by §6 of the template follow the standard `setup/` layout:
   `blueprints/universal/universal-tool-and-setup-adapter.md`.

## 3. Relationship to the governance layer

| Concern | Single source of truth |
|---|---|
| Host OS, hardware, drivers, ports, paths, handover staging | [`../SYSTEM_INVENTORY.md`](../SYSTEM_INVENTORY.md) |
| Project capability binding (tier · `security_mode` · capabilities · endpoints · constraints) | [`../PROJECT_PROFILE.yaml`](../PROJECT_PROFILE.yaml) |
| Per-project environment document (the filled-in copy of this folder's template) | `<project>/docs/ENV_SETUP.md` |
| Setup / pre-flight / dry-run / rollback contract | `blueprints/universal/universal-tool-and-setup-adapter.md` |
| Disposable integration test environments (Tier 3+) | `blueprints/testing/integration-environments.md` |
| Release handover to AI-free production | `blueprints/infrastructure/prod-handover-protocol.md` |
| Cost ledger / resource ceilings | `finops/cost-tracking-template.md`, `finops/infrastructure-cost-control.md` |

## 4. Naming convention

| Environment type | File name | Notes |
|---|---|---|
| `Dev` | `docs/ENV_SETUP.md` | default — the developer workstation local to the project |
| `Test` | `docs/ENV_SETUP.test.md` | disposable / CI / containerized; synthetic data only |
| `Staging` | `docs/ENV_SETUP.staging.md` | Tier 4 parity only; still Dev/Test-governed, never production credentials |

State the environment type in §1 of the document — one value per file, never a mix.

## 5. Guardrails

- **English only** — `scripts/audit/verify_repo_integrity.py` (`[i18n]`) fails otherwise.
- **No secrets** — key *names* and `.env.example` structure only; real values come from the
  env or the encrypted store (`SYSTEM_INVENTORY.md` §5.3).
- **Pinned versions, verified by a recorded command** — never a guessed version
  (`SYSTEM_INVENTORY.md` §3.1).
- **Loopback by default** — every local service binds `127.0.0.1`
  (`SYSTEM_INVENTORY.md` §4.5); `0.0.0.0` needs human approval and a firewall rule.
- **Explicit resource limits** — every container/VM declares `cpus` + `memory`; the
  worst-case sum stays below the host budget (`finops/infrastructure-cost-control.md`).
- **Keep the filled document ≤ ~350 lines** (`AGENTS.md` §2d) — link to the inventory and
  blueprints instead of copying them.
- **Dev/Test only** — no production host, credential, endpoint or data ever appears here
  (`AGENTS.md` §2e).
