# Domain Examples

Starter kits for the three supported project domains. Each folder is a
self-contained, fill-in-the-blank example; copy one with
`scripts/project_init/init_project.py` (or manually).

| Folder | Domain | Highlights |
|---|---|---|
| `01_software_engineering/` | Web / app development | `PROJECT_CHARTER.md`, `AGENT.md`, `docker-compose.example.yml`, `Makefile` |
| `02_design_and_media/` | AI film / media / audio production | `PROJECT_CHARTER.md`, `AGENT.md`, `storyboards/README.md`, `assets/README.md`, `blender_scene_template.py` |
| `03_infrastructure_and_sysadmin/` | Infra / virtualization | `PROJECT_CHARTER.md`, `AGENT.md`, `kvm/vm-template.xml`, `lxc/container-profile.yml`, `docker/docker-compose.cluster.yml`, `docker/networking/bridge-setup.sh`, `virtualbox/vm-provision.sh` |

## Common contract
Every example `AGENT.md` embeds the **3-Tier Asset & AI Escalation Pipeline**
(`../rules/3TIER_PIPELINE.md`) and references the central single source of truth
(`../SYSTEM_INVENTORY.md`).

Placeholders use `{{…}}` syntax. Run the initializer to substitute the project
name and link the inventory:

```bash
python3 ../scripts/project_init/init_project.py \
  --name MY_PROJECT --domain media --target /path/to/new/project
```
