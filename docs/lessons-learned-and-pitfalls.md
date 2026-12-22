# Lessons Learned & Pitfalls — carried over from AI_CINEHAUS_Cinemasystem_SASS

> Hard-won failure patterns from a real T3 project (PHP 8.5 / MariaDB 11.4, ~70
> revision waves, rebuilt from a 2017 school project). Each row: what you will see →
> why it happened → the rule that prevents it. Load this before any legacy takeover
> or greenfield slice — it is the memory the template carries so no project relearns it.

## 1. Legacy inheritance (what an old project leaves behind)

| Pitfall | Symptom you will see | Root cause | Prevention rule |
|---|---|---|---|
| Unvalidated request data in SQL | anything can be read or dropped | queries built from raw request parameters | prepared statements only (`?` placeholders) |
| Credentials in source files | DB password readable by anyone | connection call copied into every file | env only (`APP_DB_PASS`), `.env` gitignored |
| Unescaped output | script tags execute from DB rows | raw `echo` of every value | escape every dynamic value — text, attributes, JS strings |
| No auth / no roles | anyone can call admin pages | never implemented | sessions + roles + one permission guard, server-side |
| HTTP CDNs | mixed content + known CVEs | old UI libraries loaded from `http://` | local assets; no external CDNs |
| Raw database errors shown | stack and path details leaked | `die("MySQL error ...")` pattern | generic user message; details to `error_log()` only |
| No transactions | double bookings | read-then-write without a transaction | transaction + UNIQUE constraint as the last line of defense |
| latin1 charset / `double` prices | broken umlauts, cent rounding | charset and type defaults | utf8mb4 + `DECIMAL(10,2)` from day one |
| No soft delete | rows cannot be deactivated | hard `DELETE` only | an `Aktiv` flag + archive-delete flow with reference check |
| Duplicated head / connection per file | nested HTML, drift between pages | no shared include | front controller + shared layout includes |

## 2. Database & schema pitfalls

| Pitfall | Symptom you will see | Root cause | Prevention rule |
|---|---|---|---|
| Unapplied schema block | `PDOException: Unknown column 'X'` on a dev DB | DB provisioned before the block existed; ensure-schema only re-imports when a table is missing | guarded `information_schema` ALTERs + explicit migration version check; queries degrade gracefully when optional tables are absent |
| Engine-specific guarded ALTER | `ADD COLUMN IF NOT EXISTS` fails on another engine | MariaDB-only syntax | portable `information_schema` + `PREPARE` pattern for every guarded ALTER |
| Demo rows inside the schema file | test accounts and fixtures reach production | one file mixed structure with seed rows | two-mode init — see `blueprints/initialization/two-mode-init.md` |
| Column-name typo in a foreign key | relationship silently broken | no FK constraint to catch it | real foreign keys + schema lint |
| Missing index on filter columns | slow lists as data grows | index added only after the incident | add the index with the feature; name it `IDX_<Table>_<Cols>` |
| Query selects an unused column | breakage when the column is absent | `SELECT` copied from an older feature | select explicit columns, only what the code consumes |
| `SET time_zone` omitted | dates drift between host and DB | no explicit session timezone | `SET time_zone = "+00:00"` in the schema/connection bootstrap |

## 3. Containers & infrastructure pitfalls

| Pitfall | Symptom you will see | Root cause | Prevention rule |
|---|---|---|---|
| Wrong init-mount filename | first DB start imports NOTHING; empty directory mounted | the mount source file did not exist — Docker created an empty directory | preflight check that the mount source file exists; pin the real filename |
| Missing PHP extensions | "could not find driver" on every request | the official PHP image ships neither `pdo_mysql` nor `mysqli` | install extensions explicitly in the Dockerfile (`docker-php-ext-install`) |
| Wrong persistence path | all mail/server data lost on container recreate | image documented a different data path | verify the image docs; named volumes; dev/prod parity |
| Host port collision | compose up fails or hits the wrong service | 8080 already taken by another stack on the same host | explicit loopback binds, documented port map (`127.0.0.1:<port>:<port>`) |
| Optional env with a default | silently runs with a weak value | `${VAR:-default}` fallback | required vars via `${VAR:?}` — fail fast |
| Mutable image tags | an update arrives unannounced | `:latest` tag | pin explicit image tags |
| No log rotation | host disk fills up | default json-file logging | set `max-size` / `max-file` per service |
| Slow / throttled Docker dev environment | builds, PHP requests and DB seeds crawl; containers capped like prod | prod-style `deploy.resources.limits` copied into the dev compose, optional tools always running | dev compose without limits — core services only, optional tools behind Docker `profiles` — split `blueprints/infrastructure/docker-compose.dev.yml` (unthrottled) from `blueprints/infrastructure/docker-compose-hardened.yml` (Prod limits) |
| Sluggish page loads (PHP file parsing / blocking external services) | every request re-parses each PHP include; pages stall when mail/AI/LDAP is down | OPcache disabled in dev; optional calls block with long or default timeouts | enable PHP Dev OPcache (`opcache.enable=1`, `revalidate_freq=2`), isolate optional services via Docker profiles, enforce short timeouts (< 2–3 s) — `blueprints/language-stacks/php-reference.md` |
| Infinite redirect loops (`ERR_TOO_MANY_REDIRECTS`) in Docker or local LAMP VMs | browser bounces login ↔ start forever on an HTTP-only dev host | DocumentRoot = repo root instead of `app/`/`public/`; HTTPS forced on an HTTP host; `www-data` cannot write session/cache dirs | point DocumentRoot at `app/` or `public/`, set `FORCE_HTTPS=false` in Dev, grant `www-data` write access to session/cache dirs, clear browser HSTS cache — `blueprints/infrastructure/server-baseline-hardening.md` |

## 4. Integration & architecture pitfalls

| Pitfall | Symptom you will see | Root cause | Prevention rule |
|---|---|---|---|
| Integration decoupling retrofitted late | a down LDAP/mail service breaks core pages | direct calls everywhere | core-first, flags default OFF — see `blueprints/architecture/decoupling-core-integrations.md` |
| Inline styles/handlers from day one | strict CSP impossible later (no nonces) | `style=` / `onclick=` / inline `<script>` in templates | no inline style, handler or script from the first template — see `blueprints/security/security-headers.md` |
| Multi-tenant scope creep | a whole tenant layer built, then deleted | building for demand that never came | do not build multi-tenancy, analytics or forecasting ahead of a real requirement |
| Path/rename drift | stale references after a rename | 399 files touched by `kino/` → `app/` | a rename is its own slice; grep gate must return 0 matches before the slice closes |
| Compatibility symlink legacy | two "canonical" paths for the same thing | old root paths kept as symlinks | one canonical path, no aliases |

## 5. AI workflow & FinOps pitfalls

| Pitfall | Symptom you will see | Root cause | Prevention rule |
|---|---|---|---|
| Escalation sprawl | 3.7× over cap: $73.91 actual vs $20 cap | 78.7 % of spend on escalation/frontier models | strict 85/12/3 routing, no auto-escalation — see `docs/finops-empirical-report.md` |
| Slices "finished" without a full re-run | seed-generator syntax errors, LDAP attribute drift, routing drift, panel TypeErrors | gates 5–8 skipped | the 8-gate vertical slice (`workflows/05-vertical-slice-protocol.md`); no new slice while a gate is red |
| "Fictional only" credentials file committed | credentials file later receives real generated values and stays in git history | the file existed in git at all | never commit any credentials file — gitignored from day one |
| Escalating AI costs from PLAN ↔ ACT mode-hopping & bloated threads | every small fix re-enters the expensive PLAN model; 15–20-turn threads re-send a huge history per call | switching back to PLAN for each bug and never resetting the chat | **Stay-in-ACT** (fix bugs directly in the cheap ACT model without switching back to PLAN) + **New-Chat reset** after 15–20 turns via `workflows/00-handoff-snapshot.md` (`AGENTS.md` §2d, `finops/llm-token-optimization.md`) |

## 6. Repository hygiene pitfalls

| Pitfall | Symptom you will see | Root cause | Prevention rule |
|---|---|---|---|
| Dead files accumulated | superseded plans, duplicate GUI, stray nested dir, `.env.bak`, backup LDIF, logs, runtime PDFs | no cleanup manifest per wave | delete instead of commenting out; a cleanup manifest per work package |
| `.gitignore` inline comments | ignore pattern silently broken (`.env` became visible) | comment on the same line breaks the pattern | comments on their own line; verify with `git check-ignore -v` |
| Documents drifted from truth | docs describe states that no longer exist | no update obligation | one topic = one file; doc update is part of the Definition of Done |

## 7. Prevention checklist (the rules in one screen)

- [ ] Prepared statements only; `?` placeholders; no string-concatenated SQL.
- [ ] Output escaped on every dynamic value (text, attribute, JS string).
- [ ] Secrets only from env / secret store; `.gitignore` comments on their own line.
- [ ] One idempotent schema + guarded portable ALTERs; seeds separated (Mode B).
- [ ] Transaction + UNIQUE constraint on every write path that can race.
- [ ] Integrations behind flags default OFF; core runs alone.
- [ ] No inline style/handler/script; strict CSP stays possible.
- [ ] A rename is a slice with a grep gate returning zero matches.
- [ ] No demo data, credentials file or runtime artifact in the repository.
- [ ] Vertical-slice gates 1–8 are all green before the next slice starts.
- [ ] Model routing stays inside the policy; escalations need a human decision.
- [ ] Dev compose is unthrottled; optional services gated behind Docker `profiles`.
- [ ] PHP dev OPcache enabled; optional external calls time out in < 2–3 s and degrade gracefully.
- [ ] Local Dev: DocumentRoot = public subdir, `FORCE_HTTPS=false`, `www-data` can write session/cache dirs.
- [ ] Stay in ACT MODE for fixes; start a fresh chat after 15–20 turns via a handoff snapshot.
