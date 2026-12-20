# OpenRouter API & Local AI Workflows – Analysis and Requirements Plan

## 1. Cost model & price tiers at OpenRouter
The **OpenRouter API** acts as the central gateway to numerous LLM providers through a single, OpenAI-compatible interface. Billing is handled via prepaid credits at the respective provider price (plus a surcharge on credit purchases) or by bring-your-own-key (BYOK). Routing variants such as `:floor` (lowest price), `:nitro` (high throughput), `:exacto` (reliable tool calling) and auto-routing are also available.

* **Token-based billing:** You pay per million input and output tokens (plus, where applicable, cache reads/writes and image, audio or video units). Output and reasoning tokens are generally more expensive than input tokens.
* **Low-cost models (Flash / Small / MoE):** ideal for high volumes, fast scripts, routing, classification and pre-filtering.
* **Mid-tier models (balanced):** a balanced trade-off between code quality, tool calling, context understanding and cost for regular feature work, refactorings and agent steps.
* **Expensive models (frontier / heavy reasoning):** suitable for deep architecture audits, complex security and fault analyses, and difficult design decisions.
* **Specialized media/speech providers:** providers such as ElevenLabs, Speechify, Runway, Krea or Black Forest Labs are used via specialized media endpoints or their own platforms, depending on the integration, and are billed by image, second or character units instead of pure text tokens.

---

## 2. Topic & task analysis (items 1–7)

| No. | Topic / activity | Budget (low-cost) | Mid-tier | Expensive (frontier / reasoning) |
| :--- | :--- | :--- | :--- | :--- |
| **1** | **Code review & audit planning** | Syntax, style and lint checks, simple diff summaries | Logic review, PR checks, test gaps, prioritization of audit items | Deep security/race-condition audits, architecture risks, complex dependencies |
| **2** | **Design, code review & change planning** | Small UI/text/config adjustments, impact list for single files | Cross-module change plans, interface alignment, migration steps | System-wide refactorings, breaking changes, complex state machines |
| **3** | **Feature planning** | User stories, acceptance criteria, rough task list | Technical specification, data model draft, edge cases & test plan | End-to-end architecture, scaling/security concepts, trade-off matrix |
| **4** | **Generate code from a plan & update docs** | Boilerplate, simple functions, README/docstring/changelog drafts | Clean feature implementation, unit tests, API/architecture docs | Complex algorithms, highly interconnected modules, precise spec implementation |
| **5** | **Agents (OpenCode / terminal / n8n etc.)** | Routine steps, file search, log evaluation, simple webhook flows | Multi-step agents with tool calls, n8n automations, test loops | Long-running autonomous agents with difficult debugging & many tool loops |
| **6** | **Config & script generation (Bash, PowerShell, Python)** | Standard scripts, cron/task templates, JSON/YAML/TOML snippets | Robust scripts with error handling, logging, CLI flags, Python tools | Complex system/deployment automations, security hardening, tricky parsers |
| **7** | **Tool integration & orchestration (Ollama, LM Studio, ComfyUI)** | Simple API calls, health checks, routing rules | Bidirectional pipelines (e.g. LLM plans a prompt/workflow -> ComfyUI renders -> LLM reviews) | Fault-tolerant multi-tool chains with retry, fallback and state management |

---

## 3. Provider & model classification (examples & use cases)

* **DeepSeek:** strong price/performance for code, reasoning and fast Flash/MoE variants (budget to mid-tier).
* **Anthropic (Claude):** very strong in code, structured changes and agentic workflows over longer stretches (mid-tier to expensive).
* **Google (Gemini):** strong with large context windows and fast Flash models (budget to mid/high depending on the Flash or Pro variant).
* **Mistral:** lean, fast models and compact variants (e.g. the Ministral/Mistral line) for budget to mid-tier tasks.
* **Groq:** focused on extremely high inference speed (tokens/sec) – ideal for interactive loops, fast agent responses and real-time steps.
* **MiniMax / Z.ai / Seed:** usable for chat, coding, reasoning or multimodal tasks depending on the model line; before productive use, always check price, context window and tool-calling support directly in the OpenRouter catalog.
* **Black Forest Labs / Krea (image), Runway (video), ElevenLabs / Speechify (audio/TTS):** specialist providers for visual or speech/audio generation – do not use them for code reviews, but integrate them deliberately as media nodes in workflows.

---

## 4. Item 8: local workflows on your hardware

### Hardware assessment
* **System:** AMD Ryzen 7 7735U with integrated Radeon 680M graphics and 64 GB RAM.
* **Assessment:** 64 GB of system RAM allows larger models and contexts than classic 16 GB systems. However, the integrated GPU (shared memory) and the memory bandwidth limit output speed and the VRAM budget. High token/s rates are mainly achieved with compact to mid-sized models (approx. 3B–14B, some small MoEs) and suitable quantization (e.g. Q4).

> Host facts consolidated (2026-12-20): the hardware assessment above is recorded once in
> `../SYSTEM_INVENTORY.md` §2.2 and §2.4 — this note keeps the dated model-selection reasoning.

### Local model selection (Ollama & LM Studio)
* **Fast & resource-efficient (approx. 3B–8B, Q4/Q5):** for Bash/PowerShell/Python snippets, short commit/diff summaries, classification and fast agent steps.
* **Balanced (approx. 9B–14B, Q4 or small MoE):** for code review drafts, feature/change plans, documentation adjustments and tool calling with clean JSON.
* **Resource-hungry (approx. 20B–32B+ or large context):** start only for demanding one-off analyses – on an iGPU, output speed drops noticeably while memory and thermal load rise.

### ComfyUI on Radeon 680M & 64 GB RAM
* ComfyUI runs on Radeon 680M systems (via ROCm, ZLUDA, DirectML or CPU fallback, depending on the operating system), but is noticeably slower than dedicated GPUs at high resolutions and with heavy checkpoints.
* **Recommendation:** use lean checkpoints/diffusion models, moderate resolutions and `--lowvram` or adjusted offload settings. For heavy video or batch workflows, fall back to cloud APIs if needed.

### Resource profiles & tool assembly (Ollama, LM Studio, ComfyUI, loops)
1. **"Lean" profile (everyday / background / loops):**
   * Keep only **one** small text model (approx. 4B–8B) loaded, limit the context window (e.g. 4k–8k) and keep `keep_alive` short so that RAM/VRAM is released again quickly.
2. **"Balanced" profile (active coding / agents / n8n):**
   * Use one 7B–14B model for planning, code and tool calls; connect external tools via local APIs/webhooks instead of holding several heavy models in memory at the same time.
3. **"Resource-hungry" profile (single audit or image batch):**
   * Close other AI processes and memory-intensive applications; with ComfyUI, finish the text/planning step first and start the image workflow afterwards.
4. **Safeguard the tool assembly & looping:**
   * **Ollama** and **LM Studio** provide local, OpenAI-compatible HTTP APIs that can be addressed directly from Python, Bash, PowerShell, OpenCode or **n8n**.
   * **Loop protection:** always define **max iterations** (e.g. max. 3–5 loops), **abort/success conditions** (e.g. tests passed or JSON schema validated) as well as **timeouts and logging**.

---

## 5. Requirements and implementation plan

1. **Phase 1 – Establish the foundation & cost guardrails:**
   * Set up an OpenRouter account, define spend limits and key limits, and define fixed model aliases for *budget*, *mid-tier* and *frontier*.
2. **Phase 2 – Calibrate the local baseline (Ollama & LM Studio):**
   * Test one fast (3B–8B) and one mid-sized model (9B–14B) locally; measure tokens/sec, RAM consumption and tool-calling reliability.
3. **Phase 3 – Tune ComfyUI & media workflows:**
   * Test a lean image workflow at moderate resolution and document load and generation times on the Radeon 680M.
4. **Phase 4 – Standardize standard tasks (items 1–4 & 6):**
   * Create reusable prompt templates for code review, change/feature planning, code/docs and Bash/PowerShell/Python scripts; start with budget/local by default and escalate to *mid-tier* or *frontier* for complex cases.
5. **Phase 5 – Build agents & the tool assembly (items 5 & 7):**
   * Connect n8n/CLI agents with clear tool schemas, retry limits and logging; test locally or hybrid and readjust based on cost, latency and result quality.
