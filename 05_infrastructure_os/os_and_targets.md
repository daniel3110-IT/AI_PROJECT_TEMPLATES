# OS & Target Platforms

## Linux
- systemd service hardening: dedicated user, no-new-privileges, read-only paths, private tmp, capability bounding.
- Restart policies explicit; resource limits (memory, tasks) set per unit.
- sysctl tuning for network (backlog, congestion control) and memory (swappiness, overcommit) based on workload.
- Packaging: AppImage for portable desktop, Flatpak for sandboxed distribution, deb for Debian-family integration; sign packages.
- Logging via journald; log rotation configured.

## Windows
- WSL2 workflows for cross-platform development parity.
- Windows Services for daemons: proper service control handlers, restart on failure, event log integration.
- PowerShell automation for provisioning and ops; execution policy documented.
- Packaging: MSIX for modern distribution, InnoSetup for classic installers; code-sign binaries.
- Path handling: long-path awareness, no hardcoded drive letters.

## macOS
- launchd daemons/agents for background services: plist with keep-alive and throttle policies.
- Apple Silicon awareness: universal binaries (arm64 + x86_64) or arm64-native; Rosetta assumptions documented.
- Packaging: DMG with drag-install; notarization and hardened runtime required for distribution; sign with Developer ID.
- Sandbox entitlements minimal; document every entitlement.

## Target Matrix
| Target | Key operational rules |
|---|---|
| Website (static/marketing) | Static-first delivery, CDN caching, SEO/accessibility gates, zero-JS core content where feasible |
| SaaS Web App | Multi-tenant isolation, per-tenant quotas, stateless app tier, session security, background jobs, audit logging |
| Native/Web Desktop | Offline-first where required, auto-update with signatures, OS integration minimal and documented, crash recovery |
| CLI Scripts | POSIX-first, fail-fast flags, idempotent, meaningful exit codes, no interactive prompts by default |
| Single Website (personal/business) | Static-first, minimal dependencies, cheap hosting, SEO + accessibility gates, optional lightweight CMS, no bespoke backend |
| Single Web App (self-hosted, single user/team) | No tenancy layer, simple auth, single database, documented backup/restore, reverse proxy + TLS, one-instance deploy |
| Single Software / App (one user) | Local data store, built-in export/backup, signed updates, no server dependency where possible, offline-capable |
| Single System (self-hosted service / homelab) | Reverse proxy + TLS, health checks, log rotation, documented restore, least-privilege service user, firewall default-deny |

## Cross-Platform Rules
- Paths via platform-neutral APIs; line endings explicit.
- Environment detection at startup; platform-specific branches isolated and tested.
- CI matrix covers every supported OS.

## Checklist
- [ ] Service hardening per OS
- [ ] Packaging signed
- [ ] Target Matrix rules applied
- [ ] CI matrix per OS
