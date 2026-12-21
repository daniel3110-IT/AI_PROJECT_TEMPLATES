<!-- tier: -,T2,T3,T4 | deps: blueprints/backend/backend-architecture.md | load-when: any FE↔BE boundary / API change | acceptance: versioned contract stored; contract test green; FE builds against it without backend impl -->

# Blueprint — API Contract (Frontend ↔ Backend)

> **Problem it solves:** the frontend and backend drift apart; one side breaks the other
> silently. **Rule:** the FE↔BE boundary is a **versioned contract** (REST/GraphQL/WebSocket
> + JSON schema), defined **first**; both sides build and test against it independently.

## 1. Contract types

| Boundary | Contract artefact |
|---|---|
| REST/HTTP | OpenAPI: method+path, request/response schema, status codes, error shape |
| GraphQL | SDL schema (types, queries, mutations, subscriptions) + error extensions |
| WebSocket/realtime | message schema (event type + payload) + lifecycle/heartbeat |
| State boundary | which fields are **server-authoritative** vs **client presentation state** |

## 2. One error envelope

RFC 9457 `problem+json` (or the stack equivalent) for **all** errors. No stack traces, no internal paths.

## 3. Versioning & compatibility

- Version at a stable prefix (`/api/v1`, versioned GraphQL fields, versioned WS messages).
- **Additive = non-breaking**; removals/renames require a new version or a deprecation window.
- Keep the spec as the single source of truth; generate or validate against it.

## 4. FE/BE boundary rules

- Frontend **consumes**, backend **provides**; neither reaches into the other's internals.
- FE can build + test against a **mock server**; the backend unit-tests the domain without the FE.
- Server-authoritative fields are documented; the FE must not treat cached values as truth.

## 5. Contract test lock

- A test asserts the shape (status/fields/types/error) for **every** changed endpoint.
- CI blocks a contract change that has no accompanying test update.

## 6. Acceptance
- [ ] Versioned contract stored in the repo (OpenAPI / SDL / JSON schema).
- [ ] Single error envelope across the API.
- [ ] Versioning strategy defined; breaking changes gated.
- [ ] Contract test per boundary, green in CI.
- [ ] Frontend builds against a mock; backend tested without the frontend.

---

## 7. Abuse protection (rate limit + lockout)

- **Rate limit per IP** — e.g. 300 requests/min per IP, logged to an access table;
  over the limit → `429` with `Retry-After`.
- **Brute-force lockout for static tokens** — 10 invalid tokens within 15 minutes lock
  the IP for 15 minutes (sliding window) → `429` + `Retry-After`.
- **Token only in a header** (`X-API-Token` / `Authorization: Bearer`) — never a
  query string; tokens in URLs leak into access logs.
- **Stable machine-readable error codes per status**:

| Status | Code |
|---|---|
| 400 | `bad_request` |
| 401 | `unauthorized` |
| 403 | `forbidden` |
| 404 | `not_found` |
| 405 | `method_not_allowed` |
| 429 | `rate_limited` |
| 502 | `bad_gateway` |
| 503 | `service_unavailable` |
| any other 5xx | `server_error` |

- **Envelope evolution** — when a new error envelope is introduced, keep the legacy
  keys for existing clients during a deprecation window (new shape + old keys in the
  same response body); remove the old keys only after the window closes.
- **Access logging never breaks the request** — the log insert is best-effort; a
  missing log table must not turn a working endpoint into a 500.

### Acceptance (additions)
- [ ] Rate limit + lockout configured and tested (`429` + `Retry-After`).
- [ ] Token never accepted from a query string.
- [ ] Stable error codes per status; envelope migration keeps legacy keys.
