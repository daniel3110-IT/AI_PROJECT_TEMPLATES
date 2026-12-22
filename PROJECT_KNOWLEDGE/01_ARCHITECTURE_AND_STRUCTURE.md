# 01 — Architecture & Structure (Project-Knowledge Template)

> Template module. Replace the guidance lines with the project's verified facts.
> Keep the section structure; drop the brand and any product-specific names.
> Covers: repository layout · routing/MVC model · FE-BE boundary ·
> core-vs-optional decoupling · vertical-slice protocol · schema/migration rules.

## 1. Repository layout (top level)

Document the top-level folders and each folder's single responsibility:

| Path | Responsibility |
|---|---|
| `<app-dir>/` | ... |
| `<dev-and-test-dir>/` | ... |
| `<docs-dir>/` | ... |

Rule of separation: anything not needed to run the product in production lives
outside the app directory, in one designated home. "No new top-level folder" is
the default; adding one is a recorded decision.

## 2. Routing & MVC model

- Front controller: ... (how a request maps to a handler).
- Thin entries: entry files delegate -> controller (logic) -> view (output).
  Controllers never echo; views never query.
- Shared logic lives in a cross-cutting module directory.
- API: a separate router with its own auth, and a spec kept in sync with routes.
- Output escaping on every dynamic value; identifiers/comments/commits in English.

## 3. Frontend <-> Backend boundary (binding)

| Layer | Owns | Must NOT |
|---|---|---|
| Frontend | views/components, client state, versioned API calls, accessibility | business logic, DB access, secrets, un-recomputed server values |
| Backend | domain rules, permissions/state, persistence, the contract | presentation/HTML, trusting client-supplied truth |

Rules: versioned contract only; no FE business logic or DB access; server-side truth;
independently testable (FE against a mocked API, BE without the UI).

## 4. Core-vs-optional: integration decoupling

- Core (app + DB) always runs alone; every integration is optional and OFF by default.
- Resolution chain: config -> env -> OFF.
- Every optional call is wrapped by a guard.
- External clients return a structured result and never throw.
- A core-only test proves the core works with all integrations OFF.

## 5. Vertical-slice protocol

Every feature completes the whole slice before the next task starts:
ANALYZE -> SPECIFY -> PLAN -> IMPLEMENT -> UNIT-TEST -> INTEGRATION-TEST -> UI-VERIFY -> REGRESSION-CHECK.
No new slice while any gate is red. Full SOP: `../workflows/05-vertical-slice-protocol.md`.

## 6. Schema & migration rules

- One consolidated, idempotent schema file (or a single authoritative migration chain).
- DDL blocks are guarded/idempotent; additive first (expand -> migrate -> contract).
- Runtime DB identity is DML-only; schema import is a privileged action.
- Revision markers in code/SQL match the docs numbering.

## 7. Data & state machines

- Note the domain state machines and where they are enforced (server-side).
- Note any time-boxed holds/locks and how they expire without a daemon.

## 8. Two-mode initialization

| Mode | What it does | Command |
|---|---|---|
| A — clean install | structure + initial admin only | `...` |
| B — dev/test seeds | demo dataset, never production | `...` |

See `../blueprints/initialization/two-mode-init.md`.
