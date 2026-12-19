---
name: universal-tool-onboarding
description: Onboard any arbitrary CLI tool, runtime, HTTP service or setup script through PROJECT_PROFILE.yaml custom_tools. Use when a new tool, generator or setup script joins the project, or when an existing tool is re-checked; outputs a declared, probed, idempotent, Dev/Test-isolated integration.
---

<!-- tier: all | trigger: new tool / runtime / setup script joins the project | outputs: custom_tools entry + adapter + availability check | acceptance: declared in PROJECT_PROFILE.yaml; availability probe green; adapter isolated; setup script idempotent + dry-run; Dev/Test only -->

# SKILL — Universal Tool Onboarding

Attach an unknown tool without editing a single core template file.

## When
A new CLI tool, runtime, workflow engine, desktop shell or setup script is introduced · an
existing tool is re-evaluated · a tool is only available on one developer machine · a future
tool must be planned for without touching the core template.

## Inputs
`PROJECT_PROFILE.yaml` (`custom_tools`, `setup`, `constraints`), the tool's own documentation
and how it is installed on each `setup.os_targets` entry.

## Steps
1. **Declare it in `custom_tools`** — `name`, `type`
   (`cli` | `http_service` | `workflow_engine` | `desktop_shell` | `runtime`), `check_cmd`
   **or** `endpoint`, `adapter_path`, `capability`, `required_in_dev`, `enabled: false` until
   complete.
2. **Write the availability probe** — `shutil.which` / `subprocess` exit code (Python, respects
   `PATHEXT` on Windows), `Get-Command` (PowerShell), `command -v` (Bash), or an HTTP probe
   with a 2 s timeout for a service. The probe prints a human-readable verdict and returns
   `0` present · `1` runtime error · `2` missing prerequisite.
3. **Follow the 4-step contract** in
   `blueprints/universal/universal-tool-and-setup-adapter.md`: declare → `verify_env` →
   isolated adapter wrapper → dry-run and rollback guard.
4. **Isolate the adapter** under `setup/adapters/<tool>.py` — one module, one tool, no import
   of the tool at module load; the import or subprocess happens inside the adapter call.
5. **Add the setup step** to `setup/install_dev.*` — idempotent (check first, install only on
   miss), dry-run aware, exit codes `0` success / `1` runtime error / `2` missing prerequisite.
6. **Register the port/path** — any endpoint goes into `SYSTEM_INVENTORY.md` §4.2 and binds to
   `127.0.0.1`; any model or asset store goes into §3.4 / §6.1.
7. **Respect the Dev/Test boundary** — the tool runs on the Dev/Test workstation only; it never
   receives production credentials or production data (`AGENTS.md` §2e).
8. **Flip `enabled: true`** only after the probe, the adapter and the dry-run are green.

## Declaration example

```yaml
custom_tools:
  - name: "my_cli"
    type: "cli"
    check_cmd: "my-cli --version"
    adapter_path: "setup/adapters/my_cli.py"
    capability: "scripting"
    required_in_dev: true
    enabled: false
    notes: "Registered via the universal onboarding contract."
```

```python
import shutil, subprocess, sys

def verify_env() -> int:
    exe = shutil.which("my-cli")          # respects PATHEXT on Windows
    if not exe:
        print("MISSING: my-cli is not on PATH")
        return 2                          # 2 = missing prerequisite
    out = subprocess.run([exe, "--version"], capture_output=True, text=True, timeout=10)
    print(out.stdout.strip() or out.stderr.strip())
    return 0 if out.returncode == 0 else 1  # 1 = runtime error

if __name__ == "__main__":
    sys.exit(verify_env())
```

## Acceptance
- [ ] `custom_tools` entry complete (`name`, `type`, `check_cmd` or `endpoint`, `adapter_path`,
  `required_in_dev`).
- [ ] Availability probe green and re-runnable; prints a clear verdict; `2` on a missing tool.
- [ ] Adapter isolated under `setup/adapters/`; one tool per module.
- [ ] Setup script idempotent, dry-run aware, exit codes `0` / `1` / `2`.
- [ ] Port or path registered in `SYSTEM_INVENTORY.md`; loopback bind only.
- [ ] No production credential, host or data in the tool configuration.
- [ ] No core template file modified to accommodate the tool.

## Anti-patterns
Editing the core template for one project · a tool checked only by "it works on my machine" ·
global install in a shared interpreter · an `enabled: true` entry with no adapter · a service
bound to `0.0.0.0` · onboarding a production tool into a Dev/Test AI session.
