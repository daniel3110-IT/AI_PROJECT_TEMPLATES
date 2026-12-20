# PROJECT CHARTER — {{PROJECT_NAME}} (Design & Media Production)

> Template example for AI-assisted design / film / audio production.
> Copy and replace all `{{…}}` placeholders.

## 1. Mission
{{PROJECT_NAME}} is a design/media production that {{PRIMARY_GOAL}} for {{AUDIENCE}}.

## 2. Deliverables
| Asset class | Format | Tool (Tier) |
|---|---|---|
| Concept art / posters | PNG / `.kra` | Krita · Pinokio (T2) |
| Vector graphics | SVG | Inkscape CLI (T1) |
| Motion / video | MP4 | Blender (T1) → Higgsfield (T3) |
| Music / SFX | WAV / `.flac` | scipy (T1) · LMMS / Audacity |
| Narration / TTS | WAV | Pinokio TTS (T2) |
| Documents / print | PDF | Sterling-PDF / LibreOffice |

## 3. Production tiers
- **Tier 1 — Code-first:** placeholders, SVGs, diagrams, synthesized audio,
  3D scene stubs (`scripts/asset_generator/`).
- **Tier 2 — Local AI:** `~/.lmstudio` + `~/pinokio` (host facts: `SYSTEM_INVENTORY.md` §2.2/§3.4).
  Respect the recorded iGPU thermal limits; prefer iterative drafts.
- **Tier 3 — Cloud:** Higgsfield (cinema-grade video), OpenRouter (reasoning),
  HF/Groq/Freesound (free assets). Cost/benefit transparency required first.

## 4. Folder conventions
- `storyboards/` — shot lists, frames (see `storyboards/README.md`).
- `assets/` — final + working assets (see `assets/README.md` naming rules).
- `exports/` — render deliverables.
- `source/` — editable project files (`.kra`, `.blend`, `.xcf`, `.aup3`).

## 5. Success criteria
- [ ] {{SUCCESS_1}} - [ ] {{SUCCESS_2}}

## 6. Milestones
| # | Stage | Gate |
|---|---|---|
| M1 | Pre-production (script, storyboard) | approved shot list |
| M2 | Asset production | placeholders → finals |
| M3 | Post-production | assembly + mix |
| M4 | Export / delivery | format + QA check |
