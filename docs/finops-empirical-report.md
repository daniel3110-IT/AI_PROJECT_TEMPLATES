# FinOps Empirical Report — measured field data (December 2026)

> Source: the T3 project **AI_CINEHAUS_Cinemasystem** (cinema SaaS) that routed
> plan/act work through OpenRouter (Dec 2026).
> Purpose: prove why the 85/12/3 routing policy, the no-auto-escalation rule and the
> **one-way PLAN → ACT workflow** (§7) exist.
> All numbers are measured; re-date them when you cite them elsewhere.
>
> Primary sources: `docs/finops/ledger.md` (actual spend, periods 1–3) and
> `docs/04_status_and_history/effort_estimate_ai_vs_developers.md`
> (effort, ROI and reconciliation: ch. 3, 12.4, 13.2, 14.2, 15).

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
**$73.91** → up to **77 % savings** (77.2 % measured) by strict routing alone.
Derivation: effort report ch. 12.4 (`FINOPS_MODEL_OPTIMIZATION_REPORT.md` §4).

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
| DeepSeek V4 Pro 0423 | $3.06 | 3.4 % |
| DeepSeek V4.1 Flash 1017 | $1.15 | 1.3 % |
| **Σ (profile view)** | **$89.06** | **100 %** |

### 3.1 Estimate vs. measured reality

| Figure | Plan estimate (both phases, ch. 14) | Measured, 7 days (ch. 15) |
|---|---:|---:|
| Token volume | 85–130 M in / 3–5 M out | **2.61 B total** (≈ 20×) |
| API cost | ≈ €9.4–18.4 | **$102.51 (≈ €95.3) in one week** |
| Cache efficiency | 80 % assumed | **95.9 % measured** |
| Blended rate | $0.102 in / $0.682 out per 1M | **$0.04 / 1M measured** |

Reading: agentic sessions stream large repeated contexts (hence the 95.9 % cache
hit rate), so the volume is ≈ 20× the planning assumption while the effective
price per token is *better* than planned. Two alarms remain: **Qwen 3.6 Plus at
57.7 %** exceeds the planned 14–18 % Plan split (PLAN volume must be trimmed) and
**Qwen4 Max at 18.3 %** exceeds the planned 1–2 % escalation share (escalation
discipline is still not enforced).

## 4. Empirical effort & ROI — AI vs. classic developer teams

Basis: 57 work packages, **230–354 PD** (conservative mean **292 PD** = 14.6 PM)
for the classic route; repository measured 16.12.2026 at 760 files / 76 840 lines
(effort report ch. 12.1, 13.2; team durations ch. 3).

| Metric | Classic team | AI-supported (actual) |
|---|---|---|
| Duration | 1 dev 8.6–13.1 months · 3 devs 3.4–5.2 months · 5 devs 10.4–15.9 weeks (ch. 3) | **4 calendar days** (Rev. 11–39, 11.–14.12.2026) + further sessions Rev. 43–51 (15.–18.12.2026) |
| Person-days | 230–354 PD (mean 292 PD) | ~4–5 PD human review/acceptance |
| Personnel cost | freelance €175.2k–262.8k · agency €262.8k–379.6k | — |
| **API/license cost** | — | **≈ €9.4–18.4** (both phases, Plan/Act stack incl. 5.5 % fee) · measured all-time ≈ $143 (≈ €133) |
| Cost ratio | baseline | **≈ 980–1,470× below the cheapest classic mean** (ch. 15.4) |
| Leverage | — | **~12–39 classic PD per AI calendar day** (ch. 10.3, 13.2) |
| API share of the human alternative | 100 % | **0.007–0.014 %** (ch. 14.2) |

*The ch. 3 durations were computed on the Rev. 39 base (172–262 PD, mean 217 PD);
the mean has since grown to 292 PD (Rev. 51), so the classic calendar durations are
a lower bound.*

**Weekly run-rate check:** $102.51 ≈ €95.3 (period 3) still stays below **one
person-day** of a freelance developer (€600–900/PD) — the cost advantage holds at
the measured volume, not only at the planned one.

## 5. The model policy that came out of it

| Tier | Role | In $/1M | Out $/1M | Cache read $/1M |
|---|---|---:|---:|---:|
| Plan (primary) | architecture, planning, multi-file context | 0.325 | 1.950 | 0.0325 |
| Plan escalation (rare, < 5 %) | deep structure analysis, hard root-cause | 1.425 | 4.275 | 0.07125 |
| Act (primary) | code edits, terminal, tests, iterative fixes | 0.036 | 0.380 | ~0.002 |

Observed target split: Act 80–85 % · Plan standard 14–18 % · Plan escalation 1–2 %.
One gateway, one bill (a single API key and invoice make the ledger complete).

## 6. Levers (what actually saved money)

1. **Strict routing** — the cheap tier does the bulk of the work.
2. **No auto-escalation** — an escalation needs a recorded human decision.
3. **Prompt caching** with stable prefixes — measured 95.9 % hit rate, blended
   $0.04 / 1M tokens.
4. **Line-range reads, grep first, context pruning** — never whole-file dumps.
5. **Fresh thread per task switch** — no context reloading tax.
6. **Budget checkpoints at 50/80/100 %** per phase; ledger updated per phase.
7. **One bill** — one gateway so every cost is tracked in one place.
8. **One-way PLAN → ACT gate** — the expensive planning model never sees
   implementation turns (§7.1–7.2).
9. **Self-contained ACT execution** — minor bugs and formatting are fixed in ACT
   mode instead of buying a trip back to PLAN (§7.3).
10. **Fresh thread for re-planning** — the escape hatch that avoids reloading a
    whole ACT transcript into the planning model (§7.4).

## 7. Workflow governance — the one-way PLAN → ACT rule

### 7.1 The rule

| Mode | Model | Reserved for |
|---|---|---|
| **PLAN** | `qwen/qwen3.6-plus` (rare escalation `qwen/qwen4-max`) | initial architecture, deep analysis, reading source files, producing **one** complete, unambiguous execution plan |
| **ACT** | `deepseek/deepseek-v4.1-flash-1214` | writing, editing, creating Markdown/code, terminal commands, fixing minor bugs and syntax errors |

The gate PLAN → ACT is **one-way inside a thread**. Never switch back and forth —
no ping-ponging between modes.

Mirrors: `AGENTS.md` §2d rule 4 (Stay-in-ACT) and rule 5 (new-chat discipline);
`finops/llm-token-optimization.md` §2.7–2.8.

### 7.2 Why the gate is one-way

| Unit price | PLAN (`qwen3.6-plus`) | ACT (`deepseek-v4.1-flash-1214`) | Factor |
|---|---:|---:|---:|
| Input $/1M | 0.325 | 0.036 | **9.0×** |
| Output $/1M | 1.950 | 0.380 | **5.1×** |
| Cache read $/1M | 0.0325 | ~0.002 | **~16×** |

- Switching back to PLAN reloads the entire ACT transcript into the model that is
  5–9× more expensive per token (up to 16× on cache reads) — the defined
  *context-reloading tax*.
- Every switch destabilises the cached prefix: the measured **95.9 % cache hit
  rate** only exists with stable system/file prefixes.

### 7.3 Self-contained ACT execution

Minor bugs, formatting errors, table alignment, syntax slips and edge cases are
fixed **directly in ACT mode**. They are never a reason to return to PLAN — the
return trip costs more than the fix, and it invalidates the cached prefix.

### 7.4 Re-planning escape hatch: a fresh thread

If a *fundamental* architectural blocker truly requires PLAN mode again: **STOP**,
summarise the blocker in **3 bullet points**, and instruct the user to open a
**fresh thread**. Rationale: no ACT-transcript reload tax, no cache invalidation
of the running thread, a clean budget checkpoint, and the new plan starts from a
clean context.

### 7.5 Further cost-optimisation levers

1. **Prompt caching with stable prefixes** — 95.9 % hit rate measured, blended
   $0.04 / 1M tokens. Keep system/file prefixes byte-identical between turns.
2. **Targeted reads instead of whole-file dumps** — grep first, then line-range
   reads (`start_line` / `end_line`); dump a whole file only when it is the object
   of the edit.
3. **Phase-based budget checkpoints at 50 % / 80 % / 100 %** — checked and
   recorded in `docs/finops/ledger.md` §5 at the end of every phase.
4. **Escalation discipline** — no auto-switch to Qwen4 Max; an escalation needs a
   recorded human decision. The escalation share is the leading indicator: 18.3 %
   measured in period 3 against a 1–2 % target means the spec or the context is
   unclear — fix that instead of buying a bigger model.

## 8. What to do in a new project

- Copy `finops/cost-tracking-template.md` to `docs/finops/ledger.md`; fill the cap,
  alert thresholds and owner.
- Measure actuals weekly at T3+; record the period actual even when it is over cap.
- Treat the escalation share as the leading indicator: when it climbs above ~3 %,
  the spec or the context is unclear — fix that instead of buying a bigger model.
- Re-baseline prices and re-date them before citing them anywhere.
- Run the decision gate (`AGENTS.md` §2c) before any tier or model change.
- Enforce the **one-way PLAN → ACT gate** from session one (§7) — no ping-ponging
  between modes inside a thread; re-planning always starts a fresh thread.
- Record the **reconciliation** (planned vs. measured token volume, cache rate and
  blended rate, §3.1) in the ledger at every period close — not only the spend.
- Keep the worked example honest: publish the cap breach (period 1) alongside the
  optimised period, because the breach is what justifies the routing policy.

---

*Updated: 22.12.2026 — numbers taken from the `AI_CINEHAUS_Cinemasystem` field data
(periods 1–3, ledger 21.12.2026; effort report Rev. 65, ch. 15). Template:
`00_AI_PROJECT_TEMPLATES/docs/finops-empirical-report.md`. Re-date the figures
when you cite them elsewhere.*
