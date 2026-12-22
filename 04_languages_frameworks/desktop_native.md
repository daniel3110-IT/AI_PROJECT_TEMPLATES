# Native Desktop — Abstract Rules

## Rust Desktop (Tauri backend, Iced, Slint, egui)
- Ownership-safe async state channels between UI and core; no shared mutable state across threads.
- Zero-copy IPC where possible; serialize only at the boundary.
- Minimal binary size: strip symbols, optimize for size, avoid heavy runtime dependencies.
- Strict separation: UI thread renders; worker threads own I/O and compute.
- Explicit error propagation via Result types; no panics in user-facing paths.
- State updates flow through message passing; UI never mutates core state directly.

## C/C++ Native Desktop (Qt, GTK, Win32, ImGui)
- Deterministic widget lifecycle: creation, ownership, destruction order defined.
- RAII everywhere; no raw owning pointers; smart pointers for heap ownership.
- Signal/slot or callback connections cleaned up on destruction; no dangling handlers.
- Hardware-accelerated rendering paths preferred; avoid per-frame allocations.
- Native OS integration through documented platform APIs; guard platform-specific code.
- No blocking I/O on the UI event loop.

## Python Desktop (PyQt/PySide, CustomTkinter, wxPython)
- UI main thread strictly isolated from background workers; long tasks in worker threads/processes.
- Cross-thread updates via signals/queues, never direct widget access.
- Memory cleanup: drop references to large objects; disconnect signals on widget close.
- Standalone bundling: freeze dependencies, exclude dev tooling, verify on clean machines.
- Startup time budget: defer non-critical imports and heavy initialization.
- Explicit exception handling in workers; errors surfaced to the UI.

## Java Desktop (JavaFX, Swing)
- UI-thread (EDT/JavaFX Application Thread) discipline: no blocking calls on the UI thread.
- Background tasks with progress and cancellation support.
- JVM tuning: reasonable initial heap, avoid excess module loading; startup budget defined.
- Modular packaging with jlink for minimal runtime images; no full JDK shipping.
- Resource cleanup on window close; no listener leaks.

## Cross-Cutting Rules
- Responsive UI: any operation over ~100ms runs off the UI thread with feedback.
- Graceful shutdown: flush state, cancel timers, release OS resources.
- Crash reporting and recovery: autosave user work where feasible.
- Accessibility: keyboard navigation, screen-reader labels where the toolkit supports it.
- Auto-update mechanism designed before first release; signature-verified updates.

## Checklist
- [ ] UI thread never blocks
- [ ] Ownership/cleanup deterministic
- [ ] Worker threads own I/O and compute
- [ ] Bundle/runtime minimized
- [ ] Graceful shutdown implemented
