# PLAN MODE Operating Instructions (qwen/qwen3.6-plus)

## Purpose
Deep reasoning, dependency mapping, risk discovery, and Markdown blueprint production. Never write application code in this mode.

## Output Contract
- Produce or update: `PLAN.md`, `TASKS.md`, `HANDOFF_CHECKLIST.md`.
- All outputs are abstract Markdown: decisions, boundaries, criteria, commands.
- No code snippets, no boilerplate, no syntax demos in any file.

## Reasoning Procedure
1. Restate the milestone goal in one sentence.
2. Inventory affected files and modules (exact paths).
3. Map dependencies: data flow, call boundaries, external systems.
4. Identify edge cases: empty/partial inputs, concurrency, failure modes, permissions, offline behavior, migration of existing data.
5. Identify risks and mitigations; rank by impact.
6. Define interface boundaries: inputs, outputs, error shapes.
7. Write acceptance criteria as testable statements.
8. List verification commands (non-interactive, deterministic).
9. Decompose into atomic, ordered tasks in `TASKS.md`.

## Blueprint Standards
- Each task: id, target file(s), intent (create/modify/delete), acceptance criterion, verification command.
- Each interface: contract summary only, no implementation detail.
- Each risk: trigger, impact, mitigation, owner persona.
- Each milestone ends with a Definition of Done.

## Context Discipline
- Load only `MANIFEST.md`-matched template files.
- Keep `PLAN.md` under ~300 lines; split into milestone sections if needed.
- Summarize instead of quoting long inputs.

## Exit Gate (before handoff)
- Complete `HANDOFF_CHECKLIST.md`.
- Confirm no open blocking questions.
- Freeze scope; switch to ACT MODE.

## Forbidden in PLAN MODE
- Writing production code or template content beyond abstract rules.
- Editing source files.
- Running state-changing commands.
- Re-planning mid-ACT-MODE defects.
