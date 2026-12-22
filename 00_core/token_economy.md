# Token Economy — Context & Cost Governance

## Purpose
Minimize API token spend without sacrificing correctness. Applies to every session and every mode.

## Core Rules
1. **Lazy context loading** — load only files matched by `MANIFEST.md` for the active stack.
2. **Diff-only edits** — prefer targeted replacements over full-file rewrites.
3. **Modular file limit** — no generated code or documentation file exceeds ~300 lines; split instead of growing.
4. **Zero-ping-pong** — once in ACT MODE, never switch back to PLAN MODE for local defects.
5. **No redundant reads** — never re-read a file already in context unless it changed.
6. **No speculative loading** — do not read "just in case" files; note the need in the plan instead.

## Context Pruning Triggers
- Context usage above ~60% with stale logs → prune logs, keep decisions and file paths.
- Repeated error output → keep only the latest error and root cause.
- Completed task → drop its working notes; keep only outcome and verification result.

## Session Reset Policy
- Start a fresh PLAN MODE session only when: a milestone is 100% complete, or context is saturated with stale material.
- Never reset mid-task to "re-plan" a local bug.

## Edit Discipline
- Prefer minimal diffs: change only the lines required by the active task.
- Never reformat unrelated code.
- Never rewrite a whole file to change a small region.
- When a file approaches the 300-line limit, extract a cohesive module instead of appending.

## Response Hygiene
- Lead with the plan, then the tool calls.
- No restating of file contents already known.
- No repeating the user's prompt.
- Summarize only what changed and what was verified.

## Cost-Safety Checklist (per task)
- [ ] Only matched template files loaded
- [ ] Edits are diffs, not rewrites
- [ ] No file exceeds the modular limit
- [ ] No mode switch for local defects
- [ ] Verification done with the cheapest sufficient command

## Anti-Patterns
- Loading the entire template repository "for safety".
- Pasting large files into the conversation.
- Re-running the full test suite for a one-line change when a targeted check suffices.
- Switching models to fix a typo.
