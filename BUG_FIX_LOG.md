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
