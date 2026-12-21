# Legacy Migration Playbook — from a 2017 PHP/MySQL dump to a modern baseline

> Derived from AI_CINEHAUS_Cinemasystem_SASS: a 2017 school project (PHP 7 / MySQL
> 5.7 / latin1 / no auth) was rebuilt into PHP 8.5 / MariaDB 11.4 with no framework.
> This playbook captures the assessment, the error → solution mapping and the phase
> order that worked. Use it for any brownfield takeover; pair it with
> `USAGE_GUIDE.md` §6 (incremental adoption, non-destructive).

## 1. Assess the legacy project first (30-minute inventory)

| Aspect | Record what you find |
|---|---|
| Stack | language / DB versions, web server, dump source |
| Structure | file count, front controller present? shared includes? |
| DB access | connection string duplicated per file? |
| Schema | table count, charset, foreign keys, soft-delete flags |
| UI | CDN dependencies, outdated libraries, mixed content |
| Security | injection surfaces, plaintext credentials, XSS, auth, CSRF, rate limiting |

Findings to expect in an old school project (all observed in the source):

1. queries built directly from request parameters (SQL injection surfaces);
2. plaintext credentials in several places, plus one publicly readable test page;
3. all DB output unescaped;
4. no authentication, no roles, no sessions, no CSRF, no rate limiting;
5. UI libraries via HTTP CDN (mixed content, known CVEs);
6. schema typos, no foreign keys, latin1, `double` for money, no soft delete;
7. duplicated connection + HTML head in every file (`die()` leaks on error);
8. no transactions (double bookings), no tests, no documentation.

## 2. Error → solution mapping (15 observed items)

| # | Legacy error | Solution in the rebuild |
|---|---|---|
| 1 | SQL injection via request parameters | prepared statements everywhere; strict error mode |
| 2 | Credentials in code | central config + env vars; delete the publicly readable test page |
| 3 | XSS on all DB output | escape helper on every dynamic output (`ENT_QUOTES`, UTF-8) |
| 4 | No auth | sessions (httponly/SameSite/timeout), argon2id, roles, `requireRole()`, CSRF tokens, rate limiting, audit log |
| 5 | HTTP CDNs | no external CDNs; local design system, local fonts and icons |
| 6/7/8 | Schema errors (column-name typo, varchar id, latin1, double price) | utf8mb4, real FKs + CASCADE, `DECIMAL` prices, `Aktiv` flags, idempotent schema |
| 9 | Guest book junk | moderation page, fixed ID ranges for seeds |
| 10 | No soft delete | `Aktiv` flag (soft delete) + archive-delete flow with reference check |
| 11 | Duplicated head / DB connection per file | front controller + enum routing + `includes/` + `pages/` layers |
| 12 | `die()` leaks | errors only to the server log; generic 500 to visitors |
| 13 | Double bookings | transactions in the booking flow + UNIQUE constraints |
| 14 | No footer / timezone concept | shared header/footer layout; explicit session timezone |
| 15 | No tests / docs | smoke script, API smoke, quality gate, guides, Mermaid docs, Docker stack |

## 3. Phase order that worked

1. **Freeze + inventory** — write the legacy state document (findings list, numbered).
2. **Purge secrets** — rotate every credential; delete publicly readable test pages.
3. **Schema rebuild** — one idempotent file; FKs, utf8mb4, `DECIMAL`, soft-delete
   flags (`blueprints/architecture/database-migrations.md`).
4. **Front controller** — route enum + 404 for unknown values; thin page files.
5. **Auth & RBAC** — sessions, roles, one guard function, page→permission map
   (`blueprints/architecture/rbac-auth.md`, `blueprints/security/session-hardening.md`).
6. **Output escaping + CSRF + audit** (`blueprints/security/audit-trail.md`).
7. **Transactions** on every write path that can race.
8. **Tests** — smoke script + API smoke + one-command quality gate
   (`blueprints/quality/quality-gate-sweep.md`).
9. **Docs** — architecture, data model, guidelines; revision annotations in code.
10. **Docker** — dev + prod stacks with healthchecks; loopback binds only.

## 4. Never during a migration

- No big-bang rewrite without a safety net — use vertical slices
  (`workflows/05-vertical-slice-protocol.md`).
- No rename without a grep gate returning zero stale references.
- No second SQL file — one idempotent schema; seeds are a separate bundle
  (`blueprints/initialization/two-mode-init.md`).
- No plaintext password in any doc, seed or script.
- No "temporary" test page left callable.
- No change of scope inside a bug-fix diff.

## 5. Verification gates

- **Grep gate**: the old path prefix returns zero matches in the functional tree.
- **Syntax sweep**: `php -l`, `bash -n`, `py_compile` on all touched files.
- **Smoke**: run against the live stack after every phase.
- **Core-only gate**: app + DB serve every core route with integration flags OFF.
- **Secret scan**: exits 0 over the whole tree (`scripts/audit/secret_scanner.py`).

## 6. Acceptance

- [ ] Assessment document written (numbered findings list).
- [ ] Every mapping row applied item by item with a test or verification step.
- [ ] Grep gate returns zero stale references.
- [ ] No secret outside env / secret store.
- [ ] Vertical-slice protocol used for every later change.
