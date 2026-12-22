# 04 — Reusable Patterns & Lessons (Project-Knowledge Template)

> Template module. Replace guidance with verified project facts; keep the structure.
> Covers: proven patterns · pitfall -> prevention catalog · reusable references ·
> copy checklist.

## 1. Proven patterns (copy these first)

| # | Pattern | One-line rule |
|---|---|---|
| P-1 | Thin entries, fat controllers | entry delegates; controller holds logic; view renders only |
| P-2 | Single idempotent schema | one authoritative schema; guarded DDL |
| P-3 | DML-only runtime DB identity | runtime cannot run DDL; schema import is privileged |
| P-4 | Core-first, integrations optional | flag -> config -> env -> OFF; guard around every call |
| P-5 | No-throw client contract | external clients return a structured result, never throw |
| P-6 | Server-side truth | prices/permissions/state recomputed on the backend |
| P-7 | Escape + CSRF everywhere | escape output; verify CSRF on every state change |
| P-8 | Audit on writes | every state change writes an audit row |
| P-9 | Versioned contract boundary | FE <-> BE only via a versioned API |
| P-10 | Vertical-slice gate | all gates green per feature; no next slice while red |
| P-11 | Two-mode init | clean install != demo seeds; same structure, different data |
| P-12 | Revision markers | `// Rev. N: <why>` in code/SQL, matching the docs |

Add project-specific rows below; delete the ones that do not apply.

## 2. Pitfall -> prevention catalog

| Pitfall (observed) | Prevention (now standard) |
|---|---|
| ... | ... |

Cross-reference the full catalog in `../docs/lessons-learned-and-pitfalls.md`.

## 3. Reusable boilerplate & config references

| Artefact | Path | Reuse for |
|---|---|---|
| ... | `...` | ... |

## 4. Copy checklist for a new project

1. Copy `../AGENTS.md` and `../workflows/05-vertical-slice-protocol.md`.
2. Copy this folder and rename product-specific terms.
3. Copy container/schema/env patterns; re-check every path and port.
4. Copy the gate scripts and wire them into CI.
5. Keep the two-mode init separation.
6. Keep the docs hub pattern (English only, dated metrics).

## 5. Governance cross-references

- Agent contract: `../AGENTS.md` (FE/BE boundary, anti-drift, Dev/Test-only, capability binding, DoD).
- Lessons: `../docs/lessons-learned-and-pitfalls.md`.
- Migration: `../docs/legacy-migration-playbook.md`.
