# Cost Ledger — Invoice Portal (filled one-shot example, Tier 2)

> Filled-in example of `finops/cost-tracking-template.md` after one billing period,
> showing the 85/12/3 distribution in practice (prices dated Dec 2026).

## 1. Budget header
```
Project: Invoice Portal        Tier: T2
Monthly AI/token ceiling:  $15/mo
Monthly infra ceiling:     $10/mo
Alert thresholds:          50% / 80% / 100%   owner: Lead Senior Project Manager
Start date:                2026-12-01
```

## 2. Model policy snapshot
| Tier | Model | In $/M | Out $/M | Dated |
|---|---|---|---|---|
| Cheap/fast | `deepseek/deepseek-v4.1-flash-1214` | 0.018 | 0.45 | 2026-12-14 |
| Medium | `deepseek/deepseek-v4-pro` | 0.90 | 1.50 | 2026-12-14 |
| Frontier | `qwen/qwen4-max` (not used) | 1.425 | 4.275 | 2026-12-14 |
| Local | local LM Studio model | 0 marginal | 0 marginal | – |

## 3. Usage ledger
| Period | Phase/work | Input M | Output M | Model tier | Cost | Notes |
|---|---|---|---:|---:|---|---:|---|
| 2026-12 | discovery + spec | 0.28 | 0.04 | medium | $0.31 | architecture planning (12 %) |
| 2026-12 | build slices | 2.85 | 0.40 | cheap | $0.23 | coding, tests, lint fixes (88 %) |
| 2026-12 | audit pass | 0.12 | 0.02 | medium | $0.14 | targeted security review |
| 2026-12 | **total** | 3.25 | 0.46 | mixed | **$0.68** | input share: cheap 88 % / medium 12 % / frontier 0 % |

## 4. Infrastructure ledger
| Service | Limits (CPU/RAM) | Est. monthly | Actual | Notes |
|---|---|---|---|---|
| app | 1.0 cpu / 1 GB | $0 | $0 | shared budget VPS (below) |
| db | 1.0 cpu / 2 GB | $5 | $5 | same host, no extra cost |
| host (budget VPS) | 2 vCPU / 4 GB total | $5 | $5 | worst case fits the budget |

## 5. Variance review
- Actual vs ceiling: 4.5 % of the $15 AI ceiling; 100 % of the $10 infra ceiling.
- Biggest cost driver this period: one medium-tier architecture session.
- Action if over budget: route cheaper / raise caching / right-size / pause feature.

## 6. Optimisation backlog
- [ ] Cache the repeated schema prompt prefix — expected saving ~$0.08/mo — owner: agent — open
