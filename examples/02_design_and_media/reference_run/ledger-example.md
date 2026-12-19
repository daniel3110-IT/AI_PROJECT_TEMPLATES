# Cost Ledger — Brand Reel 2026 (filled one-shot example, Tier 2 design & media)

> Filled-in example of `finops/cost-tracking-template.md` after one billing period.
> Tier-1 deterministic generators and short local Tier-2 bursts keep this at $0.

## 1. Budget header
```
Project: Brand Reel 2026       Tier: T2
Monthly AI/token ceiling:  $5/mo (only for approved Tier-2/Tier-3 escalations)
Monthly infra ceiling:     $0/mo (owned workstation hardware)
Alert thresholds:          50% / 80% / 100%   owner: Lead Designer
Start date:                2026-12-01
```

## 2. Model policy snapshot
| Tier | Model | In $/M | Out $/M | Dated |
|---|---|---|---|---|
| Tier 1 deterministic | `scripts/asset_generator/` (no model) | 0 | 0 | 2026-12-19 |
| Tier 2 local AI | local LM Studio / Pinokio models | 0 marginal | 0 marginal | 2026-12-19 |
| Tier 3 cloud | paid API — requires an approved ADR | per request | per request | – |

## 3. Usage ledger (AI tokens)
| Period | Phase/work | Input M | Output M | Model tier | Cost | Notes |
|---|---|---|---:|---:|---|---:|---|
| 2026-12 | storyboard placeholders | 0.00 | 0.00 | tier-1 code | $0.00 | deterministic generators, no tokens |
| 2026-12 | concept frame draft (one local session) | 0.00 | 0.00 | tier-2 local | $0.00 | short iGPU burst, no cloud call |
| 2026-12 | **total** | 0.00 | 0.00 | tier-1/2 | **$0.00** | frontier share: 0 % |

## 4. Infrastructure ledger
| Service | Limits (CPU/RAM) | Est. monthly | Actual | Notes |
|---|---|---|---|---|
| workstation iGPU | shared, thermal-limited | $0 | $0 | short bursts only |
| storage (2 TB NVMe) | – | $0 | $0 | project assets |

## 5. Variance review
- Actual vs ceiling: 0 % of the $5 escalation ceiling; 0 % of infra.
- Biggest cost driver: none — the Tier-1 generators cover the current phase.
- Action if over budget: return to Tier-1 placeholders; escalate only with approval.

## 6. Optimisation backlog
- [ ] Reuse the scene-diagram JSON spec instead of re-authoring SVGs — saving: time — owner: agent — open
