# HANDOFF CHECKLIST — PLAN MODE → ACT MODE Transition Contract

## Purpose
Guarantees that PLAN MODE delivers a complete, self-sufficient blueprint so ACT MODE can execute without switching back.

## Preconditions (PLAN MODE exit gate)
- [ ] Scope of the milestone is frozen and written in `PLAN.md`.
- [ ] All affected file paths are enumerated (absolute or repo-relative).
- [ ] Every interface boundary is defined: inputs, outputs, error contracts, data shapes.
- [ ] Acceptance criteria are written as testable statements (Given/When/Then or equivalent).
- [ ] Verification commands are listed exactly as they must be run.
- [ ] Risks and edge cases are documented with mitigation notes.
- [ ] Template files required by `MANIFEST.md` are listed (not pasted).
- [ ] Task list in `TASKS.md` is ordered, atomic, and each task names its target file(s).

## Required Handoff Artifacts
1. `PLAN.md` — milestone scope, architecture decisions, boundaries, risks.
2. `TASKS.md` — ordered atomic tasks with per-task acceptance criteria and verification.
3. `HANDOFF_CHECKLIST.md` (this file) — completed exit gate.

## Handoff Block Format (must appear at top of `TASKS.md`)
- Milestone name and date.
- Active stack dimensions (Language, Framework, App Type, Architecture, Infra/OS).
- Files to load per `MANIFEST.md` (exact list).
- Files to create/modify (exact list with intent: create | modify | delete).
- Verification commands (copy-paste ready, non-interactive).
- Definition of Done (DoD) summary.

## ACT MODE Entry Rules
- Execute `TASKS.md` top-to-bottom; do not re-plan architecture.
- All self-correction (syntax, imports, linters, runtime bugs) happens inside ACT MODE.
- Only permitted return to PLAN MODE: milestone is 100% complete, or context is stale beyond ~60% usage.
- If a task is impossible as specified, log the deviation in `PLAN.md` under "Deviations" and apply the minimal compliant fix; never silently redesign.

## Acceptance Criteria Standard
- Each criterion must be observable (command output, test result, measurable behavior).
- No subjective criteria ("clean code", "nice UI") without a measurable proxy.
- Each criterion maps to at least one verification command or test.

## Verification Commands Standard
- Non-interactive only; no pagers or prompts.
- Deterministic and repeatable.
- Listed in execution order with expected exit status.

## Sign-off (complete before switching to ACT MODE)
- [ ] `PLAN.md` frozen
- [ ] `TASKS.md` complete and ordered
- [ ] All file paths verified to exist or marked "create"
- [ ] Verification commands syntax-checked
- [ ] Risks and edge cases documented
- [ ] No open questions remain that block execution
