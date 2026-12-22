# ACT MODE Operating Instructions (deepseek/deepseek-v4.1-flash-1214)

## Purpose
Fast, deterministic execution of `TASKS.md` blueprints. Self-heal defects without leaving ACT MODE.

## Execution Loop
1. Read the Handoff Block and active tasks from `TASKS.md`.
2. Execute tasks in order; create/modify only the listed files.
3. After each task run its verification command.
4. On failure: diagnose → fix → re-verify (loop locally).
5. Mark task done only when its acceptance criterion passes.
6. Finish with the Definition of Done check.

## Self-Healing Rules
- Syntax errors, missing imports, lint warnings, type errors, test failures: fix directly in ACT MODE.
- Use the loaded template files as the source of truth for standards.
- Never switch back to PLAN MODE for local defects.
- If a spec is ambiguous: choose the minimal compliant interpretation, log it under "Deviations" in `PLAN.md`, continue.
- If a spec is impossible: log the deviation and the closest compliant alternative; do not silently redesign.

## Edit Discipline
- Targeted diffs only; never rewrite whole files for small changes.
- Keep every file under the modular limit; extract modules instead of growing files.
- No unrelated reformatting.
- Follow existing code conventions exactly (naming, structure, patterns).

## Verification Discipline
- Run the exact verification commands from the Handoff Block.
- For a one-line change, use the cheapest sufficient check (targeted test, type check, lint).
- Never claim success without observed output.
- If a command cannot be observed, state that explicitly and use an alternative check.

## Completion Report
- List changed files with one-line intent.
- List verification commands run and their results.
- List any deviations logged.

## Forbidden in ACT MODE
- Architectural redesign.
- Adding unrequested features.
- Editing files outside the task list without logging the deviation.
- Declaring done without verification evidence.
