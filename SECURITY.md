# SECURITY.md — Security Policy

> Scope: this repository is a **template library** (Markdown, YAML and stdlib-only
> Python helpers) — it ships no runnable service and stores no customer data.
> The policy below covers (1) this repository itself and (2) the mandatory security
> rules a project bootstrapped from it inherits.

## 1. Supported versions

| Version | Supported |
|---|---|
| `v1.12.x` (current) | ✅ security fixes |
| `v1.11.x` | PATCH fixes only |
| `< v1.11` | ❌ no support |

Upgrade guidance: copy the changed artifacts into your project — see `README.md` §2,
Option C (brownfield adoption).

## 2. Reporting a vulnerability

- **Do not open a public issue for a suspected vulnerability.**
- Use the repository's private GitHub Security Advisory form (Report a vulnerability)
  or contact the publisher listed in [`PROVENANCE.md`](PROVENANCE.md) §1 directly.
- Include: affected file(s) and version, a minimal reproduction, impact, and a
  suggested fix if known.
- Expect an acknowledgement within 48 hours; fixes ship as a PATCH/MINOR entry in
  [`PROVENANCE.md`](PROVENANCE.md) §2.2.

## 3. What counts as a vulnerability here

| Class | Example |
|---|---|
| Secret leakage | A real token, key, password or `.env` value committed anywhere in the tree |
| Contract bypass | An artifact that tells an agent to reach Production or auto-approve spend (`AGENTS.md` §2c, §2e) |
| Unsafe default | A blueprint that enables root containers, `0.0.0.0` binds or disabled TLS checks by default |
| Script defect | Path traversal, command injection or a destructive default in `scripts/` |

## 4. Mandatory rules inherited by every bootstrapped project

1. **Secrets only from env or an encrypted store** — never in code, docs or commits
   (`blueprints/security/secrets-and-crypto.md`).
2. **Dev/Test-only AI** — AI agents never touch Production; the only handover path
   is the checksummed package (`AGENTS.md` §2e).
3. **`security_mode: local-only`** blocks every external LLM call (`AGENTS.md` §2f).
4. **Infrastructure safety protocol** — read-only discovery → snapshot/rollback plan →
   execute → update `SYSTEM_INVENTORY.md` (`roles/_routing_matrix.md` §5).
5. **Least privilege** — RBAC, session hardening, audit trail
   (`blueprints/security/session-hardening.md`, `blueprints/security/audit-trail.md`).
6. **No production data in a Dev/Test context** — PII never leaves Production.

## 5. Automated security gates

| Gate | Command | When |
|---|---|---|
| Secret scan | `python3 scripts/audit/secret_scanner.py` | every change / CI |
| Repo integrity | `python3 scripts/audit/verify_repo_integrity.py --strict` | every change / CI |
| CI lint | `.github/workflows/template-lint.yml` | push / pull request / manual dispatch |

A release is not tagged until both audit scripts exit `0` (`PROVENANCE.md` §2.1).

## 6. Out of scope

- Vulnerabilities in a **downstream project** bootstrapped from this template —
  report them to that project's maintainers.
- Third-party content (fonts, sample data, referenced assets) keeps its own terms.

## 7. Related documents

| Document | Role |
|---|---|
| [`AGENTS.md`](AGENTS.md) | Behaviour contract (§2c decision gate, §2e Dev/Test boundary, §2f capabilities) |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Contribution + validation checklist |
| [`MAINTAINERS.md`](MAINTAINERS.md) | Release + maintenance process |
| [`PROVENANCE.md`](PROVENANCE.md) | Provenance, versioning, license |
