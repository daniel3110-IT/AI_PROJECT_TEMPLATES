# Domain-Agnostic Extensions (2026-12-17)

This file indexes the domain-agnostic additions layered on top of the existing
Enterprise AI Project Template (v1.1.0, software-engineering focused). It does
**not** modify any existing curated file (README.md, AGENTS.md, TEMPLATE_INDEX.md).

## Single source of truth
| File | Purpose |
|---|---|
| `SYSTEM_INVENTORY.md` | Canonical workstation hardware/OS/tools/AI stack/ports. Reference or symlink everywhere; never duplicate. |
| `rules/3TIER_PIPELINE.md` | Canonical **3-Tier Asset & AI Escalation Pipeline** (Tier 1 code-first → Tier 2 local AI → Tier 3 cost-optimized cloud). |

## Domain examples (`examples/`)
| Domain | Folder | Contents |
|---|---|---|
| Software engineering | `examples/01_software_engineering/` | AGENT.md, PROJECT_CHARTER.md, docker-compose.example.yml, Makefile |
| Design & media | `examples/02_design_and_media/` | AGENT.md, PROJECT_CHARTER.md, storyboards/, assets/, blender_scene_template.py |
| Infrastructure & sysadmin | `examples/03_infrastructure_and_sysadmin/` | AGENT.md, PROJECT_CHARTER.md, kvm/, lxc/, docker/ (+networking), virtualbox/ |

Every example `AGENT.md` embeds the 3-Tier pipeline and points to
`SYSTEM_INVENTORY.md`.

## Deterministic asset generators (`scripts/asset_generator/`)
Stdlib-only (no Pillow/numpy required), zero external APIs, Tier-1 by design:
- `generate_icon.py` — SVG placeholder (text label) + PNG placeholder (colour tile)
- `generate_audio.py` — WAV cues (tone / sweep / noise / chime / click / pad)
- `generate_diagram.py` — SVG block/flow diagram from JSON spec (or `--demo`)
- `generate_3d_placeholder.py` — Wavefront `.obj` mesh (cube / pyramid / prism)

## Project initializer (`scripts/project_init/init_project.py`)
```bash
python3 scripts/project_init/init_project.py \
  --name MY_PROJECT --domain software|media|infra --target /path/to/new/project
```
Copies the chosen example, substitutes `{{PROJECT_NAME}}`, symlinks
`docs/SYSTEM_INVENTORY.md` to the central inventory.

## Relationship to the existing template
- The existing `AGENTS.md` / `tiers/` / `workflows/` remain the software-engineering
  contract. The 3-Tier pipeline (`rules/3TIER_PIPELINE.md`) is the canonical
  asset/AI escalation rule reused by all three domains.
- See also `examples/README.md` and `scripts/README.md`.
