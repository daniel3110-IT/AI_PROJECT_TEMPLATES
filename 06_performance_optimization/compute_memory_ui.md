# Compute, Memory & UI — Performance Rules

## Algorithmic Complexity
- Know the complexity of hot paths; replace quadratic scans with maps/sorts where measured.
- Avoid repeated work: memoize pure expensive computations; hoist invariants out of loops.
- Batch I/O and network round-trips; parallelize independent async work.
- Paginate or stream anything unbounded.

## Async I/O & Concurrency
- Overlap independent I/O; never serialize when parallel is safe.
- Lock-free where possible; lock ordering documented when not.
- Backpressure on every queue; bounded buffers; drop or spill policies explicit.
- Connection reuse (HTTP keep-alive, pooling) everywhere.

## Asset & Bundle Compression
- Tree-shake and minify production bundles; split by route.
- Compress text assets (Brotli/gzip); modern image formats with responsive sizes.
- Font subsetting; lazy-load below-the-fold media.
- Budget per bundle; CI gate on size regressions.

## CDN & Edge Caching
- Immutable, hashed static assets with long cache TTLs.
- Edge caching for public responses; cache keys include tenant where relevant.
- Stale-while-revalidate for content that tolerates slight staleness.

## 60fps UI Rendering
- Animate only transform/opacity; avoid layout-triggering properties in animations.
- Virtualize long lists; windowing for large datasets.
- Avoid per-frame allocations and synchronous layout reads in loops.
- Offload heavy computation to workers; keep input latency under one frame.
- Debounce/throttle high-frequency events.

## Minimal Footprints (Containers/VMs/Desktop)
- Trim images: minimal bases, no build tools in runtime layers.
- Right-size CPU/memory requests; measure actual usage.
- Startup budget: lazy-init heavy subsystems; measure cold start.
- Idle memory budget for desktop apps; release caches under memory pressure.

## Checklist
- [ ] Hot path complexity measured
- [ ] Queues bounded with backpressure
- [ ] Bundle budgets in CI
- [ ] Animations GPU-composited
- [ ] Lists virtualized
- [ ] Footprint measured and budgeted
