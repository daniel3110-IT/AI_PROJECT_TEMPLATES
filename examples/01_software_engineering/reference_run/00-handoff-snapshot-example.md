# Handoff — Invoice upload slice (filled one-shot example)

> Filled-in example of `workflows/00-handoff-snapshot.md` for a Tier 2 software project.
> Saved as `docs/handoff/2026-12-18-invoice-upload.md` in the project.

## 1. Active Tier / Domain / Persona
- Tier: `T2` (`tiers/scaling_matrix.md`) · domain: `01_software_engineering`
- Active personas: `roles/engineering/senior-software-engineer.md` (primary),
  supporting `roles/quality-docs/senior-documentation-specialist.md`
- Model tier in use: cheap / fast worker · budget state: within ($0.68 of $15/mo used)

## 2. Completed & Verified Slices
| Slice | Last green gate (`05` step) | Acceptance command | Date |
|---|---|---|---|
| Auth login | REGRESSION-CHECK | `make test` | 2026-12-17 |
| Invoice list + create | REGRESSION-CHECK | `make test` | 2026-12-18 |

Only green gates are listed — the upload slice is mid-flight, not done.

## 3. Modified Files & Inventory / Ledger Status
- `src/invoicing/upload.php → route stub added, parser still pending`
- `tests/upload_test.php → failing test written (RED)`
- `SYSTEM_INVENTORY.md` updated? no (no host/port change) ·
  `docs/finops/ledger.md` updated? yes (period 2026-12)
- `TEMPLATE_INDEX.md` updated? no (no new artifact)

## 4. Blockers & Open ADRs
- Blockers: `<PDF parser library choice still open>` (med) — ADR-002 draft in progress
- Open ADRs: `ADR-002` (proposed) — `adr/0002-pdf-parser.md`
- Failing gate: UNIT-TEST — `tests/upload_test.php` expects 422 on an empty file, stub returns 200

## 5. Exact Next Vertical Slice & Token Budget
- Next slice: invoice upload validation → next `05` step: IMPLEMENT → UNIT-TEST
  (exit criterion: the red test passes and the full regression suite stays green)
- Acceptance command: `make test`
- Token budget: task class small ≤ 8k tokens (`TEMPLATE_INDEX.md` §2; estimate with
  `scripts/audit/token_budget_estimator.py --tier 2 --cost`)
- Loaded already (do not reload): `AGENTS.md`, `workflows/05-vertical-slice-protocol.md`,
  `blueprints/architecture/contract-first-design.md`
