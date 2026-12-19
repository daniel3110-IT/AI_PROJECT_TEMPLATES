# Production Handover Package — Dev/Test (AI) → Production (AI-Free)

> Copy-ready skeleton of the **standard handover package** produced by a Dev/Test AI
> workflow and executed by human DevOps engineers / system administrators. Protocol:
> `blueprints/infrastructure/prod-handover-protocol.md` (`AGENTS.md` §2e).
>
> **AI agents never execute in production.** This folder is the artifact boundary: what
> was built and verified in Dev/Test, frozen, checksummed and documented for a human.

## 1. Usage

```bash
# 1) copy the skeleton into the Dev/Test handover staging path (SYSTEM_INVENTORY.md §6)
cp -r examples/prod_handover_template ~/handover/<project>/<version>
```

2. Fill every `<…>` / `«…»` placeholder (project, version, owner, operator, ports, hosts).
3. Replace the example artifacts with the real release content (see `artifacts/README.md`).
4. Regenerate the checksums **as the last step** (§3).
5. Transfer the package to a human operator — the AI is out of the loop from here.

## 2. Folder structure

| Path | Purpose | Filled by |
|---|---|---|
| `artifacts/` | frozen deployables: Compose/IaC, proxy config, units, `env.example`, `release-manifest.yml` | AI in Dev/Test |
| `migrations/` | idempotent, numbered migrations + rollback snippet per file | AI in Dev/Test |
| `runbooks/` | human step-by-step runbooks (deploy, migrate, rollback) | AI in Dev/Test, reviewed by a human |
| `checksums.sha256` | SHA-256 of every artefact — verified before execution | AI in Dev/Test (regenerated last) |
| `RELEASE_CHECKLIST.md` | the human gate, ticked and signed during execution | human operator |
| `README.md` | this overview: version, owner, scope, verification result | AI in Dev/Test |

## 3. Regenerate the checksums (last step)

```bash
cd ~/handover/<project>/<version>
find artifacts migrations runbooks -type f -print0 | sort -z | xargs -0 sha256sum \
  > checksums.sha256
sha256sum -c checksums.sha256        # every line must end with OK
```

## 4. Verify before transfer

```bash
python3 scripts/audit/secret_scanner.py --root .   # must exit 0 (no secrets in the package)
```

## 5. Package rules

- **No secrets** — only `env.example` with placeholders; real values come from the production vault.
- **Pinned versions / digests only** — never `:latest`, never an unpinned tag.
- **Idempotent migrations** — forward + rollback, tested on a clean DB copy.
- **Human-readable runbook** — one copy-paste command per step, expected output, stop condition.
- **Checksums last** — any edit after generating `checksums.sha256` invalidates the package.
- **Environment boundary** — everything in this package was built and verified in Dev/Test;
  execution is manual and AI-free (`blueprints/infrastructure/prod-handover-protocol.md`).
