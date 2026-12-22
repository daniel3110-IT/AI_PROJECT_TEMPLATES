# 06 — Open-Topics Tracker (Multi-Wave Task & Status Register)

> One living register for all open topics of a project or a revision wave. Each topic
> is one row in the task register plus one detail section (goal, actors, scope,
> acceptance criteria, verification log). Use when coordinating several tasks across
> waves or threads; pair with `05-vertical-slice-protocol.md` (gates) and
> `00-handoff-snapshot.md` (fresh-thread resume). Binding: `AGENTS.md` §2, §2d.

## 1. When to use it

- Multiple independent tasks/open topics run under one wave.
- Several agents/threads contribute; one authoritative status is needed.
- A slice is closed and its evidence must be recorded (green gate + command).

## 2. Register format

Keep a single status file (for example `docs/01_project_topics/OPEN_TOPICS_STATUS.md`
in a project). Status legend: `TODO` open · `IN_PROGRESS` being worked ·
`DONE` slice fully green (code + verification log).

| Task ID | Title | Assigned expert role(s) | Status |
|---|---|---|---|
| OT-001 | <one-line task> | <role(s) via `roles/_routing_matrix.md`> | `TODO` |

Rules:
- One task = one intent; route it via `roles/_routing_matrix.md` before acting.
- Update the status and the detail section immediately after every slice.
- A task may only move to `DONE` when every acceptance criterion is checked AND the
  verification log records a passing command.

## 3. Detail section per topic

Copy this block per topic (keep it short and factual):

```
### OT-NNN — <title>

**Goal (one sentence):** <...>
**Actors:** <who triggers it / who consumes it>
**Scope / root cause (investigated):** <files, functions, blast radius>
**Strict constraints:** <invariants that must not break>

**Acceptance criteria (verifiable):**
- [ ] AC1: <observable statement>
- [ ] AC2: <observable statement>

**Verification log:**
- AC1 pass — <command + result>
- AC2 pass — <command + result>
- UNVERIFIED: <what could not be proven here, and who runs it>
```

## 4. Session verification evidence

After a work session, record the gate evidence in one table so the wave status is
auditable without re-running everything:

| Gate | Command | Result |
|---|---|---|
| Syntax sweep | `...` | pass — N files, 0 findings |
| Audit | `...` | pass — 0 new findings |
| Unit discovery | `...` | pass — N tests |
| Secret scan | `...` | pass — 0 findings |

Any red or `UNVERIFIED` gate stays open as a blocker — never close it silently.

## 5. Closing a wave

1. Every register row is `DONE` (or explicitly deferred with a reason).
2. Every detail section has all acceptance criteria checked with a verification log.
3. The session evidence table shows all gates green (or lists the UNVERIFIED item
   and its owner).
4. Write the compact resume state in `00-handoff-snapshot.md` and start a fresh
   thread (`AGENTS.md` §2d, new-chat reset at 15–20 turns).

## 6. Rules

- One authoritative register per project or per wave; no scattered status notes.
- The register is English only; record facts and commands, not narrative.
- Update on every slice boundary: status + detail + evidence move together.
- A red gate is a blocker, never "done".
