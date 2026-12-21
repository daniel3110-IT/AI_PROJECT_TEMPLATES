# FinOps Empirical Report — measured field data (December 2026)

> Source: a T3 project that routed plan/act work through OpenRouter (Dec 2026).
> Purpose: prove why the 85/12/3 routing policy and the no-auto-escalation rule exist.
> All numbers are measured; re-date them when you cite them elsewhere.

## 1. Period 1 — cap breach (closed 15.12.2026, provider export 2026-11-15 → 12-15)

| Metric | Value |
|---|---|
| Cap | $20.00 |
| Actual spend | $73.91 |
| Ratio | 3.7× over cap |
| Models used | 8 |
| Token volume | 2.056 trillion tokens |
| Requests | 7,066 |
| Escalation/frontier share | 78.7 % of spend |

Top lines of the breach:

| Model class | Spend |
|---|---:|
| Frontier Opus 5.5 | $28.09 |
| Qwen 3.6 Plus | $25.43 |
| Qwen4 Max | $4.20 |
| Haiku | $0.41 |
| **Escalation subtotal** | **$58.13** |

## 2. Counterfactual

If the cheap tier had done the escalation-tier tokens: **$16.88** instead of
**$73.91** → up to **77 % savings** by strict routing alone.

## 3. Period 3 — measured 7-day window (15.12.2026 → 21.12.2026)

| Metric | Value |
|---|---|
| 7-day spend | $102.51 |
| Profile 7-day view | $89.06 (+64.2 % vs previous) |
| Requests | 9,210 |
| Token volume | 2.61 B |
| Cache hit rate | 95.9 % |
| Blended rate | $0.04 / 1M tokens |
| Credits this month | $121.86 |

Top models (7-day spend):

| Model | Spend | Share |
|---|---:|---:|
| Qwen 3.6 Plus | $51.40 | 57.7 % |
| DeepSeek V4.1 Flash 1214 | $17.15 | 19.3 % |
| Qwen4 Max | $16.30 | 18.3 % |
| DeepSeek V4 Pro 0423 | $3.06 | — |
| DeepSeek V4.1 Flash 1017 | $1.15 | — |

## 4. The model policy that came out of it

| Tier | Role | In $/1M | Out $/1M | Cache read $/1M |
|---|---|---:|---:|---:|
| Plan (primary) | architecture, planning, multi-file context | 0.325 | 1.950 | 0.0325 |
| Plan escalation (rare, < 5 %) | deep structure analysis, hard root-cause | 1.425 | 4.275 | 0.07125 |
| Act (primary) | code edits, terminal, tests, iterative fixes | 0.036 | 0.380 | ~0.002 |

Observed target split: Act 80–85 % · Plan standard 14–18 % · Plan escalation 1–2 %.
One gateway, one bill (a single API key and invoice make the ledger complete).

## 5. Levers (what actually saved money)

1. **Strict routing** — the cheap tier does the bulk of the work.
2. **No auto-escalation** — an escalation needs a recorded human decision.
3. **Prompt caching** with stable prefixes — measured 95.9 % hit rate, blended
   $0.04 / 1M tokens.
4. **Line-range reads, grep first, context pruning** — never whole-file dumps.
5. **Fresh thread per task switch** — no context reloading tax.
6. **Budget checkpoints at 50/80/100 %** per phase; ledger updated per phase.
7. **One bill** — one gateway so every cost is tracked in one place.

## 6. What to do in a new project

- Copy `finops/cost-tracking-template.md` to `docs/finops/ledger.md`; fill the cap,
  alert thresholds and owner.
- Measure actuals weekly at T3+; record the period actual even when it is over cap.
- Treat the escalation share as the leading indicator: when it climbs above ~3 %,
  the spec or the context is unclear — fix that instead of buying a bigger model.
- Re-baseline prices and re-date them before citing them anywhere.
- Run the decision gate (`AGENTS.md` §2c) before any tier or model change.
