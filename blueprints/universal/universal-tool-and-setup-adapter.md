<!-- tier: all | deps: - | load-when: attaching any custom/unknown tool or setup script | acceptance: every custom tool declared in PROJECT_PROFILE.yaml; pre-flight check green; adapter isolated; dry-run + rollback documented -->

# Blueprint — Universal Tool & Setup Adapter

> Onboard **any** arbitrary or future tool — CLI, runtime, HTTP service, workflow engine,
> desktop shell — without modifying a single core template file. The core template stays
> universal; each project declares its own stack in [PROJECT_PROFILE.yaml](../../PROJECT_PROFILE.yaml).

## 1. The 4-Step Universal Integration Contract

Every tool — built in or not yet written — is integrated in exactly these four steps. A step
that is skipped is a defect, even if the tool "already works".

| Step | Name | Artefact | Exit condition |
|---|---|---|---|
| **1** | **Declare** | an entry in `PROJECT_PROFILE.yaml` → `custom_tools` | `name`, `type`, `check_cmd` **or** `endpoint`, `adapter_path`, `required_in_dev`; `enabled: false` until green |
| **2** | **Pre-flight `verify_env`** | `setup/check_prerequisites.*` | availability probe returns `0` and prints a verdict; missing **required** tool ⇒ exit `2` with the install hint |
| **3** | **Isolated adapter wrapper** | `setup/adapters/<tool>.<py\|ps1\|sh>` | one module, one tool, no import/subprocess at module load; the tool is reached only through the adapter |
| **4** | **Dry-run & rollback guard** | in the adapter and in `setup/install_dev.*` | `--dry-run` / `-WhatIf` prints the plan and mutates nothing; the rollback path is documented one line per action |

**Why isolation matters:** the ad-hoc integration lives in the project, not in the template.
When the tool changes or disappears, one adapter directory is deleted — no blueprint, role,
skill or script in the core template is touched.

## 2. Standard project `setup/` folder layout

```
setup/
  check_prerequisites.py      # step 2 — verify_env for every declared tool + runtime
  install_dev.py              # idempotent dev/test install; --dry-run first
  run_local.py                # start the local stack (loopback only, see SYSTEM_INVENTORY.md)
  adapters/
    ollama_adapter.py         # one adapter per external tool
    lmstudio_adapter.py
    <custom_tool>.py
  README.md                   # what each script does, exit codes, rollback
```

Native variants — `check_prerequisites.(py|ps1|sh)`, `install_dev.(py|ps1|sh)`,
`run_local.(py|ps1|sh)` — are allowed per `setup.os_targets` (`[windows, macos, linux]`); the
contract, exit codes and dry-run semantics stay identical on every OS. The Python variant is
the portable default; keep one tool per adapter module.
Script conventions: [scripting-standards.md](../language-stacks/scripting-standards.md).

### 2.1 File responsibilities

| File | Owns | Must not |
|---|---|---|
| `check_prerequisites.*` | probing every runtime, tool and endpoint; printing a table of verdicts | install anything |
| `install_dev.*` | idempotent install of dev/test dependencies; dry-run aware | touch production hosts or write secrets |
| `run_local.*` | starting loopback services and waiting for their health endpoint | bind `0.0.0.0`; start production services |
| `adapters/*` | one thin, tested wrapper per tool (`verify_env`, typed errors) | contain business logic; hard-code credentials |

### 2.2 Calling convention

```bash
python3 setup/check_prerequisites.py --dry-run   # exit 0 when every declared tool is present
python3 setup/install_dev.py --dry-run           # prints the plan, mutates nothing
python3 setup/install_dev.py                     # idempotent install
python3 setup/run_local.py                        # loopback services only
```

## 3. `custom_tools` declaration schema

```yaml
custom_tools:
  - name: "my_tool"              # unique slug, lower_snake_case
    type: "cli"                  # cli | http_service | workflow_engine | desktop_shell | runtime
    check_cmd: "my-tool --version"   # cli / runtime probe (exit 0 = present)
    # endpoint: "http://localhost:9000/health"   # http_service / workflow_engine probe
    adapter_path: "setup/adapters/my_tool.py"
    capability: "scripting"      # the capabilities.* key, or "custom"
    required_in_dev: true        # true = pre-flight fails (exit 2) when it is missing
    enabled: false               # flip to true only after steps 2-4 are green
    notes: "Short why + install hint."
```

### 3.1 `type` values and their probe

| `type` | Probe | Notes |
|---|---|---|
| `cli` | `check_cmd` exit code / `shutil.which` / `Get-Command` | never assume PATH on another machine |
| `runtime` | `check_cmd` version output | pin the version in `SYSTEM_INVENTORY.md` §3.1 |
| `http_service` | `endpoint` GET with a 2 s timeout | loopback only; register the port in `SYSTEM_INVENTORY.md` §4.2 |
| `workflow_engine` | `endpoint` health route | see [node-workflow-integration.md](../automation/node-workflow-integration.md) |
| `desktop_shell` | `check_cmd` or app binary path | see [standalone-app-architecture.md](../desktop/standalone-app-architecture.md) |

## 4. Pre-flight check (`verify_env`) pattern

The probe is deterministic, read-only and prints one line per tool. It never installs.

```python
#!/usr/bin/env python3
"""Verify every tool declared in PROJECT_PROFILE.yaml -> custom_tools (read-only, stdlib only).

Exit codes: 0 every enabled tool is present | 1 runtime error | 2 missing prerequisite or usage error.
"""
from __future__ import annotations

import pathlib
import shutil
import subprocess
import sys
import urllib.request

PROFILE = pathlib.Path(__file__).resolve().parents[1] / "PROJECT_PROFILE.yaml"


def read_custom_tools(path: pathlib.Path) -> list[dict[str, str]]:
    """Minimal stdlib reader for the flat `custom_tools:` list (no PyYAML dependency)."""
    tools: list[dict[str, str]] = []
    in_block = False
    current: dict[str, str] | None = None
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.rstrip()
        if not line or line.lstrip().startswith("#"):
            continue
        if not line.startswith(" "):
            in_block = line.startswith("custom_tools:")
            current = None
            continue
        if not in_block:
            continue
        stripped = line.strip()
        if stripped.startswith("- "):
            current = {}
            tools.append(current)
            stripped = stripped[2:]
        if current is None or ":" not in stripped:
            continue
        key, _, value = stripped.partition(":")
        current[key.strip()] = value.strip().strip('"').strip("'")
    return tools


def probe_cli(check_cmd: str) -> tuple[bool, str]:
    parts = check_cmd.split()
    if not parts or not (shutil.which(parts[0]) or shutil.which(parts[0] + ".exe")):
        return False, f"{check_cmd} -> not on PATH"
    try:
        out = subprocess.run(parts, capture_output=True, text=True, timeout=10)
    except (OSError, subprocess.SubprocessError) as exc:
        return False, str(exc)
    first = ((out.stdout or out.stderr).strip().splitlines() or [""])[0]
    return out.returncode == 0, first or f"exit {out.returncode}"


def probe_http(url: str, timeout: float = 2.0) -> tuple[bool, str]:
    try:
        with urllib.request.urlopen(url, timeout=timeout) as resp:  # loopback only
            return 200 <= resp.status < 300, f"HTTP {resp.status}"
    except OSError as exc:
        return False, str(exc)


def main(argv: list[str]) -> int:
    if any(arg not in ("--dry-run", "-h", "--help") for arg in argv):
        print("usage: check_prerequisites.py [--dry-run]")
        return 2
    if not PROFILE.is_file():
        print(f"FAIL  PROJECT_PROFILE.yaml not found at {PROFILE}")
        return 2
    missing = 0
    for tool in read_custom_tools(PROFILE):
        name = tool.get("name", "<unnamed>")
        if tool.get("enabled", "false").lower() != "true":
            print(f"SKIP  {name}: enabled=false")
            continue
        if tool.get("check_cmd"):
            ok, detail = probe_cli(tool["check_cmd"])
        elif tool.get("endpoint"):
            ok, detail = probe_http(tool["endpoint"])
        else:
            ok, detail = False, "no check_cmd and no endpoint declared"
        if ok:
            print(f"OK    {name}: {detail}")
        elif tool.get("required_in_dev", "true").lower() == "true":
            print(f"FAIL  {name}: {detail}  (required_in_dev: true)")
            missing += 1
        else:
            print(f"WARN  {name}: {detail}  (optional in dev)")
    print(f"summary: {missing} missing required tool(s)")
    return 2 if missing else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
```

Declared tools with `enabled: false` are reported as `SKIP` and never fail the run; an enabled
tool with `required_in_dev: false` reports `WARN` and does not fail either.

## 5. Dry-run and rollback guard

| Guard | Rule |
|---|---|
| **Dry-run** | `--dry-run` (Python/Bash) and `-WhatIf` (PowerShell) print each planned action with its target path; nothing is written, spawned or downloaded |
| **Idempotence** | check → act → re-check; a second run reports `no change` |
| **Rollback** | every mutating step names its undo in one line (`apt remove`, `rm -rf <dir>`, restore snapshot) or states explicitly that it is additive only |
| **Exit codes** | `0` all green · `1` runtime error · `2` missing prerequisite (`required_in_dev: true`) or usage error |
| **Cross-platform** | `pathlib.Path` + `shutil.which` in Python; no GNU-only flags in Bash (macOS ships Bash 3.2 / BSD `sed`); `Get-Command` in PowerShell |
| **Secrets** | read from env or the secret store; never echoed, never written into `setup/` |
| **Scope** | Dev/Test workstation only; no production host, credential or data (`AGENTS.md` §2e) |

## 6. Onboarding a brand-new tool (checklist)

1. Add the `custom_tools` entry with `enabled: false` and `required_in_dev` set.
2. Re-run `setup/check_prerequisites.py --dry-run` and confirm the tool is reported as SKIPPED.
3. Write `setup/adapters/<tool>.py` with `verify_env()` and the minimal typed call surface.
4. Add the idempotent install step to `setup/install_dev.*` (dry-run aware).
5. Register port / model path / data path in `SYSTEM_INVENTORY.md`.
6. Run: pre-flight → `install_dev --dry-run` → `install_dev` → adapter smoke test.
7. Set `enabled: true` and record the version in the project `AGENTS.md` / ADR.
8. **No file outside the project `setup/` folder and `PROJECT_PROFILE.yaml` was modified** —
   if one was, the integration is wrong.

Operator procedure: [../../skills/universal-tool-onboarding/SKILL.md](../../skills/universal-tool-onboarding/SKILL.md).

## 7. Acceptance

- [ ] Every tool used by the project appears in `custom_tools` with `type`, probe and `adapter_path`.
- [ ] `setup/check_prerequisites.*` probes every declared tool and exits `0` / `1` / `2` deterministically (`2` = required tool missing).
- [ ] `setup/install_dev.*` is idempotent and honours `--dry-run` / `-WhatIf`.
- [ ] `setup/run_local.*` starts loopback services only and waits for their health endpoint.
- [ ] Adapters are isolated one-tool-per-module under `setup/adapters/`.
- [ ] Rollback for every mutating step is documented (or the step is explicitly additive).
- [ ] No core template file modified to onboard the tool.
- [ ] Roles/skills/blueprints activated from `PROJECT_PROFILE.yaml` via
  [../../roles/_routing_matrix.md](../../roles/_routing_matrix.md) §5.

