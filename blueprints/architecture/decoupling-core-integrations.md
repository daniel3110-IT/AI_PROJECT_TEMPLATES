<!-- tier: opt,T2,T3,T4 | deps: - | load-when: app has optional external services | acceptance: core-only gate passes with integrations OFF -->

# Blueprint — Core / Integration Decoupling

> **Problem it solves:** any optional external service — Identity/SSO (LDAP/OAuth/OIDC),
> Email/SMS/Notifications, AI/LLM endpoints, Payment gateways, Storage/Groupware, Webhooks,
> test simulators — takes the whole app down when it is missing, slow or misconfigured.
> Learned the hard way: integration decoupling was retrofitted late in the source project.
> **Rule:** the app + its primary database must always run alone. Everything else is a
> flag, **default OFF**.
> Reference example: the source project's **LDAP (identity) / Mail (notifications) /
> AI (LLM)** stack; the same pattern applies to every category in §1.

## 1. Integration categories (each one optional by default)

| Category | Examples |
|---|---|
| Identity / SSO | LDAP/AD, OAuth2/OIDC, SAML, social login |
| Email / SMS / notifications | SMTP relay, transactional mail API, push/SMS gateway |
| AI / LLM | local LLM endpoint, hosted model API, embeddings, speech |
| Payments | payment gateway, invoicing, subscription billing |
| Storage / groupware | object storage (S3-compatible), Nextcloud/groupware, CDN |
| Webhooks / events | outbound webhooks, external queue/bus, CRM/ticketing hooks |
| Test doubles | simulators, fakes, mock servers (Dev/Test only) |

## 2. The pattern

```
core (web + db)  ── always on ──▶ must return 200 with integrations OFF
   └─ integration_guard('name') ──▶ returns enabled? or a safe default
       └─ flag resolver: config-json → env → DEFAULT OFF
           └─ client (never throws) → {ok, data, error}
```

## 3. Flag resolution

Resolve in this order, first match wins:
1. Local config file (e.g. `integrations.json`) — developer override.
2. Environment variables (e.g. `APP_INTEGRATION_SSO=1`, `APP_INTEGRATION_MAIL=1`).
3. **Default: OFF.**

```text
integration_enabled(name):
    cfg := read_json("integrations.json")[name]
    if cfg is bool: return cfg
    env := getenv("APP_INTEGRATION_" + upper(name))
    if env != "": return env in ["1","true","on"]
    return false
```

## 4. Guard every optional call

```
integration_guard(name) -> enabled?boolean
```

Call it **before** contacting any optional service. If disabled, the feature must
render its "unavailable" state, not crash.

## 5. Clients never throw

Every integration client returns a structured result and must not raise:

```
client.call(...) -> { ok: boolean, data: mixed, error: string }
```
- Timeout **≤ 5 s**; retries with backoff (bounded); circuit-breaker for repeated failure.
- On failure: `{ok:false, error:"…"}` — the caller degrades gracefully.

## 6. Outbox / queue for side effects

Anything that leaves the core asynchronously (mail, webhook, notification, payment sync,
LLM batch job) is written to an **outbox table** inside the core transaction and processed
by a worker with retry + idempotency keys. The core request never waits for the
integration; when the worker is down, work stays queued.

```
core transaction ─▶ outbox row ─▶ worker (retry, backoff, idempotent) ─▶ integration client
                                  └─ repeated failure: mark failed, keep the row, alert
```

## 7. Graceful degradation matrix (examples per category)

| Integration category / service | OFF / down behaviour |
|---|---|
| Identity / SSO (LDAP, OAuth) | fall back to local auth, or show "SSO unavailable" |
| Email / SMS / notifications | write to the outbox; deliver later |
| AI / LLM | hide the AI features; disable the buttons |
| Payments | offline mode (status `pending`) |
| Storage / groupware | hide the panel; return no 5xx |
| Webhooks / events | retry via outbox; dead-letter after the limit |
| Test doubles / simulators | disabled in production; enabled only in Dev/Test |

## 8. Keep separate lifecycles separate

Systems with their own upgrade cycle (IAM/SSO, mail/groupware, AI gateways, payment
providers) must **not** be merged into the app's Compose stack. Reference them as
external endpoints behind a flag.

## 9. Core-only E2E test gate

- With **every** integration flag OFF, the app + primary DB start from a clean checkout
  and serve 200 on the core routes.
- The gate runs in CI for every tier (`tiers/scaling_matrix.md`); a red core-only gate
  blocks the merge.
- One test per integration proves both paths: enabled → `{ok:true}`, disabled → the
  "unavailable" state renders.

## 10. Acceptance

- [ ] **Core-only gate**: with all integration flags OFF, the app serves 200 on core routes and shows no 5xx.
- [ ] Every optional call is guarded by `integration_guard`.
- [ ] Every client returns `{ok,data,error}` and never throws.
- [ ] Timeouts ≤ 5 s; retries bounded; circuit-breaker present; failure path tested.
- [ ] Async side effects go through the outbox/queue with retries and idempotency.
- [ ] A degradation behaviour is defined for each integration category in use.
- [ ] The reference example (LDAP / Mail / AI) shows the same pattern end to end.

---

## 11. Reference implementation notes (source project)

| Element | How it was implemented |
|---|---|
| Flag resolver | `integration_flags()` loads a JSON flag file once per request (static cache); resolution order: JSON file → env `APP_INTEGRATION_<NAME>` = `0` or `1` → default false |
| Guard | `integration_guard('name')` returns a ready-made error array `{ok:false, data:null, error:"Integration 'x' is switched off."}` so callers never throw |
| Provenance readout | `integration_source('name')` returns where the value came from; admin pages display "switched off — source: default" |
| AND-gate | an app-level DB toggle (e.g. `nextcloud_aktiv`) is AND-combined — both must be ON |
| Client contract | `['ok'=>bool,'data'=>mixed,'error'=>string]`, timeout ≤ 3 s, never throws, never `die()` |
| LDAP fallback | LDAP login returns null when off → local password path; break-glass local hash only if explicitly set |
| Mail fallback | flag OFF or queue mode → a row in the `MailOutbox` table; bookings never block |
| Payment fallback | flag OFF or provider `offline` → payment status open; checkout completes, pay at the desk |
| LLM fallback | flag OFF or health check down → the chat widget script is not embedded; no probe on core pages |
| Control-plane UI | a dev Control Center writes the JSON flag file before `compose up`; production reads env only and needs no GUI |

