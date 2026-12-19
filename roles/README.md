# roles/ — Modular Expert Personas

Each file is a self-contained expert persona with six sections: Mission,
Responsibilities, Mental model, Decision framework, Quality gates, Activation
triggers (see `../EXPERT_ROLES.md` §3 for the contract).

## Layout

| Folder | Personas |
|---|---|
| `architecture/` | 6 (5 principals: software, infrastructure, system, devops, elite-AI + discovery/domain analyst) |
| `engineering/` | 13 (software, infrastructure, system, devops, AI, automation, prompt/eval, SRE/DR, network-edge, local-AI runtime, automation workflow, system scripting, desktop client) |
| `design-ux/` | 2 (senior UI/UX, lead designer) |
| `strategy-management/` | 6 (AI lead, devops strategist, technical strategist, PM, FinOps controller, coordinator) |
| `quality-docs/` | 4 (documentation + knowledge curation, audit, security/hardening, research) |

## How to load a persona (dynamic routing)

1. Open `_routing_matrix.md`.
2. Find the row for your **task type** and your project **tier**.
3. Load **only** the personas listed (normally 1–3; Tier 4 may load more).
4. Adopt the persona's mental model and quality gates for the task, then drop it.

Do **not** preload all 31 personas. That is the single largest avoidable token
cost in AI-assisted work and it reduces answer quality by diluting focus.

## Adding a persona

- Check `../EXPERT_ROLES.md` §5 first — merged aliases extend the owning persona, not a new file.
- Copy an existing file into the matching category folder, keep the six-section structure, keep it ≤ ~90 lines.
- Add it to `_routing_matrix.md` (task table, tier table, and the §5 domain override where relevant).
- Add it to `../EXPERT_ROLES.md` §1.
- If the persona needs deep procedures, put those in a `skills/` file and link it.
