---
name: desktop-ipc-security
description: Harden the renderer-to-main boundary of an Electron, Tauri or Python desktop client. Use when IPC channels are added or reviewed, when a renderer needs OS access, or when a desktop security audit is due; outputs a hardened IPC configuration with a whitelisted API and validated payloads.
---

<!-- tier: opt,T2,T3,T4 | trigger: desktop client IPC change / renderer OS access / desktop security review | outputs: hardened main-process config + whitelisted API | acceptance: contextIsolation on; nodeIntegration off; sandbox on; payload validated; children cleaned up -->

# SKILL — Desktop IPC Security

Treat the renderer as untrusted and the main process as the only privileged actor.

## When
A new IPC channel or preload method is added · a renderer asks for filesystem, shell or
network access · a desktop client security review is due · a child process survives app quit.

## Inputs
The main-process bootstrap file, the preload script, the IPC handler map, and
`PROJECT_PROFILE.yaml` (`capabilities.desktop_client`).

## Steps
1. **Lock the `BrowserWindow` webPreferences** — `contextIsolation: true`,
   `nodeIntegration: false`, `sandbox: true`, `webSecurity: true`; no `nodeIntegrationInWorker`.
2. **Expose a whitelist only** — `contextBridge.exposeInMainWorld` publishes named, typed
   methods; never export `ipcRenderer`, `require` or a dynamic channel name.
3. **Use fixed channel names** — a closed channel map (`files:read`, `app:quit`), no string
   concatenation from renderer input.
4. **Validate every payload in the main process** — type, schema, size cap, allow-listed
   values; a failed validation returns an error and logs once, never throws into the renderer.
5. **Deny path traversal for any file API** — resolve against the OS user-data directory
   (`%APPDATA%\<App>\` · `~/Library/Application Support/<App>/` · `~/.config/<app>/`) and
   reject anything outside it.
6. **Set the renderer CSP** — no `unsafe-inline`, no remote script origin; block
   `will-navigate` / `setWindowOpenHandler` to external hosts by default.
7. **Track child processes** — spawn only from the main process, store the PID, kill the tree
   on `before-quit` and on crash (`process.on('exit')` cleanup). Do **not** rely on
   `window-all-closed` alone: on macOS the app stays alive after the last window closes.
   On Windows use `taskkill /PID <pid> /T /F` as the tree-kill fallback; on Linux/macOS kill
   the process group (`process.kill(-pid)`).
8. **Verify** — inspect the built bundle for the three flags, grep the renderer for
   `ipcRenderer`, then exercise one rejected payload and one happy path.

## Reference configuration

```js
// main.js — Electron baseline
const win = new BrowserWindow({
  webPreferences: {
    preload: path.join(__dirname, 'preload.js'),
    contextIsolation: true,
    nodeIntegration: false,
    sandbox: true,
    webSecurity: true,
  },
});
```

```js
// preload.js — whitelist only
const { contextBridge, ipcRenderer } = require('electron');
contextBridge.exposeInMainWorld('api', {
  readConfig: (key) => ipcRenderer.invoke('config:read', { key }),
});
```

## Acceptance
- [ ] `contextIsolation: true`, `nodeIntegration: false`, `sandbox: true` present in the build.
- [ ] `contextBridge` exposes a named whitelist; no `ipcRenderer` or `require` in the renderer.
- [ ] Channel names come from a fixed map; no renderer-controlled channel string.
- [ ] Main process validates every payload (schema, type, size) and rejects out-of-scope paths.
- [ ] CSP set; navigation and new windows restricted by default.
- [ ] Child processes tracked and terminated on quit and on crash on Windows, macOS and Linux.
- [ ] One rejected payload and one happy path exercised and recorded.

## Anti-patterns
`nodeIntegration: true` "just for the file dialog" · exposing `ipcRenderer` wholesale ·
trusting a renderer-supplied path · `shell.openExternal(userInput)` unvalidated · spawning a
detached child with no teardown · disabling the sandbox to make a package work.
