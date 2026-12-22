<!-- tier: opt | deps: - | load-when: PHP / point-of-reference | acceptance: templates copied + validated -->

# Blueprint — PHP Reference Stack (carried from KI_CINEHAUS)

> The source project is a **no-framework PHP 8 + MariaDB** SSR portal. Its proven
> patterns are bundled as copy-ready templates under `reference/php-templates/`.
> Use this as a reference, not a mandate — the stack-agnostic core still applies.

## 1. Proven shape

| Concern | Pattern in the reference |
|---|---|
| Routing | front controller + backed `enum Route` whitelist (English cases) |
| Layers | `app/public/` (web root only) · `app/src/` (bootstrap, integrations) · `app/pages/` (one file per route) |
| DB | **native PDO** (`pdo()`), `ERRMODE_EXCEPTION`, native prepares — **no compatibility shim** |
| Auth | sessions (HttpOnly/SameSite/Secure), argon2id, CSRF, RBAC tables |
| Integrations | flag resolver `json → env → OFF` + `integration_guard()`; clients return `{ok,data,error}`, never throw |
| Design | one `tokens.css` (CSS custom properties, light+dark), `ch-*` components |
| Schema | numbered forward migrations + `schema_migrations` (blueprint replaces the source's single guarded file) |
| Tests | `smoke.sh` core-only gate + PHPUnit for domain |
| CI | lint → unit → secret-scan → build → (integration) |
| Tooling | `.editorconfig`, `phpcs.xml.dist` (PSR-12, 120 cols), `ruff.toml`, `Makefile` |

## 2. Templates available in `reference/php-templates/`

`bootstrap.sh` (scaffold) · `Dockerfile` · `docker-compose.yml` · `vhost.conf` ·
`php.ini` · `opcache.ini` · `phpcs.xml.dist` · `ruff.toml` · `editorconfig` · `gitignore` · `dockerignore` ·
`env.template` · `ci.yml` · `Makefile` · `core/bootstrap.php` · `core/integrations.php` ·
`core/index.php` · `core/migrate.php` · `core/0001_init.sql` · `core/tokens.css` ·
`core/smoke.sh`.

## 3. Deliberate improvements over the source (apply these)
- `app/public/` is the **only** web root (source exposed includes/cli/sql).
- **Numbered migrations** instead of one guarded `ALTER` mega-file.
- **Native PDO only** — no mysqli shim (the shim dropped `send_long_data` and broke indexing).
- **English identifiers** from line one (source froze German column names).
- **Dev tooling allowed** (PHPUnit, PHPStan, phpcs) — the "no Composer ever" dogma
  blocked all PHP unit tests; runtime stays dependency-light, dev is not.
- **AEAD** secret encryption (AES-256-GCM), no keyless fallback.
- **Strict CSP**-ready frontend (no inline styles/handlers).

## 4. Mapping (reference → blueprint)
| Reference artefact | Blueprint that governs it |
|---|---|
| `bootstrap.php`, `integrations.php` | `architecture/decoupling-core-integrations.md` |
| `index.php` routing | stack-agnostic-core §1 |
| `migrate.php`, `0001_init.sql` | `architecture/database-migrations.md` |
| `tokens.css` | `testing/layout-regression.md` (token discipline) |
| `smoke.sh` | `testing/test-pyramid.md` (core-only gate) |
| `ci.yml` | `cicd/pipeline-and-gates.md` |

## 5. PHP Dev OPcache Configuration (mandatory in Dev)

Frameworkless PHP re-parses **every include file on every request** — this is the
number-one cause of sluggish page loads. Enable OPcache in Dev and mount this ini
(`docker/dev/php/opcache.ini` → `/usr/local/etc/php/conf.d/99-opcache.ini:ro`; see
`blueprints/infrastructure/docker-compose.dev.yml`):

```ini
; Dev OPcache: parse each PHP file once, re-validate changed files every 2s.
opcache.enable=1
opcache.memory_consumption=128
opcache.validate_timestamps=1
opcache.revalidate_freq=2
; Performance tuning — room for large multi-file codebases + JIT:
opcache.interned_strings_buffer=16
opcache.max_accelerated_files=10000
opcache.jit=tracing
opcache.jit_buffer_size=64M
```

- `validate_timestamps=1` + `revalidate_freq=2`: edits stay live with ≤ 2 s latency.
- `interned_strings_buffer=16` + `max_accelerated_files=10000`: defaults (8 MB / 10 k
  files) thrash on large multi-file codebases — raise them in Dev.
- `jit=tracing` + `jit_buffer_size=64M`: OPcache JIT for CPU-heavy PHP; compatible with
  `validate_timestamps=1`. Disable when step-debugging with Xdebug.
- Realpath cache in `php.ini`: `realpath_cache_size=4096K` + `realpath_cache_ttl=600`
  — faster include resolution on deep include trees.
- Production keeps `validate_timestamps=0` (preloaded, immutable code — see the hardened image).
- Verify: `<?php var_dump(opcache_get_status()['opcache_enabled']);` → `bool(true)`.

## 6. Short Connection/Read Timeouts & Graceful Fallbacks

An offline optional service (Mail, LDAP, AI-RAG, payment simulator) must **never block
page loads**. For every optional external call:

- **Connect/read timeouts < 2–3 s** (health checks 2–3 s, LLM connect ≤ 3 s, payment ≤ 6 s);
  never rely on the language default (which can be minutes).
- Divert through the integration flag resolver (`integration_guard()`) — flag OFF means
  no network call at all.
- Client returns `{ok, data, error}` and never throws; log the failure via `error_log()`
  and render the feature's "unavailable" state.
- The core page must still return 200 with every optional service down
  (core-only gate: `blueprints/architecture/decoupling-core-integrations.md`).

```php
$ctx = stream_context_create(['http' => ['timeout' => 2]]);
$res = mail_client()->send($msg);                 // never throws
if (!$res['ok']) { error_log('[mail] ' . $res['error']); /* degrade: queue in outbox */ }
```

## 7. Acceptance
- [ ] Only `app/public/` is web-reachable.
- [ ] Native PDO; no shim; all inputs parameterized.
- [ ] Numbered migrations + `schema_migrations`.
- [ ] Dev tooling (tests/static analysis) present and run in CI.
- [ ] Secrets via env/AEAD; strict-CSP-ready frontend.
- [ ] Dev OPcache enabled (`opcache.enable=1`, `revalidate_freq=2`) and mounted via compose.
- [ ] Optional external calls time out in < 2–3 s and degrade gracefully (core stays 200).
