<!-- tier: opt | deps: blueprints/frontend/frontend-architecture.md | load-when: UI/design-system work (Design/Media + frontend only) | acceptance: activated for UI/design-system tasks only; DESIGN.md tokens reused before generation; escalations approved; MCP install recorded -->

# Blueprint — OpenDesign Integration (Design Tokens + MCP)

> **Problem it solves:** ad-hoc UI generation that ignores the design system, duplicates
> tokens and spends frontier-tier effort on work a token file already answers. **Rule:**
> OpenDesign (`DESIGN.md` + the `od mcp` server) is a **design-layer tool**, activated
> strictly for frontend UI / design-system tasks. It never overrides `AGENTS.md`.

## 1. Activation guardrail

| Task | OpenDesign |
|---|---|
| Frontend UI: screens, components, layouts, themes | **activate** |
| Design system: tokens, typography, spacing, component specs | **activate** |
| Pure backend: APIs, domain rules, persistence, auth | **do NOT activate** |
| Infrastructure: hosts, containers, pipelines, networks | **do NOT activate** |
| Mixed full-stack slice | UI step only; the FE↔BE boundary (`AGENTS.md` §2b) stays binding |

- Domain check first: `roles/_routing_matrix.md` §5 — Design & Media (`02_design_and_media`)
  and frontend surfaces of software projects; **never** `03_infrastructure_and_sysadmin`.
- The MCP server is an optional integration: present
  `Option | Best For | Est. Cost | Recommendation` and wait for the human (`AGENTS.md` §2c)
  before `od mcp install <ide>`.
- Generated UI still obeys `AGENTS.md` §2b: no business logic, no direct database access,
  versioned API contract only (`blueprints/api/api-contract.md`).

## 2. Contract separation (three sources, three jobs)

| Artefact | Owns | Must NOT |
|---|---|---|
| `AGENTS.md` | behaviour contract, architecture, FE↔BE boundary (§2b), decision gate (§2c) | hold visual values or tool commands |
| `DESIGN.md` | design tokens (color, spacing, radius, type scale), typography, component specs, light/dark | define domain rules, API shape or persistence |
| OpenDesign MCP (`od mcp`) | design generation and token lookup inside the IDE | become a source of truth; override `AGENTS.md`; emit backend logic |

Precedence on conflict (highest first): `AGENTS.md` → project `AGENTS.md` → `DESIGN.md` →
OpenDesign MCP output → other docs. `DESIGN.md` sits at the project root and is the single
visual source of truth: the MCP server reads it and proposes additions, it does not own it.

## 3. Setup (project side)

1. Confirm the project domain and task type against §1.
2. Create or update `DESIGN.md` in the project root (tokens, typography, component specs).
3. Install the MCP server into the IDE once, with approval: `od mcp install <ide>`.
4. Start every design task by reading `DESIGN.md` — not by prompting for a new look.
5. Record the setup (chosen IDE, approval) in the project `AGENTS.md` or an ADR
   (`adr/000-template.md`).

## 4. FinOps rule (tokens first, generation second)

1. **Existing tokens win.** If `DESIGN.md` already defines the color, spacing, typography
   or component, use it — no model call and no frontier-tier design generation.
2. **Smallest tier that answers the need** — follow the 85 / 12 / 3 split
   (`finops/model-routing-table.md`). Frontier-tier design generation is an exception that
   needs a written Yes/No justification and the §2c human approval.
3. **A missing token is added to `DESIGN.md`**, not replaced by a generated look-alike;
   one-off duplicated styles are a defect (see `blueprints/frontend/frontend-architecture.md` §5).
4. **No speculative redesigns.** A visual refresh is a specified task with acceptance
   criteria (`skills/spec-writing/SKILL.md`), never a side effect of another slice.
5. **Log the spend class** in the ledger when generation was used
   (`finops/cost-tracking-template.md`).

## 5. Workflow per UI task

1. Read `AGENTS.md` §2b and `DESIGN.md`; list the tokens/components that already cover the task.
2. Only if something is genuinely missing: generate it through OpenDesign MCP, then **write
   the result into `DESIGN.md`** as a token or component spec.
3. Implement the UI from tokens only (no hardcoded hex, no inline styles).
4. Verify layout and accessibility (`blueprints/testing/layout-regression.md`,
   `frontend-architecture.md` §4); keep the API mocked.
5. Report: files changed, token additions, tools used, verification result (≤3 lines).

## 6. Never

- Activate OpenDesign for backend, database, infrastructure or CI tasks.
- Let OpenDesign output override `AGENTS.md` §2b (business logic, DB access, secrets in UI).
- Keep design values only in generated output instead of `DESIGN.md`.
- Escalate to frontier-tier design generation while `DESIGN.md` tokens suffice.
- Install the MCP server (`od mcp install <ide>`) without the §2c decision record.

## 7. Acceptance

- [ ] Activation justified (UI / design-system task, correct domain).
- [ ] Every visual value comes from a `DESIGN.md` token; no hardcoded hex or inline style.
- [ ] Tokens reused before any generation; escalations recorded (justification + approval).
- [ ] MCP install recorded in the project `AGENTS.md` / ADR when used.
- [ ] FE↔BE boundary intact: versioned API only, no business logic or DB in the frontend.
- [ ] Layout and accessibility verified; report filed.
