# Web-Native Desktop — Abstract Rules (Tauri, Electron, PWA)

## Tauri
- Lightweight system webview + Rust core; keep the Rust core small and focused.
- Minimal RAM footprint: avoid loading unused plugins; lazy-init heavy subsystems.
- Strict IPC command boundaries: explicit commands, typed payloads, validated inputs.
- Capabilities/permissions scoped to the minimum required; no blanket filesystem or shell access.
- Frontend never executes privileged operations directly; all privileged actions go through audited commands.
- CSP configured; no remote content in the privileged window by default.

## Electron
- Process isolation: renderers sandboxed; node integration disabled in renderers.
- contextBridge preload exposes the minimal, validated API surface.
- All IPC validated on the main process; never trust renderer input.
- Chromium memory reduction: single-window where possible, lazy-load secondary windows, avoid duplicate Chromium instances.
- Bundle size reduction: exclude unused locales, tree-shake renderer bundles, prune dev dependencies from packaging.
- Auto-update with signature verification; staged rollouts.
- Disable the remote module; CSP enforced.

## PWA
- Service worker caching strategy per resource class: cache-first for static assets, network-first for API, stale-while-revalidate where acceptable.
- Offline-first resilience: app shell cached; queued mutations with background sync where supported.
- Versioned caches; old caches purged on activate; skip-waiting strategy explicit.
- Installability: manifest with icons, start URL, display mode; maskable icons.
- Native OS shell integration: window controls overlay, shortcuts, file handlers where supported.
- Update flow: prompt user or silent update with reload notice; never strand users on stale shells.

## Cross-Cutting Rules
- Security baseline: CSP, least-privilege IPC surface, validated boundaries.
- Update mechanism signature-verified and rollback-capable.
- Local storage: IndexedDB/local files with schema versioning and migration.
- Crash resilience: recover unsaved state on restart.

## Checklist
- [ ] Privileged surface minimal and validated
- [ ] Sandbox/isolation enforced
- [ ] Caching strategies per resource class
- [ ] Memory and bundle budgets defined
- [ ] Signed auto-updates
