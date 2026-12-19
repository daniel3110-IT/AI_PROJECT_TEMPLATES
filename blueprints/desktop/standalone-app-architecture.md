<!-- tier: opt,T2,T3,T4 | deps: security/secrets-and-crypto.md | load-when: Electron / Tauri / Python GUI desktop client | acceptance: contextIsolation on; nodeIntegration off; sandbox on; typed IPC whitelist; OS-standard user data paths; child processes cleaned up -->

# Blueprint — Standalone Desktop App Architecture

> A desktop client is a **three-layer system**: an untrusted renderer, a privileged main
> process, and local services behind a loopback contract. Data lives where the OS expects it.

## 1. Process topology

```
[Renderer / UI]  <--Typed IPC (contextBridge, whitelist)-->  [Main / Core]  <--Local HTTP / CLI-->  [Local Services]
   sandboxed                                                  privileged                             loopback only
   no Node, no fs, no shell                                   validates payloads                     Ollama · LM Studio
   presentation only                                          owns windows, files, children          n8n · ComfyUI · DB
```

| Layer | Owns | Must not |
|---|---|---|
| **Renderer / UI** | views, component state, formatting, calls to the whitelisted preload API | touch the filesystem, spawn processes, hold secrets, contain business rules |
| **Main / Core** | window lifecycle, IPC validation, file and process access, config loading | expose raw Node primitives to the renderer, trust a payload |
| **Local Services** | inference, automation, persistence | be exposed beyond `127.0.0.1` |

The renderer ↔ main boundary is a contract in the sense of
`../api/api-contract.md`: named channels, typed arguments, one validated payload shape.
Security baseline: [../../skills/desktop-ipc-security/SKILL.md](../../skills/desktop-ipc-security/SKILL.md).

## 2. Mandatory `webPreferences` baseline (Electron)

```js
new BrowserWindow({
  webPreferences: {
    preload: path.join(__dirname, 'preload.js'),
    contextIsolation: true,
    nodeIntegration: false,
    sandbox: true,
    webSecurity: true,
  },
});
```

Tauri equivalent: a minimal `allowlist` in `tauri.conf.json` with only the commands the UI
actually calls. Python GUI (PySide/Qt): no `eval`, no `shell=True`, signals instead of direct
cross-thread mutation.

## 3. Typed IPC surface

| Channel | Direction | Payload | Validation in main |
|---|---|---|---|
| `config:read` | renderer → main | `{ key: string }` | key is in a fixed allow-list |
| `config:write` | renderer → main | `{ key: string, value: string }` | key allow-listed, value length-capped |
| `files:pick` | renderer → main | `{ purpose: "open" \| "save" }` | purpose enum only, dialog opens in main |
| `job:status` | main → renderer | `{ jobId: string, state: string }` | origin is the main process |
| `app:quit` | renderer → main | `{}` | no arguments accepted |

Rules: fixed channel names from a closed map · no renderer-provided channel string · size cap on
every string · every handler wrapped in a single validation helper · a rejected payload returns
an error object and logs once — it never throws into the renderer.

## 4. OS-standard data locations

| Data | Windows | macOS | Linux |
|---|---|---|---|
| User data (DB, settings) | `%APPDATA%\<App>\` | `~/Library/Application Support/<App>/` | `~/.config/<app>/` |
| Cache (regenerable) | `%LOCALAPPDATA%\<App>\Cache\` | `~/Library/Caches/<App>/` | `~/.cache/<app>/` |
| Logs | `%LOCALAPPDATA%\<App>\Logs\` | `~/Library/Logs/<App>/` | `~/.local/state/<app>/logs/` |
| Secrets | Windows Credential Manager | macOS Keychain | secret service / encrypted vault |

Rules:
- Resolve paths through the shell API (`app.getPath('userData')`, Tauri `path::app_data_dir`)
  — never `__dirname`, never an absolute development path, never a hard-coded `~`.
- The install directory is **read-only** at runtime; nothing is written next to the binary.
- The registry of real paths per machine belongs in `SYSTEM_INVENTORY.md` §6.1.

## 5. Child-process lifecycle

| Phase | Action |
|---|---|
| Spawn | only from the main process; record `pid`, command, start time |
| Health | poll the local health endpoint before the UI enables the feature |
| Crash | surface a single user-readable error; no silent restart loop (max 1 retry) |
| Quit / window-all-closed | `before-quit` → graceful stop (`SIGTERM`), then kill the tree (`taskkill /PID <pid> /T /F` on Windows, `process.kill(-pid)` on macOS/Linux) |
| Crash of the app itself | `process.on('exit')` best-effort teardown; a watchdog on the next start |

macOS note: the app stays alive after the last window closes (`window-all-closed` does not
quit), so teardown must hang on `before-quit` / `will-quit` — never on `window-all-closed`
alone. Windows note: the tree-kill flag `/T` is what removes the grandchildren.

An orphaned process after quit is a release-blocking defect on every platform.

## 6. Optional integrations stay optional

Auto-update, telemetry, cloud sync and remote content are **optional integrations** behind a
flag with default OFF — the core app must start and be fully usable without them
(`../architecture/decoupling-core-integrations.md`).

## 7. Acceptance

- [ ] `contextIsolation: true`, `nodeIntegration: false`, `sandbox: true` verified in the build.
- [ ] `contextBridge` exposes a named whitelist; no `ipcRenderer` or `require` in the renderer.
- [ ] Every IPC channel appears in the table above; payloads validated in the main process.
- [ ] User data, cache, logs and secrets resolved via OS-standard paths on Windows, macOS and Linux; install dir read-only.
- [ ] Child processes tracked and terminated on quit and on crash — no orphan on any platform.
- [ ] Renderer CSP set; navigation and new windows restricted by default.
- [ ] Optional integrations (update, telemetry, sync) default OFF; the core runs without them.
- [ ] Reproducible build with pinned runtime versions.
