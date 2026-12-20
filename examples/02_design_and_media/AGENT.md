# AGENT.md — {{PROJECT_NAME}} (Design & Media Production)

> Example agent rules for a design/media project. Embeds the 3-Tier pipeline.

## 0. Ground truth
- Workstation capabilities: `SYSTEM_INVENTORY.md` (single source of truth).
- Escalation rules: `rules/3TIER_PIPELINE.md`.

## 1. Output contract
1. Reply with the requested artefact only (file, diff, or direct answer).
2. No greeting, no apology, no emoji; concise technical notes only.
3. Never invent tool flags, paths, or model names — inspect first.

## 2. 3-Tier Asset & AI Escalation Pipeline (mandatory)
- **Tier 1 — Deterministic code-first (ALWAYS FIRST):**
  - Icons/SVGs: hand-authored SVG → PNG (CairoSVG / Inkscape CLI).
  - Diagrams: matplotlib / templated SVG.
  - Audio/SFX: scipy / numpy synthesis + FFmpeg tones/sweeps.
  - 3D placeholders: `blender --background --python script.py` (`bpy`).
  - Reuse `scripts/asset_generator/` before invoking any model.
- **Tier 2 — Local AI (`~/.lmstudio`, `~/pinokio` — host facts: `../../SYSTEM_INVENTORY.md` §2.2/§3.4):**
  - Inspect existing local models/datasets/workflows FIRST; reuse before creating.
  - Image, audio, TTS, light video — short iterative bursts only.
  - Respect the recorded iGPU thermal + shared-memory limits; offload heavy renders.
  - The host RAM pool is the main asset: LLM text work is CPU/RAM-bound (cheap).
- **Tier 3 — Cost-optimized cloud APIs:**
  - Higgsfield (cinema-grade motion), OpenRouter (reasoning), HF/Groq/Freesound (free).
  - Only when local hardware is insufficient or a specialized benchmark justifies it.
  - Free tiers before paid; explicit approval + cost/benefit note before any paid call.

## 3. Asset hygiene
- Keep editable sources in `source/`; never overwrite finals — version as `name_vNN`.
- Record provenance (tier, tool/model, prompt) in `assets/MANIFEST.md`.
- Placeholder-first: produce a Tier-1 placeholder so downstream work is never blocked.

## 4. Workflow per task
1. Clarify the asset spec (format, size, palette, duration). 2. Tier-1 placeholder.
3. Escalate only if needed. 4. Verify output. 5. Report + log provenance (≤3 lines).

## 5. Never
- Jump to a paid API without exhausting Tier 1/2 and getting approval.
- Destroy a user-created `.kra`/`.blend`/`.aup3` source file.
- Claim a render succeeded without checking the output file.

## 6. OpenDesign (UI/UX tasks only)

- Activate OpenDesign (`DESIGN.md` + `od mcp`) only for frontend UI or design-system tasks — never for pure backend or infrastructure work.
- `DESIGN.md` tokens are the single visual source: reuse existing tokens before any generation; frontier-tier design generation needs Tier-3 approval from §2.
- Install the MCP server once per IDE (`od mcp install <ide>`) and record the approval.
- Full contract: `blueprints/frontend/opendesign-integration.md`.
