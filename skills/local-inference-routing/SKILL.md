---
name: local-inference-routing
description: Route a request to a local LLM endpoint (Ollama, LM Studio, llama.cpp) using PROJECT_PROFILE.yaml. Use when a task needs local text inference, when an endpoint must be health-checked before use, or when security_mode must be enforced; outputs a normalised OpenAI-compatible request with explicit context limits.
---

<!-- tier: opt,T2,T3,T4 | trigger: local text inference / endpoint health / security_mode check | outputs: normalised request + measured latency | acceptance: 2s health check passed; endpoint from PROJECT_PROFILE.yaml; num_ctx + max_tokens explicit; no cloud call in local-only -->

# SKILL — Local Inference Routing

Send an inference request to the right local runtime without guessing endpoints.

## When
A task needs local text inference · an endpoint must be probed before use · `security_mode`
must be enforced · a fallback chain between Ollama and LM Studio is needed · a model id must
be verified before a long job.

## Inputs
`PROJECT_PROFILE.yaml` (`local_endpoints`, `capabilities.local_ai`, `project.security_mode`,
`constraints.max_context_tokens`, `constraints.max_vram_gb`) and the task prompt.

## Steps
1. **Read the profile, never guess** — take endpoints from `PROJECT_PROFILE.yaml`
   (`local_endpoints.ollama`, `local_endpoints.lmstudio`). Missing key ⇒ stop and ask.
2. **Enforce `security_mode`** — `local-only` ⇒ loopback endpoints only, any external host is a
   hard block (`AGENTS.md` §2f). `hybrid` / `cloud-enabled` ⇒ a cloud call still needs the
   Human-in-the-Loop Decision Gate (`AGENTS.md` §2c) and a dated cost basis.
3. **Pre-flight health check with a 2 s timeout** — Ollama `GET /api/tags`; LM Studio and
   llama.cpp `GET /v1/models`. Probe the loopback IP `127.0.0.1` (on Windows `localhost` may
   resolve to `::1` first and stall). Timeout or non-200 ⇒ endpoint unavailable, try the next
   **local** candidate (never a cloud host).
4. **Normalise to the OpenAI-compatible shape** — `POST /v1/chat/completions` for LM Studio and
   llama.cpp; for Ollama use `GET /api/tags` for discovery and `/v1/chat/completions` when the
   build exposes it, otherwise `/api/generate` with `options.num_ctx`.
5. **Set the limits explicitly** — `num_ctx` (or `options.num_ctx`) and `max_tokens`, bounded
   by `constraints.max_context_tokens`. An inherited unbounded default is a defect.
6. **Verify the model id** — it must be listed by the health check response; an unknown id
   fails fast with exit code 2 (missing prerequisite).
7. **Log the outcome** — endpoint, model, prompt/completion tokens, latency → FinOps ledger
   (`finops/cost-tracking-template.md`). Local calls are €0 marginal; latency is the budget.

## Probe and request (loopback only)

```bash
curl -sS --max-time 2 http://localhost:11434/api/tags
curl -sS --max-time 2 http://localhost:1234/v1/models
curl -sS --max-time 120 http://localhost:1234/v1/chat/completions \
  -H 'Content-Type: application/json' \
  -d '{"model":"<id from /v1/models>","messages":[{"role":"user","content":"..."}],
       "max_tokens":512,"temperature":0.2}'
```

## Fallback order
`security_mode: local-only` ⇒ `ollama` → `lmstudio` → stop (report unavailable).
`hybrid` / `cloud-enabled` ⇒ the same local chain first, then the §2c decision gate.

## Acceptance
- [ ] Endpoint and model read from `PROJECT_PROFILE.yaml`, not hard-coded.
- [ ] Health check ran with a 2 s timeout and passed before the request.
- [ ] Request uses the OpenAI-compatible `/v1/chat/completions` shape (or a documented equivalent).
- [ ] `num_ctx` and `max_tokens` explicit and within `constraints.max_context_tokens`.
- [ ] `security_mode: local-only` ⇒ no external host contacted.
- [ ] Latency and token counts logged.

## Anti-patterns
Hard-coded port · unbounded context · silent fallback to a cloud model · calling without a
health check · retrying a dead endpoint more than twice (`AGENTS.md` §2d circuit breaker) ·
assuming a model is loaded without asking `/api/tags` or `/v1/models`.
