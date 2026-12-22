# 02 — Tech Stack & Infrastructure (Project-Knowledge Template)

> Template module. Replace guidance with verified project facts; keep the structure.
> Covers: stack choices · container/compose design · resource & log policy ·
> two-mode init · Dev/Test vs Production handover · CI & quality gates.

## 1. Stack

| Component | Choice | Notes |
|---|---|---|
| Language | `<lang >= x>` | ... |
| Web server / runtime | ... | ... |
| Database | ... | one authoritative schema |
| Extensions / key libraries | ... | pinned; installed explicitly |
| Frontend | ... | no bundler / CDN unless decided |

No-framework/no-dependency policy: adding a framework, package manager, CDN or build
step requires an explicit recorded decision — never a side effect of a feature slice.

## 2. Image / runtime definition

- Base image and how missing extensions are installed explicitly.
- Upload/request limits that must be set at the runtime config.
- Serve the public subdirectory as the doc root; do not rewrite the tree.

## 3. Container / compose topology

| Stack | File | Purpose | UI |
|---|---|---|---|
| Production | `...` | ... | loopback `127.0.0.1:...` |
| Quick dev | `...` | ... | ... |
| Full dev | `...` | ... | ... |

Design rules: explicit project name; explicit networks (internal core + edge);
loopback-only port publishing; DB never published in production; healthchecks on
app + db; log rotation on every service; named volumes for persistence; hot-reload
in dev.

## 4. Resource & log policy

- Dev stacks stay unthrottled; staging/production get explicit CPU/RAM limits.
- The real dev guards are healthchecks + log rotation + loopback binding.
- Log driver: json-file with max-size / max-file on every service.

## 5. Port map (all loopback)

| Port | Service | Stack |
|---|---|---|
| ... | ... | ... |

Pick ports that avoid known host clashes; document the full map.

## 6. Dev/Test vs Production separation (binding)

- AI operates in Dev/Test only; production is AI-free.
- No production credential in Dev/Test or in a prompt.
- The only Dev/Test -> Production path is a checksummed handover package executed by
  a human (`../blueprints/infrastructure/prod-handover-protocol.md`).
- No production data in Dev/Test AI contexts.

## 7. CI & quality gates

- CI: syntax sweep + repo-wide audit; container stack smoke.
- Local gate before commit: one-command syntax + audit + exit-code contract.
- Test entry points: smoke, RBAC, core-only, unit discovery.
- Static config in repo: linter/formatter/editorconfig.

## 8. One-command dev/test lifecycle

```bash
bash scripts/<setup>.sh --clean      # clean baseline
bash scripts/<setup>.sh --with-demo  # + demo dataset
bash scripts/<reset>.sh              # destructive reset + re-seed
```

Dev/Test credentials are fictional only and live outside production import paths.
