# SYSTEM INVENTORY — Single Source of Truth

> **This file is the canonical, single source of truth for the local workstation.**
> Do NOT duplicate these definitions elsewhere — reference this file (or symlink it) instead.
> Last updated: 2026-12-17

---

## 1. Host Hardware

| Component | Specification | Notes |
|---|---|---|
| CPU | AMD Ryzen™ 7 7735U (8C / 16T) | Zen 3+ · 28W TDP mobile |
| iGPU | AMD Radeon™ 680M | RDNA2 · shared memory, thermal-limited |
| RAM | 64.0 GiB | Shared / GTT capable · enables mid-to-large quantized LLMs |
| Storage | 2 TB NVMe SSD | Fast scratch + model storage |
| Hostname | `daniel` | User: `daniel` |

**Compute notes**
- The **Radeon 680M iGPU** is capable of light-to-moderate inference, **but is thermally constrained**. Prefer CPU/RAM-bound workloads (LLM text work) on the 64 GiB RAM pool; reserve iGPU acceleration for short iterative bursts; escalate heavy video/rendering to cloud (Tier 3).
- **64 GiB RAM** is the primary asset: leverage GTT/shared memory for mid-to-large quantized models in LM Studio.

---

## 2. Operating System

| Item | Value |
|---|---|
| OS | Ubuntu 26.04.1 LTS |
| Kernel | Linux (5.15+ recommended) |
| Shell | bash |
| Init | systemd |

---

## 3. Virtualization & Containers

| Tool | Role | Notes |
|---|---|---|
| Docker | Container runtime | primary for services |
| Docker Compose | Multi-container orchestration | cluster + dev stacks |
| LXC / LXD | System containers | lightweight VM-like workloads |
| KVM / QEMU | Full virtualization | via libvirt |
| VirtualBox | Desktop VMs | GUI sandboxes, Windows/legacy |

---

## 4. Local AI Stack

| Path | Role | Contents |
|---|---|---|
| `/home/daniel/.lmstudio` | Local LLM inference | Quantized models (GGUF), text/code analysis, prompt engineering, JSON workflow generation |
| `/home/daniel/pinokio` | Multimodal AI pipelines | Image, audio, TTS, light video; datasets, models, saved workflows |

**Usage rules**
- **Always inspect existing local models/workflows FIRST** before any external call.
- Use local inference for privacy, zero cost, and iterative drafting.
- Respect the Radeon 680M iGPU thermal/compute limits (see `rules/3TIER_PIPELINE.md`).

**Discovered local catalog (scan 2026-12-17):**

LM Studio models (`~/.lmstudio/models/`):
| Publisher | Model (GGUF) |
|---|---|
| ubergarm | `Qwen3-Coder-30B-A3B-Instruct-GGUF` |
| bartowski | `cerebras_Qwen3-Coder-REAP-25B-A3B-GGUF` |
| lmstudio-community | `Qwen3.5-9B-GGUF` (+mmproj) |
| lmstudio-community | `Qwen3.6-35B-A3B-GGUF` (+mmproj) |
| lmstudio-community | `Qwen3.8-27B-GGUF` (+mmproj) |
| lmstudio-community | `Qwen4-35B-A3B-GGUF` (+mmproj) |
| lmstudio-community | `gemma-4-E2B-it-GGUF` (+mmproj) |
| lmstudio-community | `gemma-4-26B-A4B-it-QAT-GGUF` (+mmproj) |
| lmstudio-community | `Bonsai-27B-GGUF` (+mmproj) |
| lmstudio-community | `Ministral-3-14B-Reasoning-2512-GGUF` (+mmproj) |
| lmstudio-community | `Inkling-2-Mini-GGUF` |

Pinokio apps (`~/pinokio/api/`): `comfy` · `fooocus` · `VoiceStudio-Pinokio.git`

---

## 5. Local Creative & Office Suite (GUI & CLI)

| Tool | Purpose | Headless / CLI |
|---|---|---|
| LibreOffice | Office docs / spreadsheets | `soffice --headless` |
| OnlyOffice | Collaborative docs | GUI / server |
| Obsidian | Notes / knowledge base | GUI (Markdown) |
| Krita | Raster art / digital painting | GUI · `.kra` |
| Inkscape | Vector graphics | `inkscape --export-type=svg\|png` |
| GIMP | Raster image editing | `gimp -i -b` (batch) |
| Vectr | Vector editor | GUI |
| Blender | 3D modeling / animation / video | `blender --background --python script.py` (`bpy`) |
| Sterling-PDF | PDF manipulation | CLI |
| ArtCraft Suite | Design tools | GUI |
| Audacity | Audio editing | GUI / `audacity` |
| LMMS | Music production | GUI |

> **Scan note (2026-12-17):** only `python3` (3.14) and `ffmpeg` were on `PATH` at scan
> time; `inkscape`, `blender`, `gimp`, `soffice` were **not** on `PATH` (may exist via
> snap/flatpak/desktop entry). Confirm a tool with `which <tool>` before relying on it.

---

## 6. Cloud & External API Fallbacks (Cost-Optimized)

| Service | Use Case | Cost Tier |
|---|---|---|
| **OpenRouter** | Multi-model routing: complex reasoning, coding, batch processing | Paid (cost-to-performance routing) |
| **Higgsfield API** | High-end video / motion generation (exceeds iGPU limits) | Paid |
| **HuggingFace Inference** | Zero-cost asset generation / conversion | Free |
| **Groq** | Fast free-tier text inference | Free |
| **Freesound** | Free SFX / audio assets | Free |

> **Escalation gate:** paid calls require cost/benefit transparency before use (see `rules/3TIER_PIPELINE.md`).

---

## 7. Python Tooling (for Deterministic Asset Generation)

**Verified at scan (2026-12-17):** `python3` = 3.14.10 and `ffmpeg` present. The system
Python does **NOT** have Pillow / numpy / scipy / matplotlib / cairoSVG installed, so
`scripts/asset_generator/` is **stdlib-only** (zero hard deps) and uses optional
accelerators only when importable.

| Package / Binary | Status | Used for |
|---|---|---|
| `python3` stdlib (`zlib`,`struct`,`wave`,`math`,`json`) | ✅ present | core generators (SVG, PNG, WAV, diagrams, OBJ) |
| FFmpeg | ✅ present | audio/video synthesis & conversion |
| Pillow (`PIL`) | ⛔ not installed (optional) | faster raster / text rendering if installed |
| numpy / scipy | ⛔ not installed (optional) | richer signal synthesis if installed |
| matplotlib | ⛔ not installed (optional) | chart rendering if installed |
| CairoSVG (`cairosvg`) | ⛔ not installed (optional) | SVG → PNG if installed |
| Inkscape CLI | not on PATH (optional) | vector export |
| Blender `bpy` | not on PATH (optional) | headless 3D scene stubs |

**Optional install:** `pip install --user pillow numpy scipy matplotlib cairosvg`

---

## 8. Reserved Ports & Network

| Port | Service |
|---|---|
| `1234` | LM Studio local inference server (OpenAI-compatible) |
| `42000` | Pinokio web UI (default) |
| `8080` | Local dev web apps / reverse proxy |
| `3306` / `5432` | MySQL / PostgreSQL (containerized) |

*(Update this table as services are registered; keep it the single registry.)*

---

## 9. Change Log

| Date | Change |
|---|---|
| 2026-12-17 | Created canonical inventory from workstation ground truth |
