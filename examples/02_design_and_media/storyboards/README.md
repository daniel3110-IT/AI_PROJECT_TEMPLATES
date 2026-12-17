# Storyboards — {{PROJECT_NAME}}

Conventions for pre-production shot planning.

## Naming
```
SB_<seq>_<shot>_v<NN>.<ext>      e.g. SB_01_003_v02.png
```

## Required fields per shot (in `shotlist.md`)
| Field | Meaning |
|---|---|
| `seq` / `shot` | sequence + shot number |
| `description` | action / framing |
| `camera` | movement (static, pan, dolly…) |
| `duration_s` | target duration in seconds |
| `audio` | sfx / dialogue / music cue |
| `status` | placeholder · draft · final |

## Workflow
1. Script → shot list (`shotlist.md`).
2. Tier-1 placeholder frames (matplotlib/SVG) for pacing.
3. Tier-2 local AI (Pinokio) or Tier-3 (Higgsfield) for final frames only when needed.
