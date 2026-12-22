# Database & Caching — Performance Rules

Engine-class selection and per-engine rules: see `04_languages_frameworks/database_systems.md`.

## Query Profiling
- Profile with execution plans before optimizing; no guess-driven tuning.
- Watch for: sequential scans on large tables, nested loops on big inputs, sorts spilling to disk.
- Statement timeouts and slow-query logging enabled.
- Measure p95/p99 latency, not averages.

## Indexing
- Composite indexes ordered by equality filters first, then range, then sort.
- Covering indexes for hot read paths.
- No redundant indexes (each costs writes); audit unused indexes.
- Index foreign keys used in joins; partial indexes for filtered hot queries.

## N+1 Elimination
- Detect via query counts per request in dev/test.
- Batch or join; eager-load only what is used.
- Batching loaders for nested reads.

## Connection Pooling
- Pool sized to database limits and app concurrency; not unlimited.
- Connections returned on every path; timeouts on checkout.
- External poolers for high-connection-count environments.

## Multi-Tier Caching
- L1 in-process cache: small, bounded, short TTL; per-instance only.
- L2 shared cache (Redis/Memcached): session data, hot reads, rate-limit counters.
- L3 HTTP/CDN cache for public, cacheable responses.
- Cache keys tenant-scoped; explicit invalidation strategy per entity (TTL, write-through, versioned keys).
- Stampede protection: locks or single-flight on cache misses.
- Never cache authorization decisions across users.

## SQLite (Desktop/Offline)
- WAL mode for concurrent readers + single writer.
- Batch writes in transactions; avoid per-row commits.
- VACUUM/ANALYZE scheduled; page size tuned for workload.
- Prepared statements reused; no string-built SQL.

## Checklist
- [ ] Plans profiled
- [ ] Composite/covering indexes for hot paths
- [ ] N+1 eliminated
- [ ] Pools bounded with timeouts
- [ ] Cache invalidation explicit
- [ ] SQLite WAL + batched writes
