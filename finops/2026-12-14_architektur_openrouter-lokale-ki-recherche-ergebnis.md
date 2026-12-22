# OpenRouter + Local AI – Architecture, Research & Reorganization Result

| Field | Value |
| :--- | :--- |
| **As of** | 2026-12-14 |
| **Related to** | `2026-12-14_anforderungen_openrouter-lokale-ki.md` (formerly `00Wichtig/openrouter-lokale-ki-anforderungsplan.md`) |
| **Target system** | AMD Ryzen 7 7735U (8C/16T), Radeon 680M (RDNA2, gfx1035, iGPU/UMA), 64 GB RAM (61 GiB usable), Linux; VS Code runs as a **Flatpak** |
| **Data sources** | File-system audit of `00Wichtig` (43 files / 9 folders), OpenRouter docs (provider routing, model fallbacks, limits, ZDR, presets, latest resolution, FAQ), live catalog `GET /api/v1/models` (469 models, retrieved 2026-12-14), LiteLLM docs (reliability/fallbacks, OpenRouter provider) |
| **Companion files** | `config/litellm-config.yaml`, `config/ollama.env`, `scripts/bench_local.py`, `../../00_Meta/reorganize_00wichtig.py` |

> **Host facts consolidated (2026-12-20):** the hardware, GPU/backend and editor-sandbox
> findings of this dated research note are consolidated in `../SYSTEM_INVENTORY.md` §2.2,
> §2.4 and §3.5 — that file is the single source of truth; this note keeps the dated reasoning.

> **Note on reliability:** Prices and model IDs come from the live catalog of 2026-12-14 and change continuously (for DeepSeek, for example, prices depend on the time of day via `pricing.overrides`). Token/s figures for the local hardware are **physically derived estimates** (memory bandwidth ÷ active model size). They must be measured with `scripts/bench_local.py` in roadmap phase 1.

---

## 1. Management Summary

### 1.1 Brief conclusion

The existing requirements plan is **solid in substance regarding the task/tier classification** (7 task areas × 3 cost tiers). For reliable operation, however, it lacks four things:

1. **A single central entry point (gateway).** Today every tool (OpenCode, n8n, scripts, CINEHAUS AI module) would talk to OpenRouter, Ollama or LM Studio separately. Consequences: no uniform cost control, no fallbacks across the local ↔ cloud boundary and no central logging.
2. **Data classification & privacy routing.** The plan says nothing about *which data* is allowed to leave the machine. The CINEHAUS project contains customer data, secrets (`config.php`, `logindaten.txt`) and credentials. That is GDPR-relevant.
3. **Concrete, pinned model aliases.** "Budget / mid-tier / expensive" has so far only been described, not implemented technically.
4. **A hardware strategy that fits the iGPU.** The plan recommends dense 3B–14B models. On a bandwidth-limited iGPU with 64 GB RAM, **MoE models with approx. 3–4 B active parameters** (e.g. `gpt-oss-20b`, `qwen3-coder-30b-a3b`, `gemma-4-26b-a4b`) are clearly superior. They deliver the quality of a 20–30B model at roughly the speed of a 4B model.

### 1.2 Key decisions (recommendation)

| # | Decision | Rationale |
| :-- | :--- | :--- |
| E1 | **LiteLLM proxy** (Docker, `127.0.0.1:4000`) as the single gateway for all clients | OpenAI-compatible, local → cloud fallbacks, budgets per key, spend logs, caching; OpenRouter becomes *one* backend among several |
| E2 | **OpenRouter remains the only cloud backend** (no direct contract per provider required) | One invoice, cross-provider fallbacks, `provider.zdr` / `data_collection: deny` enforceable per request; no markups on inference prices, only a 5.5 % (min. $0.80) fee on card purchases |
| E3 | **Three data classes**: `C0 public`, `C1 internal`, `C2 confidential` → C2 **local only**, C1 only cloud with `zdr: true` + `data_collection: deny`, C0 unrestricted | Privacy is enforced technically (dedicated gateway keys with model whitelist) rather than merely by convention |
| E4 | **Local-first cascade**: `local → cloud-cheap → cloud-mid → cloud-heavy` with explicit escalation (not automatic to "expensive") | Cost model (Sec. 4.6, approx. 2,500 requests/month): approx. **$7/month** hybrid with prompt cache, versus approx. **$134** with a frontier model throughout (factor approx. 20) |
| E5 | **Local inference via Ollama (Vulkan backend)** as the default, llama.cpp `llama-server` for fine-tuning, LM Studio only as GUI/test bench; **no local vLLM** (requires a dedicated GPU, no sensible iGPU support) | The 680M is not officially supported by ROCm; Vulkan is the most stable path |
| E6 | **Model pinning**: production uses concrete slugs only (`deepseek/deepseek-v4.1-flash-1214`), `~…-latest` only in the experimental alias | `~latest` silently remaps parameters (reasoning effort) and is therefore not reproducible |
| E7 | **Observability**: LiteLLM spend logs (Postgres) + Langfuse (self-hosted, phase 3) | Cost, latency and quality measurable per task, as the basis for tier calibration |

### 1.3 Result of phase 1 (reorganization) – already implemented

- 43 files migrated into a **PARA structure with numeric prefixes** (`00_Meta`, `01_Projekte`, `02_Bereiche`, `03_Ressourcen`, `99_Archiv`); naming convention `YYYY-MM-DD_kategorie_thema.ext`.
- **Backup** before the migration: `/home/daniel/Schreibtisch/Dokumenet_Material/00Wichtig_backup_20261214-173602.tar.gz`. **Manifest old → new**: `00_Meta/migration/manifest_20261214-173602.csv`.
- **56 internal references** in 10 files adjusted automatically; re-check: 0 orphaned old references. Rollback tested in a copy (`diff -rq` reported "identical").

---

## 3. Detailed requirements & gap analysis

### 3.1 Functional requirements (derived from the plan and made more precise)

| ID | Requirement | Source in the plan | Acceptance criterion |
| :--- | :--- | :--- | :--- |
| FR-01 | Uniform OpenAI-compatible interface for all clients (OpenCode, n8n, Python/Bash, CINEHAUS AI module) | §1, §4 "tool assembly" | All clients use **one** `base_url` (`http://127.0.0.1:4000/v1`); switching local ↔ cloud requires only a different alias name |
| FR-02 | Three cost tiers + local tier as fixed aliases | §2, §5 phase 1 | Aliases `local-fast`, `local-coder`, `cloud-cheap`, `cloud-mid`, `cloud-heavy` exist and are pinned to concrete slugs |
| FR-03 | Task-based model selection for the 7 task areas | §2 table | Routing matrix (Sec. 4.5) is documented as the default alias per task and stored in prompt templates |
| FR-04 | Escalation from budget to expensive for complex cases | §5 phase 4 | Escalation is **explicit** (alias change or tag), *not* via error fallback; error fallbacks stay within the same or a cheaper tier |
| FR-05 | Agents with tool calls (OpenCode, n8n) | §2 no. 5, §5 phase 5 | Tool-calling models with `require_parameters: true`; JSON schema validation of every tool response |
| FR-06 | Local image generation (ComfyUI) as a pipeline step | §4 ComfyUI, §2 no. 7 | ComfyUI API (`:8188`) reachable via n8n; the local LLM is unloaded before the render step (VRAM/UMA conflict) |
| FR-07 | Integrate media providers (TTS/image/video) in a targeted way | §1, §3 | Separate aliases (`media-*`), separate from text aliases, with their own budget |
| FR-08 | Loop protection for agents | §4 point 4 | `max_iterations ≤ 5`, hard timeouts, abort on schema error × 2; additionally `max_tokens` and budget limit per key in the gateway |
| FR-09 | Local resource profiles (lean / balanced / hungry) | §4 profiles | Switchable by script (`OLLAMA_KEEP_ALIVE`, `OLLAMA_MAX_LOADED_MODELS`, `num_ctx`) |

### 3.2 Non-functional requirements

| ID | Category | Requirement | Metric / target |
| :--- | :--- | :--- | :--- |
| NFR-01 | Latency | Prompt interactive agent steps | TTFT ≤ 2 s (cloud-cheap), ≤ 5 s (local, warm); local cold start ≤ 30 s |
| NFR-02 | Local throughput | Usable speed | ≥ 15 tok/s output for `local-fast`/`local-coder` (MoE approx. 3B active), measured with `bench_local.py` |
| NFR-03 | Availability | Work continues despite the failure of one backend | Fallback chain with ≥ 2 targets per alias; Ollama down → cloud (C0/C1 only), OpenRouter down → local |
| NFR-04 | Cost | Predictable spending | Monthly budget $10 (gateway `max_budget`), OpenRouter key limit $15/month as a second line, warning at 80 % |
| NFR-05 | Privacy | GDPR-compliant processing | C2 data never leaves the machine (enforced technically via key whitelist); C1 only ZDR endpoints |
| NFR-06 | Reproducibility | Same input → comparable behaviour | Concrete slugs pinned, `temperature` fixed per template, prompt templates versioned in Git |
| NFR-07 | Observability | Cost/latency/errors visible per task | Every request carries `metadata.tags` (task, project); spend report per day/alias |
| NFR-08 | Security | Secrets protected, agents contained | No keys in `~/.bashrc`/repos; gateway only on `127.0.0.1`; OpenCode `bash: ask` |
| NFR-09 | Maintainability | Configuration as code | `litellm-config.yaml`, `ollama.env`, templates in Git; changes traceable via PR/commit |
| NFR-10 | Resources | Machine remains usable | Local AI uses ≤ 40 GB RAM; "lean" profile ≤ 12 GB |

### 3.3 Technical dependencies

| Component | Version / status (audit 2026-12-14) | Dependency / risk |
| :--- | :--- | :--- |
| Docker Engine + Compose v2 | **present on the host — verified 2026-12-22: Docker 29.1.3 + Compose 2.40.3**; not visible inside the VS Code Flatpak sandbox (`which docker` without a hit) – reachable via `flatpak-spawn --host docker …` | basis for LiteLLM, Postgres, Langfuse, n8n |
| Ollama | **not installed** (check on host) | Vulkan backend for Radeon 680M; alternatively ROCm with `HSA_OVERRIDE_GFX_VERSION=10.3.0` (unofficial) |
| `/dev/kfd`, `/dev/dri/renderD128` | **present** | prerequisite for ROCm or Vulkan GPU access; the user must be in the `render` and `video` groups |
| LM Studio | in the setup list | its own server `:1234`; competes with Ollama for UMA memory, never load both models in parallel |
| ComfyUI | planned (Pinokio) | `--lowvram`; PyTorch-ROCm on gfx1035 only with override |
| OpenRouter account | present (key in `~/.bashrc` according to the guide) | credits + key limit; move the key to the gateway |
| Python 3.14 + PyYAML | present | bench and helper scripts |
| CINEHAUS AI module | uses LM Studio `:1234` / Ollama `:11434` + `nomic-embed-text-v1.5` | switch to the gateway alias `local-embed` |

### 3.4 Security & privacy (GDPR)

**Data classification (new, binding):**

| Class | Examples | Permitted target | Technical enforcement |
| :--- | :--- | :--- | :--- |
| **C0 public** | Open-source code, documentation drafts, generic scripts, learning questions | local + any cloud alias | gateway key `sk-c0-*` → all aliases |
| **C1 internal** | Own project code (CINEHAUS without secrets), architecture, logs without personal data | local + cloud **only** with `provider.zdr: true` and `data_collection: "deny"` | gateway key `sk-c1-*` → only aliases with ZDR parameters |
| **C2 confidential** | Personal data (customers, bookings, emails), `config.php`, `.env`, `logindaten.txt`, DB dumps, credentials | **local only** | gateway key `sk-c2-*` → `models: [local-*]` (every cloud alias is rejected with 401); fallbacks local only |

**GDPR assessment:**

- **Art. 28 (processing on behalf) / Art. 44 ff. (third-country transfer):** OpenRouter is a US provider. The downstream providers are partly in the USA and partly in China (DeepSeek, Z.ai, Moonshot, MiniMax first-party providers). Anyone sending personal data to the cloud needs an AVV/DPA and standard contractual clauses **for every provider in the chain**. For private or single-developer use this is disproportionate. Therefore: **C2 stays local.**
- **Understanding ZDR correctly:** `zdr: true` restricts routing to endpoints without routine storage. According to the OpenRouter docs, "safety retention" endpoints are **allowed by default** for self-serve accounts. From 27 Oct 2026, every request (including ZDR) is additionally scanned for CSAM. → Select "**ZDR only**" in the [privacy settings](https://openrouter.ai/settings/privacy) so that safety-retention endpoints are excluded.
- **`data_collection: "deny"`** excludes providers that are allowed to store prompts or use them for training. This affects many **`:free` variants** in particular. → Use `:free` models only for C0.
- **Regional data residency** (EU in-region routing) is, according to the OpenRouter docs, available only in the business/enterprise plans. The auto router runs exclusively in the global region.
- **Logging in your own gateway** is itself processing: store LiteLLM spend logs without prompt content (`general_settings.disable_spend_logs: false`, but `litellm_settings.turn_off_message_logging: true`). Langfuse (phase 3) gets a retention period of 30 days.

**Security findings from the audit (existing documents):**

| Finding | File | Action |
| :--- | :--- | :--- |
| OpenRouter key via `echo 'export OPENROUTER_API_KEY=…' >> ~/.bashrc` | `03_Ressourcen/32_KI-Tools/…opencode…guide.md` §1.1 | key in `~/.config/ki-gateway/secrets.env` (chmod 600), only LiteLLM gets it; clients receive virtual gateway keys with a budget |
| OpenCode `"permission": {"bash": "allow", "edit": "allow"}` | ibid. §1.2 | `bash: "ask"`, `edit: "ask"` or allow-lists. An agent with unrestricted shell access and a cloud model is a prompt-injection risk (e.g. through prepared README files in third-party repos) |
| Postgres MCP with `dev:dev@localhost` | ibid. | only against a test database; never against the CINEHAUS production DB (C2) |
| Proxmox root/`admin` in plain text | archive `_SENSIBEL` | rotate the password, delete the file (Sec. 2.5) |

### 3.5 Cost factors

| Factor | Detail (as of 2026-12-14) | Impact |
| :--- | :--- | :--- |
| Inference price | Passed through without markup; range in the catalog: $0.036/M input (`glm-5.3-flash`) up to $8/$40 per M (`claude-fable-5.2`, `gpt-6.3-astra`) | Factor > 100 between the tiers. Routing discipline is the biggest cost lever |
| Credit purchase fee | 5.5 % (min. $0.80) per card, 5 % per crypto | Buy credits in $20–25 tranches (the minimum fee then no longer matters) |
| Output and reasoning tokens | Output costs 4 to 10 times as much as input; reasoning tokens are billed as output | `reasoning.effort: low` as the default, `high` only for `cloud-heavy` |
| Prompt caching | `input_cache_read` e.g. $0.003/M for DeepSeek V4.1 Flash (50× cheaper than input) | Keep stable system prompts + repo context **at the front** of the prompt so the cache hits |
| Time-of-day pricing | DeepSeek `pricing.overrides`: **double price** on weekdays 01–04 and 06–10 UTC | Schedule batch jobs (n8n night runs) outside these windows |
| `:batch` variants | e.g. `deepseek-v4.1-flash:batch` at $0.05/0.15 instead of $0.05/0.48 | For non-interactive mass jobs (documentation generation, classification) |
| Free models | 50 requests/day, ≥ $10 purchased credits → 1000 requests/day | C0 only, not as a production fallback |
| Local costs | Electricity: notebook under AI load approx. 35–45 W; 2 h/day ≈ 2.5 kWh/month ≈ **€0.80** | Negligible; the bottlenecks are time (tok/s) and quality |

### 3.6 Gap analysis & proposed solutions

| # | Gap in the original plan | Risk | Concrete proposed solution | Implementation (chapter / file) |
| :--- | :--- | :--- | :--- | :--- |
| L1 | **No gateway**: every tool talks directly to OpenRouter, Ollama or LM Studio | No overall view of budget, fallbacks or logging; key in every tool | LiteLLM proxy as the only `base_url` | 4.3, `config/litellm-config.yaml` |
| L2 | **No data classification** | GDPR violation, secret leak to the cloud | C0/C1/C2 + gateway keys with model whitelist; pre-call secret scanner | 3.4, 4.4 |
| L3 | **Error handling** mentioned only as "retry limits" | Infinite loops, duplicate costs, abort in the middle of a stream | Error class matrix (see below), `num_retries: 2`, exponential backoff, respect `Retry-After`, cooldown for failed deployments | 4.3, table below |
| L4 | **Rate limits** not addressed | 429 on `:free` (50/day), provider 429 | `:free` not as a fallback; leave OpenRouter provider fallback enabled (`allow_fallbacks: true`); gateway `rpm`/`tpm` per key | 4.3 |
| L5 | **No caching** | Identical prompts (lint, classification) are paid for multiple times | 2 levels: provider prompt cache (stable prefixes) + LiteLLM response cache (Redis, TTL 24 h, `temperature: 0` only) | 4.3, 4.7 |
| L6 | **Prompt management** only "create templates" | Sprawl, no versioning | Templates as files in Git (`prompts/<task>/<version>.md` with YAML frontmatter: alias, temperature, schema); optionally OpenRouter presets (`@preset/code-review`) for cloud-only | 4.8 |
| L7 | **Logging/observability** only "define logging" | No basis for tier calibration | LiteLLM spend logs → Postgres; `metadata.tags` per request; phase 3: Langfuse (OTel) | 4.3, 5 |
| L8 | **No model pinning strategy** | Silent behaviour drift through `~latest` | Production: concrete slugs; `exp-latest` alias for tests; monthly review | 4.5 |
| L9 | **Hardware strategy** relies on dense 3B–14B models | Underestimates the MoE advantage on UMA iGPUs | MoE with approx. 3–4 B active parameters as the default (`gpt-oss:20b`, `qwen3-coder:30b-a3b`, `gemma4:26b-a4b`) | 4.2 |
| L10 | **ROCm vs. Vulkan** left open ("ROCm, ZLUDA, DirectML") | Hours of driver troubleshooting | Linux: **Vulkan** (Ollama ≥ 0.12 `OLLAMA_VULKAN=1` or a llama.cpp Vulkan build); ROCm only with `HSA_OVERRIDE_GFX_VERSION=10.3.0`. ZLUDA/DirectML are Windows paths | 4.2, `config/ollama.env` |
| L11 | **UMA memory conflict** LLM ↔ ComfyUI solved only organizationally | OOM, system hangs | n8n workflow explicitly unloads the LLM (`keep_alive: 0`) before the ComfyUI call | 4.7 |
| L12 | **No quality gate / evaluation** | Unclear whether "budget" is sufficient | mini eval set (20 tasks per field) + `bench_local.py`; success rate ≥ 80 % → tier stays, otherwise escalate | 5 |
| L13 | **No cost monitoring with alerts** | Nasty surprise on the credit balance | OpenRouter key limit (monthly reset) + LiteLLM `max_budget`/`budget_duration` + weekly `GET /api/v1/key` check via n8n | 4.3, 4.9 |
| L14 | **Agent security** (shell permissions, prompt injection) missing | Data loss, exfiltration | `bash: ask`, sandbox (Docker Webtop from the guide), C2 repos only with a local agent | 3.4 |
| L15 | **Embedding model / RAG** only in the roadmap, not in the plan | CINEHAUS AI hangs directly on `:1234`/`:11434` | alias `local-embed` (`nomic-embed-text`) in the gateway, switch the CINEHAUS config to the gateway | 4.3 |
| L16 | **Streaming errors** (429 in the middle of a stream, `finish_reason: "error"`) not considered | Truncated answers are counted as success | clients check `finish_reason`; on `error` or `length` retry or continue | table below |
| L17 | **Backup/portability** of the configuration missing | Rebuild after a machine change | project folder = Git repo; `docker compose` + `.env.example` | 4.3 |

**Error class matrix (for gateway and clients):**

| HTTP / event | Cause (OpenRouter semantics) | Behaviour |
| :--- | :--- | :--- |
| `400` | invalid request (e.g. parameter not supported by the model) | **no** retry; log the error, fix the template |
| `401` / `403` | key invalid / budget guardrail reached | no retry; alert |
| `402` | credits or key limit exhausted | **no** cloud retry → fallback local only (C0/C1) or abort |
| `408` / timeout | provider slow | 1 retry, then fallback alias |
| `429` | rate limit OpenRouter (free) or provider | backoff according to `Retry-After`, otherwise 2ⁿ s (max. 2 retries), then fallback |
| `5xx` / `502` / `503` | provider down / no endpoint available | OpenRouter itself tries other providers; gateway: cooldown 60 s, fallback |
| stream: `finish_reason: "error"` | error after stream start | discard the partial answer, retry with fallback |
| `finish_reason: "length"` | `max_tokens` reached | continuation request or higher limit (only with agent budget reserve) |
| content policy | moderation (e.g. on moderated endpoints) | `content_policy_fallbacks` → different model of the **same** tier |
| context window exceeded | prompt too long | `context_window_fallbacks`: `local-*` (32k) → `cloud-cheap` (1M), C0/C1 only |

---

## 4. Technical research: hybrid AI architecture (OpenRouter & local)

### 4.1 Comparison of routing strategies

| Strategy | Description | Local | Privacy enforceable | Cost control | Fallback local ↔ cloud | Effort | Assessment |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **A. Client → OpenRouter directly** | Status quo in the OpenCode guide | ❌ | ⚠️ per request, individually in every tool | ⚠️ key limit only | ❌ | low | Single tests only |
| **B. OpenRouter auto router** (`openrouter/auto`, `openrouter/auto-code`) | OpenRouter selects the model + reasoning effort; `cost_tier`, `allowed_models`; no extra fee | ❌ | ✅ respects ZDR/guardrails | ⚠️ `cost_tier` + `max_price` | ❌ | very low | **Experimental alias**; not reproducible, global region only |
| **C. OpenRouter `models` array + `provider` object** | Model fallbacks + provider filter (`zdr`, `data_collection`, `sort`, `max_price`, `require_parameters`) | ❌ | ✅ | ✅ `max_price` | ❌ | low | **Building block** inside D |
| **D. LiteLLM proxy (self-hosted)** | One OpenAI-compatible endpoint; aliases → Ollama / LM Studio / OpenRouter; fallbacks, retries, cooldowns, budgets, virtual keys, cache, spend logs | ✅ | ✅ per key whitelist (C2 local only) | ✅ budget per key/period | ✅ | medium (1 Docker stack) | **Recommended** |
| **E. Custom routing logic in the client** | Router function in every script | ✅ | ⚠️ | ⚠️ | ✅ | high, distributed | Not recommended |
| **F. Local only** | Ollama / LM Studio | ✅ | ✅ maximum | ✅ $0 | – | low | Mandatory for C2 |

**Decision:** **D + C combined.** LiteLLM is the control plane (which alias, which data class, which budget). The OpenRouter parameters (`provider.zdr`, `data_collection`, `sort`, `max_price`) are stored **per alias, fixed in the gateway configuration**, so that no client can forget them. **B** is available as the alias `exp-auto-code` for comparison tests.

### 4.2 Local inference: engines, hardware, quantization

#### 4.2.1 Engines compared (Radeon 680M / Linux)

| Engine | GPU backend for 680M (gfx1035) | API | Strengths | Weaknesses | Role |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Ollama** | Vulkan (newer versions; depending on the version `OLLAMA_VULKAN=1`), ROCm only with `HSA_OVERRIDE_GFX_VERSION=10.3.0` (unofficial) | `:11434/v1` (OpenAI) + `/api/*` (with timing metrics) | Model management, `keep_alive`, natively supported by LiteLLM/n8n/OpenCode | Fewer tuning options | **Default backend** |
| **llama.cpp `llama-server`** | Vulkan (`-DGGML_VULKAN=ON`), mature | `:8080/v1` | Full control (`-ngl`, `--ctx-size`, `--cache-type-k q8_0`, speculative decoding) | One model per process; manual updates | **Tuning / benchmark reference** |
| **LM Studio** | Vulkan (llama.cpp runtime) | `:1234/v1` | GUI, model search | Hard to automate; second memory consumer | **Test bench**, legacy CINEHAUS integration |
| **vLLM** | ROCm only for official dGPUs/Instinct, **no iGPU** | OpenAI | Throughput, batching, AWQ/GPTQ/FP8 | **Not sensible on this hardware** | Only on a rented GPU (RunPod/Vast) |

**Hardware characteristic:** The 680M has no dedicated VRAM and instead uses system RAM (UMA): BIOS carve-out (typically 512 MB–8 GB) plus dynamic **GTT** (under Linux by default approx. 50 % of RAM, i.e. approx. 30 GB). More is possible via kernel parameters (depending on the kernel `amdgpu.gttsize` or `ttm.pages_limit`). Measure first, then tune.

#### 4.2.2 Performance estimate (bandwidth model)

Generation on UMA is **bandwidth-limited**: `tok/s ≈ effective bandwidth ÷ (active parameters × bytes/weight)`. Assumption: DDR5-4800 dual channel, 76.8 GB/s theoretical, **approx. 55–60 GB/s effective** (with LPDDR5-6400 about +25 %). **The values are estimates and must be measured with `scripts/bench_local.py`.**

| Model (Ollama tag) | Type | active / total | Quant | File ≈ | gen. tok/s | prefill tok/s | Suitability |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `qwen3:4b` | dense | 4 B | Q4_K_M | 2.6 GB | 18–22 | 250–400 | Classification, commit texts |
| `qwen3:8b` | dense | 8 B | Q4_K_M | 5 GB | 9–11 | 120–200 | overtaken by MoE |
| `qwen3:14b` | dense | 14 B | Q4_K_M | 9 GB | 5–6 | 70–110 | ❌ too slow for loops |
| **`gpt-oss:20b`** | **MoE** | **3.6 / 21 B** | MXFP4 | 13 GB | **15–25** | 150–300 | Reasoning, tool calling |
| **`qwen3-coder:30b`** (A3B) | **MoE** | **3.3 / 30.5 B** | Q4_K_M | 18.6 GB | **15–22** | 150–300 | **Code**, diffs, scripts |
| `qwen3:32b` | dense | 32 B | Q4_K_M | 20 GB | 2.5–3 | 30–50 | ❌ better in the cloud |
| `nomic-embed-text` | Embedding | 0.14 B | F16 | 0.3 GB | – | > 1000 | RAG / CINEHAUS |

**Consequences:**

1. **MoE instead of dense.** `qwen3-coder:30b` runs at roughly the speed of a 4B model but reaches nearly the quality of a 30B model. 64 GB RAM holds the *total* parameters; the bandwidth only has to cover the *active* ones. This corrects the plan's recommendation of "3B–14B dense".
2. **Prefill is the bottleneck for agents.** An agent step with a 20k token context needs locally **approx. 70–130 s to the first token**. → Agents with large contexts run in the cloud (C0/C1). Locally, short prompts (≤ 8k), the Ollama prefix cache and C2 remain.
3. **EXL2/EXL3, AWQ and GPTQ are CUDA or vLLM formats** and cannot be used on the 680M. → **GGUF only** (Q4_K_M standard, Q5_K_M/Q6_K for code, IQ4_XS as a compromise) plus MXFP4 for gpt-oss.
4. **Set the context explicitly.** KV cache of `qwen3-coder:30b` ≈ 96 KB/token (f16): 32k ≈ 3 GB, with `q8_0` KV ≈ 1.6 GB. Without an explicit `num_ctx`, Ollama **silently** truncates long prompts to the default value.

#### 4.2.3 Resource profiles (64 GB)

| Profile | Loaded | RAM for AI | Settings |
| :--- | :--- | :--- | :--- |
| **schonend** (lean) | `qwen3:4b` + `nomic-embed-text` | approx. 4 GB | `MAX_LOADED_MODELS=2`, `KEEP_ALIVE=5m`, `num_ctx=8192` |
| **ausgewogen** (balanced) | `qwen3-coder:30b` **or** `gpt-oss:20b` (+ embed) | approx. 22 GB | `MAX_LOADED_MODELS=2`, `KEEP_ALIVE=30m`, `num_ctx=32768`, `NUM_PARALLEL=1` |
| **hungrig** (resource-hungry) | one large model **or** ComfyUI (SDXL/Flux-schnell approx. 8–14 GB) | ≤ 40 GB | beforehand `ollama stop <model>`; ComfyUI `--lowvram` |

### 4.3 Hybrid gateway & fallback model

#### 4.3.1 Architecture diagram

```mermaid
flowchart LR
    subgraph Clients["Clients (127.0.0.1:4000/v1 only)"]
        OC["OpenCode / Hermes<br/>Key: sk-c0 / sk-c1"]
        N8N["n8n (Docker)<br/>Key: sk-c1"]
        PY["Python / Bash scripts<br/>Key: sk-c0"]
        CH["CINEHAUS AI module<br/>Key: sk-c2 (local only)"]
    end

    subgraph GW["LiteLLM Proxy :4000 (Docker)"]
        AUTH["Virtual keys<br/>model whitelist per data class<br/>budget / RPM per key"]
        ROUTER["Router<br/>aliases · retries · cooldown<br/>fallbacks · context_window_fallbacks"]
        CACHE[("Redis<br/>response cache")]
        DB[("Postgres<br/>keys · spend logs")]
        AUTH --> ROUTER
        ROUTER <--> CACHE
        ROUTER --> DB
    end

    subgraph LOCAL["Local · Ryzen 7 7735U · Radeon 680M (Vulkan) · 64 GB UMA"]
        OLL["Ollama :11434<br/>qwen3:4b · qwen3-coder:30b<br/>gpt-oss:20b · nomic-embed-text"]
        LMS["LM Studio :1234<br/>(optional / tests)"]
        COMFY["ComfyUI :8188<br/>(not via gateway)"]
    end

    subgraph CLOUD["OpenRouter (US) · provider.zdr / data_collection=deny"]
        CHEAP["cloud-cheap<br/>DeepSeek V4.1 Flash · GLM-5.3 Flash"]
        MID["cloud-mid<br/>DeepSeek V4 Pro · Claude Haiku 5.5"]
        HEAVY["cloud-heavy<br/>Claude Sonnet 5.5 · GPT-6.2 Sol"]
        AUTO["exp-auto-code<br/>openrouter/auto-code"]
    end

    OC & N8N & PY & CH --> AUTH
    ROUTER -->|"C0/C1/C2"| OLL
    ROUTER -.->|optional| LMS
    ROUTER -->|"C0/C1 only"| CHEAP
    ROUTER -->|"C0/C1 only"| MID
    ROUTER -->|"C0/C1 only · explicit"| HEAVY
    ROUTER -.->|"C0 only"| AUTO
    N8N -->|"HTTP · after keep_alive=0"| COMFY

    OLL -. "error / context too large (C0/C1)" .-> CHEAP
    CHEAP -. "5xx / 429" .-> MID
    CHEAP -. "OpenRouter down / 402" .-> OLL
```

#### 4.3.2 Routing rules (decision logic)

```mermaid
flowchart TD
    A[Request] --> B{Data class<br/>via gateway key}
    B -->|C2 confidential| L[local-* only<br/>fallback local only]
    B -->|C0 / C1| C{Prompt > 24k tokens<br/>or agent with repo context?}
    C -->|yes| D[cloud-cheap]
    C -->|no| E{Task marked 'local'<br/>in the routing matrix?}
    E -->|yes| F[local-fast / local-coder]
    E -->|no| D
    F -->|error / timeout / context| D
    D -->|quality insufficient<br/>explicit escalation| G[cloud-mid]
    G -->|explicit escalation| H[cloud-heavy]
    D -->|5xx / 429| G2[cloud-cheap-alt → cloud-mid]
    D -->|402 credits empty| F
```

**Principles:**

1. **Error fallback ≠ quality escalation.** Fallbacks on errors switch to an *equivalent* or *cheaper* tier. Moving to `cloud-heavy` happens only **explicitly** via alias, so that an outage never becomes a cost trap.
2. **Two fallback levels complement each other:** OpenRouter automatically switches the provider within a model (`allow_fallbacks: true`, default). LiteLLM switches between models or aliases and between local and cloud. Do **not** additionally set the OpenRouter `models` parameter (server-side model fallback), otherwise duplicated, hard-to-follow chains arise.
3. **Data class before cost:** a C2 key only knows `local-*` (whitelist). If Ollama fails, the client gets an error but **never** a cloud answer.

#### 4.3.3 Gateway configuration (excerpt from `config/litellm-config.yaml`)

The complete file is at `01_Projekte/ki-hybrid-gateway/config/litellm-config.yaml`. It was validated with PyYAML: 12 aliases, ZDR on all `cloud-*`, all fallback targets exist, no automatic path to `cloud-heavy`. Key sections:

```yaml
model_list:
  - model_name: local-coder
    litellm_params:
      model: ollama_chat/qwen3-coder:30b
      api_base: os.environ/OLLAMA_API_BASE
      num_ctx: 32768          # explicit! otherwise silent truncation
      keep_alive: 30m
      timeout: 300            # local prefill of large prompts takes time

  - model_name: cloud-cheap
    litellm_params:
      model: openrouter/deepseek/deepseek-v4.1-flash-1214
      api_key: os.environ/OPENROUTER_API_KEY
      extra_body: &or_private          # YAML anchor -> all cloud-* aliases
        provider:
          zdr: true
          data_collection: deny
          allow_fallbacks: true        # OpenRouter provider fallback within the model
          require_parameters: true     # only providers that support tools/response_format

router_settings:
  num_retries: 2
  allowed_fails: 3
  cooldown_time: 60
  fallbacks:                           # never automatically to cloud-heavy
    - local-coder:  [cloud-cheap]
    - cloud-cheap:  [cloud-cheap-alt, local-coder]
    - cloud-mid:    [cloud-mid-alt, cloud-cheap]
    - cloud-heavy:  [cloud-heavy-alt, cloud-mid]
  context_window_fallbacks:
    - local-coder: [cloud-cheap]

litellm_settings:
  turn_off_message_logging: true       # GDPR: no content in logs
  cache: true
  cache_params: { type: redis, host: os.environ/REDIS_HOST, port: 6379, ttl: 86400 }

general_settings:
  master_key: os.environ/LITELLM_MASTER_KEY
  database_url: os.environ/DATABASE_URL
  enforce_fallback_budget: true
```

**Equivalent raw request to OpenRouter** (debugging without the gateway):

```bash
curl -s https://openrouter.ai/api/v1/chat/completions \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" -H "Content-Type: application/json" \
  -d '{
    "model": "deepseek/deepseek-v4.1-flash-1214",
    "messages": [{"role": "user", "content": "Explain set -euo pipefail in 3 sentences."}],
    "provider": { "zdr": true, "data_collection": "deny", "require_parameters": true,
                  "sort": "price", "max_price": { "prompt": 0.5, "completion": 2 } },
    "reasoning": { "effort": "low" },
    "max_tokens": 400
  }' | jq '{model, provider, usage}'
```

#### 4.3.4 Operations: Docker stack, profiles, keys

```bash
cd /home/daniel/Schreibtisch/Dokumenet_Material/00Wichtig/01_Projekte/ki-hybrid-gateway
# 1) Ollama (host, native) + models
curl -fsSL https://ollama.com/install.sh | sh
sudo usermod -aG render,video "$USER"              # GPU access, then log in again
./scripts/ollama_profile.sh ausgewogen             # systemd override from config/ollama.env
ollama pull qwen3:4b && ollama pull qwen3-coder:30b && ollama pull gpt-oss:20b && ollama pull nomic-embed-text
journalctl -u ollama -b | grep -iE 'vulkan|gpu|offload'   # is the GPU really active?

# 2) Gateway
cd config && cp .env.example .env && chmod 600 .env && ${EDITOR:-nano} .env
docker compose up -d && docker compose ps
cd .. && ./scripts/create_keys.sh                  # keys C0/C1/C2 -> KeePassXC

# 3) Smoke test
curl -s http://127.0.0.1:4000/v1/chat/completions -H "Authorization: Bearer $KEY_C1" \
  -H "Content-Type: application/json" \
  -d '{"model":"local-fast","messages":[{"role":"user","content":"ping"}]}' | jq .choices[0].message.content
```

On networking in the Compose file: LiteLLM runs with `network_mode: host` and `--host 127.0.0.1`. Ollama listens only on `127.0.0.1`; a bridge container would **not** reach it via `host.docker.internal`. The alternative `OLLAMA_HOST=0.0.0.0` would expose Ollama to the LAN without authentication. Postgres and Redis are likewise published only on `127.0.0.1`.

#### 4.3.5 Fallback test (mandatory before productive operation)

```bash
sudo systemctl stop ollama
# C1 key: local-coder must fall back to cloud-cheap (check headers)
curl -si http://127.0.0.1:4000/v1/chat/completions -H "Authorization: Bearer $KEY_C1" \
  -H "Content-Type: application/json" -d '{"model":"local-coder","messages":[{"role":"user","content":"ping"}]}' \
  | grep -iE 'x-litellm-(model-group|attempted-fallbacks)|"model"'
# C2 key: MUST end with an error (no cloud fallback!)
curl -si http://127.0.0.1:4000/v1/chat/completions -H "Authorization: Bearer $KEY_C2" \
  -H "Content-Type: application/json" -d '{"model":"local-coder","messages":[{"role":"user","content":"ping"}]}' | head -1
sudo systemctl start ollama
```

> **Verification obligation:** how strictly LiteLLM enforces a key's model whitelist on fallbacks depends on the version (docs section "Enforce Key Model Access on Fallbacks"). The C2 test is therefore an **acceptance criterion**. If it fails, C2 gets its **own LiteLLM instance** (second config without `cloud-*`, port 4001). That costs about 5 minutes and gives a hard guarantee.

### 4.4 Privacy enforcement in detail (defense in depth)

| Level | Mechanism | Protects against |
| :--- | :--- | :--- |
| 1. Key → data class | Virtual keys `c0/c1/c2` with `models` whitelist (`scripts/create_keys.sh`) | Accidental cloud use for C2 |
| 2. Alias → provider policy | `provider.zdr: true`, `data_collection: deny` fixed per `cloud-*` | Providers that store or train |
| 3. Account | OpenRouter privacy settings "ZDR only", training opt-out, key limit with monthly reset | Misconfiguration in the gateway |
| 4. Content checks (phase 2) | Pre-call hook in the gateway: regex for `sk-or-v1-`, `-----BEGIN`, `password\s*=`, IBAN, email → block | Secrets/PII in C1 prompts |
| 5. Client | OpenCode exclusions for `config.php`, `.env`, `logindaten.txt`, `*.sql`; `bash: ask` | Agent reads secrets into the context |

### 4.5 Model catalog & routing matrix

#### 4.5.1 Concrete alias assignment (prices: live catalog 2026-12-14, USD per 1M tokens)

| Alias | Model (slug, pinned) | Input | Output | Context | Tools | ZDR endpoints (excerpt) | Use |
| :--- | :--- | ---: | ---: | ---: | :---: | :--- | :--- |
| `local-fast` | Ollama `qwen3:4b` | 0 | 0 | 8k (set) | ✅ | local | Classification, commit texts, routing pre-stage |
| `local-coder` | Ollama `qwen3-coder:30b` (A3B) | 0 | 0 | 32k | ✅ | local | C2 code, short scripts, diffs |
| `local-reason` | Ollama `gpt-oss:20b` | 0 | 0 | 32k | ✅ | local | C2 planning, JSON/tool calling |
| `cloud-cheap` | `deepseek/deepseek-v4.1-flash-1214` | 0.15¹ | 0.60¹ | 1 M | ✅ | Relace, Cloudflare, Inferact | **Default** for reviews, agents, code |
| `cloud-cheap-alt` | `z-ai/glm-5.3-flash` | 0.074 | 0.24 | 1 M | ✅ | Fireworks, Together, Nebius … | Fallback / mass jobs |
| `cloud-mid` | `deepseek/deepseek-v4-pro-0813` | 0.55 | 2.00 | 1 M | ✅ | DeepInfra, Parasail, Nebius … | Specs, cross-module plans |
| `cloud-mid-alt` | `anthropic/claude-haiku-5.5` | 0.10 | 0.50 | 1 M | ✅ | Google Vertex, Bedrock | Structured changes, tool loops |
| `cloud-heavy` | `anthropic/claude-sonnet-5.5` | 2.00 | 10.00 | 1 M | ✅ | Google Vertex, Bedrock | In-depth audits, system-wide refactorings |
| `cloud-heavy-alt` | `openai/gpt-6.2-sol` | 2.00 | 10.00 | 1.05 M | ✅ | OpenAI, Azure | Second opinion on architecture decisions |
| `exp-auto-code` | `openrouter/auto-code` | variable | variable | – | ✅ | respects ZDR | A/B comparison against the matrix (C0 only) |
| `exp-free` | `z-ai/glm-5.3:free` | 0 | 0 | 1 M | ✅ | ⚠️ provider may log | C0 experiments only (50 or 1000 req/day) |

¹ DeepSeek V4.1 Flash 1214 has **time-of-day-dependent prices**: on weekdays 01–04 and 06–10 UTC it costs $0.30/1.20. Cache read $0.003/M.
**Deliberately not chosen as the default:** `claude-opus-5.5` ($4/20) and `claude-fable-5.2` / `gpt-6.3-astra` ($8/40). They are twice to four times as expensive as `cloud-heavy` and are intended only for exceptional cases via direct slug. `~…-latest` aliases are not reproducible (Sec. 1.2 E6).

**Maintenance:** once a month, run `scripts/bench_local.py --gateway …` against the aliases and check the catalog:

```bash
curl -s https://openrouter.ai/api/v1/models | jq -r '.data[] | select(.id|test("deepseek-v4|glm-5.3-flash|claude-(haiku|sonnet)-5")) |
  "\(.id)\t\(.pricing.prompt|tonumber*1e6)\t\(.pricing.completion|tonumber*1e6)\t\(.context_length)"' | column -t
curl -s https://openrouter.ai/api/v1/endpoints/zdr | jq -r '.data[].model_id' | sort -u | grep -E 'deepseek-v4|glm-5.3|claude'
```

#### 4.5.2 Routing matrix: task areas 1–7 × tier (operationally replaces plan §2)

| No. | Task | Default alias | Escalation (explicit) | Local mandatory for C2 | `temperature` | Special notes |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| 1 | Code review & audit planning | `cloud-cheap` (lint/diff: `local-fast`) | `cloud-mid` → `cloud-heavy` (security/race conditions) | `local-coder` | 0.1 | diff + affected files in stable order (cache) |
| 2 | Design review & change planning | `cloud-cheap` | `cloud-mid` (cross-module), `cloud-heavy` (breaking changes) | `local-reason` | 0.2 | output as a JSON impact list (schema) |
| 3 | Feature planning | `cloud-mid` | `cloud-heavy` (E2E architecture, trade-off matrix) | `local-reason` | 0.4 | user stories where applicable on `local-fast` |
| 4 | Code from plan + docs | `cloud-cheap` (boilerplate/README: `local-coder`) | `cloud-mid` | `local-coder` | 0.2 | generate tests as well, run them in the agent loop |
| 5 | Agents (OpenCode/n8n) | `cloud-cheap` | `cloud-mid-alt` (tool-loop stability) | `local-coder` (short contexts) | 0.0–0.2 | `max_iterations ≤ 5`, `require_parameters: true` |
| 6 | Config/scripts (Bash, PS, Python) | `local-coder` | `cloud-cheap` → `cloud-mid` (security hardening) | `local-coder` | 0.1 | `shellcheck`/`ruff` as success condition |
| 7 | Tool orchestration (Ollama/LM Studio/ComfyUI) | `local-reason` (prompt planning) | `cloud-cheap` | `local-reason` | 0.3 | unload LLM before ComfyUI (4.7) |

### 4.6 Cost model: local vs. OpenRouter (monthly calculation)

Assumptions for an active single developer: approx. 2,500 requests/month, prices see 4.5.1 (DeepSeek at the standard price), 60 % cache hits on input for agents and reviews (stable prefix). Calculated with a reproducible Python script, results rounded.

| Task | Requests | Ø in / out tokens | Local share | Tier | **Hybrid** | without cache | all `cloud-heavy` |
| :--- | ---: | :--- | ---: | :--- | ---: | ---: | ---: |
| Lint/diff/commit (1, 6 simple) | 600 | 3k / 0.4k | 80 % | cheap | $0.08 | $0.08 | $6.00 |
| Code review/PR (1, 2) | 120 | 25k / 2k | 0 % | cheap | $0.33 | $0.59 | $8.40 |
| Feature plan/spec (3) | 40 | 15k / 3k | 0 % | mid | $0.57 | $0.57 | $2.40 |
| Code + docs (4) | 200 | 20k / 3k | 20 % | cheap | $0.77 | $0.77 | $14.00 |
| Agent steps (5, 7) | 1,500 | 30k / 0.8k | 0 % | cheap | $3.50 | $7.47 | $102.00 |
| In-depth audit (1, 3 expensive) | 8 | 60k / 6k | 0 % | heavy | $1.44 | $1.44 | $1.44 |
| **Total** | **2,468** | | | | **$6.69** (+5.5 % fee = **$7.06**) | $10.92 | **$134.24** |

**Insights:**

- **Agent steps account for about 52 % of the cost.** Prompt caching (stable system prompt plus repo context at the front, variable parts at the end) halves this item. That is the biggest single lever after the tier choice.
- **Local saves little in euro terms** (approx. $0.30/month for the lint share), because `cloud-cheap` is extremely cheap. **Local is worthwhile because of privacy (C2), offline capability and free-tier independence, not because of cost.** This insight corrects the plan's implicit assumption that local is primarily a cost-saving tool.
- **Hardware upgrade vs. API:** a dedicated GPU solution (e.g. an eGPU with 24 GB or a mini PC with large UMA memory) for approx. €1,000–2,000 does **not** amortize at approx. $7/month API cost (over 10 years). It is only worthwhile if large amounts of C2 data must be processed.
- **Budget recommendation:** total gateway budget $12/30 days (C1 $8, C0 $4), OpenRouter key limit $15/month as a second line, warning at 80 %.

### 4.7 Caching, media pipeline & loop protection

**Caching strategy (two levels):**

| Level | Where | Effective when | Rule |
| :--- | :--- | :--- | :--- |
| Provider prompt cache | OpenRouter/provider (automatic for DeepSeek/Gemini/OpenAI; Anthropic automatically via OpenRouter) | Same prefix in quick succession | Prompt structure: `[system prompt][project rules][repo context sorted][task]`, i.e. put variable parts at the end |
| Gateway response cache | LiteLLM + Redis (TTL 24 h) | Identical request (lint, classification, embeddings) | Only with `temperature: 0`; exempt agent requests with `cache: {"no-cache": true}` (request parameter) |
| Ollama prefix cache | local (KV cache persists with `keep_alive`) | Follow-up requests with the same prefix | `OLLAMA_NUM_PARALLEL=1` so the cache is not shared |

**ComfyUI pipeline with UMA protection (n8n or Bash logic):**

```bash
# 1) plan the prompt (local), 2) unload the LLM immediately, 3) render, 4) review
PLAN=$(curl -s http://127.0.0.1:4000/v1/chat/completions -H "Authorization: Bearer $KEY_C1" -H 'Content-Type: application/json' \
  -d '{"model":"local-reason","temperature":0.3,"response_format":{"type":"json_object"},
       "messages":[{"role":"user","content":"Generate JSON {positive, negative, steps<=25, width<=1024, height<=1024} for: movie poster, retro style"}]}'
  | jq -r .choices[0].message.content)
curl -s http://127.0.0.1:11434/api/generate -d '{"model":"gpt-oss:20b","keep_alive":0}' >/dev/null   # free UMA
# ComfyUI: fill the workflow JSON (API format) with $PLAN and send it to /prompt
jq --argjson p "$PLAN" '.["6"].inputs.text=$p.positive | .["7"].inputs.text=$p.negative' workflow_api.json \
  | jq '{prompt: .}' | curl -s -X POST http://127.0.0.1:8188/prompt -H 'Content-Type: application/json' -d @-
```

**Loop protection (binding for items 5 and 7):**

```yaml
# agent-policy.yaml – applies to n8n/Python agents (OpenCode: equivalent settings)
max_iterations: 5            # tool loop rounds
max_wall_time_s: 600
max_tokens_per_run: 60000    # sum of in+out across all steps
on_schema_error: { retry: 1, then: abort }
success_when: ["tests_passed", "json_schema_valid"]
abort_when: ["same_tool_same_args_twice", "finish_reason in [error, content_filter]"]
escalate_to: cloud-mid       # only after an abort and with human confirmation
```

### 4.8 Prompt management & client integration

**Template structure (versioned in Git):**

```text
01_Projekte/ki-hybrid-gateway/prompts/
├── 01_code-review/v1.md
├── 02_aenderungsplan/v1.md
├── 03_feature-spec/v1.md
├── 04_code-doku/v1.md
├── 05_agent-system/v1.md
└── 06_skript/v1.md
```

```markdown
---
id: 01_code-review
version: 1
alias: cloud-cheap            # default; escalation: cloud-mid -> cloud-heavy
datenklasse_min: C1           # C2 content -> alias local-coder
temperature: 0.1
max_tokens: 2500
response_schema: schemas/review.json
---
You are a senior reviewer. Check the diff for: logic errors, security vulnerabilities (OWASP),
missing tests, performance. Respond as JSON per schema. No prose outside the JSON.
## Project rules
{{projektregeln}}            # stable -> prompt cache
## Diff
{{diff}}                      # variable -> at the end
```

**Connecting OpenCode to the gateway** (replaces the direct OpenRouter configuration from the guide; schema according to the current OpenCode docs `providers` + `package` + `settings.baseURL`. Compare field names with `opencode --version` or the docs before use, since the schema changed between V1 and V2):

```jsonc
// ~/.config/opencode/opencode.jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "model": "gateway/cloud-cheap",
  "providers": {
    "gateway": {
      "name": "AI Hybrid Gateway",
      "env": ["KI_GATEWAY_KEY"],                     // C1 key from create_keys.sh
      "package": "@opencode/ai/providers/openai-compatible",
      "settings": { "baseURL": "http://127.0.0.1:4000/v1" },
      "models": {
        "local-coder": { "name": "Local · Qwen3-Coder 30B" },
        "cloud-cheap": { "name": "Cloud · DeepSeek V4.1 Flash" },
        "cloud-mid":   { "name": "Cloud · DeepSeek V4 Pro" },
        "cloud-heavy": { "name": "Cloud · Claude Sonnet 5.5 (expensive!)" }
      }
    }
  },
  "permission": { "bash": "ask", "edit": "ask" }   // instead of "allow" (Sec. 3.4)
}
```

**n8n / Python / CINEHAUS:** OpenAI credential or client with `base_url=http://127.0.0.1:4000/v1` and the matching key. For CINEHAUS: embeddings via `local-embed` and the **C2 key**. That is the only change required in Administration → AI (`ki_embedding_modell = local-embed`, URL to `:4000`).

```python
from openai import OpenAI
client = OpenAI(base_url="http://127.0.0.1:4000/v1", api_key=os.environ["KI_GATEWAY_KEY"])
r = client.chat.completions.create(
    model="cloud-cheap", temperature=0.1,
    messages=[{"role": "user", "content": "…"}],
    extra_body={"metadata": {"tags": ["aufgabe:01_code-review", "projekt:cinehaus"]}},  # -> spend report
)
if r.choices[0].finish_reason in ("length", "error"):
    ...  # error class matrix Sec. 3.6
```

### 4.9 Observability & cost monitoring

| Signal | Source | Evaluation |
| :--- | :--- | :--- |
| Cost per alias/day/key | LiteLLM spend logs (Postgres) – UI at `http://127.0.0.1:4000/ui` | weekly; target: `cloud-heavy` < 25 % of the cost |
| Fallback frequency | response header `x-litellm-attempted-fallbacks`, spend logs | > 5 % → check the primary model or provider |
| Latency (TTFT, total) | LiteLLM metrics / Langfuse (phase 3) | NFR-01 |
| Credit balance | `GET https://openrouter.ai/api/v1/key` (`limit_remaining`) | n8n cron daily → email/Telegram if < 20 % |
| Local performance | `scripts/bench_local.py` (CSV) | re-measure after Ollama/driver updates |
| Quality | eval set (20 tasks per field), success rate per alias | monthly; < 80 % → raise the task's default alias |

```bash
# Credit check (for n8n "Execute Command" or cron)
curl -s https://openrouter.ai/api/v1/key -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  | jq '{label: .data.label, limit: .data.limit, rest: .data.limit_remaining, reset: .data.limit_reset}'
```

---

## 5. Concrete implementation & roadmap plan

The roadmap consolidates the five plan phases into **three prioritized phases** (original phases in parentheses in each case).

```mermaid
gantt
    title AI Hybrid Gateway – roadmap (from 2026-12-15)
    dateFormat  YYYY-MM-DD
    axisFormat  %d.%m.
    section Phase 1 · Foundation & security
    Immediate security measures             :crit, p1a, 2026-12-15, 1d
    Harden OpenRouter account               :p1b, after p1a, 1d
    Ollama + Vulkan + benchmarks            :p1c, after p1a, 3d
    LiteLLM stack + keys + fallback test    :crit, p1d, after p1c, 3d
    section Phase 2 · Standardization
    Switch clients (OpenCode, CINEHAUS)     :p2a, after p1d, 3d
    Prompt templates 1-4, 6 + schemas       :p2b, after p1d, 5d
    Secret guardrail + eval set             :p2c, after p2b, 4d
    section Phase 3 · Agents & observability
    n8n agents + loop policy                :p3a, after p2c, 5d
    ComfyUI pipeline                        :p3b, after p3a, 3d
    Langfuse + monthly review               :p3c, after p3a, 4d
```

### Phase 1 – Foundation & security (week 1) · **MUST** · (plan phases 1 + 2)

| # | Task | Result / acceptance | Effort |
| :--- | :--- | :--- | :--- |
| 1.1 | 🔴 Rotate the Proxmox root password, store it in KeePassXC; `shred -u 99_Archiv/_SENSIBEL/*` | plain-text file gone, login with the new password ok | 15 min |
| 1.2 | Remove the OpenRouter key from `~/.bashrc` and **rotate** it; place the new key only in `config/.env` | `grep -r sk-or-v1 ~` finds only `config/.env` | 15 min |
| 1.3 | OpenRouter: privacy "ZDR only" + training opt-out; key limit $15/month; $20 credits (≥ $10 → 1000 free requests/day) | `GET /api/v1/key` shows the limit + reset | 15 min |
| 1.4 | Ollama natively, groups `render`/`video`, `scripts/ollama_profile.sh ausgewogen`, pull models | `journalctl -u ollama` shows the Vulkan GPU; `ollama ps` shows a high GPU share | 1–2 h |
| 1.5 | `scripts/bench_local.py --models qwen3:4b qwen3-coder:30b gpt-oss:20b` (8k and 32k) | CSV; NFR-02 (≥ 15 tok/s MoE) met, otherwise correct table 4.2.2 and compare Vulkan vs. ROCm | 1 h |
| 1.6 | LiteLLM stack: `.env`, `docker compose up -d`, `scripts/create_keys.sh` | `/health/liveliness` ok, 3 keys present | 1 h |
| 1.7 | **Fallback test** (4.3.5) | C1 falls back to the cloud, **C2 returns an error** (acceptance criterion) | 30 min |

### Phase 2 – Standardization (week 2–3) · **SHOULD** · (plan phase 4, parts of 3)

| # | Task | Result / acceptance | Effort |
| :--- | :--- | :--- | :--- |
| 2.1 | Switch OpenCode to the gateway (4.8), `permission: ask`, exclude secret files | session via `gateway/cloud-cheap`; spend visible in the LiteLLM UI | 1 h |
| 2.2 | CINEHAUS AI to `local-embed` + C2 key | embedding rebuild ok; no cloud request in the spend log | 1 h |
| 2.3 | Prompt templates fields 1, 2, 3, 4, 6 + JSON schemas | `prompts/*/v1.md` in Git | 1 day |
| 2.4 | Secret/PII guardrail as a pre-call hook (regex from 4.4) | a prompt with `sk-or-v1-…` is blocked | 0.5 day |
| 2.5 | Eval set (10–20 real tasks per field) against `local-*`, `cloud-cheap`, `cloud-mid`, `exp-auto-code` | success rate × cost × latency → matrix 4.5.2 confirmed or adjusted | 1 day |
| 2.6 | Project folder as a Git repo, pin the LiteLLM image tag | reproducible start | 30 min |

### Phase 3 – Agents, media & observability (week 4–6) · **MAY** · (plan phases 3 + 5)

| # | Task | Result / acceptance | Effort |
| :--- | :--- | :--- | :--- |
| 3.1 | n8n (Docker, `127.0.0.1:5678`), OpenAI credential → gateway (C1); agent policy (4.7) as a sub-workflow | example agent stops after ≤ 5 iterations | 1–2 days |
| 3.2 | ComfyUI (`--lowvram`) + "plan → unload → render → review" pipeline | SDXL 1024² without OOM; times documented | 1 day |
| 3.3 | Langfuse self-hosted + `callbacks: ["langfuse"]`, retention 30 days | traces with latency/cost, without content | 0.5 day |
| 3.4 | n8n cron: credit check daily, spend report weekly | notification when remaining budget < 20 % | 2 h |
| 3.5 | Monthly review: catalog/ZDR check, benchmarks, eval, pinning | changelog entry in the project folder | 1 h/month |

### Risks & countermeasures

| Risk | Likelihood | Impact | Countermeasure |
| :--- | :---: | :---: | :--- |
| Vulkan/ROCm unstable or slow on the 680M | medium | medium | llama.cpp Vulkan as reference; CPU fallback for MoE still usable on 8C/16T; otherwise more `cloud-cheap` |
| Fallback bypasses the key whitelist | low–medium | **high** (C2 leak) | acceptance test 1.7; if necessary a separate C2 instance |
| Slug disappears / price changes | high | low | legacy alias per tier; monthly review |
| Provider loses ZDR status | medium | medium | `zdr: true` filters automatically; error → fallback alias |
| Cost explosion through an agent loop | medium | medium | `max_iterations`, token budget per run, key budget, OpenRouter key limit |
| Docker/Ollama not visible in Flatpak VS Code | high | low | use a host terminal or `flatpak-spawn --host` |

---

## Appendix A – Generated & changed files

| Path (relative to `00Wichtig/`) | Purpose | Verification |
| :--- | :--- | :--- |
| `00_Meta/reorganize_00wichtig.py` | migration script (dry run/apply/restore) | ✅ executed; apply + restore + `diff -rq` in a copy |
| `00_Meta/migration/manifest_20261214-173602.csv` | old → new (43 lines) | ✅ |
| `../00Wichtig_backup_20261214-173602.tar.gz` | full backup before the migration | ✅ |
| `01_Projekte/ki-hybrid-gateway/2026-12-14_architektur_openrouter-lokale-ki-recherche-ergebnis.md` | this document | ✅ |
| `01_Projekte/ki-hybrid-gateway/config/litellm-config.yaml` | gateway (12 aliases) | ✅ YAML + consistency check |
| `01_Projekte/ki-hybrid-gateway/config/docker-compose.yml` | LiteLLM + Postgres + Redis (127.0.0.1 only) | ✅ YAML |
| `01_Projekte/ki-hybrid-gateway/config/.env.example`, `.gitignore` | secret template, git exclusion | ✅ |
| `01_Projekte/ki-hybrid-gateway/config/ollama.env` | Ollama profiles | ✅ override generation tested |
| `01_Projekte/ki-hybrid-gateway/scripts/ollama_profile.sh` | profile switching | ✅ `bash -n` |
| `01_Projekte/ki-hybrid-gateway/scripts/create_keys.sh` | virtual keys C0/C1/C2 | ✅ `bash -n`, JSON build tested |
| `01_Projekte/ki-hybrid-gateway/scripts/bench_local.py` | local/gateway benchmark → CSV | ✅ `py_compile`, `--help` |

**Not tested live** (as of 2026-12-14: neither Ollama nor Docker was available in the VS Code Flatpak sandbox; **update 2026-12-22: host Docker 29.1.3 + Compose 2.40.3 verified reachable via `flatpak-spawn --host docker`**, Ollama still unverified): starting the LiteLLM stack, real benchmarks, the fallback test and `create_keys.sh` against a running instance. These steps are defined as acceptance points in roadmap phase 1 (1.4–1.7).

## Appendix B – Sources (retrieved 2026-12-14)

- OpenRouter: provider routing – <https://openrouter.ai/docs/features/provider-routing>
- OpenRouter: model fallbacks – <https://openrouter.ai/docs/guides/routing/model-fallbacks>
- OpenRouter: auto router – <https://openrouter.ai/docs/features/model-routing>
- OpenRouter: limits (402/403/429, `GET /api/v1/key`, mid-stream errors) – <https://openrouter.ai/docs/api-reference/limits>
- OpenRouter: zero data retention (safety retention, CSAM screening from 27 Oct 2026) – <https://openrouter.ai/docs/guides/privacy/zdr>
- OpenRouter: presets, latest model resolution – <https://openrouter.ai/docs/guides/features/presets>, <https://openrouter.ai/docs/guides/features/latest-resolution>
- OpenRouter: FAQ (fees 5.5 % / min. $0.80; free limits 50 or 1000 per day) – <https://openrouter.ai/docs/faq>
- OpenRouter live API: `GET /api/v1/models` (469 models), `GET /api/v1/endpoints/zdr` (1067 endpoints)
- LiteLLM: fallbacks/reliability – <https://docs.litellm.ai/docs/proxy/reliability>; OpenRouter/Ollama providers – <https://docs.litellm.ai/docs/providers/openrouter>, <https://docs.litellm.ai/docs/providers/ollama>
- OpenCode: providers – <https://opencode.ai/docs/providers/>
- Local system audit: `lspci` (Rembrandt Radeon 660M/680M), `free -h` (61 GiB), `/dev/kfd` + `/dev/dri/renderD128` present
