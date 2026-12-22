# Containers & Orchestration — Docker & Kubernetes

## Docker
- Multi-stage builds: build stage with toolchain, runtime stage with artifacts only.
- Minimal bases: distroless or slim images; no shells in production images where avoidable.
- Layer cache optimization: dependency manifests copied and installed before source.
- Non-root execution: dedicated user, read-only filesystem where possible.
- One process per container; signals handled correctly for graceful shutdown.
- Exclude everything not needed via ignore files; pin base image digests.
- Secrets never baked into layers; injected at runtime.

## Kubernetes
- Resource requests and limits on every container; no unbounded pods.
- HPA autoscaling on meaningful metrics (CPU, RPS, queue depth); scale-down stabilization defined.
- Readiness probes gate traffic; liveness probes detect deadlocks; startup probes for slow boots.
- ConfigMaps for config, Secrets for sensitive data; no config baked in images.
- Namespace per environment/team; RBAC least-privilege.
- Helm or Kustomize for modularity: base + overlays per environment; no copy-pasted manifests.
- Pod disruption budgets for critical workloads; rolling updates with max-unavailable tuned.
- Network policies default-deny where supported.

## Resource Efficiency
- Right-size requests from observed usage; avoid overcommit without evidence.
- Pod density and node utilization reviewed periodically.
- Graceful termination: preStop hooks, termination grace periods aligned with drain behavior.

## Checklist
- [ ] Multi-stage, minimal, non-root images
- [ ] Requests/limits everywhere
- [ ] Probes correct (readiness ≠ liveness)
- [ ] Config/secret separation
- [ ] Base + overlay manifests
- [ ] HPA metrics meaningful
