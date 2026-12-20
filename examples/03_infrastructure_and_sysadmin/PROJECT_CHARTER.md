# PROJECT CHARTER — {{PROJECT_NAME}} (Infrastructure & Sysadmin)

> Template example for system architecture / infrastructure projects.
> Copy and replace all `{{…}}` placeholders.

## 1. Mission
{{PROJECT_NAME}} provides reliable infrastructure that {{PRIMARY_GOAL}}
for {{AUDIENCE}} on the local workstation (see `SYSTEM_INVENTORY.md`).

## 2. Scope
| In scope | Out of scope |
|---|---|
| {{IN_SCOPE_1}} | {{OUT_OF_SCOPE_1}} |
| {{IN_SCOPE_2}} | {{OUT_OF_SCOPE_2}} |

## 3. Platform matrix
| Layer | Technology | Notes |
|---|---|---|
| Containers | Docker / Compose | primary services |
| System containers | LXC / LXD | lightweight VM-like workloads |
| Virtualization | KVM / QEMU (libvirt) | full VMs |
| Desktop VMs | VirtualBox | GUI sandboxes |
| Networking | bridges, subnets, firewall | see `docker/networking/` |

## 4. Resource budget (workstation)
- Host capacity: `SYSTEM_INVENTORY.md` §2.2 (single source of truth — do not copy the numbers).
- **Every container/VM MUST declare explicit CPU/RAM limits.**
- Worst-case sum of limits must not exceed host capacity (see `finops/infrastructure-cost-control.md`).

## 5. Success criteria
- [ ] {{SUCCESS_1}} - [ ] {{SUCCESS_2}}

## 6. Milestones
| # | Stage | Gate |
|---|---|---|
| M1 | Network + storage design | reviewed diagram |
| M2 | Provisioning automation | idempotent scripts |
| M3 | Hardening + monitoring | health checks green |
| M4 | Backup/restore drill | restore verified |
