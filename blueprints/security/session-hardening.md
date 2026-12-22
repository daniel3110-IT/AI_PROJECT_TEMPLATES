<!-- tier: opt,T2,T3,T4 | deps: architecture/rbac-auth.md | load-when: implementing or reviewing session/cookie authentication | acceptance: httponly + SameSite + secure cookie; proxy-aware TLS detection; idle timeout; session id regenerated after login; login throttling -->

# Blueprint — Session Hardening

> **Problem it solves:** session cookies without flags, sessions that never expire,
> a cookie `secure` flag that assumes direct TLS and breaks (or silently weakens)
> behind a reverse proxy, and session fixation because the id is never regenerated.
> **Rule:** harden the session lifecycle once, in one place, and call it before any
> session is used.

## 1. Cookie parameters (baseline)

| Parameter | Value | Why |
|---|---|---|
| `HttpOnly` | on | stops script access to the cookie |
| `SameSite` | `Lax` (or `Strict` if no cross-site navigation) | CSRF defense-in-depth |
| `Secure` | on behind TLS (see §2 for proxy detection) | never send over plain HTTP |
| `Path` | `/` (narrow if possible) | least scope |
| `lifetime` | session cookie (0) + idle timeout server-side | see §3 |

## 2. Proxy-aware TLS detection (do not hard-code `secure`)

A TLS-terminating reverse proxy means the direct HTTPS server flag is often empty
while the request is in fact HTTPS. Detect both, first hop wins:

```text
function request_is_https():
    https     := server("HTTPS")                        # direct TLS
    if https not in ("", "off", "0"): return true
    forwarded := server("X-Forwarded-Proto")            # proxy chain
    if forwarded != "": return first(forwarded.split(",")) == "https"
    return false
```

- Add an explicit override switch (env `APP_SECURE_COOKIES=1|0`) for odd setups.
- When the switch is unset, the protocol decision above governs.
- When the switch forces `0` (local HTTP dev), document it in `.env.example`.

## 3. Session lifecycle

```
start_secure()          # idempotent; before any session use; cookie params apply here
  └─ login succeeds
       └─ session_regenerate_id(true)     # kills session fixation
  └─ each request
       └─ idle timeout (e.g. 30 min)      # last-activity timestamp in session
       └─ absolute timeout (optional)     # hard cap regardless of activity
  └─ logout
       └─ session_destroy() + clear cookie
```

- Store the last-activity time in the session; on timeout destroy and redirect to login.
- Never accept a session id from the query string.
- Rotate the session id on privilege change as well as on login.

## 4. CSRF binding

- Every state-changing method (POST/PUT/PATCH/DELETE) requires a CSRF token.
- One token per session (or per form); compare with a constant-time function.
- Reject on mismatch with a generic error; never echo the token into a log.

## 5. Login throttling

| Control | Typical value |
|---|---|
| Failed logins per identity+IP before lockout | 5 |
| Window | 15 minutes |
| Lockout duration | 15 minutes (sliding or fixed) |
| Response on lockout | generic message; `429` + `Retry-After` for APIs |

- Log the lockout (see `audit-trail.md`) without logging the attempted password.
- Use the same generic message for "unknown user" and "wrong password".

## 6. Error hygiene

- Never reveal whether the account or the password was wrong.
- Never write session ids, tokens or passwords into application logs.

## 7. Local Dev redirect-prevention (HTTP-only environments)

Session checks are a common source of `ERR_TOO_MANY_REDIRECTS` loops in local Docker /
LAMP stacks. Prevent them:

- **No HTTPS enforcement in Dev:** set `APP_ENV=development` and `FORCE_HTTPS=false`;
  for cookie flags use the env override `APP_SECURE_COOKIES=0` on HTTP-only hosts
  (§2) — a `Secure` cookie that never arrives looks like a failed login and loops.
- **Session storage writable:** the web server user (`www-data`) must be able to write
  the session save path; a failed session write fails the login check and re-redirects.
- **`DocumentRoot` = public subdir** (`app/` or `public/`), never the repository root.
- **Stale HSTS:** if a previous HTTPS setup cached HSTS in the browser, clear the HSTS
  cache or test in an Incognito window before debugging server-side.

Full checklist: `blueprints/infrastructure/server-baseline-hardening.md` §7.

## 8. Acceptance

- [ ] Cookie is `HttpOnly` + `SameSite` + `Secure` (proxy-aware, with env override).
- [ ] `session_regenerate_id(true)` on login (and on privilege change).
- [ ] Idle timeout enforced server-side; logout destroys the session.
- [ ] CSRF token verified on every state-changing request.
- [ ] Login throttling active; lockout logged without credentials.
- [ ] No session identifier accepted from a query string.
- [ ] Local Dev: `FORCE_HTTPS=false` + `APP_SECURE_COOKIES=0` on HTTP-only hosts; session dir writable by `www-data`.
