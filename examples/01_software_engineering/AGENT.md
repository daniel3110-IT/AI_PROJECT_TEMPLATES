# AGENT.md — {{PROJECT_NAME}} (Software Engineering)

> Derived from the enterprise template `AGENTS.md`. This example shows how to
> embed the **3-Tier Asset & AI Escalation Pipeline** in a software project.

## 0. Ground truth
- Workstation capabilities: `SYSTEM_INVENTORY.md` (central, single source of truth).
- Escalation rules: `rules/3TIER_PIPELINE.md`.

## 1. Output contract
1. Reply with the requested artefact only (code, diff, or direct answer).
2. No greeting, no apology, no emoji; ≤3 lines of prose per change.
3. Never invent paths, symbols, flags, or ports — grep first.
4. Ask back only when a wrong guess destroys data or needs a product decision.

## 2. Context economy
- Grep before reading; read line ranges; batch independent reads.
- One task → one doc via `TEMPLATE_INDEX.md`.
- Stop gathering context once the acceptance command is writable.

## 3. 3-Tier Asset & AI Escalation Pipeline (mandatory)
- **Tier 1 — Deterministic code-first:** icons/SVGs/diagrams/placeholder assets
  via `scripts/asset_generator/` (Pillow, CairoSVG, matplotlib, scipy, FFmpeg).
  Always exhaust this tier before any AI call.
- **Tier 2 — Local AI:** `~/.lmstudio` (LLMs) and `~/pinokio` (multimodal). Host RAM
  pool, paths and iGPU limits: `../../SYSTEM_INVENTORY.md` §2.2/§3.4 — reference, never copy.
  Inspect local models/workflows first; respect the recorded iGPU thermal/compute limits.
- **Tier 3 — Cloud APIs (cost-optimized):** OpenRouter, Higgsfield, HF Inference,
  Groq, Freesound. Only when local is insufficient and cost/benefit is justified.
  Free tiers before paid; get explicit approval before any paid call.

## 4. Code rules
1. New DB code uses prepared statements; no string-concatenated SQL.
2. Escape every output; add CSRF tokens to forms; gate protected routes.
3. State changes are audited; external clients never throw (return status structs).
4. `strict_types`, consistent formatting, final newline; no secret outside `.env`.

## 5. Workflow per task
1. Identify 1–3 files (map or grep). 2. Smallest diff satisfying acceptance.
3. Run applicable gates (lint, tests). 4. Report files + verification (≤3 lines).

## 6. Definition of done
- [ ] Lint/syntax/tests green. - [ ] No secret in git. - [ ] Diff limited to scope.
- [ ] 3-tier pipeline respected (Tier 1 tried first).

## 7. Never
- Add frameworks/build steps not in the approved stack.
- Claim a command passed without running it.
- Escalate to a paid API without approval + cost/benefit note.
