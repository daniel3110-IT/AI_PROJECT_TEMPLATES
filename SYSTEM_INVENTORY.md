# SYSTEM INVENTORY — Dev/Test Single Source of Truth (Template Example)

> **Template example notice** — this file is the author's **sanitized Dev/Test workstation
> example**, published as a reference for how to document *any* Dev/Test system. It is **not**
> a requirement of this template: replace it with your own machine's facts, or symlink your
> own global inventory (`DOMAIN_EXTENSIONS.md` → *Single source of truth*).
> Values written as `<…>` (for example `<your-user>`, `dev-workstation`) stand in for
> personal identifiers removed for public release — adapt every hardware, network and path
> entry to your own environment.
>
> **Single source of truth rule:** do NOT duplicate these definitions elsewhere — reference
> this file (or symlink it) instead. AI agents must never guess environment details: if a
> fact is missing here, add it here instead of assuming it.
>
> **Per-project stacks live elsewhere.** Software stack, runtime pins, `.env.example` and
> setup commands of an individual project belong in `<project>/docs/ENV_SETUP.md`,
> instantiated from [`environments/ENV_SETUP_TEMPLATE.md`](./environments/ENV_SETUP_TEMPLATE.md).
> This file stays the host-level truth those project documents reference.
> Last updated: 2026-12-22

---

## 1. Environment Scope

| Scope | Value |
|---|---|
| Environment | **Dev & Test only** — the workstation described in this file |
| In scope | local development, unit/integration tests, local AI inference for drafting, release packaging |
| Out of scope | **Production** — no production host, credential, database or endpoint is listed here |
| Production rule | Production is **AI-free**: human DevOps engineers / system administrators execute deterministic automation and reviewed runbooks (`blueprints/infrastructure/prod-handover-protocol.md`) |
| Handover artefact | verified, checksummed package built from `examples/prod_handover_template/` |

> If a production detail ever lands in this file, remove it — this document is a
> Dev/Test blueprint, never a production runbook (`AGENTS.md` §2e).

---

## 2. OS & Hardware

### 2.1 Operating System

| Item | Value (example reference) |
|---|---|
| OS | Ubuntu 26.04.1 LTS (Canonical) |
| Kernel | Linux (5.15+ recommended) |
| Shell | bash |
| Init | systemd |
| Hostname | `dev-workstation` — placeholder for `<your-hostname>` |
| Login user | `<your-user>` — single interactive desktop account |

### 2.2 Hardware (example reference — adapt to your machine)

| Component | Specification | Notes |
|---|---|---|
| CPU | AMD Ryzen™ 7 7735U (8C / 16T) | Zen 3+ · 28W TDP mobile |
| iGPU | AMD Radeon™ 680M | RDNA2 · shared memory, thermal-limited |
| GPU memory | shared via GTT — no dedicated VRAM | the iGPU draws from the 64 GiB system RAM pool |
| RAM | 64.0 GiB | shared / GTT capable · enables mid-to-large quantized LLMs |
| Storage | 2 TB NVMe SSD | OS + project workspaces + local model storage |

**Compute notes**
- The **Radeon 680M iGPU** is capable of light-to-moderate inference, **but is thermally constrained**. Prefer CPU/RAM-bound workloads (LLM text work) on the 64 GiB RAM pool; reserve iGPU acceleration for short iterative bursts; escalate heavy video/rendering to cloud (Tier 3).
- **64 GiB RAM** is the primary asset: leverage GTT/shared memory for mid-to-large quantized models in LM Studio.

### 2.3 Disk layout

| Path | Purpose | Notes |
|---|---|---|
| `/` | OS + packages | verify before documenting: `lsblk -f; df -h` |
| `~` | project workspaces, local models, handover staging | one 2 TB NVMe in this example |

### 2.4 GPU acceleration & driver notes (iGPU host)

| Item | Value (example reference) |
|---|---|
| Device | Radeon 680M — RDNA2, `gfx1035`, iGPU / unified memory (UMA) |
| Device nodes | `/dev/kfd` and `/dev/dri/renderD128` present; the login user must be in the `render` and `video` groups |
| Usable RAM | ~61 GiB of the 64 GB pool after firmware/reserved carve-outs |
| ROCm | **not officially supported** on the 680M — only with `HSA_OVERRIDE_GFX_VERSION=10.3.0` (unofficial) |
| Preferred backend | **Vulkan** — Ollama ≥ 0.12 (`OLLAMA_VULKAN=1` where the build needs it) or a llama.cpp Vulkan build |
| vLLM | not sensible on this hardware (official ROCm targets dGPUs / Instinct) — rent a GPU instead |
| ZLUDA / DirectML | Windows-only paths — not applicable on Linux |

**Rules**

- CPU/RAM-bound text work is the cheap default; iGPU acceleration is for short iterative
  bursts (`rules/3TIER_PIPELINE.md`).
- Confirm group membership and device nodes before blaming a model: `id -nG`, `ls -l /dev/kfd /dev/dri/renderD128`.
- Change the backend only as a recorded decision (`adr/000-template.md`); a failed driver
  experiment is rolled back, never left half-applied.
- Consolidated from the dated research notes
  [`finops/2026-12-14_architektur_openrouter-lokale-ki-recherche-ergebnis.md`](./finops/2026-12-14_architektur_openrouter-lokale-ki-recherche-ergebnis.md)
  (§4.2) and [`finops/2026-12-14_anforderungen_openrouter-lokale-ki.md`](./finops/2026-12-14_anforderungen_openrouter-lokale-ki.md) (§4).

---

## 3. Programming Runtimes & Dependencies

### 3.1 Languages & exact versions

| Runtime | Version | How it was verified |
|---|---|---|
| Python 3 | 3.14.10 | `python3 --version` at scan 2026-12-17 |
| FFmpeg | present | `ffmpeg -version` at scan 2026-12-17 |
| Other runtimes (Node.js, PHP, Go, Java, …) | `<pin exact version>` | record only what you installed and verified |

> List exact versions only — an unverified or guessed version breaks reproducibility.
> Leave `<pin exact version>` until you ran `<tool> --version` (§3.8).

### 3.2 Package managers & build tools

| Tool | Role | Notes |
|---|---|---|
| `apt` | OS packages | standard on Ubuntu |
| `pip` (`python3 -m pip`) | Python packages | user installs only: `pip install --user …` |
| `npm` / `composer` / `cargo` | language dependencies | add the ones your project uses |
| `git`, `make`, `curl`, `jq` | VCS, build, diagnostics | confirm with `command -v <tool>` |

### 3.3 Container & virtualization runtimes

| Tool | Role | Notes |
|---|---|---|
| Docker | container runtime | primary for services · **29.1.3 verified 2026-12-22 on the host** (login user in the `docker` group) |
| Docker Compose | multi-container orchestration | dev + test stacks · **v2.40.3 verified 2026-12-22 on the host** |

> **Host vs. sandbox (verified 2026-12-22):** Docker/Compose are **not visible inside the
> VS Code Flatpak sandbox** (`which docker` finds nothing) — they run on the **host** and
> are reachable via `flatpak-spawn --host docker …`. The sandbox needs **no Docker of its
> own**. A live `docker compose up --build --wait` e2e of the Dev stack (core `app` + `db`,
> `tools`/`full` profiles, dev OPcache) passed through this path.
| Podman | rootless container runtime (optional) | alternative to Docker — record `<version>` if installed |
| LXC / LXD | system containers | lightweight VM-like workloads |
| KVM / QEMU | full virtualization | via libvirt |
| VirtualBox | desktop VMs | GUI sandboxes, Windows/legacy |

### 3.4 Local AI runtime & model catalog (endpoints in §4)

| Path | Role | Contents |
|---|---|---|
| `~/.lmstudio` | local LLM inference | quantized models (GGUF), text/code analysis, prompt engineering, JSON workflow generation |
| `~/pinokio` | multimodal AI pipelines | image, audio, TTS, light video; datasets, models, saved workflows |

**Usage rules**
- **Always inspect existing local models/workflows FIRST** before any external call.
- Use local inference for privacy, zero cost and iterative drafting.
- Respect the iGPU thermal/compute limits (see `rules/3TIER_PIPELINE.md`).

**Model catalog (example, scan 2026-12-17)** — `~/.lmstudio/models/`:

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

### 3.5 Local desktop & CLI tooling (optional)

| Tool | Purpose | Headless / CLI |
|---|---|---|
| LibreOffice | office docs / spreadsheets | `soffice --headless` |
| OnlyOffice | collaborative docs | GUI / server |
| Obsidian | notes / knowledge base | GUI (Markdown) |
| Krita | raster art / digital painting | GUI · `.kra` |
| Inkscape | vector graphics | `inkscape --export-type=svg\|png` |
| GIMP | raster image editing | `gimp -i -b` (batch) |
| Vectr | vector editor | GUI |
| Blender | 3D modeling / animation / video | `blender --background --python script.py` (`bpy`) |
| Sterling-PDF | PDF manipulation | CLI |
| ArtCraft Suite | design tools | GUI |
| Audacity | audio editing | GUI / `audacity` |
| LMMS | music production | GUI |

> **Scan note (2026-12-17):** only `python3` (3.14) and `ffmpeg` were on `PATH` at scan
> time; `inkscape`, `blender`, `gimp`, `soffice` were **not** on `PATH` (may exist via
> snap/flatpak/desktop entry). Confirm a tool with `which <tool>` before relying on it.
>
> **Editor sandbox note:** VS Code runs as a **Flatpak** on this workstation — `docker` and
> `ollama` are invisible inside the sandbox (`which` finds nothing), but the **host Docker
> 29.1.3 + Compose 2.40.3 are reachable via `flatpak-spawn --host docker …`** (verified
> 2026-12-22 with a live compose e2e) — the sandbox needs no Docker of its own. Run other
> host-level commands the same way: `flatpak-spawn --host <cmd>`.

### 3.6 Optional cloud AI fallbacks (cost-gated)

| Service | Use Case | Cost Tier |
|---|---|---|
| **OpenRouter** | multi-model routing: complex reasoning, coding, batch processing | paid (cost-to-performance routing) |
| **Higgsfield API** | high-end video / motion generation (exceeds iGPU limits) | paid |
| **HuggingFace Inference** | zero-cost asset generation / conversion | free |
| **Groq** | fast free-tier text inference | free |
| **Freesound** | free SFX / audio assets | free |

> **Escalation gate:** paid calls require cost/benefit transparency before use (see
> `rules/3TIER_PIPELINE.md`, `AGENTS.md` §2c).

### 3.7 Python packages (stdlib-only asset generators)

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

### 3.8 Refresh this section (copy-paste, read-only)

```bash
python3 --version; node --version 2>/dev/null; php --version 2>/dev/null | head -1
docker --version 2>/dev/null; docker compose version 2>/dev/null; podman --version 2>/dev/null
ffmpeg -version 2>/dev/null | head -1; git --version; make --version 2>/dev/null | head -1
```

### 3.9 Ubuntu base-install baseline (host setup checklist)

Consolidated from the archived workstation setup list (`Setup-Computer.txt`). Example
reference — adapt it; verify a package with `dpkg -l <pkg>` / `flatpak list` before relying
on it. **Per-project stacks do not go here** — see `environments/ENV_SETUP_TEMPLATE.md` §4.

```bash
# 1) base
sudo apt update && sudo apt upgrade -y
sudo apt install -y flatpak curl wget git htop unzip ncdu tar
flatpak remote-add --if-not-exists flathub https://flathub.org/repo/flathub.flatpakref

# 2) containers (rootless alternative: podman)
sudo apt install -y docker.io docker-compose-v2 podman
sudo usermod -aG docker "$USER"          # re-login afterwards

# 3) web stack (LAMP) + databases + Python
sudo apt install -y apache2 libapache2-mod-php8.3 php8.3-cli php8.3-mysql php8.3-curl \
  php8.3-mbstring php8.3-xml php8.3-gd php8.3-imagick php8.3-opcache mariadb-server
sudo apt install -y postgresql postgresql-contrib python3 python3-pip python3-venv

# 4) dev & IT tooling
sudo apt install -y qtcreator qt6-base-dev git-gui tig virtualbox filezilla wireshark \
  remmina pacmanager keepassxc

# 5) media, office & misc
sudo apt install -y gimp krita inkscape darktable blender audacity vlc kdenlive lmms \
  obs-studio libreoffice thunderbird evince pdfmixtool steam-installer
```

| Layer | Install channel | Notes |
|---|---|---|
| VS Code | deb or Flatpak | the Flatpak sandbox hides host Docker/Ollama (§3.5) |
| DBeaver · pgAdmin · draw.io · Podman Desktop · Postman | Flatpak / vendor download | `flatpak install flathub <app-id>` |
| Apache Directory Studio | vendor archive | LDAP tooling |
| LM Studio · Pinokio | vendor installer | local AI runtime (§3.4) |
| Stirling-PDF · PDF Mix Tool | self-hosted / apt | PDF manipulation |
| Chrome · Obsidian · Telegram · Prism Launcher · ProtonUp-Qt | deb / Flatpak / vendor | workstation apps |

**Database hardening (MariaDB):**

- Run `sudo mysql_secure_installation` after install.
- App users get DML only: `CREATE USER '<user>'@'localhost' IDENTIFIED BY '<password>';`
  then `GRANT SELECT, INSERT, UPDATE, DELETE ON <db>.* TO '<user>'@'localhost';` and
  `FLUSH PRIVILEGES;`.
- Per-project schema and user names belong in the project `docs/ENV_SETUP.md` §4, not here.

---

## 4. Network & Port Map

### 4.1 Address plan (private, sanitized examples — never publish real ranges)

| Network | Example (sanitized) | Purpose |
|---|---|---|
| LAN | `192.168.10.0/24` | workstation + local devices |
| Lab / VLAN | `10.0.50.0/24` | test VMs and containers |
| Container bridge | `172.16.0.0/16` | Compose / Docker internal networks |

> Replace with your own plan; never overlap existing subnets. Record every subnet here
> before use (`roles/engineering/network-edge-specialist.md`).

### 4.2 Local service ports

| Port | Bind | Service |
|---|---|---|
| `1234` | `127.0.0.1` | LM Studio local inference server (OpenAI-compatible, `http://127.0.0.1:1234/v1`) |
| `11434` | `127.0.0.1` | Ollama local inference server (`/api/tags` health check · Dev/Test default) |
| `5678` | `127.0.0.1` | n8n workflow automation (editor + webhooks · Dev/Test default) |
| `8188` | `127.0.0.1` | ComfyUI API (`/prompt`, `/history` · Dev/Test default) |
| `42000` | `127.0.0.1` | Pinokio web UI (default) |
| `8080` | `127.0.0.1` | local dev web apps / reverse proxy |
| `3306` | `127.0.0.1` | MySQL / MariaDB (containerized) |
| `5432` | `127.0.0.1` | PostgreSQL (containerized) |

> *(Update this table as services are registered; keep it the single registry. Check
> `ss -tulpn` before adding a port.)*

### 4.3 Local AI endpoints

| Endpoint | Protocol | Notes |
|---|---|---|
| `http://127.0.0.1:1234/v1` | OpenAI-compatible HTTP | local LLM (LM Studio) |
| `http://127.0.0.1:11434` | HTTP | Ollama API — `/api/tags` health check (2 s timeout) |
| `http://127.0.0.1:5678` | HTTP | n8n editor + webhooks (Dev/Test only) |
| `http://127.0.0.1:8188` | HTTP | ComfyUI API (API JSON execution) |
| `http://127.0.0.1:42000` | HTTP | Pinokio app launcher |

### 4.4 Reverse proxy rules

- One local proxy on `127.0.0.1:8080`; upstreams are loopback services only.
- TLS terminated locally with a self-signed certificate for development.
- No production traffic and no production hostnames in local configs — use `.local` / `.test` names.

### 4.5 Binding policy

- **`127.0.0.1` only** for every local service by default.
- A bind to `0.0.0.0` or a LAN address needs explicit human approval and a firewall rule
  (`blueprints/infrastructure/server-baseline-hardening.md`).

### 4.6 Dev/Test local stack defaults (`PROJECT_PROFILE.yaml`, v1.7.0)

The four local services a project may declare in `PROJECT_PROFILE.yaml` → `local_endpoints`.
They are **Dev/Test loopback services only** — never production endpoints (`AGENTS.md` §2e).

| Service | Port | Default endpoint | Health probe | Capability key |
|---|---|---|---|---|
| Ollama | `11434` | `http://localhost:11434` | `GET /api/tags` (2 s) | `capabilities.local_ai` |
| LM Studio | `1234` | `http://localhost:1234/v1` | `GET /v1/models` (2 s) | `capabilities.local_ai` |
| n8n | `5678` | `http://localhost:5678` | `GET /healthz` (2 s) | `capabilities.automation` |
| ComfyUI | `8188` | `http://localhost:8188` | `GET /system_stats` (2 s) | `capabilities.automation` |

`security_mode: local-only` restricts every call to the loopback addresses above; a non-loopback
host is a hard block (`AGENTS.md` §2f). Update this table and §4.2 together when a port changes
(`ss -tulpn` first).

---

## 5. Security & Access Boundaries

### 5.1 Host firewall & SSH

| Control | Policy (example) |
|---|---|
| Firewall | `ufw` default-deny inbound (`sudo ufw status verbose`) — verify, do not assume |
| SSH server | key-only (Ed25519) · `PermitRootLogin no` · `PasswordAuthentication no` |
| SSH on the dev workstation | optional — disable `sshd` when the workstation is desktop-only |
| Container ports | published to `127.0.0.1` only |

### 5.2 User & sudo scope

- One interactive desktop account (`<your-user>`), `sudo` for administration — no shared accounts.
- SSH keys live in `~/.ssh` with `chmod 600` on private keys; private keys never leave the machine.

### 5.3 Local secret storage

| Kind | Where | Never |
|---|---|---|
| Dev/Test secrets | `.env.local` (gitignored) | committed, pasted into a prompt, or copied into a handover package |
| Long-lived local secrets | encrypted vault (e.g. `pass`, `keepassxc`, `age`) | plaintext notes, shell history |
| Example values | `.env.example` / `env.template` with placeholders | real values |

See `blueprints/security/secrets-and-crypto.md` and `scripts/audit/secret_scanner.py`.

### 5.4 Production boundary — hard block

- **No production credentials, keys, tokens, SSH access or database dumps exist on this workstation.**
- **AI agents must never connect to production** — no SSH, no database, no API, no cloud
  console (`AGENTS.md` §2e, `blueprints/infrastructure/prod-handover-protocol.md`).
- Production secrets live only in the production vault and are entered by a human operator
  at execution time.

---

## 6. Project, Test & Handover Paths

### 6.1 Standard workspace paths

| Path | Purpose |
|---|---|
| `~/projects/` | per-project workspaces (`~/projects/<project>/`) |
| `~/projects/AI_PROJECT_TEMPLATES/` | this template library (sibling reference mode) |
| `~/projects/<project>/docs/SYSTEM_INVENTORY.md` | symlink to this file — never duplicate |
| `~/.lmstudio/models/` | local LLM model store (§3.4) |
| `~/pinokio/api/` | local app / workflow scripts (§3.4) |

### 6.2 Test databases

| Item | Convention |
|---|---|
| Test DB | `<project>_test`, containerized on `127.0.0.1:3306` / `127.0.0.1:5432`, disposable |
| Migrations | run forward + rollback on a clean copy before handover |
| Data | synthetic / test data only — never production data |

### 6.3 CI & audit scripts (zero LLM tokens)

| Script | Purpose |
|---|---|
| `scripts/audit/verify_repo_integrity.py --strict` | links, role counts, English-only, index coverage |
| `scripts/audit/secret_scanner.py` | leaked keys / PEM / hardcoded secrets |
| `scripts/audit/token_budget_estimator.py --cost` | context token + USD estimate |
| `scripts/audit/decision_advisor.py` | human decision menus (AI tier / infra / tier) |
| `.github/workflows/template-lint.yml` | CI gate running integrity + secret scan |

### 6.4 Prod Handover staging path

| Path | Purpose |
|---|---|
| `~/handover/<project>/<version>/` | local staging of the handover package built from `examples/prod_handover_template/` |
| Package contents | `artifacts/` · `migrations/` · `runbooks/` · `checksums.sha256` · `RELEASE_CHECKLIST.md` |
| Before transfer | `sha256sum -c checksums.sha256` and `secret_scanner.py` pass; checksums regenerated last |
| Execution | **human operator only** — AI never executes in production (`AGENTS.md` §2e) |

---

## 7. Change Log

| Date | Change |
|---|---|
| 2026-12-20 | v1.8.0: consolidated the host GPU/driver notes (§2.4 — Radeon 680M `gfx1035`, Vulkan vs. ROCm override, `/dev/kfd`, vLLM not sensible), the Flatpak editor-sandbox note (§3.5) and the Ubuntu base-install baseline (§3.9) from the scattered notes; per-project stacks moved to `environments/ENV_SETUP_TEMPLATE.md` (cross-linked in the header notice) |
| 2026-12-19 | v1.7.0: Dev/Test local stack defaults added — `11434` Ollama, `1234` LM Studio, `5678` n8n, `8188` ComfyUI in §4.2/§4.3 plus new §4.6 (`PROJECT_PROFILE.yaml` binding) |
| 2026-12-19 | Restructured to 6 Dev/Test sections; production boundary added; personal identifiers replaced with placeholders; template example notice added |
| 2026-12-17 | Created canonical inventory from workstation ground truth |


