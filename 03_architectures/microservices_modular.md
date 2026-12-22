# Modular Monolith & Microservices Blueprint

## Purpose
Abstract rules for service boundaries, messaging, gateways, and resilience patterns.

## Monolith vs. Microservices (Decision Matrix)
| Criterion | Modular Monolith | Microservices |
|---|---|---|
| Team size | Small/medium | Multiple autonomous teams |
| Deployment cadence | Uniform | Independent per service |
| Scaling needs | Uniform | Per-component |
| Operational maturity | Low | High (observability, automation) |
| Data coupling | High | Must be low |
| Default choice | Yes, start here | Only with a proven boundary |

## Boundary Rules
- Boundaries follow business capabilities (bounded contexts), not technical layers.
- A module owns its data; no shared tables across boundaries.
- Cross-boundary communication only via explicit contracts (API, events).
- Extract a service only when: independent scaling, independent deployment, or team autonomy demands it.
- Keep a modular monolith until extraction is justified; design modules so extraction stays cheap.

## Synchronous Contracts
- REST for public/customer-facing APIs; gRPC for internal high-throughput calls.
- Contracts are versioned; additive changes preferred; breaking changes require a new version.
- Every endpoint validates input at the boundary with a strict schema.
- Timeouts on every outbound call; no unbounded waits.
- Retries only on idempotent operations, with exponential backoff and jitter.

## Asynchronous Messaging
- Events describe facts in the past tense; commands request actions.
- At-least-once delivery is the default assumption → consumers must be idempotent.
- Idempotency keys on all message payloads; dedupe store at the consumer.
- Dead-letter queue for poison messages; monitored and alertable.
- Ordering guarantees documented per channel; do not assume global order.

## Saga Pattern
- Use orchestration for complex multi-step workflows with clear ownership.
- Use choreography for simple, loosely coupled flows.
- Every saga step defines a compensating action.
- Saga state persisted; resumable after crash.
- Timeouts per step; escalate stuck sagas.

## Circuit Breakers & Bulkheads
- Circuit breaker on every remote dependency; fail fast when open.
- Fallback behavior defined per dependency (cache, default, degraded response).
- Bulkheads isolate resource pools per dependency; one slow dependency cannot starve others.
- Health checks distinguish liveness from readiness.

## API Gateway Responsibilities
- Authentication, rate limiting, routing, request logging, CORS — at the edge only.
- No business logic in the gateway.
- Gateway-level timeouts and payload size limits.

## Idempotency
- All state-changing endpoints accept an idempotency key.
- Keys stored with the response for a defined window; replays return the stored response.
- Message consumers dedupe by event id.

## Observability
- Correlation id propagated across sync and async paths.
- Distributed tracing on cross-service calls.
- Metrics per endpoint: latency percentiles, error rate, saturation.

## Checklist
- [ ] Boundaries = business capabilities
- [ ] Module-owned data, no shared tables
- [ ] Contracts versioned and validated
- [ ] Idempotency on mutations and consumers
- [ ] Timeouts, retries with backoff, circuit breakers
- [ ] DLQ monitored
- [ ] Gateway has no business logic
