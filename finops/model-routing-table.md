# Model Routing Table

> Which model tier for which task. This is the curated, stable policy; the raw
> provider data and role-by-role recommendations are in `reference/`.

## 1. Task → tier policy

| Task class | Tier | Why |
|---|---|---|
| Bulk coding, CSS, scripts, configs, regex, log parsing | **Cheap / fast** | high volume, low reasoning need |
| Sub-agent loops, TDD cycles, lint fixes, boilerplate | **Cheap / fast** | many iterations, small deltas |
| Fast code review / smoke check | **Cheap / fast** | breadth over depth |
| Architecture planning, refactors, schema design | **Medium / reasoning** | needs planning, not speed |
| Security / audit deep pass | **Medium / reasoning** | correctness matters |
| Design-system / layout audit | **Medium** (vision) | multimodal where UI is involved |
| Frontier edge cases (rare), critical migrations, hard bugs | **Frontier** | only on evidence, ~3 % |

## 2. Provider-agnostic tier mapping

Use this table with *your* provider's catalog; fill the actual model names once
(dated) and keep them current.

| Tier | Your model (fill) | Input $/M | Output $/M | Dated |
|---|---|---|---|---|
| Cheap / fast (worker) | `«model»` | `«…»` | `«…»` | YYYY-MM-DD |
| Cheap / fast (worker #2) | `«model»` | `«…»` | `«…»` | |
| Medium / reasoning | `«model»` | `«…»` | `«…»` | |
| Vision (UI audit) | `«model»` | `«…»` | `«…»` | |
| Frontier (rare) | `«model»` | `«…»` | `«…»` | |
| Local / self-hosted | `«model»` | €0 marginal | €0 marginal | |

## 3. Distribution

Aim for roughly **85 % cheap / 12 % medium / 3 % frontier**. If frontier share
climbs, investigate: usually the spec or context is unclear, not the model too weak.

## 4. Reference evidence (decided Dec 2026, provider = OpenRouter)

From `reference/model-routing-recommendations.md` — e.g. a cheap multimodal worker
(≈ $0.03/$0.18 per M) for design/CSS, a cheap fast coder (≈ $0.02/$0.45 per M) for
daily code, a reasoning model for refactors/security, and a frontier model reserved
for rare hard cases. **Prices change** — re-verify and re-date before relying on them.

## 5. Rules
- One model per tier by default; add a second worker only if it measurably helps.
- Every routing decision cites the tier, not the brand.
- Re-baseline this table at project start and on any billing surprise.
- A feature whose cost ceiling is hit is routed cheaper before it is re-funded.

## 6. Human-in-the-Loop gate (`AGENTS.md` §2c)

- Before routing a task to a higher tier — or picking a model for a new feature — present
  `Option | Best For | Est. Cost | Recommendation` with **estimated USD/token cost** and a
  single primary recommendation, then **stop and ask the human**.
- No approval = no escalation. The chosen option + approved budget are recorded in the
  project `AGENTS.md` / ADR (`adr/000-template.md`).
- Tooling: `scripts/audit/decision_advisor.py --category ai` ·
  `scripts/audit/token_budget_estimator.py --cost`.

## 7. Measured field evidence (Dec 2026, source project)

Empirical evidence behind the 85/12/3 policy — full report: `../docs/finops-empirical-report.md`.

| Metric | Measured |
|---|---|
| Cap vs actual (period 1) | $20.00 cap · $73.91 actual → 3.7× over cap |
| Escalation/frontier share of spend | 78.7 % ($58.13 of $73.91) |
| Counterfactual with strict cheap-tier routing | $16.88 → up to 77 % savings |
| Cache hit rate (period 3) | 95.9 % · blended $0.04 / 1M tokens |
| 7-day spend / requests / tokens | $102.51 · 9,210 requests · 2.61 B tokens |

- The top spend lines were the plan/reasoning models (57.7 % on the primary plan
  model; 18.3 % on the rare escalation model) — not the cheap worker.
- Levers that worked: strict routing, no auto-escalation, prompt caching with stable
  prefixes, line-range reads, fresh threads, 50/80/100 % checkpoints.
