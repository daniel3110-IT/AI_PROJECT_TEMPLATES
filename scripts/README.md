# Scripts

Deterministic, dependency-free helpers for the template system.

## `asset_generator/` — Tier-1 deterministic asset generators (stdlib-only)

Zero third-party packages; optional accelerators (Pillow/numpy) used only when
importable. No external APIs.

| Script | Output | Example |
|---|---|---|
| `generate_icon.py` | SVG placeholders + PNG placeholders | `python3 generate_icon.py --out icon.svg --label KU` |
| `generate_audio.py` | WAV cues (tone/sweep/noise/chime/click/pad) | `python3 generate_audio.py --out cue.wav --type sweep --dur 1.5` |
| `generate_diagram.py` | SVG block/flow diagram from JSON | `python3 generate_diagram.py --out d.svg --demo` |
| `generate_3d_placeholder.py` | Wavefront `.obj` mesh | `python3 generate_3d_placeholder.py --out box.obj --shape cube` |

Run all four in one shot:

```bash
cd scripts/asset_generator
python3 generate_icon.py --out /tmp/icon.svg --label KU
python3 generate_icon.py --out /tmp/icon.png --size 256 --label KU
python3 generate_audio.py --out /tmp/cue.wav --type chime --dur 1.0
python3 generate_diagram.py --out /tmp/diagram.svg --demo
python3 generate_3d_placeholder.py --out /tmp/box.obj --shape cube
```

## `project_init/init_project.py` — bootstrap a new project

```bash
python3 scripts/project_init/init_project.py \
  --name MY_PROJECT --domain software|media|infra --target /path/to/new/project
```

Copies the domain example, substitutes `{{PROJECT_NAME}}`, and symlinks
`SYSTEM_INVENTORY.md` into `<target>/docs/`.
