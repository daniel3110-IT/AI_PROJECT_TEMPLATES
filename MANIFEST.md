# MANIFEST — Context Routing Map

## Purpose
Lightweight lookup router. Load ONLY the files mapped to the active project. Never load the full repository.

## Loading Protocol
1. Identify the 5 dimensions: Active Language + Framework + App Type + Architecture + Infra/OS.
2. Always load Core: `00_core/token_economy.md`, `00_core/engineering_standards.md`.
3. Match each dimension below and load the mapped file(s).
4. Load the role file for the active persona and the model file for the active mode.
5. Load performance files only when the task touches performance or resource budgets.
6. Load workflow files only when the task matches their trigger.
7. Never load files outside the matched set.

## Dimension 1 — App Type
Per-app-type Single vs Multi-Tenant profiles (Software, App, Website, Web App, Systems × 2 modes): see `03_architectures/single_multi_tenant_blueprints.md`.

| App Type | Mandatory files |
|---|---|
| Website (static/marketing) | `04_languages_frameworks/web_frontend.md`, `05_infrastructure_os/os_and_targets.md` (Target Matrix) |
| SaaS Web App | `03_architectures/multi_tenancy.md`, `04_languages_frameworks/web_frontend.md`, `04_languages_frameworks/backend_enterprise.md`, `05_infrastructure_os/os_and_targets.md` (Target Matrix), `06_performance_optimization/database_caching.md` |
| Native Desktop | `03_architectures/app_desktop_systems.md`, `04_languages_frameworks/desktop_native.md`, `05_infrastructure_os/os_and_targets.md` |
| Web-Native Desktop | `03_architectures/app_desktop_systems.md`, `04_languages_frameworks/desktop_web_native.md`, `05_infrastructure_os/os_and_targets.md` |
| CLI / Automation Script | `04_languages_frameworks/automation_scripting.md`, `05_infrastructure_os/os_and_targets.md` (Target Matrix) |
| Internal API / Microservice | `03_architectures/microservices_modular.md`, `04_languages_frameworks/backend_enterprise.md` |
| Single Software (standalone desktop/CLI, one user) | `03_architectures/single_instance_systems.md`, `04_languages_frameworks/desktop_native.md` or `desktop_web_native.md` (by runtime), `05_infrastructure_os/os_and_targets.md` (Target Matrix) |
| Single App (single-instance app, no backend or local backend) | `03_architectures/single_instance_systems.md`, platform file per runtime (`desktop_native.md` / `desktop_web_native.md` / `web_frontend.md`), `05_infrastructure_os/os_and_targets.md` (Target Matrix) |
| Single Website (personal/business/marketing) | `04_languages_frameworks/web_frontend.md`, `05_infrastructure_os/os_and_targets.md` (Target Matrix) |
| Single Web App (self-hosted, single user/team, no tenancy) | `03_architectures/single_instance_systems.md`, `04_languages_frameworks/web_frontend.md`, `04_languages_frameworks/backend_enterprise.md`, `05_infrastructure_os/os_and_targets.md` (Target Matrix), `06_performance_optimization/database_caching.md` |
| Single System (self-hosted service / internal tool / homelab) | `03_architectures/single_instance_systems.md`, `04_languages_frameworks/backend_enterprise.md`, `05_infrastructure_os/os_and_targets.md` |

## Dimension 2 — Language / Framework
| Stack | File(s) |
|---|---|
| HTML5 / CSS3 / JavaScript / TypeScript / React | `04_languages_frameworks/web_frontend.md` |
| Rust desktop (Tauri backend, Iced, Slint, egui) | `04_languages_frameworks/desktop_native.md` + `04_languages_frameworks/systems_lowlevel.md` |
| C / C++ desktop (Qt, GTK, Win32, ImGui) | `04_languages_frameworks/desktop_native.md` + `04_languages_frameworks/systems_lowlevel.md` |
| Python desktop (PyQt/PySide, CustomTkinter, wxPython) | `04_languages_frameworks/desktop_native.md` |
| Java desktop (JavaFX, Swing) | `04_languages_frameworks/desktop_native.md` |
| Tauri | `04_languages_frameworks/desktop_web_native.md` |
| Electron | `04_languages_frameworks/desktop_web_native.md` |
| PWA | `04_languages_frameworks/desktop_web_native.md` |
| Node.js / Bun / Deno / Next.js / NestJS / Fastify / Express / Hono | `04_languages_frameworks/backend_enterprise.md` |
| PHP | `04_languages_frameworks/backend_enterprise.md` |
| Python (backend) | `04_languages_frameworks/backend_enterprise.md` |
| Java (backend) | `04_languages_frameworks/backend_enterprise.md` |
| Go | `04_languages_frameworks/backend_enterprise.md` |
| Rust (systems) | `04_languages_frameworks/systems_lowlevel.md` |
| C / C++ (systems) | `04_languages_frameworks/systems_lowlevel.md` |
| Bash / PowerShell / Ansible | `04_languages_frameworks/automation_scripting.md` |

## Dimension 2b — Database Systems
| Engine / Class | File(s) |
|---|---|
| PostgreSQL, MariaDB/MySQL, MS SQL Server (relational) | `04_languages_frameworks/database_systems.md` |
| SQLite, DuckDB (embedded / analytical) | `04_languages_frameworks/database_systems.md` + `06_performance_optimization/database_caching.md` |
| NoSQL: key-value (Redis/Valkey), document (MongoDB/CouchDB/Firestore), wide-column (Cassandra), graph (Neo4j), search (Elasticsearch/OpenSearch), time-series (TimescaleDB/InfluxDB) | `04_languages_frameworks/database_systems.md` |

## Dimension 3 — Architecture
| Architecture | File |
|---|---|
| Multi-tenant SaaS | `03_architectures/multi_tenancy.md` |
| Modular monolith / microservices / event-driven | `03_architectures/microservices_modular.md` |
| Desktop / offline-first / DDD / CQRS / CLI pipelines | `03_architectures/app_desktop_systems.md` |
| Single-instance / standalone (non-SaaS, no tenancy) | `03_architectures/single_instance_systems.md` |
| Single & multi-tenant blueprint matrix (5 app types × 2 modes) | `03_architectures/single_multi_tenant_blueprints.md` |

## Dimension 4 — Infrastructure / OS
| Infra / OS | File |
|---|---|
| Terraform / OpenTofu | `05_infrastructure_os/iac_terraform_opentofu.md` |
| Docker / Kubernetes | `05_infrastructure_os/containers_orchestration.md` |
| Proxmox VE / VMware | `05_infrastructure_os/virtualization_hypervisors.md` |
| Linux / Windows / macOS targets | `05_infrastructure_os/os_and_targets.md` |

## Dimension 5 — Role & Model (per session)
| Mode / Role | File |
|---|---|
| PLAN MODE | `02_models/plan_qwen36_plus.md` |
| ACT MODE | `02_models/act_deepseek_v41_flash.md` |
| Persona selection | `01_roles/roles_matrix.md` |

## Performance Overlays (conditional)
| Trigger | File |
|---|---|
| DB queries, caching, pooling, SQLite offline | `06_performance_optimization/database_caching.md` (+ engine rules in `04_languages_frameworks/database_systems.md`) |
| CPU/memory budgets, UI frame rate, bundle size, CDN, container footprint | `06_performance_optimization/compute_memory_ui.md` |

## Workflow Overlays (conditional)
| Trigger | File |
|---|---|
| Debugging, refactoring, security hardening, API versioning, packaging, testing | `07_skills_workflows/sop_workflows.md` |
| PLAN → ACT transition | `HANDOFF_CHECKLIST.md` |
| Multi-wave task tracking / open topics register | `workflows/06-open-topics-tracker.md` |
| Capture / carry forward reusable project knowledge | `PROJECT_KNOWLEDGE/README.md` |

## Common Recipes
- **SaaS Web App (TypeScript full-stack):** Core + multi_tenancy + web_frontend + backend_enterprise + os_and_targets + database_caching + active model file.
- **Native Desktop (Rust):** Core + app_desktop_systems + desktop_native + systems_lowlevel + os_and_targets + active model file.
- **Web-Native Desktop (Tauri):** Core + app_desktop_systems + desktop_web_native + systems_lowlevel + os_and_targets + active model file.
- **Automation / CLI (Bash):** Core + automation_scripting + os_and_targets (Target Matrix) + active model file.
- **IaC change (Terraform):** Core + iac_terraform_opentofu + containers_orchestration (if containers) + os_and_targets.
- **Single Web App (self-hosted):** Core + single_instance_systems + web_frontend + backend_enterprise + os_and_targets + database_caching + active model file.
- **Single Software / App (desktop, one user):** Core + single_instance_systems + desktop_native (or desktop_web_native) + os_and_targets + active model file.
- **Single Website:** Core + web_frontend + os_and_targets (Target Matrix) + active model file.
- **Multi-Tenant Software / App (synced desktop):** Core + multi_tenancy + single_multi_tenant_blueprints + app_desktop_systems + desktop_native or desktop_web_native + backend_enterprise + os_and_targets + active model file.
- **Multi-Tenant System (platform service):** Core + multi_tenancy + single_multi_tenant_blueprints + microservices_modular + backend_enterprise + containers_orchestration + os_and_targets + active model file.
- **Multi-Tenant Website (multi-site platform):** Core + multi_tenancy + single_multi_tenant_blueprints + web_frontend + backend_enterprise + os_and_targets + active model file.
- **Database layer (any stack):** add `database_systems` (+ `database_caching` when performance matters) to the recipe of the chosen app type.

## Token Budget Rules
- Core + one dimension file is the minimal viable context.
- Never exceed the matched set; if an unmatched file seems relevant, note it in `PLAN.md` instead of loading it.
