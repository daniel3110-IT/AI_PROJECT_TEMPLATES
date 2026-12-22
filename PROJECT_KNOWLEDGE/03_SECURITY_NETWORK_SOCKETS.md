# 03 — Security, Network & Sockets (Project-Knowledge Template)

> Template module. Replace guidance with verified project facts; keep the structure.
> Covers: auth/RBAC · sessions & CSRF · API tokens · webhook signing · secret
> management · port/network map · TLS hardening · local-endpoint patterns.
> No credential values — variable names only.

## 1. Authentication & RBAC

- Role hierarchy: ... (lowest -> highest).
- RBAC engine: permission check + guard + route->permission map.
- Permission keys follow `domain.action`.
- Server-side truth: permissions and prices recomputed on the backend.

## 2. Sessions, CSRF, escaping, audit

- Session cookies: HttpOnly + SameSite; inactivity timeout; regenerate ID on login.
- CSRF: token + verify on every state-changing form.
- Output escaping on every dynamic value.
- Audit: every state change writes an audit trail (`../blueprints/security/audit-trail.md`).

## 3. REST API hardening

- Auth by header only; reject tokens in the query string.
- Rate limiting + brute-force lockout on repeated failures.
- Access log table; stable error envelope; spec kept in sync with routes.

## 4. Webhooks

- HMAC signature from env; retry queue drained by a scheduled job; outbound only.

## 5. Secret management (hard rules)

- Secrets live in env / secret store only; `.env` gitignored; `.env.example` committed.
- No hardcoded passwords in code.
- Variable names in use (names only): `<VAR_A>` · `<VAR_B>` · ...
- Split DB identities by privilege: a DML-only runtime identity + a DDL/root identity.
- Required secrets fail fast at start; optional secrets default empty.
- Secret scan gate in CI must exit 0.

## 6. Network & port surface

- Loopback-only publishing; DB never published in production.
- Network segmentation (internal core + edge).
- Host reachability for local services without LAN exposure.

## 7. TLS & reverse-proxy hardening

- TLS terminated in front (proxy or certbot); secure-cookie switch for TLS-terminated hosts.
- Security headers: nosniff, frame-options, HSTS once HTTPS runs.
- Never publish the DB port.

## 8. Sockets & local-endpoint patterns

- Note whether the core is request/response or uses a socket layer.
- Local AI / tool endpoints bind `127.0.0.1` / `localhost` only, never `0.0.0.0`.
- The web app never touches the container/orchestrator socket.

## 9. Environment & capability binding

- `security_mode` (`local-only` / `hybrid` / `cloud-enabled`) declares the LLM policy.
- Capabilities are opt-in; an undeclared capability activates nothing
  (`../PROJECT_PROFILE.yaml`, `../AGENTS.md` §2f).

## 10. Copy checklist for a new project

1. Copy `.env.example`; keep the required-vs-optional split.
2. Keep secrets out of code; `.env` loader only.
3. Reuse the RBAC triple; sessions HttpOnly + SameSite; regenerate ID on login.
4. Token auth in headers only; reject query tokens.
5. Bind every published port to `127.0.0.1`; keep the DB unpublished.
6. Add a secure-cookie switch for TLS-terminated hosts.
7. Run a secret-scan gate in CI — it must exit 0.
