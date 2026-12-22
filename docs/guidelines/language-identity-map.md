# Language & Identity Map (Guideline)

> Binding guideline for recording identifier renames and deferred legacy names.
> Load when a task renames routes, files, symbols or UI keys, or when legacy
> identifiers are intentionally kept. Pairs with `../lessons-learned-and-pitfalls.md`
> and `../legacy-migration-playbook.md`.

## 1. Why this exists

A rename wave that is not recorded drifts: old and new names coexist, references
break, and a later agent cannot tell a deliberate legacy name from an oversight.
This map is the single record of what was renamed, why, and what was deliberately
kept. One rule above all: new identifiers in touched code are English.

## 2. What to record

| Column | Meaning |
|---|---|
| Old name | the previous identifier / path / key |
| New name | the new canonical identifier |
| Kind | route · file · symbol · UI key · column |
| Reason | one line (e.g. English standardization) |
| Status | renamed · deferred (kept for compatibility) |

## 3. Rename-wave protocol

1. A rename is its own slice (`../workflows/05-vertical-slice-protocol.md`).
2. Grep every reference; the slice closes only when the grep gate returns 0
   stale matches (allow legacy aliases listed in §4).
3. Update every reference, test and index in the same change.
4. If a legacy deep-link / route must keep working, add a small alias map and
   list the alias here as `deferred`.
5. Never keep two canonical paths for the same thing (`../lessons-learned-and-pitfalls.md` §4).

## 4. Deferred legacy names

| Name | Kept for | Removal condition |
|---|---|---|
| `<legacy-key>` | backward-compatible deep links | when usage is confirmed zero |

Rules:
- A deferred name is documented here, not silently tolerated.
- A backward-compatible alias lives in one map, not scattered through the code.
- Data-layer identifiers that are risky to rename in a live database may be
  deferred; record the decision and the compatibility note.

## 5. Never

- Rename without updating every reference and index in the same change.
- Leave an undocumented legacy alias behind.
- Mix languages in one identifier namespace.
- Cite a rename as done without a grep gate returning 0 stale matches.
