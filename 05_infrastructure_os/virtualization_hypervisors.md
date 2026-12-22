# Virtualization & Hypervisors — Proxmox VE & VMware

## Proxmox VE
- LXC vs KVM decision matrix:
  - LXC: Linux-only workloads, lowest overhead, shared kernel acceptable.
  - KVM: full OS isolation, non-Linux guests, kernel-level requirements, stronger security boundary.
- ZFS/storage I/O tuning: ARC sized within RAM budget; separate pools for VMs vs. backups; SSD for hot data.
- CPU allocation: don't overcommit cores beyond 1.5–2x without monitoring; pin vCPUs for latency-sensitive guests.
- RAM allocation: no overcommit for databases; ballooning for dev/test only.
- Snapshots are not backups; scheduled backups to separate storage; verify restores.
- Network: bridges per VLAN; firewall at host level; no guest on the management network.

## VMware (ESXi / Workstation)
- vCPU/NUMA alignment: vCPU count ≤ physical cores per NUMA node where possible; monitor NUMA migrations.
- Resource pools with reservations for critical VMs; shares for contention priority.
- Thin provisioning with monitoring; datastore capacity alerts.
- VMware Tools current; paravirtualized drivers where supported.
- Snapshots short-lived; delete before backups; consolidate regularly.

## Cross-Cutting Rules
- Document every VM/container: purpose, owner, resources, backup policy.
- Capacity planning reviewed on a schedule; alerts on saturation.
- Templates for golden images; provisioning reproducible.
- Host patching windows with live-migration where available.

## Checklist
- [ ] LXC vs KVM chosen by decision matrix
- [ ] Backups tested (restore verified)
- [ ] No management network exposure
- [ ] NUMA/overcommit monitored
- [ ] Snapshots not used as backups
