# 3-Tier Asset & AI Escalation Pipeline (Canonical Reference)

> This is the authoritative, reusable definition of the escalation pipeline.
> Every project `AGENT.md` MUST embed (or reference) these rules.

## Principle
Before invoking any heavy AI model or paid API, always exhaust the cheapest
deterministic path. Escalate only one tier at a time, and only when the lower
tier cannot satisfy the requirement.

---

## Tier 1 — Deterministic Code-First (ALWAYS TRY FIRST)

Generate assets deterministically with code and local CLI tools.

| Asset | Method |
|---|---|
| Icons | SVG (hand-authored / templated) → PNG via CairoSVG |
| Diagrams | matplotlib / Mermaid / Graphviz-style block diagrams |
| UI placeholders | Pillow / SVG shapes with labels & sizing |
| 3D placeholders | Blender `--background` scene stubs (`bpy`) |
| Basic audio / SFX | scipy / numpy synthesis, FFmpeg tones & sweeps |
| Vector export | Inkscape CLI (`inkscape --export-type=...`) |

**Why:** zero cost, reproducible, versionable, instant, no privacy exposure.
If a deterministic generator satisfies the requirement → STOP. Do not escalate.

---

## Tier 2 — Local AI (FREE, PRIVATE, RAM-BOUND)

Use local models and workflows **only after Tier 1 is exhausted**.

| Source | Use |
|---|---|
| `~/.lmstudio` | LLM text/code analysis, prompt engineering, JSON workflow generation |
| `~/pinokio` | Image, audio, TTS, light video pipelines |

> Host facts — paths, hardware, GPU backends — are documented once in `SYSTEM_INVENTORY.md`
> §2.2, §2.4 and §3.4. Reference them, never copy them.

**Rules**
1. **Inspect existing local models / datasets / workflows FIRST** — reuse before creating.
2. Prefer local inference for privacy, zero cost, and iterative drafting.
3. **Respect the iGPU limits in `SYSTEM_INVENTORY.md` §2.2/§2.4:** thermal + shared-memory constrained. Keep iGPU jobs short and iterative; offload long/heavy renders.
4. Prefer CPU/RAM-bound LLM tasks — the host RAM pool (`SYSTEM_INVENTORY.md` §2.2) holds mid-to-large quantized models comfortably.

---

## Tier 3 — Cost-Optimized Cloud APIs (ESCALATE ONLY WHEN JUSTIFIED)

Escalate when local hardware is insufficient or when specialized model benchmarks justify the cost.

| API | When to escalate | Free / Paid |
|---|---|---|
| **OpenRouter** | Complex reasoning, coding, batch processing beyond local LLM quality | Paid — route by cost-to-performance |
| **Higgsfield API** | Cinema-grade video / motion beyond the local iGPU (`SYSTEM_INVENTORY.md` §2.2) | Paid |
| **HuggingFace Inference** | Asset generation / conversion | Free |
| **Groq** | Fast text inference | Free |
| **Freesound** | SFX / audio assets | Free |

**Human decision gate (MANDATORY before Tier 1 → Tier 2 or Tier 3 — `AGENTS.md` §2c):**
1. State *why* the lower tier is insufficient.
2. Present a comparison table — `Option | Best For | Est. Cost | Recommendation` — with
   **estimated USD and token** cost (estimate: `scripts/audit/token_budget_estimator.py --cost`).
3. State one clear recommendation, then **stop and ask the human** — no approval, no escalation.
4. Record the human's choice + approved budget in the project `AGENTS.md` / ADR (`adr/000-template.md`).
5. Prefer free tiers first (HF / Groq / Freesound) before paid.

---

## Decision Flow

```
Need an asset?
  └─ Can code/CLI produce an acceptable result? ── yes → TIER 1 (deterministic) ✅
       │ no
       └─ Do we have a local model / workflow? ── yes → TIER 2 (local AI) ✅
            │ no / inadequate
            └─ Is cost justified + approved? ── yes → TIER 3 (cloud API) ✅
                 │ no
                 └─ Re-scope requirement or return to Tier 1 placeholder
```

**At every escalation arrow** (1→2 and 2→3): present options + estimated USD/token cost +
one recommendation → the **human decides** (`AGENTS.md` §2c; `scripts/audit/decision_advisor.py`).
