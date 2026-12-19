# ADR-000 — <short decision title>

> **Template.** Copy to `adr/NNNN-<slug>.md`, number sequentially (0001, 0002, …) and
> never rewrite a filed ADR — change `Status` or add a superseding link instead.
> One decision per ADR. An ADR is **persistent architectural memory** across threads and
> is binding for template defaults (`blueprints/`, `roles/`, `tiers/`) within its scope;
> it never overrides `AGENTS.md` or `workflows/`.

| Metadata | Value |
|---|---|
| Status | proposed · accepted · superseded by ADR-NNNN · deprecated |
| Date | YYYY-MM-DD |
| Decider | <persona / role> |
| Scope | <module · system · project-wide> |
| Conflict order | **Architect → Audit → Engineer → PM** (`roles/_routing_matrix.md` §3) |
| Supersedes | ADR-NNNN or – |

## 1. Context & Problem Statement
What forces a decision? Constraints, tier, domain and the facts that matter. Link
docs/lines — do not restate them. Unresolved disagreement is settled by the conflict
order **Architect → Audit → Engineer → PM**; a PM scope/time override is recorded here.

## 2. Decision Drivers & FinOps Impact
- Drivers: <correctness · time · cost · reliability · compliance>
- Model tier + routing (`finops/model-routing-table.md`): <cheap / medium / frontier>
- Est. cost: <USD or tokens per run/month> · budget ceiling: <…> · 85/12/3 impact: <…>
- Human decision gate (`AGENTS.md` §2c): <approved by human · not applicable>

## 3. Considered Options Table
| Option | Best For | Est. Cost | Recommendation |
|---|---|---|---|
| <option A> | <…> | <…> | ✅ chosen |
| <option B> | <…> | <…> | rejected: <why> |

## 4. Chosen Decision & Rationale
The decision in one sentence, then the rules it implies. Use **MUST / MUST NOT** for
binding clauses. State why the chosen option beats every rejected one. A governance
override of a template default names **what is overridden, by whom, and until when** — an
override without an expiry or review date is invalid.

## 5. Consequences & Rollback Plan
- Positive:
- Negative / accepted trade-offs:
- Follow-up work (owner, due):
- **Rollback plan:** <exact revert steps / command> · **revisit by:** YYYY-MM-DD

## Filing checklist
- [ ] Status set; decider named; date recorded.
- [ ] Options table filled; recommendation justified.
- [ ] FinOps impact stated (tier, est. cost, ceiling).
- [ ] Rollback plan + revisit date recorded.
- [ ] File numbered sequentially and linked from the project docs index.
