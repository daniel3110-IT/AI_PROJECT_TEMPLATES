# Systems & Low-Level — Abstract Rules

## Rust
- Ownership/borrowing discipline: no needless clones; borrow where possible, own where required.
- Zero-cost abstractions: iterators and generics over dynamic dispatch on hot paths.
- Explicit error handling: Result for recoverable, panic only for programmer errors.
- Safe concurrency: Send/Sync respected; channels or scoped threads over shared mutation.
- Minimal `unsafe` boundaries: isolated, documented invariants, audited.
- Lifetimes make ownership explicit; no reference cycles without weak references.
- Async: no blocking calls inside async contexts; bounded channels with backpressure.

## C
- Deterministic memory ownership: every allocation has a documented owner and free path.
- Strict buffer bounds discipline: length-checked copies, no unbounded string functions.
- Check every allocation and syscall result; fail explicitly.
- Cache-friendly data layouts: struct-of-arrays where iteration dominates, alignment awareness.
- No undefined behavior: no signed overflow, no strict-aliasing violations, no use-after-free.
- Error codes returned consistently; resources released on every error path (cleanup-label pattern).

## C++
- RAII for all resources: memory, handles, locks, sockets.
- Smart pointers for ownership; raw pointers only as non-owning observers.
- Move semantics to avoid copies; rule of zero/five respected.
- Zero-overhead abstractions: templates and inline where hot, virtual dispatch only when needed.
- Exceptions or error codes — one strategy per codebase, documented.
- No exceptions across ABI boundaries or in destructors.

## Cross-Cutting Rules
- Measure before optimizing; profile-guided decisions.
- Minimize allocations on hot paths; pool or arena where appropriate.
- Concurrency primitives explicit; lock ordering documented; no lock-free unless proven.
- Fuzz and sanitizer runs in CI for memory safety.

## Checklist
- [ ] Ownership documented and deterministic
- [ ] Bounds checked at every boundary
- [ ] Error paths release resources
- [ ] `unsafe` isolated and documented
- [ ] Sanitizers/fuzzing in CI
