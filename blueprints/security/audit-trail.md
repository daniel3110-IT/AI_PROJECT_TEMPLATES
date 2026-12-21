<!-- tier: opt,T2,T3,T4 | deps: architecture/rbac-auth.md | load-when: state-changing actions need traceability | acceptance: every write path calls audit(action, object, detail); append-only log; no secrets logged -->

# Blueprint — Audit Trail

> **Problem it solves:** state changes happen with no trace of who did them, when and
> what changed; incidents cannot be reconstructed. In the source project every
> content- and security-relevant write calls one central `audit()` helper that appends
> to an `AenderungsLog` table.
> **Rule:** one audit helper, called on every state-changing action, append-only,
> never logging secrets.

## 1. What must be audited

| Category | Examples |
|---|---|
| Authentication & access | login failure / lockout, role or permission change |
| Domain writes | reservations, orders, payments, refunds |
| Content moderation | publish, hide, delete, archive |
| Configuration | pricing rules, feature switches, integration flags |
| Data lifecycle | export, GDPR delete, backup restore |

## 2. The audit contract

```
audit(action, object, detail)        # one call, never throws
```

| Field | Meaning |
|---|---|
| who | actor id (or `system` / `anonymous`) |
| action | short verb, e.g. `create`, `update`, `delete`, `login_failed` |
| object | entity type and id, e.g. `reservation:42` |
| detail | before→after diff or short JSON payload — no secrets |
| when | server timestamp (UTC) |
| context | request IP and user agent where legally permitted |

- The call must be safe inside the write transaction: either log within the same
  transaction, or make the logger best-effort and log its failure with `error_log`.

## 3. Table shape (generic)

```sql
CREATE TABLE IF NOT EXISTS audit_log (
  id          BIGINT UNSIGNED AUTO_INCREMENT PRIMARY KEY,
  actor_id    BIGINT UNSIGNED NULL,
  action      VARCHAR(64)  NOT NULL,
  object_type VARCHAR(64)  NOT NULL,
  object_id   VARCHAR(64)  NULL,
  detail      TEXT         NULL,
  ip          VARCHAR(45)  NULL,
  created_at  TIMESTAMP    NOT NULL DEFAULT CURRENT_TIMESTAMP,
  INDEX idx_audit_object (object_type, object_id),
  INDEX idx_audit_created (created_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
```

## 4. Reading the trail

- Admin UI: filter by actor, action, object, date range. Read-only; no edit or delete.
- Incident review: query by object id to get the full history of one entity.
- Retention: define a policy (e.g. 12–24 months) and delete only by age in a CLI job.

## 5. Never log

- passwords or password hashes
- session identifiers or CSRF tokens
- API tokens or secrets
- full payment card data
- PII beyond what the audit purpose needs

## 6. Acceptance

- [ ] One central `audit()` helper exists; every write path calls it.
- [ ] Table is append-only; the UI has no edit/delete path.
- [ ] Secrets, tokens and credentials never appear in audit rows.
- [ ] Object queries reconstruct the full history of an entity.
- [ ] Retention job documented and tested.
