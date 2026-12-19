---
name: cross-platform-scripting
description: Author fail-fast, dry-run-first operational scripts in PowerShell, Bash 3.2+ or Python for Linux, macOS and Windows. Use when a setup, install or maintenance script is written or changed; outputs a deterministic script with explicit exit codes and a verified dry-run path.
---

<!-- tier: all | trigger: new or changed PowerShell / Bash / Python operational script | outputs: deterministic script + dry-run evidence | acceptance: fail-fast header; --dry-run / -WhatIf honoured; exit codes 0/1/2 asserted; idempotent re-run -->

# SKILL — Cross-Platform Scripting

Write operational scripts that cannot surprise the operator.

## When
A new `setup/` script · a PowerShell (`.ps1`), Bash (`.sh`) or Python CLI script is added or
changed · a script must run on Linux, macOS and Windows · a dry-run flag is missing · a script
grew past the 350-line cap.

## Inputs
`PROJECT_PROFILE.yaml` (`setup.os_targets`, `setup.script_language`,
`constraints.require_dry_run_on_scripts`) and the task the script performs.

## Steps
1. **Choose one language per `os_targets`** — Python (stdlib) for portability; a native
   `*.ps1` + `*.sh` pair when OS-native behaviour is required.
2. **Add the fail-fast header** per `blueprints/language-stacks/scripting-standards.md`:
   PowerShell `Set-StrictMode -Version Latest` + `$ErrorActionPreference = 'Stop'`;
   Bash `set -euo pipefail`; Python: no bare `except`, explicit `raise`/`sys.exit`.
3. **Implement the dry-run switch first** — `--dry-run` (Bash/Python) and `-WhatIf`
   (PowerShell): print the planned actions, mutate nothing, exit `0`.
4. **Guard every mutation** behind one helper (`run` / `Invoke-Step`) that respects the switch —
   no scattered `if ($DryRun)` branches.
5. **Reserve the exit codes** — `0` success · `1` runtime error · `2` missing prerequisite
   (a usage error is also `2`, which is argparse's native code); never invent a fourth meaning.
6. **Use portable paths** — `pathlib.Path` (Python), `Join-Path` (PowerShell); quote every
   variable in Bash; no hard-coded `/` or `\\` in a cross-platform script.
7. **Stay macOS-safe in Bash** — shebang `#!/usr/bin/env bash`; Bash **3.2 compatible** (no
   `declare -A`, no `mapfile`, no GNU-only `sed -i`); Zsh users run the same script via the
   shebang.
7. **Make it idempotent** — pre-check state, change only what is missing; a second run is a no-op.
8. **Validate secrets handling** — read credentials from env or the secret store; no literal
   in the file (`scripts/audit/secret_scanner.py` must exit 0).
9. **Prove it** — run the syntax gate and one dry-run; paste the command + exit code into the
   change note.

## Syntax gate commands

```bash
bash -n script.sh
python3 -m py_compile script.py
pwsh -NoProfile -Command '$null = [System.Management.Automation.Language.Parser]::ParseFile("script.ps1", [ref]$null, [ref]$e); if ($e.Count) { $e; exit 1 }'
python3 script.py --dry-run; echo "exit=$?"
```

## Acceptance
- [ ] Fail-fast header present in the script.
- [ ] `--dry-run` / `-WhatIf` implemented and exercised; the run exits `0` and mutates nothing.
- [ ] Exit codes `0` / `1` / `2` asserted for success, runtime error and missing prerequisite.
- [ ] Portable path handling; no hard-coded separator in a cross-platform script.
- [ ] Bash script is 3.2+ compatible (macOS default shell) and uses `#!/usr/bin/env bash`.
- [ ] Idempotent — verified by a second run.
- [ ] No secret literal; env or secret store only.
- [ ] Syntax gate clean; script under the 350-line cap.

## Anti-patterns
Mutating before parsing the arguments · `set -e` without `pipefail` · unquoted Bash variables ·
`catch { }` swallowing errors · one script for both OS targets full of `if ($IsWindows)` ·
asking the operator to "just run it and see".
