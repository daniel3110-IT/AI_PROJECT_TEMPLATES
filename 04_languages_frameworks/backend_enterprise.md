# Backend & Enterprise — Abstract Rules

## JavaScript/TypeScript Runtimes (Node.js, Bun, Deno)
- Non-blocking event loop discipline: no sync I/O in request paths; no long CPU loops on the main thread.
- CPU-bound work offloaded to worker threads; pools sized to core count.
- Streams with backpressure handling for large payloads and file I/O.
- Boundary schema validation on every request (body, query, params, headers).
- Memory leak prevention: unbounded caches prohibited, listeners removed, timers cleared, bounded queues.
- Graceful shutdown: stop accepting, drain in-flight, close pools.

## Next.js (App Router)
- Server Components by default; Client Components only for interactivity.
- Server Actions and API routes validate input at the boundary.
- Caching strategy explicit per route: static, revalidated, dynamic — never accidental.
- Edge runtime only for lightweight, stateless logic; no Node-only APIs there.
- RSC payload discipline: pass minimal serializable props; no secrets to the client.

## NestJS
- Modular DI boundaries: one module per domain capability; explicit imports/exports.
- Providers stateless where possible; request-scoped only when required.
- Global validation pipes; DTO validation at controller boundaries.
- Guards for authn/authz; interceptors for logging/mapping; filters for error shaping.

## Fastify / Express / Hono
- Stateless API design; no in-process session state.
- Middleware order explicit; error middleware last and total.
- Route-level schema validation; consistent error envelope.
- Hono: edge-compatible patterns; no Node-specific globals.

## PHP
- Strict types declared; typed properties and parameters.
- OPcache enabled and tuned in production; preloading where beneficial.
- Stateless worker hygiene: no shared mutable globals; request data isolated.
- Parameterized queries only; output escaping by default in templates.

## Python
- Static type hints on public interfaces; checked in CI.
- Async I/O concurrency for network-bound work; thread/process pools for CPU-bound work.
- No blocking calls inside async handlers.
- Memory profiling for long-running workers; bounded caches.

## Java
- JVM tuning: heap sized to container limits, GC choice matched to workload, startup budget for serverless.
- Virtual threads for high-concurrency I/O; bounded pools for CPU work.
- Clean layering: controllers thin, services own logic, repositories own persistence.
- No reflection-heavy hot paths.

## Go
- Goroutine lifecycle management: every goroutine has an owner and an exit path; context cancellation propagated.
- Small interfaces defined at the consumer.
- Zero-allocation hot paths where measured; avoid needless copies.
- Explicit error handling; errors wrapped with context.
- Bounded worker pools; no unbounded goroutine spawning.

## Cross-Cutting Rules
- Stateless services; state in databases/caches/queues.
- Every external input validated at the boundary.
- Structured logging with correlation ids; no secrets logged.
- Timeouts on all outbound calls; retries only on idempotent operations.
- Health and readiness endpoints.

## Checklist
- [ ] Event loop never blocked
- [ ] Worker offload for CPU-bound work
- [ ] Boundary validation everywhere
- [ ] Stateless design
- [ ] Graceful shutdown
- [ ] No unbounded memory growth
