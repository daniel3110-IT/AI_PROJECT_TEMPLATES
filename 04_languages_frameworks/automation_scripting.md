# Automation & Scripting — Abstract Rules

## Bash
- POSIX portability where feasible; document bashisms when used deliberately.
- Strict fail-fast flags at the top of every script (errexit, nounset, pipefail).
- Quote all variable expansions; no word-splitting surprises.
- Idempotent operations: safe to re-run; check-then-act where needed.
- Trap cleanup for temp files and background processes.
- Small functions with local variables; no global state sprawl.
- Explicit exit codes; errors to stderr; usage/help output documented.

## PowerShell
- Object pipeline efficiency: filter early, avoid formatting commands mid-pipeline.
- Cross-platform compatibility: check platform before OS-specific calls; use cross-platform path APIs.
- Explicit error handling: prefer terminating errors for failures; try/catch around risky operations.
- Idempotent cmdlets/scripts; dry-run support for destructive operations.
- Parameters validated with attributes; no positional-only ambiguity.
- Secrets never in script files or history; use secure vaults.

## Ansible
- Idempotent roles: every task declares desired state, not steps.
- Clean inventory/group_vars separation; environment-specific values in group_vars, never in roles.
- Vault for secrets; vaulted files excluded from logs; no secrets in plain tasks.
- Roles single-purpose; handlers for restarts; tags for selective runs.
- No shell/command when a native module exists; when required, idempotency guards.
- Check mode supported by every task.

## Cross-Cutting Rules
- Scripts are deterministic and re-runnable; no hidden environment assumptions.
- Configuration via flags/env, with sensible defaults; document every input.
- Logging: informative, no secrets, timestamps where helpful.
- Long-running automation: checkpointing and resume support.

## Checklist
- [ ] Fail-fast flags
- [ ] Idempotent re-runs
- [ ] Secrets vaulted/injected
- [ ] Exit codes meaningful
- [ ] Check/dry-run mode
