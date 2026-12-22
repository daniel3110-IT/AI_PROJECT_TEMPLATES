# PROJECT_KNOWLEDGE — Reusable Engineering Knowledge Base

> A copy-carry module structure that packages the transferable engineering knowledge of
> one project so the next project does not relearn it. Domain-agnostic, English only,
> no credentials, every file under ~350 lines. Populate it as the project matures, then
> copy the folder into the successor repository (`AGENTS.md` §2h).

## 1. Purpose

`PROJECT_KNOWLEDGE/` holds **verified, transferable** knowledge distilled from a real
project: architecture, stack choices, security/network patterns and a pitfall catalog.
Each module is self-contained: read only the module the current task needs
(`TEMPLATE_INDEX.md` §2 budgets). The folder carries no product secrets and no customer
data — only patterns and decisions that generalize.

## 2. Module index

| # | File | Read this when you need ... |
|---|---|---|
| 01 | `01_ARCHITECTURE_AND_STRUCTURE.md` | repo layout, routing/MVC model, FE-BE boundary, core-vs-optional decoupling, slice protocol, schema rules |
| 02 | `02_TECH_STACK_AND_INFRA.md` | stack choices, container/compose topology, resource & log policy, two-mode init, Dev/Test vs Production handover, CI gates |
| 03 | `03_SECURITY_NETWORK_SOCKETS.md` | auth/RBAC, sessions & CSRF, API token & webhook signing, secret handling, port/network map, TLS hardening, local endpoints |
| 04 | `04_REUSABLE_PATTERNS_AND_LESSONS.md` | proven patterns, pitfall -> prevention catalog, reusable boilerplate references, copy checklist |

## 3. How to populate it (per project)

1. Start each module from the section headings already present (they are a checklist).
2. Add only **verified** facts: a path, a command, a measured result — not aspirations.
3. Replace every `...` placeholder with the project's real value; delete unused rows.
4. Strip product-specific names before copying forward (keep the pattern, drop the brand).
5. Keep credentials as variable **names only** — never values.

## 4. How to reuse it in a new project

1. Copy the folder: `cp -r PROJECT_KNOWLEDGE <new-project>/`.
2. Read this `README.md` first, then load only the module the task needs.
3. Rename project-specific references to the new product's terms.
4. Re-validate every version pin and path against the new target environment.
5. Never copy a real `.env`, key or dataset — names and patterns only.

## 5. Boundaries (what is NOT here)

- No credentials, tokens or passwords — variable names only.
- No environment-specific values (host names, real IPs, `.env` contents).
- No customer data or demo rows; those belong to the Mode B seed bundle
  (`blueprints/initialization/two-mode-init.md`).

## 6. Related governance documents

| Document | Role |
|---|---|
| `../AGENTS.md` | universal AI-agent execution contract (invariant layer) |
| `../workflows/05-vertical-slice-protocol.md` | the anti-regression loop every slice obeys |
| `../workflows/06-open-topics-tracker.md` | multi-wave task / open-topics status register |
| `../docs/lessons-learned-and-pitfalls.md` | symptom -> root cause -> prevention catalog |
| `../docs/guidelines/` | binding project-level engineering guidelines |
