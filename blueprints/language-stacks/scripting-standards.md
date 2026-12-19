<!-- tier: all | deps: - | load-when: writing PowerShell / Bash / Python CLI scripts | acceptance: fail-fast header; --dry-run / -WhatIf honoured; exit codes 0/1/2 deterministic; idempotent re-run -->

# Blueprint — Cross-Platform Scripting Standards

> Copy-ready starter templates for operational scripts on **Linux, macOS and Windows**. Every
> script carries a fail-fast header, a dry-run switch and fixed exit codes.
> Operator procedure: [../../skills/cross-platform-scripting/SKILL.md](../../skills/cross-platform-scripting/SKILL.md).

## 1. Non-negotiable rules

| Rule | PowerShell | Bash | Python |
|---|---|---|---|
| Minimum runtime | PowerShell 7.2+ (`pwsh`) | **Bash 3.2+** (macOS default) · Zsh 5 | Python 3.10+ |
| Fail fast | `Set-StrictMode -Version Latest` + `$ErrorActionPreference = 'Stop'` | `set -euo pipefail` | no bare `except`; explicit `raise` / `sys.exit` |
| Dry-run | `-WhatIf` (`SupportsShouldProcess`) | `--dry-run` | `--dry-run` (`argparse`) |
| Exit codes | `0` ok · `1` runtime error · `2` missing prerequisite / usage | `0` ok · `1` runtime error · `2` missing prerequisite / usage | `0` ok · `1` runtime error · `2` missing prerequisite / usage |
| Paths | `Join-Path` | `"$DIR/..."` with quoted vars | `pathlib.Path` |
| Idempotence | check before set | check before set | check before set |
| Secrets | env / secret store | env / secret store | env / secret store |
| Portability trap | `$IsWindows` / `$IsMacOS` only in PS 6+ | no `declare -A`, `mapfile`, GNU-only `sed -i` | no `os.system`, no `shell=True` |

## 2. PowerShell starter (`.ps1`)

```powershell
#Requires -Version 7.2
<#
.SYNOPSIS
  Starter template: fail-fast + -WhatIf.
.EXAMPLE
  ./install_dev.ps1 -WhatIf
#>
[CmdletBinding(SupportsShouldProcess = $true)]
param(
  [string]$TargetDir = (Join-Path $env:LOCALAPPDATA 'MyApp')
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

function Test-Prerequisite {
  if (-not (Get-Command python3 -ErrorAction SilentlyContinue)) {
    Write-Error 'python3 not found on PATH'
    exit 1
  }
}

Test-Prerequisite

if ($PSCmdlet.ShouldProcess($TargetDir, 'Create directory')) {
  New-Item -ItemType Directory -Force -Path $TargetDir | Out-Null
}
Write-Host "done: $TargetDir"
exit 0
```

Usage-error path: `throw`/`Write-Error` on a bad parameter and `exit 2` before any action.

## 3. Bash starter (`.sh`) — macOS 3.2+ and Linux safe

```bash
#!/usr/bin/env bash
# Fail-fast + dry-run starter template (Bash 3.2+ / Zsh 5 safe — no GNU-only builtins).
set -euo pipefail
IFS=$'\n\t'

DRY_RUN=0
TARGET_DIR="${HOME}/.local/share/myapp"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --dry-run) DRY_RUN=1; shift ;;
    --target)  [[ $# -ge 2 ]] || { echo "missing value for --target" >&2; exit 2; }
               TARGET_DIR="$2"; shift 2 ;;
    -h|--help) echo "usage: $0 [--dry-run] [--target DIR]"; exit 0 ;;
    *) echo "unknown argument: $1" >&2; exit 2 ;;
  esac
done

run() {
  if [[ "$DRY_RUN" -eq 1 ]]; then
    local joined
    joined="$(printf '%q ' "$@")"
    printf '[dry-run] %s\n' "${joined% }"
  else
    "$@"
  fi
}

command -v python3 >/dev/null 2>&1 || { echo "python3 not found on PATH" >&2; exit 2; }

run mkdir -p "$TARGET_DIR"
echo "done: $TARGET_DIR"
```

## 4. Python starter (`.py`, stdlib only, cross-platform)

```python
#!/usr/bin/env python3
"""Fail-fast + --dry-run starter template (Linux, macOS, Windows — Python 3.10+)."""
from __future__ import annotations

import argparse
import pathlib
import sys


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Create the local app directory.")
    parser.add_argument("--dry-run", action="store_true", help="print the plan, change nothing")
    parser.add_argument("--target", default=str(pathlib.Path.home() / ".local/share/myapp"))
    return parser


def run(cmd: str, dry_run: bool) -> None:
    print(f"[dry-run] {cmd}" if dry_run else f"[exec] {cmd}")


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    target = pathlib.Path(args.target).expanduser()
    if target.exists() and target.is_file():
        print(f"error: {target} is a file, not a directory", file=sys.stderr)
        return 1
    run(f"mkdir -p {target}", args.dry_run)
    if not args.dry_run:
        target.mkdir(parents=True, exist_ok=True)
    print(f"done: {target}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        sys.exit(1)
```

`argparse` exits with `2` on a usage error by itself — do not override that code.

## 5. Verification commands

```bash
bash -n script.sh
python3 -m py_compile script.py
python3 script.py --dry-run; echo "exit=$?"
pwsh -NoProfile -Command '$e=$null; [void][System.Management.Automation.Language.Parser]::ParseFile("script.ps1",[ref]$null,[ref]$e); if($e){$e;exit 1}'
```

## 6. Acceptance

- [ ] Fail-fast header present in every script.
- [ ] `--dry-run` / `-WhatIf` exercised; the run exits `0` and mutates nothing.
- [ ] Exit codes `0` / `1` / `2` asserted for success, runtime error and missing prerequisite.
- [ ] Portable paths; no hard-coded separator in a cross-platform script.
- [ ] Bash 3.2+ compatible (`#!/usr/bin/env bash`, no `declare -A` / `mapfile` / GNU-only `sed -i`).
- [ ] Python starter runs on Python 3.10+ with the standard library only.
- [ ] Idempotent — a second run reports no change.
- [ ] No secret literal; env or secret store only.
- [ ] Syntax gate clean; each script under the 350-line cap (`AGENTS.md` §2d).
- [ ] `setup/` placement follows
  [../universal/universal-tool-and-setup-adapter.md](../universal/universal-tool-and-setup-adapter.md).
