# CLAUDE.md — AI Entry Point (Claude Code / Anthropic CLI)

> Thin wrapper (<35 lines). Copy to the project root (or `~/.claude/CLAUDE.md`).
> The binding contract is `AGENTS.md`; this file only points at it.

1. **Read `AGENTS.md` first** — Plan-before-Act, vertical-slice protocol, context hygiene,
   output contract, Definition of Done.
2. **Route, don't preload:** open `TEMPLATE_INDEX.md` and load only the row for the task.
3. **Human-in-the-Loop Decision Gate (`AGENTS.md` §2c):** never auto-select model tiers,
   local vs. cloud, cost/infra profiles or optional integrations — present
   `Option | Best For | Est. Cost | Recommendation`, recommend one, stop and ask.
4. **Anti-drift (`AGENTS.md` §2d):** keep files under ~350 lines; make diff-only edits;
   after 3 consecutive failures stop, log the root cause
   (`workflows/04-debugging-postmortem.md`) and ask the human.
5. **Language:** English only. **Cost:** 85/12/3 model routing
   (`finops/model-routing-table.md`).
6. **Precedence:** `AGENTS.md` → project `AGENTS.md` → `workflows/` → `blueprints/` → rest.

If `AGENTS.md` is missing here, stop and ask before editing anything.
