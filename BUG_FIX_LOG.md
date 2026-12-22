# BUG_FIX_LOG.md — Micro-planning & bug-fix log (ACT-Mode protocol)

> Every bug, missing dependency or ambiguity encountered during an ACT-Mode run is
> logged here **before** the fix (see `EXECUTION_PLAN.md` §4). The entry format is
> binding for future runs; keep entries short and factual.

## Entry format

```text
YYYY-MM-DD · step (e.g. B5) · SYMPTOM (<= 2 lines) · ROOT CAUSE · FIX · PREVENTION RULE
```

## Run 2026-12-21 — CINEHAUS-derived template update

| Date | Step | Symptom | Root cause | Fix | Prevention rule |
|---|---|---|---|---|---|
| 2026-12-21 | B5 | editor rejected the lessons-learned file: 8,176 characters > 6,000-character limit | one create call carried the whole document | created the file in two parts (create + anchored append) | split every new .md over ~5,500 characters into at most two editor calls |
| 2026-12-21 | repo | shell (`run_commands`) output was not captured reliably in this environment | shell integration did not return command output | verified files directly with the read/edit tools instead of shell commands | in this environment verify with read_files first; use shell only when its output is captured |
| 2026-12-21 | verify | `verify_repo_integrity.py --strict` reported 6 pre-existing broken links under `environments/` | commit `bcd3191 new sort` moved `SYSTEM_INVENTORY.md` into `environments/` without updating any reference (README table, `PROJECT_PROFILE.yaml`, `init_project.py`, the environments links and the file's own links all still assume repo root) | moved the file back to the repo root (`mv environments/SYSTEM_INVENTORY.md SYSTEM_INVENTORY.md`); strict check now exits 0 | a file move is its own slice: run `scripts/audit/verify_repo_integrity.py --strict` in the same change as the move |

## Run 2026-12-22 — Rev. 73 (CINEHAUS time tracking / accounting / collapsible UI)

| Date | Step | Symptom | Root cause | Fix | Prevention rule |
|---|---|---|---|---|---|
| 2026-12-22 | Slice 2 | `editor` rejected `app/includes/time_tracking.php` (10,909 chars > 6,000 limit) | one create call carried the whole helper | created the file in two parts (create + anchored `insert_line` append) | for new files > ~5,500 chars: create header + first functions, then `insert_line` append the rest (same rule as the 2026-12-21 .md split) |
| 2026-12-22 | Slice 3 | `editor` rejected the open-sessions block (6,507 chars > limit) | one insert carried two tables + forms | split into two inserts (open sessions table, then entries table) | split large view blocks into one table/section per edit call |
| 2026-12-22 | Slice 2 | new German helper identifier `zeiterfassung_darf_aktion()` conflicted with the English-identifier mandate (AGENT.md §9 Rule 1) | copied the German function-name style of neighbouring legacy code | renamed to `time_tracking_may_act()` in controller (4 call sites) | new identifiers in Rev. ≥ 73 code are English — table/column/FK names stay German for backward compat |
| 2026-12-22 | verify | `code_audit.py` would fail: 11 lines > 120 chars in the three NEW views (no baseline allowance) plus admin_panel.php at 5 long lines vs baseline 4 (re-indentation pushed `$navKlasse` from 118 → 122) | new files start with 0 baseline; details-nesting added 4 spaces of depth | wrapped long labels/buttons/options onto continuation lines; restored the flat inner indentation in `views/admin_panel.php` (navKlasse back to 20 spaces); split the `admin_panel_shell.php` `<details>` tag | run a `length > 120` sweep over new/modified files and compare modified views against `code_audit_baseline.txt` counts BEFORE declaring the audit gate green |
| 2026-12-22 | verify | `php -l`, `docker exec` and DB smoke unavailable: shell has no `php`/`docker` CLI (`sh: php: Kommando nicht gefunden`); `run_commands` output is only capturable via file redirect | workstation sandbox has no PHP/Docker; terminal integration drops foreground output | wrote all check output to `/tmp/rev73_*.txt` via `{ …; } > file 2>&1` and read the files; ran `python3 dev_and_test/tools_dev/code_audit.py` → `clean – baseline-tolerated`, exit 0 | in this sandbox always redirect check output to a temp file and read it back; PHP lint/DB smoke stay `UNVERIFIED` here (run inside `cinehaus-web` / CI) |


## Run 2026-12-22 — v1.11.0 template delta (PROJECT_KNOWLEDGE · open-topics tracker · identity map)

| Date | Step | Symptom | Root cause | Fix | Prevention rule |
|---|---|---|---|---|---|
| 2026-12-22 | verify | `run_commands` returned no shell output (foreground output not captured; file-redirect workaround also not observable) | workstation terminal integration dropped interactive output | verified all edits directly with `read_files`; recorded the audit scripts as `UNVERIFIED` by shell in this environment | in this environment verify with `read_files` first; treat shell-dependent gates as `UNVERIFIED` and name the owner |
| 2026-12-22 | index | new `workflows/06-open-topics-tracker.md` must be registered to pass the `[index]` audit | the audit requires every `workflows/*.md` to be referenced in `TEMPLATE_INDEX.md` | added explicit rows in `TEMPLATE_INDEX.md` §1 and §4 (the `workflows/` path form also auto-registers) | register every new artifact in `TEMPLATE_INDEX.md` in the same change that adds it |
| 2026-12-22 | link | new files must not add unresolved relative Markdown links | the `[link]` audit resolves every non-code `[text](target)` in all `.md` | referenced existing targets inside inline code (backticked paths) or real existing files only | put paths in inline code unless the target exists; verify with the `[link]` audit |

## Run 2026-12-22 — v1.12.0 template delta (CONTRIBUTING · SECURITY · MAINTAINERS)

| Date | Step | Symptom | Root cause | Fix | Prevention rule |
|---|---|---|---|---|---|
| 2026-12-22 | G1–G3 | the plan listed `blueprints/README.md` and `docs/guidelines/README.md` as missing creates, but both already existed | planning assumed a gap without a file-existence check | skipped both creates; verified the existing files instead (no content change needed) | check `read_files` on a planned create target before proposing it |
| 2026-12-22 | verify | root-level governance docs (`CONTRIBUTING.md`, `SECURITY.md`, `MAINTAINERS.md`) are not covered by the `[index]` audit candidate globs | the audit only scans workflows, skills, blueprints, adr, tiers, scripts/audit, .github/workflows, adapters, examples/*/reference_run | registered all three in `TEMPLATE_INDEX.md` §1 and the `README.md` §3 folder table anyway | register root governance docs in both indexes; do not rely on the audit to catch an unregistered root file |
| 2026-12-22 | verify | audit output not visible in the terminal directly, but file redirect worked | terminal integration drops foreground output; `/tmp` file reads are reliable | ran `verify_repo_integrity.py --strict` and `secret_scanner.py` with `{ ...; echo "EXIT:$?"; } > /tmp/audit_*.txt 2>&1` and read the files: 0 errors / 0 warnings, 0 secret findings, both EXIT:0 | keep the redirect-to-/tmp + read-back pattern for every gate in this environment |

