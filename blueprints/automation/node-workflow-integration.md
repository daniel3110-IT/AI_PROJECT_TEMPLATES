<!-- tier: opt,T2,T3,T4 | deps: - | load-when: n8n or ComfyUI workflow integration | acceptance: workflows_external/ layout used; async 202 + polling; Error Trigger present; exported JSON free of credentials -->

# Blueprint — Node Workflow Integration

> n8n and ComfyUI are **services with contracts**, not a hidden second backend. They live in
> Dev/Test, expose schema-validated webhooks, answer asynchronously and fail loudly.

## 1. Standard `workflows_external/` layout

```
workflows_external/
  n8n/
    README.md                       # import steps, node-pack versions, credential list
    contracts/<flow>.schema.json    # webhook request + response JSON schema
    <flow>.workflow.json            # exported workflow (sanitised, versioned)
  comfyui/
    README.md                       # custom-node versions, model files, import steps
    <graph>.ui.json                 # UI variant — authoring only, never executed by API
    <graph>.api.json                # API variant — the one the backend posts
    contracts/<graph>.schema.json   # prompt payload + result schema
```

Rules:
- **UI JSON and API JSON are never the same file.** The ComfyUI *UI* export carries `nodes`,
  `links` and `extra`; the *API* export maps node ids to `class_type` + `inputs`. Only the API
  variant is executed by a backend.
- Every JSON is **sanitised before commit** — no API key, webhook secret, instance ID or
  personal URL (`constraints.sanitize_exported_workflows`).
- Every flow is **versioned** — a flow change is a reviewable diff, not a click in a UI.
- Patching procedure: [../../skills/workflow-json-handling/SKILL.md](../../skills/workflow-json-handling/SKILL.md).

## 2. Webhook contract

| Element | Requirement |
|---|---|
| Method + path | fixed, versioned (`POST /webhook/v1/render`) |
| Auth | header token or HMAC signature; never an unauthenticated public webhook |
| Request body | JSON schema stored in `contracts/` and validated before enqueue |
| Idempotency key | required header/field; duplicate delivery = one side effect |
| Ack | `202 Accepted` with a `job_id` (or `200` when the work is genuinely synchronous) |
| Polling | `GET /webhook/v1/jobs/<job_id>` → `queued` · `running` · `done` · `failed` |
| Errors | stable error envelope; HTTP status reflects the class of failure |

### 2.1 Webhook authentication — HMAC or token

An unauthenticated webhook is an open remote trigger. Pick **one** scheme per endpoint and
verify it **before** the payload is parsed:

| Scheme | Header | Verification |
|---|---|---|
| **HMAC-SHA256** | `X-Signature: sha256=<hex>` | `hmac.compare_digest(hmac.new(secret, raw_body, hashlib.sha256).hexdigest(), provided)` over the **raw** body |
| **Bearer token** | `Authorization: Bearer <token>` | constant-time compare against the value from the secret store / env |

```python
import hashlib, hmac

def verify_signature(secret: bytes, raw_body: bytes, provided: str) -> bool:
    expected = hmac.new(secret, raw_body, hashlib.sha256).hexdigest()
    return hmac.compare_digest(expected, provided.removeprefix("sha256="))
```

Rules: compare with a constant-time function · reject with `401` before parsing or enqueuing ·
never log the header value · the secret comes from env or the secret store, never from the
exported workflow JSON (`AGENTS.md` §2f, §2e).

## 3. Async `202 Accepted` queue + polling pattern

```
client ──POST /webhook/v1/render──► n8n / ComfyUI        (returns 202 + job_id, < 1 s)
client ──GET  /jobs/<job_id>──────► status + result_url  (poll with backoff)
client ──GET  /result/<job_id>────► artefact (JSON / image / file path)
```

| Rule | Why |
|---|---|
| The webhook never waits for the work | a slow graph would time out the caller |
| Every job has a `job_id` + correlation id | traceable across logs |
| Polling uses backoff (e.g. 0.5 s → 5 s) with a hard deadline | no busy loop, no infinite wait |
| Terminal states are explicit: `done` / `failed` / `expired` | the caller never guesses |
| Results expire after a stated TTL and are cleaned up | no unbounded disk growth |
| Queue depth and retry count are observable | backlog is visible before it is an outage |

## 4. Mandatory `Error Trigger` handling

Every production-shaped flow ships a **second workflow** wired to the engine's error trigger
(`Error Trigger` in n8n; an error branch + on-failure handler for ComfyUI):

1. **Catch** — receive the failed execution payload (execution id, node, message, retry count).
2. **Classify** — transient (timeout, 5xx) vs. permanent (schema violation, missing model).
3. **Notify** — one structured log line + the project alert channel; no secrets in the payload.
4. **Bound the retry** — max attempts (typically 3) with exponential backoff, then dead-letter.
5. **Record** — append to a dead-letter table / file with the correlation id so a human can
   replay it deliberately.

`constraints.require_error_trigger: true` makes the error flow a release gate, not a nice-to-have.

## 5. Runaway-loop protection

| Control | Default |
|---|---|
| Max loop iterations per execution | explicit constant, never "until success" |
| Max executions per job id | 1 (idempotency key blocks a second trigger) |
| Retry ceiling + backoff | 3 attempts, exponential, dead-letter afterwards |
| Global timeout per execution | set on the flow, not on the caller |
| Self-triggering prevention | a flow must never trigger its own webhook |

## 6. Dev/Test isolation

- n8n on `http://localhost:5678`, ComfyUI on `http://localhost:8188` — loopback only
  (`PROJECT_PROFILE.yaml` → `local_endpoints`; ports registered in `SYSTEM_INVENTORY.md` §4.2).
- No production credential, host or dataset reaches a workflow (`AGENTS.md` §2e).
- Workflow engines are **optional integrations**: the application core must run with them
  switched off (`../architecture/decoupling-core-integrations.md`).

## 7. Acceptance

- [ ] `workflows_external/n8n/` and `workflows_external/comfyui/` exist with `README.md` + contracts.
- [ ] Every webhook has a versioned path, auth, JSON schema and an idempotency key.
- [ ] Auth is verified before parsing (`HMAC-SHA256` or bearer token, constant-time compare, `401` on failure).
- [ ] Long work returns `202 Accepted` + `job_id`; polling has backoff and a deadline.
- [ ] `Error Trigger` flow exists, is attached and was verified with a forced failure.
- [ ] Retry ceiling, backoff and dead-letter destination are documented.
- [ ] No loop can run unbounded; a flow cannot trigger itself.
- [ ] Exported JSON is sanitised; `scripts/audit/secret_scanner.py` exits 0.
- [ ] ComfyUI UI JSON and API JSON are separate files, and the executed variant is named.
- [ ] Application core still starts and passes its tests with the workflow engine OFF.
