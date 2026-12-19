# Handoff — Reverse-proxy TLS change (filled one-shot example, infra & sysadmin)

> Filled-in example of `workflows/00-handoff-snapshot.md` for a Tier 3 infrastructure
> project — note the infra safety-protocol state (discovery done, snapshot taken, timer cancelled).

## 1. Active Tier / Domain / Persona
- Tier: `T3` (`tiers/scaling_matrix.md`) · domain: `03_infrastructure_and_sysadmin`
- Active personas: `roles/architecture/senior-principal-infrastructure-architect.md`,
  `roles/quality-docs/security-hardening-auditor.md`, `roles/engineering/sre-disaster-recovery.md`
- Safety protocol: read-only discovery done · ZFS snapshot taken · `at` rollback timer cancelled
- Model tier in use: cheap worker · budget state: within

## 2. Completed & Verified Slices
| Slice | Last green gate (`05` step) | Acceptance command | Date |
|---|---|---|---|
| Read-only discovery (host/ports/subnets) | ANALYZE | `ip a; ss -tulpn; zpool status` | 2026-12-18 |
| SSH key-only hardening | REGRESSION-CHECK | second-session `ssh -o PreferredAuthentications=publickey` login | 2026-12-18 |

## 3. Modified Files & Inventory / Ledger Status
- `docker-compose.yml → proxy service bound to 127.0.0.1:8080`
- `SYSTEM_INVENTORY.md` §8 ports → `8080 reserved for the reverse proxy` (updated)
- `docs/finops/ledger.md` updated? no (no cost change) · `TEMPLATE_INDEX.md` updated? no

## 4. Blockers & Open ADRs
- Blockers: `<certificate renewal job not yet scheduled>` (med)
- Open ADRs: `ADR-001` (accepted) — `adr/0001-proxmox-hosting.md`
- Failing gate: none — the pre-change `zfs snapshot` is available for rollback

## 5. Exact Next Vertical Slice & Token Budget
- Next slice: arm the dead-man's-switch timer and reload the proxy config → next `05` step:
  IMPLEMENT → INTEGRATION-TEST (exit criterion: `/healthz` returns 200 via loopback and via the domain)
- Acceptance command: `curl -fsS http://127.0.0.1:8080/healthz` and the same URL through the edge
- Token budget: task class small ≤ 8k tokens (`TEMPLATE_INDEX.md` §2)
- Loaded already (do not reload): `blueprints/infrastructure/server-baseline-hardening.md`,
  `roles/_routing_matrix.md` §5
