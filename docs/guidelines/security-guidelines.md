# Security Guidelines — Defence Baseline for Every Change

> Security rules that apply to **every** change touching input, output, auth or
> configuration. Deep-dive blueprints: `blueprints/security/secrets-and-crypto.md`,
> `blueprints/security/session-hardening.md`, `blueprints/security/security-headers.md`,
> `blueprints/security/audit-trail.md`.

## 1. Input & output (the two unbreakable rules)

| Rule | Implementation |
|---|---|
| **Input** never reaches SQL directly | prepared statements only (`?` placeholders); never interpolate values |
| **Output** is always encoded | escape helper on every DB/request value — text, attributes, JS strings |
| Paths & uploads | whitelist extension + `basename()`; never concatenate user input |
| Redirects | validate targets against an allow-list of known routes |

- Server-side truth: prices, permissions and state are recomputed on the server —
  never trusted from the request.
- Validation happens once, server-side; client-side validation is UX only.

## 2. Session & cookie hardening

| Parameter | Value | Why |
|---|---|---|
| `HttpOnly` | on | stops script access to the cookie |
| `SameSite` | `Lax` or `Strict` | CSRF defence-in-depth |
| `Secure` | on behind TLS (proxy-aware detection) | never send over plain HTTP |
| `Path` | `/` (narrow if possible) | least scope |
| `lifetime` | session cookie + idle timeout server-side | see lifecycle below |

- **Proxy-aware TLS detection:** check the direct HTTPS flag first, then the first hop
  of `X-Forwarded-Proto`; provide an explicit env override (`APP_SECURE_COOKIES=1|0`)
  for local HTTP development.
- **Lifecycle:** regenerate the session id on login and on privilege change; enforce
  an idle timeout server-side; destroy the session and clear the cookie on logout.
- Never accept a session id from the query string.
- **CSRF:** every state-changing request (POST/PUT/PATCH/DELETE) requires a CSRF token,
  compared with a constant-time function; reject with a generic error.
- **Login throttling:** 5 failed attempts per identity+IP in a 15-minute window → lockout;
  same generic message for "unknown user" and "wrong password".
- **Local dev exception:** `FORCE_HTTPS=false` and `APP_SECURE_COOKIES=0` prevent
  redirect loops on HTTP-only dev hosts (`blueprints/infrastructure/server-baseline-hardening.md` §7).

## 3. Secrets management

- Secrets come from **environment variables or an encrypted store only** — never from
  code, SQL, docs, tests or committed files.
- Never commit a credentials file, even a "fictional only" one — the file itself
  normalises committing real values later.
- Use AEAD (e.g. AES-256-GCM) for secrets at rest; no keyless fallback.
- Required env vars fail fast: `${VAR:?must be set}` — no fallback defaults in compose files.
- `.gitignore` comments go on their own line (an inline comment silently breaks the pattern).
- Run the secret scan (`scripts/audit/secret_scanner.py`) before every commit; exit 0 is the gate.

## 4. Access control

- Guard protected pages **before any output**: role/permission check at the top of the file.
- Deny by default; grant the minimum role needed.
- Permission names follow `area.action` (English).
- Unauthorized access must be a `403`, not a silent redirect to the login page.

## 5. Error hygiene

- User-visible errors: **generic message only**; details go to `error_log()`.
- Never reveal whether an account or a password was wrong.
- Never write session ids, tokens or passwords into application logs.
- Never display raw database errors (stack traces, SQL, paths) to a browser.

## 6. Audit trail

- Every state-changing action calls `audit('<action>', '<object>', '<detail>')`.
- The audit table is append-only; no updates or deletes from application code.
- Never log secrets, tokens or full personal payloads.
- Full contract: `blueprints/security/audit-trail.md`.

## 7. Security headers (web-facing apps)

- Send security headers once, at the edge/front controller: `Content-Security-Policy`,
  `X-Content-Type-Options`, `Referrer-Policy`, frame options, and HSTS on TLS production.
- No inline styles, handlers or scripts from day one — strict CSP stays possible.
- Full details: `blueprints/security/security-headers.md`.

## 8. Change checklist (every change touching input or output)

- [ ] SQL: prepared statement only (`?` placeholders)
- [ ] Output: escape helper on every DB/request value (text, attributes, JS strings)
- [ ] POST: CSRF token field + constant-time verification
- [ ] Access: role/permission guard before any output
- [ ] Path/upload: whitelist extension + `basename()`, never concatenate user input
- [ ] No secret printed, logged, committed or echoed back
- [ ] Write action: `audit('<action>','<object>','<detail>')`
- [ ] Redirects validated against the route allow-list
- [ ] External calls behind the integration guard with a short timeout
