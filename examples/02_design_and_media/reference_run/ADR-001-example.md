# ADR-001 — Deterministic Tier-1 storyboard before local AI rendering (Brand Reel 2026)

> Filled-in one-shot example of `adr/000-template.md` for a Tier 2 design & media project.

| Metadata | Value |
|---|---|
| Status | accepted |
| Date | 2026-12-19 |
| Decider | Senior UI/UX Designer (with Lead Designer) |
| Scope | asset pipeline |
| Conflict order | **Architect → Audit → Engineer → PM** (`roles/_routing_matrix.md` §3) |
| Supersedes | – |

## 1. Context & Problem Statement
The Brand Reel 2026 storyboard must be locked before any render budget is spent. The
3-Tier pipeline (`rules/3TIER_PIPELINE.md`) forbids jumping to a paid API, and the local
Radeon 680M iGPU is thermal-limited (`SYSTEM_INVENTORY.md` §2.2), so heavy Tier-2 renders must stay short and iterative.

## 2. Decision Drivers & FinOps Impact
- Drivers: zero-cost first · reproducibility · fast iteration
- Model tier + routing (`finops/model-routing-table.md`): Tier-1 deterministic generators;
  short local Tier-2 bursts; frontier never
- Est. cost: $0/mo · budget ceiling: $0 (no paid API) · 85/12/3 impact: n/a (no LLM tokens)
- Human decision gate (`AGENTS.md` §2c): approved by human — 2026-12-19

## 3. Considered Options Table
| Option | Best For | Est. Cost | Recommendation |
|---|---|---|---|
| Tier-1 SVG/PNG placeholders (`scripts/asset_generator/`) | layout decisions, zero cost | $0 | ✅ chosen |
| Tier-2 local render (Pinokio/ComfyUI, short bursts) | concept frames | $0 marginal + heat/time | allowed only after the Tier-1 lock |
| Tier-3 cloud video API (paid) | final cinema-grade motion | paid per render | rejected now: not needed for the storyboard gate |

## 4. Chosen Decision & Rationale
Storyboard frames **MUST** be generated deterministically first (`generate_icon.py`,
`generate_diagram.py`) and signed off before any Tier-2 render. Every asset records tier,
tool and prompt provenance in `assets/MANIFEST.md`. A paid Tier-3 call **MUST NOT** happen
without a separate approved ADR (`AGENTS.md` §2c). Beats the alternatives because a
storyboard is a layout decision, not a finished render.

## 5. Consequences & Rollback Plan
- Positive: zero spend, reproducible frames, instant iteration.
- Negative / accepted trade-offs: placeholders are not photoreal — acceptable for a storyboard gate.
- Follow-up work: optional Tier-2 concept frame per approved shot (owner: Lead Designer).
- **Rollback plan:** delete the regenerated `storyboards/` output and re-run the generator (deterministic, no data loss) · **revisit by:** 2027-01-15

## Filing checklist
- [x] Status set; decider named; date recorded.
- [x] Options table filled; recommendation justified.
- [x] FinOps impact stated (tier, est. cost, ceiling).
- [x] Rollback plan + revisit date recorded.
- [x] File numbered sequentially and linked from the project docs index.
