# Handoff — Scene 03 asset pass (filled one-shot example, design & media)

> Filled-in example of `workflows/00-handoff-snapshot.md` for a Tier 2 design project.
> Conditional skill `skills/localization-i18n/` is active because the UI captions ship in two locales.

## 1. Active Tier / Domain / Persona
- Tier: `T2` (`tiers/scaling_matrix.md`) · domain: `02_design_and_media`
- Active personas: `roles/design-ux/lead-designer.md` (primary),
  supporting `roles/design-ux/senior-ui-ux-designer.md`
- Model tier in use: Tier-1 deterministic generators · budget state: within ($0 spent)
- Conditional skill loaded: `skills/localization-i18n/SKILL.md` (captions: source + English fallback)

## 2. Completed & Verified Slices
| Slice | Last green gate (`05` step) | Acceptance command | Date |
|---|---|---|---|
| Visual direction (palette, tokens) | LAYOUT/UI-VERIFY | `python3 scripts/asset_generator/generate_diagram.py --out /tmp/d.svg --demo` | 2026-12-17 |
| Storyboard frames 01–02 | LAYOUT/UI-VERIFY | checked against the `storyboards/README.md` spec | 2026-12-18 |

## 3. Modified Files & Inventory / Ledger Status
- `storyboards/scene-03.svg → layout block-out added`
- `assets/MANIFEST.md → provenance rows for the scene-02 placeholders`
- `SYSTEM_INVENTORY.md` updated? no · `docs/finops/ledger.md` updated? yes ($0 Tier-1/2)
- `TEMPLATE_INDEX.md` updated? no

## 4. Blockers & Open ADRs
- Blockers: `<caption locale set not confirmed>` (low)
- Open ADRs: `ADR-001` (accepted) — `adr/0001-storyboard-placeholders.md`
- Failing gate: LAYOUT/UI-VERIFY — the longest translated caption clips at the 320px breakpoint

## 5. Exact Next Vertical Slice & Token Budget
- Next slice: scene 03 caption text-expansion fix → next `05` step: IMPLEMENT → LAYOUT/UI-VERIFY
  (exit criterion: no clipping at 320px, fallback locale renders)
- Acceptance command: visual check of the exported 320px frame + keyed-catalog check (no missing keys)
- Token budget: task class micro ≤ 3k tokens (`TEMPLATE_INDEX.md` §2)
- Loaded already (do not reload): `skills/localization-i18n/SKILL.md`, `rules/3TIER_PIPELINE.md`
