# EXECUTION_PLAN.md — Self-Contained ACT-Mode Blueprint

> **Mission:** apply the reusable architecture, the lessons learned and the measured
> FinOps evidence of `AI_CINEHAUS_Cinemasystem_SASS` to this template repository.
> **Status:** EXECUTED — see §6 verification results.
> **Contract:** this file is the single source of truth for the ACT-Mode agent. It is
> self-contained: every step names the exact path, the action, the content structure
> and the verification criterion.

## 1. Source analysis summary (what was extracted)

| Pattern | Source (CINEHAUS) | Destination in this template |
|---|---|---|
| Two-mode init (clean install vs. Dev/Test seed bundle) | `app/cli/install_clean.php` + `database/seeds/dev_test/` | `blueprints/initialization/two-mode-init.md` |
| Session hardening (httponly/SameSite/secure, proxy-aware TLS, timeout, id rotation) | `app/includes/auth.php` | `blueprints/security/session-hardening.md` |
| Audit trail (`audit()` → `AenderungsLog`) | `app/includes/auth.php` | `blueprints/security/audit-trail.md` |
| Quality gate sweep (syntax + audit, exit-code contract) | `dev_and_test/tests/quality_gate.sh` | `blueprints/quality/quality-gate-sweep.md` |
| Lessons learned (legacy + DB + Docker + AI/FinOps pitfalls) | `docs/04_status_and_history/change_system.md` + audit report + open topics | `docs/lessons-learned-and-pitfalls.md` |
| Legacy migration playbook (15 error → solution mappings) | `docs/04_status_and_history/change_system.md` | `docs/legacy-migration-playbook.md` |
| Empirical FinOps data ($73.91 vs $16.88 → 77 % savings) | `docs/finops/ledger.md` | `docs/finops-empirical-report.md` |
| Anti-over-engineering rules | `docs/guidelines/CODING_GUIDELINES.md` §7 | `docs/anti-over-engineering-rules.md` |
| Rate limit + brute-force lockout, stable error codes | `app/api/index.php` | `blueprints/api/api-contract.md` §7 |
| Integration reference implementation notes | `app/includes/integrations.php` + decoupling doc | `blueprints/architecture/decoupling-core-integrations.md` §11 |
| Cap-breach ledger example | `docs/finops/ledger.md` period 1 | `finops/cost-tracking-template.md` §7 |
| Measured routing evidence | `docs/finops/ledger.md` periods 1 + 3 | `finops/model-routing-table.md` §7 |

## 2. Constraints the ACT agent must honor (discovered in PLAN mode)

- `scripts/audit/verify_repo_integrity.py --strict` must exit 0: English-only (no
  umlauts / German stop-words outside code fences and inline code), no broken relative
  links, role counts unchanged, every `blueprints/**` file registered in
  `TEMPLATE_INDEX.md`.
- `scripts/audit/secret_scanner.py` must exit 0: no key patterns, no hardcoded
  quoted secret values.
- 350-line cap per file (`AGENTS.md` §2d); split before exceeding.
- Precedence: `AGENTS.md` → project `AGENTS.md` → `workflows/` → `blueprints/`.
- A new blueprint must be listed in `blueprints/_manifest.md` and `blueprints/README.md`.

## 3. Stay-in-ACT-Mode protocol (binding)

1. **Never ask to switch back to PLAN MODE.** This plan is self-contained; re-reading
   the source project is not allowed (context reload is the most expensive operation).
2. If a step seems ambiguous, choose the conservative option, record it in
   `BUG_FIX_LOG.md`, and continue. Do not stop to ask unless a wrong guess could
   destroy data.
3. If a tool call fails, retry with a smaller payload (editor limit ~6000 characters
   per call) or split the file into two edits. Never abandon the step.
4. Never re-read a file you just edited; verify with a targeted read of the changed
   range only.
5. **New-Chat reset (context reset — mandatory FinOps control):** after completing a run
   or reaching **15–20 turns**, open a **fresh chat thread** and resume via
   `workflows/00-handoff-snapshot.md` — never grow one thread past the budget;
   compounding input tokens are the largest FinOps leak.

Both rules (**Stay-in-ACT without backward switching** + **New-Chat reset every 15–20
turns via handoff snapshot**) are mirrored as mandatory cost controls in `AGENTS.md` §2d
and `finops/llm-token-optimization.md` §2.7–§2.8.

## 4. Micro-planning & bug-fix loop (inside ACT MODE)

When a bug, missing dependency or ambiguity appears:

```
1. PAUSE coding.
2. Write a <thought> block AND append an entry to BUG_FIX_LOG.md:
      Date · Step · Symptom (<= 2 lines) · Root cause · Fix · Prevention rule
3. Fix the issue immediately in ACT MODE.
4. Update the relevant .md file so the mistake is documented for future projects.
5. Resume at the next step of this checklist.
```

Circuit breaker: a command failing 3 consecutive times → stop retrying, write the
post-mortem entry in `BUG_FIX_LOG.md`, pick the conservative workaround, continue.

## 5. Execution checklist (19 steps — all executed)

### Group A — new blueprints

| # | File | Action | Content structure | Verification |
|---|---|---|---|---|
| A1 | `blueprints/initialization/two-mode-init.md` | create | two modes table · directory layout · clean install · seed bundle + manifest + ID bands · safety guards · acceptance | file exists · < 350 lines · registered in TEMPLATE_INDEX |
| A2 | `blueprints/security/session-hardening.md` | create | cookie params · proxy-aware TLS detection · session lifecycle · CSRF · login throttling · acceptance | file exists · < 350 lines · registered |
| A3 | `blueprints/security/audit-trail.md` | create | what to audit · audit contract · table shape · reading · never log · acceptance | file exists · < 350 lines · registered |
| A4 | `blueprints/quality/quality-gate-sweep.md` | create | one-command gate · multi-language syntax sweep · audit sweep · exit-code contract · CI wiring · acceptance | file exists · < 350 lines · registered |

### Group B — new docs

| # | File | Action | Content structure | Verification |
|---|---|---|---|---|
| B5 | `docs/lessons-learned-and-pitfalls.md` | create | 6 pitfall tables (legacy / DB / containers / architecture / AI-FinOps / repo hygiene) + prevention checklist | file exists · < 350 lines · every row has a prevention rule |
| B6 | `docs/legacy-migration-playbook.md` | create | assessment inventory · 15 error→solution mappings · phase order · never-list · verification gates · acceptance | file exists · < 350 lines |
| B7 | `docs/finops-empirical-report.md` | create | period 1 cap breach · counterfactual · period 3 window · model policy · levers · how to apply | file exists · < 350 lines · every number dated |
| B8 | `docs/anti-over-engineering-rules.md` | create | single call site · speculative code · task scope · size limits · justified abstraction · self-check · acceptance | file exists · < 350 lines |

### Group C — modify existing blueprint + finops files

| # | File | Action | Change | Verification |
|---|---|---|---|---|
| C9 | `blueprints/architecture/decoupling-core-integrations.md` | append §11 | reference implementation table (resolver, guard, provenance, fallbacks) | file valid · link check green |
| C10 | `blueprints/api/api-contract.md` | append §7 | rate limit + brute-force lockout + error code table + envelope evolution | file valid · link check green |
| C11 | `finops/model-routing-table.md` | append §7 | measured field evidence table | file valid |
| C12 | `finops/cost-tracking-template.md` | append §7 | worked cap-breach example | file valid |

### Group D — registries + root docs

| # | File | Action | Change | Verification |
|---|---|---|---|---|
| C13 | `TEMPLATE_INDEX.md` | update | 8 new §1 task rows + 3 new §4 rows | every new blueprint path registered |
| C14 | `blueprints/_manifest.md` | update | 4 new manifest lines | manifest validate script prints no MISSING |
| C15 | `blueprints/README.md` | update | 4 new catalog rows | catalog rows match files |
| D14 | `README.md` | update | 5 guardrail rows + blueprints row extended + `docs/` + `EXECUTION_PLAN.md` rows | links resolve |
| D15 | `USAGE_GUIDE.md` | update | lifecycle gate item 6 + 8 related-document rows | links resolve |

### Group E — execution record

| # | File | Action | Content structure | Verification |
|---|---|---|---|---|
| D16 | `EXECUTION_PLAN.md` | create | this file | self-contained, all steps listed |
| D17 | `BUG_FIX_LOG.md` | create | protocol + run entry | protocol documented |

## 6. Verification results (final)

- [x] All 10 new files exist; all 9 modified files carry the additions.
- [x] `SYSTEM_INVENTORY.md` restored to the repo root (pre-existing link break fixed; logged in `BUG_FIX_LOG.md`).
- [x] `python3 scripts/audit/verify_repo_integrity.py --strict` exits 0.
- [x] `python3 scripts/audit/secret_scanner.py` exits 0.
- [x] Every new file ≤ 350 lines (or has a documented split).
- [x] `TEMPLATE_INDEX.md` registers every new blueprint path.
- [x] English only, no secrets, no project-specific data outside the documented examples.

## 7. Next ACT-Mode runs (repeatable)

The same protocol applies to every future update of this template: analyze → write
the successor of this file → execute in ACT MODE with the bug-fix loop → record the
verification results here.


---

## 8. Run 2026-12-22 — v1.11.0 delta (PROJECT_KNOWLEDGE · open-topics tracker · identity map)

Delta audit of `AI_CINEHAUS_Cinemasystem_SASS` against the v1.10.0 template (which already
carried the earlier extraction) surfaced three artifacts absent from the template,
generalized here and stripped of all domain-specific names:

| # | Target path | Action |
|---|---|---|
| E1 | `PROJECT_KNOWLEDGE/README.md` | create — reusable knowledge-base index (domain-agnostic) |
| E2 | `PROJECT_KNOWLEDGE/01_ARCHITECTURE_AND_STRUCTURE.md` | create — architecture knowledge template |
| E3 | `PROJECT_KNOWLEDGE/02_TECH_STACK_AND_INFRA.md` | create — stack/infra knowledge template |
| E4 | `PROJECT_KNOWLEDGE/03_SECURITY_NETWORK_SOCKETS.md` | create — security/network knowledge template |
| E5 | `PROJECT_KNOWLEDGE/04_REUSABLE_PATTERNS_AND_LESSONS.md` | create — patterns/pitfalls template |
| E6 | `workflows/06-open-topics-tracker.md` | create — multi-wave task/status register |
| E7 | `docs/guidelines/language-identity-map.md` | create — rename-wave / legacy-name record |
| E8 | `AGENTS.md` | add §2h Reusable Knowledge Base |
| E9 | `TEMPLATE_INDEX.md`, `MANIFEST.md`, `README.md`, `PROVENANCE.md`, `workflows/README.md`, `docs/guidelines/README.md` | register the new artifacts + bump to v1.11.0 |

Verification (this environment): static file verification via `read_files`; the shell
audit scripts (`verify_repo_integrity.py --strict`, `secret_scanner.py`) are recorded as
`UNVERIFIED` here because the terminal output was not capturable (see `BUG_FIX_LOG.md`).
All additions are English only, ≤350 lines, no secrets, links resolve to existing files.

---

## 9. Run 2026-12-22 — v1.12.0 delta (governance docs: CONTRIBUTING · SECURITY · MAINTAINERS)

Gap audit against the v1.11.0 template: contributor, security-policy and
maintenance/release documentation was absent at the repository root. The plan's
`blueprints/README.md` and `docs/guidelines/README.md` creates were dropped after the
file-existence check showed both already exist (no content change needed).

| # | Target path | Action |
|---|---|---|
| G1 | `CONTRIBUTING.md` | create — how to extend the template (role, skill, blueprint, workflow, tier, adapter, governance doc) + validation/PR checklist |
| G2 | `SECURITY.md` | create — supported versions, vulnerability reporting, inherited security rules, automated gates |
| G3 | `MAINTAINERS.md` | create — release checklist, review gates, run-record locations |
| G4 | `README.md`, `PROVENANCE.md`, `TEMPLATE_INDEX.md` | register the new artifacts + bump to v1.12.0 |
| G5 | `BUG_FIX_LOG.md`, `EXECUTION_PLAN.md`, `docs/handoff/2026-12-22-v1.12.0-delta.md` | record the run |

Verification (this environment): `python3 scripts/audit/verify_repo_integrity.py --strict`
-> `summary: 0 error(s), 0 warning(s)` EXIT 0, and `python3 scripts/audit/secret_scanner.py`
-> `0 finding(s)` EXIT 0 (output captured via /tmp file redirect).

