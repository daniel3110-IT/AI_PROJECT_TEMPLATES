<!-- tier: opt,T2,T3,T4 | deps: security/secrets-and-crypto.md | load-when: new host / SSH / firewall hardening | acceptance: rollback timer armed; key-only SSH verified in a second session; default-deny firewall active; SYSTEM_INVENTORY.md updated -->

# Blueprint — Server Baseline Hardening

> **Problem it solves:** ad-hoc SSH/firewall edits lock operators out, and an unhardened
> host is compromised minutes after exposure. **Rule:** every host change follows the infra
> safety protocol — **read-only discovery → snapshot/rollback plan → execute → update
> `SYSTEM_INVENTORY.md`** (`roles/_routing_matrix.md` §5).
> Owner: `roles/quality-docs/security-hardening-auditor.md` · execution:
> `roles/engineering/senior-system-engineer.md` · rollback discipline:
> `roles/engineering/sre-disaster-recovery.md`.

## 1. Read-Only Discovery (copy-paste — no mutation)

```bash
# identity, network, listeners
ip a; ip r
ss -tulpn
hostnamectl; uname -a
# capacity and storage
df -h; free -h; lsblk; zpool status 2>/dev/null || true
# auth and service state
systemctl --failed
ufw status verbose 2>/dev/null || nft list ruleset 2>/dev/null || true
lastlog | head -20
# current SSH policy
grep -RE '^(PermitRootLogin|PasswordAuthentication|PubkeyAuthentication)' \
  /etc/ssh/sshd_config /etc/ssh/sshd_config.d 2>/dev/null
```

Record hosts, ports, subnets and capacities in `SYSTEM_INVENTORY.md` **before** any change.

## 2. Dead-Man's-Switch Rollback Timer (arm BEFORE editing SSH/firewall)

```bash
# 1) snapshot what you are about to change
sudo cp /etc/ssh/sshd_config /root/sshd_config.bak
sudo sh -c 'ufw status verbose > /root/ufw.bak' || true

# 2) auto-revert in 10 minutes unless you cancel the job after a verified login
echo 'cp /root/sshd_config.bak /etc/ssh/sshd_config && systemctl restart ssh' \
  | sudo at now + 10 minutes
# firewall equivalent:
#   echo 'ufw --force reset && ufw --force enable' | sudo at now + 10 minutes

# 3) verify from a NEW terminal: ssh -o PreferredAuthentications=publickey <user>@<host>
# 4) success -> cancel the timer; lockout -> do nothing, the timer restores access
atq                      # list pending jobs
sudo atrm <job-id>       # cancel after a successful second-session login
```

## 3. SSH Hardening (Ed25519, key-only)

```bash
# client side, once — never commit the private key
ssh-keygen -t ed25519 -C "operator@workstation" -f ~/.ssh/id_ed25519_host
ssh-copy-id -i ~/.ssh/id_ed25519_host.pub <user>@<host>
```

`/etc/ssh/sshd_config.d/00-hardening.conf`:

```
PermitRootLogin no
PasswordAuthentication no
KbdInteractiveAuthentication no
PubkeyAuthentication yes
AuthenticationMethods publickey
MaxAuthTries 3
X11Forwarding no
AllowTcpForwarding no
```

Validate and reload: `sudo sshd -t && sudo systemctl reload ssh` — test in a **second**
session before closing the first one.

## 4. Firewall — default-deny (`ufw` or `nftables`)

```bash
# ufw (simple hosts)
sudo ufw default deny incoming
sudo ufw default allow outgoing
sudo ufw limit OpenSSH comment 'rate-limited SSH'
sudo ufw enable
sudo ufw status verbose
```

```nft
# nftables equivalent (/etc/nftables.conf) — default-deny inbound, conntracked outbound
table inet filter {
  chain input   { type filter hook input priority 0; policy drop;
    ct state established,related accept
    iif lo accept
    tcp dport 22 limit rate 5/minute accept
  }
  chain forward { type filter hook forward priority 0; policy drop; }
  chain output  { type filter hook output priority 0; policy accept; }
}
```

Never bind a service to `0.0.0.0` without explicit human approval
(`roles/quality-docs/security-hardening-auditor.md`); prefer `127.0.0.1` + a reverse proxy.

## 5. Verify & Record

- [ ] Rollback timer armed before the change; cancelled after a verified login.
- [ ] Second-session SSH login works with the key; password login is refused.
- [ ] Firewall is default-deny; only justified ports open (`ss -tulpn` matches the rules).
- [ ] `SYSTEM_INVENTORY.md` updated (hosts, ports, subnets, capacities).
- [ ] Findings recorded in the audit register (`skills/report-audit/SKILL.md`).

## 6. Cost & Hosting Decision Matrix (the human decides — `AGENTS.md` §2c)

| Option | Best For | Est. Cost | Recommendation |
|---|---|---|---|
| **Local bare-metal / Proxmox (KVM/LXC)** | self-hosted services, dev, homelab; full control | **$0/mo** marginal (owned hardware) | ✅ default when the host is reachable and backed up |
| **Budget VPS** | small public service, low ops effort | **$5–$15/mo** | use when home uptime/egress is insufficient |
| **Managed cloud** | compliance, HA, managed backups, team scale | **$50+/mo** | only on a documented requirement (ADR) |

- Present this table via `scripts/audit/decision_advisor.py --category infra`; the human
  chooses and the approved budget is recorded in the project `AGENTS.md` / ADR.
- Right-size before paying: `finops/infrastructure-cost-control.md` (limits, retention, egress).

## 7. Local Dev / VM (LAMP) & Docker Redirect-Prevention Checklist

Infinite redirect loops (`ERR_TOO_MANY_REDIRECTS`) in a local stack almost always come
from one of three causes. Check them in this order:

1. **Web Server `DocumentRoot`** — must point directly at the public subdirectory
   (`/app` or `/public`), **never** the repository root. Enable `mod_rewrite` and
   `AllowOverride All` (Apache) or the proper `try_files` rule (Nginx). A wrong root
   makes every route fall through to the redirect catch-all.
2. **Disable HTTPS Enforcement in Local Dev** — set `APP_ENV=development` and
   `FORCE_HTTPS=false` on local HTTP environments without SSL certificates. An active
   force-HTTPS flag on an HTTP-only host bounces the browser forever. If the browser
   already cached an HSTS entry for the host, **clear the HSTS cache or test in an
   Incognito window** — HSTS is cached client-side and ignores server-side fixes.
3. **Session & Cache Write Permissions** — the web server user (`www-data`) must own or
   have write permissions on the session storage and cache directories. When a session
   write fails, the session check fails too and the app redirects to login again — loop.

```bash
# quick permission fix (LAMP example)
sudo chown -R www-data:www-data /var/lib/php/sessions <app>/var/session <app>/var/cache
```

- [ ] `DocumentRoot` (Apache) / `root` (Nginx) points at `app/` or `public/` — not the repo root.
- [ ] `APP_ENV=development` + `FORCE_HTTPS=false` on HTTP-only local environments.
- [ ] `www-data` can write session + cache directories.
- [ ] Browser HSTS cache cleared (or Incognito used) after an HTTPS-enforcement change.
