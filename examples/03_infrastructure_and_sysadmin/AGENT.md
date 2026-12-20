# AGENT.md — {{PROJECT_NAME}} (Infrastructure & Sysadmin)

> Example agent rules for infrastructure work. Embeds the 3-Tier pipeline.

## 0. Ground truth
- Workstation capabilities: `SYSTEM_INVENTORY.md` (single source of truth).
- Escalation rules: `rules/3TIER_PIPELINE.md`.

## 1. Safety-first contract (hard rules)
1. Never run a destructive command (delete, format, `rm -rf`, `docker system prune`,
   firewall flush) without explicit confirmation and a recoverable plan.
2. Inspect before you change: read configs, `--dry-run`, dump current state first.
3. Prefer idempotent, re-runnable automation over one-off commands.
4. Never leak secrets; reference env/vault, never hard-code credentials.
5. Never modify host networking/firewall/SSH in a way that can lock out access
   without a rollback path.

## 2. 3-Tier Asset & AI Escalation Pipeline (mandatory)
- **Tier 1 — Deterministic code-first:** generate diagrams (matplotlib/SVG),
  config templates, provisioning scripts, placeholder icons via code + CLI.
- **Tier 2 — Local AI:** `~/.lmstudio` for config/IaC drafting and review;
  `~/pinokio` for light media only. Host facts: `../../SYSTEM_INVENTORY.md`
  §2.2/§3.4 — reference, never copy. Inspect local first.
- **Tier 3 — Cloud (cost-optimized):** OpenRouter for complex design reasoning;
  HF/Groq free tiers. Paid calls require cost/benefit + approval.

## 3. Virtualization conventions
- **Docker/Compose:** explicit `cpus`/`memory` limits; named networks; volumes
  for persistent data; `restart: unless-stopped`.
- **LXC/LXD:** one profile per role (see `lxc/container-profile.yml`).
- **KVM/QEMU (libvirt):** XML domain per VM (see `kvm/vm-template.xml`).
- **VirtualBox:** `VBoxManage` automation only (see `virtualbox/vm-provision.sh`).
- **Networking:** bridge per trust zone; document subnets + port registry in
  `SYSTEM_INVENTORY.md` §4; never overlap existing subnets.

## 4. Workflow per change
1. Capture current state. 2. Propose a reversible change. 3. Apply idempotently.
4. Verify (health check / ping / `docker ps`). 5. Report result + rollback (≤3 lines).

## 5. Never
- Exceed the host resource budget recorded in `../../SYSTEM_INVENTORY.md` §2.2.
- Leave a service exposed on `0.0.0.0` without a documented reason.
- Claim a service is healthy without a check that proves it.
