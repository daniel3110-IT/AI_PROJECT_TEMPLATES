<!-- tier: opt,T2,T3,T4 | deps: universal/universal-tool-and-setup-adapter.md | load-when: integrating a local LLM (Ollama / LM Studio / llama.cpp) | acceptance: health_check() + generate() implemented; local-first routing honours security_mode; token/latency logging active -->

# Blueprint — Local LLM Adapter

> One adapter interface in front of every local runtime. The application never talks to a
> vendor SDK directly — it calls the adapter, and the adapter obeys
> [PROJECT_PROFILE.yaml](../../PROJECT_PROFILE.yaml).

## 1. Unified adapter interface

```python
class LocalLlmAdapter:            # one implementation per runtime, one shared contract
    def health_check(self) -> bool: ...          # ≤ 2 s pre-flight probe, never raises
    def list_models(self) -> list[str]: ...      # ids served by this runtime
    def generate(self, prompt: str, **opts) -> dict: ...  # text + usage + latency
```

| Method | Contract |
|---|---|
| `health_check()` | `True` only if the runtime answers within 2 s; never raises; never calls a remote host |
| `list_models()` | returns the model ids the runtime actually serves — the id used in `generate()` must be in this list |
| `generate(prompt, model=…, max_tokens=…, num_ctx=…, temperature=…)` | returns `{"text": str, "usage": {"prompt_tokens": int, "completion_tokens": int}, "latency_ms": int, "model": str}` |
| error path | typed exception (`AdapterUnavailable`, `ModelNotFound`, `ContextTooLarge`); no silent fallback to a cloud host |

### 1.1 Reference implementation (stdlib only)

```python
#!/usr/bin/env python3
"""Ollama adapter — stdlib only, loopback only."""
from __future__ import annotations

import json
import time
import urllib.request

OLLAMA = "http://localhost:11434"


class AdapterUnavailable(RuntimeError):
    pass


class OllamaAdapter:
    name = "ollama"

    def __init__(self, base: str = OLLAMA, timeout: float = 2.0) -> None:
        self.base, self.timeout = base.rstrip("/"), timeout

    def health_check(self) -> bool:
        try:
            with urllib.request.urlopen(f"{self.base}/api/tags", timeout=self.timeout) as r:
                return r.status == 200
        except OSError:
            return False

    def list_models(self) -> list[str]:
        with urllib.request.urlopen(f"{self.base}/api/tags", timeout=self.timeout) as r:
            return [m.get("name", "") for m in json.load(r).get("models", [])]

    def generate(self, prompt: str, model: str, max_tokens: int = 512,
                 num_ctx: int = 8192, temperature: float = 0.2) -> dict:
        if not self.health_check():
            raise AdapterUnavailable(f"{self.name} unreachable at {self.base}")
        if model not in self.list_models():
            raise AdapterUnavailable(f"model {model!r} not served by {self.name}")
        payload = {
            "model": model,
            "prompt": prompt,
            "stream": False,
            "options": {"num_ctx": num_ctx, "num_predict": max_tokens, "temperature": temperature},
        }
        req = urllib.request.Request(
            f"{self.base}/api/generate", data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"}, method="POST")
        started = time.perf_counter()
        with urllib.request.urlopen(req, timeout=180) as r:
            body = json.load(r)
        return {
            "text": body.get("response", ""),
            "usage": {"prompt_tokens": body.get("prompt_eval_count", 0),
                      "completion_tokens": body.get("eval_count", 0)},
            "latency_ms": int((time.perf_counter() - started) * 1000),
            "model": model,
        }
```

`LMStudioAdapter` uses the same shape against `{base}/models` and `{base}/chat/completions`
with `max_tokens` in the request body; `LlamaCppAdapter` targets `{base}/v1/models` and
`{base}/v1/completions`. All three share the `LocalLlmAdapter` contract.

## 2. Local-first routing chain

```
request → security_mode? ── local-only ──► ollama → lmstudio → AdapterUnavailable (stop)
                         └─ hybrid / cloud-enabled ──► ollama → lmstudio
                                                          └─► §2c decision gate → human chooses
```

| `security_mode` | Allowed | Blocked |
|---|---|---|
| `local-only` | loopback endpoints declared in `local_endpoints` | every external host — hard block, no prompt, no retry |
| `hybrid` | the same local chain first | automatic cloud escalation (needs §2c, the human decides) |
| `cloud-enabled` | cloud providers inside the FinOps budget | escalation without the §2c gate and a dated cost basis |

Rules:
1. Both local candidates are probed with `health_check()` (2 s) before use.
2. A failure moves to the **next local** candidate only — never implicitly to a cloud endpoint.
3. `security_mode: local-only` is enforced at the adapter boundary: a non-loopback base URL is
   rejected with `AdapterUnavailable` (`AGENTS.md` §2f).
4. `num_ctx` and `max_tokens` come from `constraints.max_context_tokens`; a larger request is
   rejected with `ContextTooLarge`.

### 2.1 Graceful offline behaviour

| Situation | Required behaviour |
|---|---|
| Ollama not running | `health_check()` → `False`; chain falls through to LM Studio |
| both runtimes offline | `AdapterUnavailable` — the caller degrades (feature flag OFF), reports `exit 2`, never crashes and never calls the cloud |
| runtime up, model missing | `ModelNotFound` from `list_models()`; suggest the closest served id |
| runtime stalls mid-request | bounded request timeout (≤ 180 s) → `AdapterUnavailable`, one retry at most (`AGENTS.md` §2d) |

Probe `127.0.0.1`, not `localhost`: on Windows `localhost` may resolve to `::1` first and
stall. The same adapter code runs unchanged on Linux, macOS and Windows.

Operator procedure: [../../skills/local-inference-routing/SKILL.md](../../skills/local-inference-routing/SKILL.md).

## 3. FinOps token and latency logging

| Field | Why |
|---|---|
| `endpoint`, `model` | reproducible routing decision |
| `prompt_tokens`, `completion_tokens` | context-budget accounting (local cost is €0 marginal) |
| `latency_ms`, `tokens_per_second` | wall-clock budget on a shared workstation |
| `security_mode`, `timestamp` | proves no cloud call happened in `local-only` |

Write one line per call to the project ledger (`docs/finops/ledger.md`, template
`finops/cost-tracking-template.md`). Local calls are recorded with cost `0.00` — the point is
the latency and token trend, not the price.

## 4. Acceptance

- [ ] `health_check()`, `list_models()` and `generate()` implemented per runtime, both loopback-only.
- [ ] Health check bounded to ≤ 2 s; a down runtime raises `AdapterUnavailable`.
- [ ] Model id verified against `list_models()` before the call; offline behaviour degrades gracefully.
- [ ] `num_ctx` and `max_tokens` explicit, bounded by `constraints.max_context_tokens`.
- [ ] `security_mode: local-only` blocks any non-loopback base URL.
- [ ] Token + latency line written to the FinOps ledger per call.
- [ ] No hard-coded port — endpoints read from `PROJECT_PROFILE.yaml`.
- [ ] Model + quantization footprint recorded in `SYSTEM_INVENTORY.md` §3.4.

