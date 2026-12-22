# Database Systems — Abstract Blueprints

## Purpose
Abstract rules per database class and engine: relational, embedded/analytical, and NoSQL families. For query/caching performance rules see `06_performance_optimization/database_caching.md`.

## Selection Decision Matrix
| Workload | Class | Default candidates | Notes |
|---|---|---|---|
| OLTP, strong consistency, relations | Relational | PostgreSQL, MariaDB, MS SQL | Default for SaaS and business apps |
| Desktop / offline single-user | Embedded relational | SQLite (WAL) | See `database_caching.md` |
| Local analytics on files/Parquet | Embedded OLAP | DuckDB | Columnar, vectorized, read-mostly |
| Cache, sessions, counters | Key-Value | Redis / Valkey / Memcached | Never the source of truth |
| Flexible documents, evolving schema | Document DB | MongoDB, CouchDB, Firestore | Schema design still matters |
| Massive write throughput, wide rows | Wide-column | Cassandra / ScyllaDB | Partition-key design first |
| Relationship-heavy queries | Graph | Neo4j | Traversal over joins |
| Full-text search | Search engine | Elasticsearch / OpenSearch | Index, not source of truth |
| Metrics / time-series | Time-series | TimescaleDB, InfluxDB | Retention + downsampling |
| Enterprise Microsoft stack | Relational | MS SQL Server | T-SQL, RCSI, columnstore |

## Selection Rules
- Default to relational (PostgreSQL unless the stack dictates otherwise).
- Choose NoSQL only for a concrete access-pattern reason, never by fashion.
- One source of truth per entity; secondary stores are derived (see Polyglot Persistence).
- SQLite for desktop/offline; DuckDB for local analytics — never swap their roles.

## Relational Engines
### PostgreSQL
- MVCC: know snapshot visibility; long transactions bloat tables — keep them short.
- Indexes: B-tree default; GIN/GiST for JSONB/full-text/geo; partial + expression indexes for hot filtered queries.
- JSONB for flexible attributes only; hot query paths get real columns.
- Row-Level Security (RLS) as the multi-tenant isolation baseline (see `multi_tenancy.md`).
- Connection pooling mandatory in production (external pooler at scale); statement timeouts set.
- Extensions pinned and audited; migrations versioned and reviewed.
- VACUUM/autovacuum monitored; bloat alerts.
- Partitioning for very large append-only tables.

### MariaDB / MySQL
- InnoDB only; utf8mb4 charset everywhere; strict SQL mode enabled.
- Composite index order matters (equality → range → sort); respect index prefix rules.
- No query cache reliance (removed in modern versions); cache at the app layer.
- Replication: read replicas for read scaling; beware replica lag on read-after-write paths.
- Connection limits per user; pool at the app layer.
- Slow query log + execution plan review on every new hot query.
- Migrations: online schema change tooling for big tables; lock time budgets.

### MS SQL Server
- T-SQL idioms: parameterized procedures, set-based logic over cursors.
- RCSI (read-committed snapshot) for OLTP concurrency; avoid lock escalations.
- Clustered vs nonclustered index design; included columns for covering indexes.
- Columnstore indexes for analytical/reporting workloads.
- tempdb sizing and file growth monitored.
- Azure SQL: DTU/vCore limits understood; connection resiliency built in.
- Query store enabled; execution plan regressions analyzed.

## Embedded & Analytical
### SQLite (summary — details in `database_caching.md`)
- Single-writer, WAL mode, batched transactions, versioned migrations.
- Perfect for desktop/offline; wrong for concurrent multi-client servers.

### DuckDB
- Embedded OLAP: columnar, vectorized, single-process — no server.
- Reads Parquet/CSV directly; ideal for local analytics, ETL previews, reporting on files.
- Not a multi-writer transactional store; one process owns the database file.
- Push filters/aggregations into SQL; avoid pulling raw rows into the app.
- Use for: local dashboards, analytical pipelines, data validation on exports.
- Persist only what is needed; large datasets stay in Parquet and are queried in place.
- Version-pin the engine; verify extension behavior across upgrades.

## NoSQL Families
### Key-Value (Redis / Valkey / Memcached)
- Not the source of truth; design keys with explicit prefixes and TTLs.
- Bounded memory policy (eviction) explicit; never let it OOM silently.
- Use for: cache, sessions, rate-limit counters, lightweight queues.
- Persistence options understood; treat data as reconstructible.
- Key naming convention documented; no unbounded key cardinality.

### Document DB (MongoDB, CouchDB, Firestore)
- Design for access patterns first: embed for read-together, reference for independently updated.
- Document size limits respected; unbounded arrays prohibited.
- Indexes for every query shape; execution plans reviewed.
- Consistency model explicit: read/write concerns, transactions where needed.
- Schema validation at the app boundary (or native validators) — "schemaless" is not schema-free.
- Firestore: denormalize deliberately; batch writes; watch listener costs.
- CouchDB: revision model and conflict handling understood (offline-sync friendly).

### Wide-Column (Cassandra / ScyllaDB)
- Query-first design: partition key determines distribution; clustering key determines order.
- Denormalize freely; no joins; model one table per query.
- Partition size kept bounded; hot partitions detected and avoided.
- Consistency level chosen per query (quorum for critical writes).
- Tombstones and compaction strategy configured for the workload.

### Graph (Neo4j)
- Relationships are first-class; model traversals, not tables.
- Index entry points only; deep traversal via relationships.
- Use for: social graphs, permission trees, recommendations — not as a general store.

### Search Engines (Elasticsearch / OpenSearch)
- Index, never source of truth; rebuildable from the primary store.
- Mapping explicit (no dynamic mapping surprises); analyzer chosen per field.
- Index lifecycle: aliases, reindex strategy, snapshot policy.
- Query cost aware: avoid leading wildcards; paginate with search_after.

### Time-Series (TimescaleDB, InfluxDB)
- Time is the primary key dimension; retention policies and downsampling mandatory.
- High-cardinality tags are the main scaling risk — control them.
- Continuous aggregates for dashboards; raw data expires.

## Polyglot Persistence Rules
- One system of record per entity; every other store is derived and rebuildable.
- Sync between stores via events/CDC, never dual writes from the app.
- Derived stores carry rebuild procedures (reindex/reproject scripts documented).
- Cross-store consistency is eventual; the app tolerates staleness explicitly.
- Avoid two relational engines in one product without a strong reason.

## Migrations (all engines)
- Forward-only, versioned, reviewed; no manual production edits.
- Expand-contract for zero-downtime: add new → backfill → switch reads → remove old.
- Backfills batched and resumable; never one giant transaction on big tables.
- Migrations tested against a production-like dataset size.
- Rollback plan per migration (or explicit forward-fix decision).

## Backup & Restore
- Automated backups per store; restore drill performed and documented.
- Point-in-time recovery for relational OLTP; snapshots for derived stores.
- Backup credentials least-privilege; backups encrypted.
- RPO/RTO defined per store; tested, not assumed.

## Security Baseline (all engines)
- Parameterized queries only; no string-built SQL/NoSQL queries.
- Least-privilege DB users per service; no shared admin credentials.
- Encryption in transit and at rest; TLS required by default.
- Audit admin/schema changes; no direct human access to production data without audit trail.
- Multi-tenant stores follow `multi_tenancy.md` isolation rules.

## Checklist
- [ ] Engine class chosen from the decision matrix with a documented reason
- [ ] One source of truth per entity; derived stores rebuildable
- [ ] Indexes exist for every hot query shape (plans reviewed)
- [ ] Migrations versioned, expand-contract for zero-downtime
- [ ] Backups automated; restore tested
- [ ] Least-privilege users; parameterized queries; TLS
