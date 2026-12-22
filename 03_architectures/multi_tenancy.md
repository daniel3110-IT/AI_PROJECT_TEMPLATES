# Multi-Tenancy Architecture — SaaS Blueprint

## Purpose
Abstract rules for isolating tenants, propagating tenant context, and protecting shared resources.

Per-app-type profiles (Single vs Multi-Tenant, all 5 app types): see `single_multi_tenant_blueprints.md`.

## Isolation Models (Decision Matrix)
| Model | Isolation | Cost | Best For | Watch-outs |
|---|---|---|---|---|
| Shared DB + Row-Level Security | Logical | Lowest | Most SaaS, high tenant count | RLS policy correctness; every query must carry tenant context |
| Schema-per-Tenant | Structural | Medium | Mid-size tenant count, custom extensions | Migration fan-out; schema drift |
| DB-per-Tenant | Physical | Highest | Enterprise, compliance-heavy tenants | Provisioning automation; connection sprawl |
| Hybrid (tiered) | Mixed | Variable | Freemium + enterprise tiers | Routing complexity; keep routing table authoritative |

## Selection Rules
- Default to shared DB + RLS unless a compliance or scale constraint forces higher isolation.
- Enforce isolation at the data layer, not only in application filters.
- Every table storing tenant data carries a non-null tenant identifier.
- Cross-tenant queries are prohibited outside explicitly reviewed admin paths.

## Tenant Context Propagation
- Resolve tenant from the request (subdomain, token claim, header) at the outermost boundary.
- Bind tenant context once per request/event; never re-derive deep in the stack.
- Tenant context travels with every async job, event, and cache key.
- Cache keys include the tenant identifier; no cross-tenant cache sharing.
- Background workers receive explicit tenant identifiers in job payloads.

## Noisy-Neighbor Mitigation
- Per-tenant rate limits and quotas at the gateway/API layer.
- Per-tenant resource accounting for expensive operations (exports, reports, bulk jobs).
- Fair scheduling for background queues: per-tenant queue partitions or weighted fairness.
- Bulk operations chunked and throttled; never unbounded per request.
- Slow-query guardrails and statement timeouts at the database layer.

## Metering & Billing Primitives
- Meter at the boundary: requests, seats, storage, compute time, feature usage.
- Metering records are append-only events with tenant id, timestamp, quantity, source.
- Aggregation is asynchronous; billing reads aggregates, never raw logs.
- Idempotency keys on metering events to prevent double counting.

## Feature Gating
- Plan entitlements resolved per tenant at request start.
- Feature checks centralized; no scattered plan comparisons.
- Graceful degradation when entitlements are exceeded (read-only mode, upgrade prompt).

## Data Lifecycle
- Tenant offboarding: export → retention window → verified purge.
- Soft-delete with tenant-scoped recovery; hard-delete jobs are audited.
- Backups are tenant-aware; restore procedures tested per isolation model.

## Security Checklist
- [ ] Isolation enforced at data layer
- [ ] Tenant context bound at boundary and propagated everywhere
- [ ] Cache keys tenant-scoped
- [ ] Per-tenant rate limits and quotas
- [ ] Metering events idempotent
- [ ] Cross-tenant access impossible by default, audited when granted
