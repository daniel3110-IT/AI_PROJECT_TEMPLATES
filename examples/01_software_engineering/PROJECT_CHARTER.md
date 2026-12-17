# PROJECT CHARTER — {{PROJECT_NAME}} (Software Engineering)

> Template example. Copy and replace all `{{…}}` placeholders.

## 1. Mission
{{PROJECT_NAME}} is a software project that {{PRIMARY_GOAL}} for {{AUDIENCE}}.

## 2. Scope
| In scope | Out of scope |
|---|---|
| {{IN_SCOPE_1}} | {{OUT_OF_SCOPE_1}} |
| {{IN_SCOPE_2}} | {{OUT_OF_SCOPE_2}} |

## 3. Tier
- Tier: **{{TIER}}** (see `tiers/scaling_matrix.md`)

## 4. Stakeholders
| Role | Name | Responsibility |
|---|---|---|
| Product owner | {{NAME}} | scope / priorities |
| Tech lead | {{NAME}} | architecture / quality gate |
| Operators | {{NAME}} | deployment / monitoring |

## 5. Success criteria
- [ ] {{SUCCESS_1}}
- [ ] {{SUCCESS_2}}

## 6. Constraints & assumptions
- Local workstation: see `SYSTEM_INVENTORY.md` (single source of truth).
- Cost is a first-class NFR: follow `finops/` routing + budget ledger.
- 3-tier asset/AI pipeline: see `rules/3TIER_PIPELINE.md`.

## 7. Milestones
| # | Deliverable | Gate |
|---|---|---|
| M1 | {{M1}} | lint + smoke |
| M2 | {{M2}} | unit + API contract |
