# ADR-001 — Modular monolith with a versioned REST contract (Invoice Portal)

> Filled-in one-shot example of `adr/000-template.md` for a Tier 2 software project.

| Metadata | Value |
|---|---|
| Status | accepted |
| Date | 2026-12-19 |
| Decider | Senior Principal Software Architect (with Lead Senior Project Manager) |
| Scope | system |
| Conflict order | **Architect → Audit → Engineer → PM** (`roles/_routing_matrix.md` §3) |
| Supersedes | – |

## 1. Context & Problem Statement
The Invoice Portal (Tier 2) must ship in six weeks with one developer and AI assistance.
Three services (auth, invoicing, notifications) would separate concerns cleanly, but one
person cannot operate three deployables. The Architect quality gate (versioned contract,
testable layers) still has to hold at this size.

## 2. Decision Drivers & FinOps Impact
- Drivers: correctness · time-to-first-slice · reversibility · low operating cost
- Model tier + routing (`finops/model-routing-table.md`): cheap / fast worker for coding
  (85 %), medium reasoning for schema design (12 %), no frontier
- Est. cost: ~$1/mo AI tokens · budget ceiling: $15/mo (`docs/finops/ledger.md`) ·
  85/12/3 impact: within target
- Human decision gate (`AGENTS.md` §2c): approved by human — 2026-12-19

## 3. Considered Options Table
| Option | Best For | Est. Cost | Recommendation |
|---|---|---|---|
| Modular monolith + versioned REST contract | small teams, fast slices | $0 extra infra | ✅ chosen |
| Three microservices | independent scaling | +2 containers, ~$20/mo | rejected: operational overhead for one developer |
| Serverless functions | spiky traffic | $5–$15/mo + cold starts | rejected: invoices are not spiky; cold starts hurt |

## 4. Chosen Decision & Rationale
One deployable **MUST** serve the versioned REST API. Modules (`auth`, `invoicing`,
`notifications`) **MUST** communicate through in-process interfaces only, and
`notifications` **MUST** stay optional (flag OFF by default — core-first). A module moves
to its own service only when its scaling or failure profile proves it must (new ADR).
Beats the alternatives: the same module seam arrives without a second deployable.

## 5. Consequences & Rollback Plan
- Positive: one package to test, deploy and snapshot; FE/BE stay decoupled by contract.
- Negative / accepted trade-offs: modules share one runtime — a crash hits all routes.
- Follow-up work: extract `notifications` only if queue latency becomes contractual (owner: Architect).
- **Rollback plan:** revert the extraction with `git revert <commit>` of the split step · **revisit by:** 2027-03-31

## Filing checklist
- [x] Status set; decider named; date recorded.
- [x] Options table filled; recommendation justified.
- [x] FinOps impact stated (tier, est. cost, ceiling).
- [x] Rollback plan + revisit date recorded.
- [x] File numbered sequentially and linked from the project docs index.
