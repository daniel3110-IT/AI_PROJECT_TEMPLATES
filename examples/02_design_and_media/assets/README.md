# Assets — {{PROJECT_NAME}}

Conventions for produced assets and their provenance.

## Layout
```
assets/
  raw/         # unprocessed captures / AI outputs
  processed/   # cleaned, color-managed finals
  finals/      # deliverables
  MANIFEST.md  # provenance log (tier, tool, model, prompt)
```

## Naming
```
<type>_<subject>_v<NN>.<ext>     e.g. poster_hero_v03.png
```

## Provenance (record every asset in MANIFEST.md)
| Field | Meaning |
|---|---|
| `tier` | T1 code · T2 local AI · T3 cloud API |
| `tool` / `model` | e.g. Pillow, Pinokio workflow, Higgsfield |
| `prompt` / `seed` | reproducibility |
| `license` | usage rights |

## Never
- Overwrite a final — bump the version number instead.
- Commit large binaries blindly — respect `.gitignore`.
