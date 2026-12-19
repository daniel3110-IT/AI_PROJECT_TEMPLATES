# Domain Examples

Starter kits for the three supported project domains. Each folder is a
self-contained, fill-in-the-blank example; copy one with
`scripts/project_init/init_project.py` (or manually).

| Folder | Domain | Highlights |
|---|---|---|
| `01_software_engineering/` | Web / app development | `PROJECT_CHARTER.md`, `AGENT.md`, `docker-compose.example.yml`, `Makefile`, `reference_run/` |
| `02_design_and_media/` | AI film / media / audio production | `PROJECT_CHARTER.md`, `AGENT.md`, `storyboards/README.md`, `assets/README.md`, `blender_scene_template.py`, `reference_run/` |
| `03_infrastructure_and_sysadmin/` | Infra / virtualization | `PROJECT_CHARTER.md`, `AGENT.md`, `kvm/vm-template.xml`, `lxc/container-profile.yml`, `docker/docker-compose.cluster.yml`, `docker/networking/bridge-setup.sh`, `virtualbox/vm-provision.sh`, `reference_run/` |
| `prod_handover_template/` | Cross-domain (not a starter kit) | copy-ready Dev/Test → Production (AI-free) handover package: `README.md`, `RELEASE_CHECKLIST.md`, `checksums.sha256`, `artifacts/`, `migrations/`, `runbooks/` |

`prod_handover_template/` is **not** a domain starter kit — it is the **handover skeleton**
used to move a verified Dev/Test build to AI-free production
(`blueprints/infrastructure/prod-handover-protocol.md`; binding rule `AGENTS.md` §2e).

## One-shot references (`reference_run/`)
Every domain ships the same three **filled-in** examples so an agent can copy the shape
instead of inventing it:
- `ADR-001-example.md` — a complete decision per `adr/000-template.md`
- `00-handoff-snapshot-example.md` — a mid-project thread handoff per `workflows/00-handoff-snapshot.md`
- `ledger-example.md` — a filled FinOps ledger showing 85/12/3 routing

## Common contract
Every example `AGENT.md` embeds the **3-Tier Asset & AI Escalation Pipeline**
(`../rules/3TIER_PIPELINE.md`) and references the central single source of truth
(`../SYSTEM_INVENTORY.md`).

Placeholders use `{{…}}` syntax. Run the initializer (interactive wizard on a TTY)
to substitute the project name, copy the tier/domain files, install an IDE adapter
and pre-fill the ledger:

```bash
python3 ../scripts/project_init/init_project.py --interactive
# non-interactive:
python3 ../scripts/project_init/init_project.py \
  --name MY_PROJECT --domain media --tier 2 --ide claude --target /path/to/new/project
```
