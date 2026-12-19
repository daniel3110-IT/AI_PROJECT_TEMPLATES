<!-- tier: opt,T2,T3,T4 | deps: - | load-when: ERD / state-machine / edge-case modeling before the first vertical slice | acceptance: every entity keyed with cardinality; legal-transition table per stateful entity; edge-case matrix filled -->

# Blueprint — Data & State Modeling

> **Problem it solves:** a vertical slice built against an assumed data model discovers
> schema, states and edge cases mid-implementation — forcing rewrites and silent
> regressions. **Rule:** model entities, state and edge cases **before** the first slice.
> Output artefacts: ERD, state machines, edge-case matrix.
> Owner: `roles/architecture/discovery-domain-analyst.md`.

## 1. Problem Framing & Out-of-Scope

- **Problem (1 sentence):** <what must become possible, for whom>.
- **Actors:** <user roles / systems> and their jobs-to-be-done.
- **Domain boundary:** entities in play, invariants, single owning module per entity.
- **Out of scope (enforced):** <explicit non-goals — anything not listed is excluded until re-negotiated>.
- **Unknowns / assumptions (risk-marked):** `<assumption>` (high|med|low).
- Load when: greenfield or new bounded context, **before the first vertical slice**; any
  entity with >2 states; a migration/import touching existing data ownership.
- Not for a throwaway spike — a spike has no data contract to protect.

## 2. Mermaid erDiagram Template

```mermaid
erDiagram
    ACCOUNT ||--o{ PROJECT : owns
    PROJECT ||--o{ TASK : contains
    TASK }o--|| TASK_STATE : "current state"
    ACCOUNT {
        uuid id PK
        string email UK "lower-cased, unique"
        string status "active|suspended"
    }
    PROJECT {
        uuid id PK
        uuid account_id FK
        string name
    }
    TASK {
        uuid id PK
        uuid project_id FK
        string title
        string state "draft|submitted|approved|paid"
        int version "optimistic lock"
    }
    TASK_STATE {
        string code PK "draft|submitted|approved|paid"
        bool terminal "true for paid"
    }
```

ERD rules:
- Every entity records: primary key, natural key, invariants, lifecycle, **one owning
  module** (the only writer; everyone else reads through a contract).
- Every relationship states cardinality (1:1, 1:N, N:M) and on-delete behaviour — no
  implied cascades. N:M without a recorded join entity = unfinished model.
- An entity is not done until its ERD row and its migration agree (`database-migrations.md`).

## 3. Mermaid stateDiagram-v2 & Server-Side Validation Rules

```mermaid
stateDiagram-v2
    [*] --> draft
    draft --> submitted : submit / required fields valid
    submitted --> approved : approve / actor has approver role
    submitted --> draft : reject / actor has approver role
    approved --> paid : pay / payment reference present
    paid --> [*]
```

Illegal transitions (MUST be rejected, e.g. `409`/`422` — never silently ignored):
`paid → draft`, `approved → submitted`, `draft → paid` (skip guard states).

Server-side validation rules (binding — `AGENTS.md` §2b):
- The **backend validates every transition** (`from` + `event` + `guard`); the client only
  renders the actions the server allows.
- Guards read **server-recomputed truth** (role, price, state) — never trust client-supplied state.
- Concurrent events: guard with an optimistic `version` check or a row lock; the loser
  receives a conflict error.
- Every non-terminal state has ≥1 exit; every terminal state is named; list the side
  effect (audit row / notify / enqueue) for each transition.
- State change + side effects commit in **one transaction** (outbox pattern for async work).

## 4. Edge-Case & Failure Matrix

| Case | Probe | Expected result | Test |
|---|---|---|---|
| empty set | first render of a fresh account | empty state, no error | unit |
| maximum | max-length fields, max rows per page | truncated/paginated, no 500 | unit + contract |
| duplicate | create twice with the same natural key | 409, single row | integration |
| concurrent | two writers, same entity | one wins, other gets a conflict | integration |
| permission denied | authenticated but unauthorised actor | 403, no data leak | contract |
| offline / dependency down | integration flag OFF | core path still works | integration |
| partial failure | side effect fails after state write | transaction rolled back or outbox retried | integration |
| invalid transition | e.g. `paid → draft` request | 409/422, state unchanged | contract |

The matrix is the **spec for tests**: every filled row becomes at least one test in
`workflows/03-testing-verification.md`.

## 5. Analysis Exit Gate

- [ ] Problem framed; out-of-scope list non-empty; assumptions risk-marked.
- [ ] Every entity has a key, one owning module and stated invariants.
- [ ] ERD covers cardinality + on-delete behaviour for every relationship.
- [ ] State machine exists per stateful entity, incl. explicit illegal transitions.
- [ ] Server-side validation rule recorded per transition (guard + error shape).
- [ ] Edge-case & failure matrix filled; each row maps to a test.
- [ ] Model signed off (`workflows/01-discovery-specification.md`) — **no code before this gate is green**.

Anti-patterns: happy-path-only models · states inferred from booleans · client-authoritative
state · implied cascades · slicing from private notes instead of a recorded ERD.
