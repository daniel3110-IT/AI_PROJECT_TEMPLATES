# Cost Tracking Template

> Copy this into your project (e.g. `docs/finops/ledger.md`) and fill it in at project
> start. Review weekly at Tier 3+, monthly at Tier 1–2.

## 1. Budget header

```
Project: <name>            Tier: T<N>
Monthly AI/token ceiling:  <amount> <currency>
Monthly infra ceiling:     <amount> <currency>
Alert thresholds:          50% / 80% / 100%   owner: <role/person>
Start date:                YYYY-MM-DD
```

## 2. Model policy snapshot (from `model-routing-table.md`)

| Tier | Model | In $/M | Out $/M | Dated |
|---|---|---|---|---|
| Cheap/fast | `«…»` | `«…»` | `«…»` | |
| Medium | `«…»` | `«…»` | `«…»` | |
| Frontier | `«…»` | `«…»` | `«…»` | |
| Local | `«…»` | €0 marginal | €0 marginal | |

## 3. Usage ledger (append one row per billing period)

| Period | Phase/work | Input M | Output M | Model tier | Cost | Notes |
|---|---|---:|---:|---|---:|---|
| YYYY-MM | discovery | `«…»` | `«…»` | cheap | `«…»` | |
| YYYY-MM | build | `«…»` | `«…»` | mixed | `«…»` | |
| YYYY-MM | audit | `«…»` | `«…»` | medium | `«…»` | |

## 4. Infrastructure ledger

| Service | Limits (CPU/RAM) | Est. monthly | Actual | Notes |
|---|---|---|---|---|
| app | `«…»` | `«…»` | `«…»` | |
| db | `«…»` | `«…»` | `«…»` | |
| cache/queue | `«…»` | `«…»` | `«…»` | |

## 5. Variance review
- Actual vs ceiling: `«…»` %.
- Biggest cost driver this period: `«…»`.
- Action if over budget: route cheaper / raise caching / right-size / pause feature.

## 6. Optimisation backlog
- [ ] `«tactic»` — expected saving `«…»` — owner — status.

## 7. Worked example — cap breach recorded honestly (measured, source project)

```
PERIOD 1 (15.12.2026, closed):
  Cap:              $20.00
  Alerts:           50% = $10.00 · 80% = $16.00 · 100% = $20.00   owner: project-lead
  Spent (tracked):  $0.24 (phase-1 audit)
  Spent (ACTUALS):  $73.91  ← provider export 2026-11-15 → 12-15
                          (8 models · 2.056 trillion tokens · 7,066 requests)
  STATUS:           OVER CAP (3.7×) — cause: 78.7 % of spend on escalation/frontier
                    models ($58.13); counterfactual with strict routing: $16.88
  Action:           strict routing enforced; no auto-escalation; cache hit 95.9 %
```

Rules visible in the example:
- always record the **actual** even when it is over the cap — never hide a breach;
- name the biggest driver and the counterfactual in the ledger row;
- the next period cap is a proposal awaiting approval, not a silent reset.
