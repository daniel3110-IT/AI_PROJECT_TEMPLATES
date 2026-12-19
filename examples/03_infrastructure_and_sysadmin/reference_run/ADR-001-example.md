# ADR-001 — Host the media stack on local Proxmox instead of a budget VPS

> Filled-in one-shot example of `adr/000-template.md` for a Tier 3 infrastructure project.

| Metadata | Value |
|---|---|
| Status | accepted |
| Date | 2026-12-19 |
| Decider | Senior Principal Infrastructure Architect (with Security & Hardening Auditor) |
| Scope | hosting |
| Conflict order | **Architect → Audit → Engineer → PM** (`roles/_routing_matrix.md` §3) |
| Supersedes | – |

## 1. Context & Problem Statement
The media stack (app + Postgres + reverse proxy) must stay online for a three-person team.
Workstation hardware is already owned (64 GiB RAM, 2 TB NVMe) and Proxmox/KVM is recorded
in `SYSTEM_INVENTORY.md`; a public VPS adds a monthly bill and a second trust boundary.

## 2. Decision Drivers & FinOps Impact
- Drivers: cost · control · disaster recovery · least exposure
- Model tier + routing (`finops/model-routing-table.md`): cheap worker for config changes;
  no frontier
- Est. cost: $0/mo marginal · budget ceiling: $40/mo infra · 85/12/3 impact: within target
- Human decision gate (`AGENTS.md` §2c): approved by human — 2026-12-19
  (`scripts/audit/decision_advisor.py --category infra`)

## 3. Considered Options Table
| Option | Best For | Est. Cost | Recommendation |
|---|---|---|---|
| Local bare-metal / Proxmox (KVM + LXC) | owned hardware, full control | $0/mo marginal | ✅ chosen |
| Budget VPS | off-site availability | $5–$15/mo | rejected for now: not needed while the uplink is healthy |
| Managed cloud | compliance, HA, managed backups | $50+/mo | rejected: cost not justified for three users |

## 4. Chosen Decision & Rationale
Services **MUST** run as LXC/KVM guests on the local Proxmox host with ZFS snapshots before
every change; backups **MUST** follow 3-2-1 (one copy offsite); ports **MUST** bind
`127.0.0.1` behind the reverse proxy. A VPS **MUST NOT** be added without a new ADR.
Beats the alternatives because it runs on hardware already in `SYSTEM_INVENTORY.md` at zero
marginal cost.

## 5. Consequences & Rollback Plan
- Positive: $0/mo, full control, snapshots before every change.
- Negative / accepted trade-offs: single site — a home uplink outage is a service outage.
- Follow-up work: quarterly restore drill (owner: Site Reliability & DR Engineer).
- **Rollback plan:** stop the guest and `zfs rollback` to the pre-change snapshot; revert the `SYSTEM_INVENTORY.md` rows · **revisit by:** 2027-03-31

## Filing checklist
- [x] Status set; decider named; date recorded.
- [x] Options table filled; recommendation justified.
- [x] FinOps impact stated (tier, est. cost, ceiling).
- [x] Rollback plan + revisit date recorded.
- [x] File numbered sequentially and linked from the project docs index.
