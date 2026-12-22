# Desktop & Systems Architecture Blueprint

## Purpose
Abstract rules for clean architecture, DDD, CQRS, UI state separation, offline-first sync, and CLI pipelines.

## Clean / Hexagonal Architecture
- Layers: domain (pure logic) → application (use cases) → adapters (UI, storage, network, OS).
- Dependencies point inward; domain knows nothing about frameworks or I/O.
- Ports are interfaces owned by the domain/application layer; adapters implement them.
- Replaceable infrastructure: swap storage or UI without touching domain logic.

## Domain-Driven Design
- Ubiquitous language shared between code and domain experts.
- Bounded contexts isolate models; explicit translation at context boundaries.
- Aggregates enforce invariants; transactions never span aggregates.
- Value objects for domain concepts with validation at construction.
- Domain events for side effects outside the aggregate.

## CQRS
- Separate write model (command side) from read model (query side).
- Commands validate invariants and return outcomes; queries are side-effect free.
- Apply CQRS only where read/write asymmetry justifies it; not by default.
- Read models are projections; rebuildable from the source of truth.

## UI State Separation (MVVM / MVP)
- View: rendering only; no business logic.
- ViewModel/Presenter: state orchestration, commands, validation feedback.
- Model/domain: pure logic, no UI dependencies.
- UI state is explicit and observable; no hidden mutable globals.
- Long-running work runs off the UI thread; results marshal back to the UI thread.
- UI thread never blocks on I/O.

## Offline-First Storage & Sync
- Local store is the primary read source; network is a sync mechanism.
- Every record carries sync metadata: local id, server id, version, last-modified, tombstone.
- Conflict strategy chosen per entity: last-write-wins, server-authoritative, or merge.
- Sync engine is resumable and idempotent; safe to run repeatedly.
- Outbox pattern for local mutations queued for upload.
- Tombstones for deletions; sync must handle delete-vs-update conflicts.
- Local database in WAL mode for concurrent reads/writes; migrations versioned.

## CLI Pipeline Architecture
- Input → parse/validate → transform pipeline → output; each stage pure where possible.
- Exit codes are meaningful and documented; errors go to stderr.
- Deterministic behavior; no interactive prompts unless explicitly required.
- Streaming for large inputs; bounded memory.
- Idempotent commands; dry-run mode for destructive operations.

## Cross-Cutting Rules
- Configuration explicit and layered (defaults → file → env → flags).
- Structured logging to stderr/file; verbosity controllable.
- Graceful shutdown: finish in-flight work, flush state, release resources.
- Crash safety: atomic writes (temp + rename), recoverable state.

## Checklist
- [ ] Domain independent of frameworks and I/O
- [ ] UI thread never blocked
- [ ] Sync idempotent and resumable
- [ ] Conflicts resolved per-entity strategy
- [ ] CLI stages deterministic, exit codes documented
