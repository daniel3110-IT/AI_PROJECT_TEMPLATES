# Cost Ledger — Proxmox Media Node (filled one-shot example, Tier 3 infrastructure)

> Filled-in example of `finops/cost-tracking-template.md` after one billing period,
> showing 85/12/3 routing for infrastructure work (prices dated Dec 2026).

## 1. Budget header
```
Project: Proxmox Media Node    Tier: T3
Monthly AI/token ceiling:  $45/mo
Monthly infra ceiling:     $40/mo (electricity + offsite backup storage)
Alert thresholds:          50% / 80% / 100%   owner: Senior Principal Infrastructure Architect
Start date:                2026-12-01
```

## 2. Model policy snapshot
| Tier | Model | In $/M | Out $/M | Dated |
|---|---|---|---|---|
| Cheap/fast | `deepseek/deepseek-v4.1-flash-1214` | 0.018 | 0.45 | 2026-12-14 |
| Medium | `deepseek/deepseek-v4-pro` | 0.90 | 1.50 | 2026-12-14 |
| Frontier | not used | 1.425 | 4.275 | 2026-12-14 |

## 3. Usage ledger
| Period | Phase/work | Input M | Output M | Model tier | Cost | Notes |
|---|---|---|---:|---:|---|---:|---|
| 2026-12 | IaC refactor (Ansible playbooks) | 3.00 | 0.40 | cheap | $0.23 | idempotent config work (88 %) |
| 2026-12 | firewall + VLAN design review | 0.28 | 0.03 | medium | $0.30 | logic check (12 %) |
| 2026-12 | DR runbook review | 0.12 | 0.02 | medium | $0.14 | restore drill notes |
| 2026-12 | **total** | 3.40 | 0.45 | mixed | **$0.67** | input share: cheap 88 % / medium 12 % / frontier 0 % |

## 4. Infrastructure ledger
| Service | Limits (CPU/RAM) | Est. monthly | Actual | Notes |
|---|---|---|---|---|
| kvm-proxy (LXC) | 1 vCPU / 1 GB | $0 | $0 | on the owned Proxmox host |
| kvm-db (KVM guest) | 2 vCPU / 4 GB | $0 | $0 | ZFS-backed volume |
| offsite backup | – | $6 | $6 | the 3-2-1 third copy |

## 5. Variance review
- Actual vs ceiling: 1.5 % of the $45 AI ceiling; 15 % of the $40 infra ceiling.
- Biggest cost driver this period: offsite retention of old snapshots.
- Action if over budget: tighten ZFS retention and prune old snapshots before re-funding.

## 6. Optimisation backlog
- [ ] Prune weekly snapshots older than 8 weeks — expected saving ~$1/mo — owner: SRE & DR Engineer — open
