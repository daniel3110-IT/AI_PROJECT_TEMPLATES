# 00 — Handoff Snapshot (Fresh-Thread Resume)

> Context does not survive a new AI thread. A compact **handoff snapshot** carries the
> task state across the break so the next thread resumes without re-reading the repo.
> Output artefact: one snapshot file (`docs/handoff/<YYYY-MM-DD>-<slice>.md`, ≤ 40 lines).
> Use when ending a thread mid-slice (**resuming in a fresh thread — load it *first***),
> on plan→act hand-off (`roles/_routing_matrix.md` §4), or on a model switch.
> Binding decisions go in an ADR (`adr/000-template.md`), never in the snapshot.
> Pair with `AGENTS.md` §3; the slice gates of `workflows/05` still apply.

## 1. Active Tier / Domain / Persona
- Tier: `T<N>` (`tiers/scaling_matrix.md`) · domain: `01_software_engineering` |
  `02_design_and_media` | `03_infrastructure_and_sysadmin`.
- Active persona(s) + supporting ones: `roles/_routing_matrix.md` §1, §2, §5.
- Model tier in use: cheap / medium / frontier · budget state: within / near-ceiling.

## 2. Completed & Verified Slices
| Slice | Last green gate (`05` step) | Acceptance command | Date |
|---|---|---|---|
| <slice-1> | e.g. REGRESSION-CHECK | `<command>` | YYYY-MM-DD |

Only **green** gates belong here — a red gate is an open blocker (§4), never "done".

## 3. Modified Files & Inventory / Ledger Status
- Files touched (one line each, `path → what changed`): `<…>`
- `SYSTEM_INVENTORY.md` updated? <yes/no/–> · `docs/finops/ledger.md` updated? <yes/no/–>
- `TEMPLATE_INDEX.md` / index entries updated? <yes/no/–>

## 4. Blockers & Open ADRs
- Blockers (max 5, risk-marked): `<blocker> (high|med|low)`
- Open ADRs: `ADR-NNNN` (proposed) — `adr/NNNN-<slug>.md` · or `none`
- Failing gate, if any: `<step> — <failing line + cause, ≤2 lines>`

## 5. Exact Next Vertical Slice & Token Budget
- Next slice: `<one sentence>` → next `05` step: `<step + exit criterion>`.
- Acceptance command that proves the step: `<exact command>`.
- Token budget: task class `<micro/small/feature/review>` ≤ `<3k/8k/20k/30k>` tokens
  (`TEMPLATE_INDEX.md` §2; estimate with `scripts/audit/token_budget_estimator.py`).
- Loaded already (do not reload): `<personas/docs>`.

## 6. Snapshot template (copy)

```
# Handoff: <slice / feature>    Tier: T<N>    Domain: <01|02|03>    Date: YYYY-MM-DD
## 1. Active Tier / Domain / Persona
## 2. Completed & Verified Slices
## 3. Modified Files & Inventory / Ledger Status
## 4. Blockers & Open ADRs
## 5. Exact Next Vertical Slice & Token Budget
```

Save as `docs/handoff/<YYYY-MM-DD>-<slice>.md`; keep it ≤ 40 lines.

## 7. Resume from the snapshot (start of next thread)

1. Load the snapshot **before** anything else — it replaces a repo re-read (`AGENTS.md` §3).
2. Verify the recorded state: run the acceptance command. If it fails, treat it as a red gate.
3. Load **only** the persona for the next step (`roles/_routing_matrix.md` §1).
4. Continue at the recorded gate — never start a new slice while a gate is red.

## 8. Exit criteria

- [ ] Snapshot ≤ 40 lines; every line is a fact or a link (no narrative).
- [ ] Tier/domain/persona recorded; completed slices list green gates only.
- [ ] Inventory/ledger status stated; blockers + open ADRs linked.
- [ ] Next slice carries one exit criterion, one acceptance command and a token budget.
