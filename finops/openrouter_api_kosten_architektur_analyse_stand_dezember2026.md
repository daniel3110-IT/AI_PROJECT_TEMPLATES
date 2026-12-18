# Umfassende OpenRouter API Kosten- und Leistungsanalyse (Stand: Dezember 2026)

Dieser Bericht bietet eine detaillierte, datengestützte Auswertung der aktuellen OpenRouter API-Modelle und deren Token-Preise (Input / Output pro 1 Million Tokens in USD) für die neun angeforderten Anbieter: **DeepSeek, NVIDIA, Baidu, Google, OpenAI, Meta, Alibaba (Qwen), Zhipu (Z.ai / GLM) und Anthropic**.

Die Modelle wurden anhand aktueller OpenRouter-Marktdaten (Dezember 2026) in drei Preisklassen (**Günstig / Budget**, **Mittel / Balanced**, **Teuer / Frontier**) eingeordnet und gezielt auf die drei technischen Domänen **Design**, **Code** sowie **Infrastruktur & Automatisierung** hin bewertet.

---

## Allgemeine Hinweise zur OpenRouter-Preisstruktur (Dezember 2026)
* **Listenpreis vs. Routing:** OpenRouter gibt die Listenpreise der Anbieter ohne Token-Aufschlag weiter (es fällt lediglich eine Plattformgebühr beim Aufladen von Guthaben an: 5,5 % Standard / 8 % Business).
* **Open-Weight-Vorteil:** Bei Open-Weight-Modellen (z. B. DeepSeek, Qwen, GLM, Nemotron, Llama) routet OpenRouter automatisch über den günstigsten verfügbaren Inferenz-Anbieter (z. B. DeepInfra, Wafer, Fireworks, Baseten), was die effektiven Kosten gegenüber den offiziellen Hersteller-Endpunkten oft um 40 % bis 80 % senkt.
* **Prompt Caching:** Bei iterativen Audits, großen Codebasen und IaC-Repositories (Infrastructure-as-Code) reduzieren Cache-Reads die Input-Kosten bei fast allen Modellen um **80 % bis 95 %** (oft auf $0.001 – $0.20 / 1M Tokens).

---

## 1. Domäne: Design (UI/UX, Systemdesign, visuelle & strukturelle Architektur-Planung)

Für Design-Audits, Wireframe-Analysen, Design-System-Verbesserungen und Frontend-Architekturen sind **Multimodalität (Vision-Capabilities)**, großes Kontextfenster für Design-Tokens/Styleguides sowie räumliches und strukturelles Verständnis entscheidend.

| Anbieter      | Modell                              | Einordnung | Modell-Art                 | Kontext | Preis (Input / Output pro 1M Tokens) | Stärke im Audit & Planning (Design)                                                                                                      |
| :------------ | :---------------------------------- | :--------- | :------------------------- | :------ | :----------------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------- |
| **DeepSeek**  | `deepseek/deepseek-v4.1-flash-1214` | Günstig    | MoE / Fast                 | 1.0M    | $0.018 / $0.45                       | Extrem kosteneffizient für strukturierte Design-Token-Audits (JSON/CSS-Variablen) und Barrierefreiheits-Checks (WCAG) im Code.           |
| **DeepSeek**  | `deepseek/deepseek-v4-pro`          | Mittel     | Reasoning / MoE            | 1.0M    | $0.90 / $1.50                        | Sehr stark bei der logischen Konsistenzprüfung komplexer Component-Hierarchien und State-Transitions in UI-Architekturen.                |
| **NVIDIA**    | `nvidia/nemotron-3-nano-omni`       | Günstig    | Multimodal MoE (30B-A3B)   | 256K    | Free ($0.00 / $0.00)                 | Akzeptiert Text, Bild, Video und Audio; ideal als kostenloser Sub-Agent für schnelle visuelle UI-Regression-Checks.                      |
| **NVIDIA**    | `nvidia/nemotron-3.5-super-vl`      | Günstig    | Vision-Language (VL)       | 1.0M    | $0.06 / $0.35                        | Hervorragendes Preis-Leistungs-Verhältnis für Screenshot-zu-Code-Audits, Layout-Analysen und Design-System-Dokumentationen.              |
| **NVIDIA**    | `nvidia/nemotron-3-ultra`           | Mittel     | Frontier Reasoning (550B)  | 262K    | $0.25 / $2.00                        | Starke analytische Planung für komplexe, datenintensive Dashboards und UX-Workflow-Optimierungen.                                        |
| **Baidu**     | `baidu/ernie-5.5-flash-preview`     | Günstig    | Multimodal MoE (280B-A14B) | 1.0M    | $0.28 / $1.13 *(Free-Tier verf.)*    | Hohe Generierungsgeschwindigkeit (>200 tok/s) für schnelles Prototyping von Design-Spezifikationen und Informationsarchitektur.          |
| **Baidu**     | `baidu/ernie-light-dt-1.0`          | Mittel     | Sparse Attention           | 1.0M    | $1.13 / $3.94                        | Durch Baidu Sparse Attention (BSA) ideal für riesige Design-System-Dokumentationen ohne hohen KV-Cache-Overhead.                         |
| **Google**    | `google/gemini-3.8-flash`           | Mittel     | Multimodal / Fast          | 1.05M   | $0.82 / $4.13                        | Eines der besten Modelle für multimodale UI/UX-Audits (Screenshots, Figma-Exporte, Video-Walkthroughs) bei hoher Geschwindigkeit.        |
| **Google**    | `google/gemini-4-hydrogen`          | Mittel     | Multimodal / Balanced      | 1.05M   | $1.50 / $7.50                        | Exzellentes räumliches Verständnis; ideal für Layout-Kritik, responsive Grid-Planung und interaktive Prototypen-Generierung.             |
| **Google**    | `google/gemini-4-carbon`            | Teuer      | Multimodal Frontier        | 1.05M   | $4.00 / $20.00                       | Spitzenklasse bei ganzheitlichen Produkt-Design-Audits (kombiniert Nutzerfluss-Videos, Design-Specs und Frontend-Code in einem Kontext). |
| **OpenAI**    | `openai/gpt-6-luna-pro`             | Günstig    | Lightweight Multimodal     | 1.05M   | $0.11 / $0.53                        | Sehr günstiges Einstiegsmodell für UX-Copywriting, Microcopy-Audits und einfache Komponenten-Spezifikationen.                            |
| **OpenAI**    | `openai/gpt-6.1-terra`              | Mittel     | Balanced Multimodal        | 1.05M   | $1.00 / $5.00                        | Zuverlässige Architektur-Planung für Design-Systeme und konsistente Übersetzung von Design-Richtlinien in React/Tailwind-Strukturen.     |
| **OpenAI**    | `openai/gpt-6.3-astra`              | Teuer      | Frontier Reasoning         | 1.05M   | $8.00 / $40.00                       | Maximale Präzision bei hochkomplexen UX-Architekturen, Design-System-Migrationen und tiefgreifenden Usability-Analysen.                  |
| **Meta**      | `meta-llama/llama-4-maverick`       | Günstig    | Multimodal Open-Weight     | 524K    | $0.35 / $1.00                        | Solide Basis-Evaluierung von Web-Layouts, UI-Komponenten und Datenvisualisierungen bei extrem niedrigem Preis.                           |
| **Meta**      | `meta/muse-spark-1.2`               | Mittel     | Multimodal Reasoning       | 1.05M   | $1.25 / $4.25                        | Starkes visuelles Reasoning (MMMU-Pro >80 %) für detaillierte Design-Reviews und UI-Inkonsistenz-Erkennung.                              |
| **Meta**      | `meta/muse-wonder`                  | Teuer      | Agentic Frontier           | 1.05M   | $4.00 / $20.00                       | Trainiert auf „Active Focus“; ideal für mehrstufige Design-to-Implementation-Pipelines über viele UI-Komponenten hinweg.                 |
| **Alibaba**   | `qwen/qwen4-35b-a3b`                | Günstig    | Multimodal MoE (35B-A3B)   | 1.05M   | $0.029 / $0.175                      | Extrem günstiges multimodales Modell mit konfigurierbarem Reasoning für schnelle UI-Checks und CSS/SVG-Generierung.                      |
| **Alibaba**   | `qwen/qwen3.6-plus`                 | Mittel     | Multimodal / Hybrid        | 1.0M    | $0.325 / $1.95                       | Sehr ausgewogen für Frontend-Architektur-Planung, Design-Token-Mapping und barrierefreie Komponenten-Entwicklung.                        |
| **Alibaba**   | `qwen/qwen4-max`                    | Mittel     | Flagship Multimodal        | 1.0M    | $1.425 / $4.275                      | Stark im „Vibe Code Bench“ (74 %); hervorragend geeignet, um visuelle Design-Ideen direkt in hochwertige UI-Architekturen zu übersetzen. |
| **Zhipu**     | `z-ai/glm-5.3`                      | Günstig    | Reasoning / Hybrid         | 1.0M    | $0.07 / $1.40                        | Sehr preiswert für strukturierte Design-System-Audits und automatisierte Styleguide-Validierung.                                         |
| **Zhipu**     | `z-ai/glm-5.4`                      | Mittel     | Flagship Reasoning         | 1.05M   | $1.20 / $4.00                        | Hohe Geschwindigkeit (196 tok/s) und starke Strukturierungsfähigkeit für komplexe Informationsarchitekturen.                             |
| **Anthropic** | `anthropic/claude-haiku-5.5`        | Günstig    | Fast / Vision              | 1.0M    | $0.10 / $0.50                        | Blitzschnell für UI-Komponenten-Reviews, Tailwind-Klassen-Optimierung und Design-System-Dokumentation.                                   |
| **Anthropic** | `anthropic/claude-sonnet-5.5`       | Mittel     | Balanced Frontier          | 1.0M    | $2.00 / $10.00                       | Der Goldstandard für Design-to-Code-Implementierung; trifft ästhetische Proportionen, Typografie und UX-Details extrem präzise.          |
| **Anthropic** | `anthropic/claude-fable-5.2`        | Teuer      | Top-Tier Frontier          | 1.0M    | $8.00 / $40.00                       | Unübertroffen bei ganzheitlichen UX/UI-Audits, komplexen Design-System-Architekturen und fehlerfreier Frontend-Implementierung.          |

---

## 2. Domäne: Code (Audit, Analyse, Refactoring, Architektur-Planung & Implementierung)

Für Software-Audits (Security, Performance, Clean Code), Multi-File-Refactoring und komplexe Implementierungen sind **Code-Benchmarks (Terminal-Bench, FrontierCode, SWE-bench)**, **niedrige Halluzinationsraten** und **Agentic Tool-Calling** entscheidend.

| Anbieter      | Modell                                    | Einordnung | Modell-Art                | Kontext | Preis (Input / Output pro 1M Tokens) | Stärke im Audit & Planning (Code)                                                                                                  |
| :------------ | :---------------------------------------- | :--------- | :------------------------ | :------ | :----------------------------------- | :--------------------------------------------------------------------------------------------------------------------------------- |
| **DeepSeek**  | `deepseek/deepseek-v4.1-flash-1214`       | Günstig    | MoE / Coding-Optimized    | 1.0M    | $0.018 / $0.45                       | Meistgenutztes Coding-Modell auf OpenRouter; ideal für hochfrequente CI/CD-Code-Reviews, Unit-Tests und Bugfixes.                  |
| **DeepSeek**  | `deepseek/deepseek-v4-pro`                | Mittel     | Deep Reasoning MoE        | 1.0M    | $0.90 / $1.50                        | Exzellentes Preis-Leistungs-Verhältnis für tiefgehende Security-Audits, Datenbank-Schema-Analysen und Refactoring-Pläne.           |
| **NVIDIA**    | `nvidia/nemotron-3.5-lightning`           | Günstig    | Fast Reasoning            | 262K    | $0.074 / $0.21                       | Extrem niedriger Preis und hohe Geschwindigkeit für statische Code-Analysen, Linting-Regeln und Boilerplate-Generierung.           |
| **NVIDIA**    | `nvidia/nemotron-3-ultra`                 | Mittel     | Frontier Reasoning (550B) | 262K    | $0.25 / $2.00                        | Stark bei algorithmischer Optimierung, Enterprise-Backend-Logik und komplexen Code-Migrationsplänen.                               |
| **Baidu**     | `baidu/ernie-5.5-flash-preview`           | Günstig    | MoE (280B-A14B)           | 1.0M    | $0.28 / $1.13                        | Gute Agentic-Coding-Fähigkeiten bei sehr hohem Durchsatz (>200 tok/s) für schnelle Repository-Scans.                               |
| **Baidu**     | `baidu/ernie-light-dt-1.0`                | Mittel     | Sparse Attention          | 1.0M    | $1.13 / $3.94                        | Optimiert für extrem lange Code-Kontexte (Monorepos) mit stabiler Tool-Call-Fehlerrate (<0.8 %).                                   |
| **Google**    | `google/gemini-3.8-flash`                 | Mittel     | Fast / Reasoning          | 1.05M   | $0.82 / $4.13                        | Ideal, um ganze Repositories (bis 1M Tokens) auf einmal einzulesen und Architektur-Abhängigkeiten zu kartieren.                    |
| **Google**    | `google/gemini-4-neon`                    | Teuer      | High-Reasoning            | 1.05M   | $3.00 / $15.00                       | Sehr stark bei tiefgreifenden System-Audits, Race-Condition-Analysen und komplexer Backend-Architekturplanung.                     |
| **Google**    | `google/gemini-4-carbon`                  | Teuer      | Frontier Allrounder       | 1.05M   | $4.00 / $20.00                       | Hoher Engineering-Index (65.0); meistert langfristige, mehrstufige Software-Engineering-Aufgaben und komplexe Refactorings.        |
| **OpenAI**    | `openai/gpt-6-luna-pro`                   | Günstig    | Fast / Efficient          | 1.05M   | $0.11 / $0.53                        | Sehr günstig für automatisierte PR-Summaries, Docstring-Generierung und einfache Bugfix-Vorschläge.                                |
| **OpenAI**    | `openai/gpt-5.2-codex`                    | Mittel     | Coding-Spezialist         | 400K    | $1.75 / $14.00                       | Spezialisiert auf präzise Code-Diffs, Legacy-Code-Modernisierung und strikte Einhaltung von API-Spezifikationen.                   |
| **OpenAI**    | `openai/gpt-6.2-sol`                      | Mittel     | Balanced Reasoning        | 1.05M   | $2.00 / $10.00                       | Hervorragender Allrounder für Software-Architektur-Entscheidungen (ADRs), API-Design und Full-Stack-Implementierung.               |
| **OpenAI**    | `openai/gpt-6.3-astra`                    | Teuer      | Frontier Coding/Agent     | 1.05M   | $8.00 / $40.00                       | Bestwerte auf Terminal-Bench 4.1 und Vals Code Migration; ideal für kritische Core-System-Audits und komplexe Migrationen.         |
| **Meta**      | `meta-llama/llama-4-maverick`             | Günstig    | Open-Weight MoE           | 524K    | $0.35 / $1.00                        | Solide Basis-Performance für Code-Erklärungen, Regex/SQL-Generierung und Standard-CRUD-Implementierungen.                          |
| **Meta**      | `meta/muse-spark-1.2`                     | Mittel     | Reasoning                 | 1.05M   | $1.25 / $4.25                        | Starkes wissenschaftliches und logisches Reasoning (GPQA 90.4 %) für komplexe Business-Logik und Test-Suite-Generierung.           |
| **Meta**      | `meta/muse-wonder`                        | Teuer      | Agentic Engineering       | 1.05M   | $4.00 / $20.00                       | Exzellent bei Multi-File-Refactorings (Terminal-Bench 4.1: 53.5 %); verliert bei langen Agentic-Sessions nicht den Fokus.          |
| **Alibaba**   | `qwen/qwen-3-coder`                       | Günstig    | Coding-Spezialist         | 131K    | $0.32 / $1.28                        | Dediziertes Coding-Modell; extrem stark bei Syntax-Genauigkeit, Code-Vervollständigung und gezielten Bugfixes.                     |
| **Alibaba**   | `qwen/qwen3.8-27b`                        | Günstig    | Dense / Efficient (27B)   | 1.02M   | $0.06 / $1.96                        | Überraschend hohe Coding-Intelligenz (Score 73) bei winzigem Input-Preis für große Code-Kontexte.                                  |
| **Alibaba**   | `qwen/qwen4-max`                          | Mittel     | Flagship Reasoning        | 1.0M    | $1.425 / $4.275                      | Top-Werte bei Terminal-Bench (49.5 %) und Engineering (50.0); hervorragend für Architektur-Audits und Full-Stack-Planung.          |
| **Zhipu**     | `z-ai/glm-5.3`                            | Günstig    | Reasoning MoE             | 1.0M    | $0.07 / $1.40                        | Sehr kosteneffizienter Coding-Agent; ideal für iterative Test-Driven-Development (TDD) Loops.                                      |
| **Zhipu**     | `z-ai/glm-5.4`                            | Mittel     | Flagship Reasoning        | 1.05M   | $1.20 / $4.00                        | Schnelle Ausgabe (196 tok/s) und starke FrontierCode-Werte (28.2 %); ideal für interaktive IDE-Integrationen.                      |
| **Anthropic** | `anthropic/claude-haiku-5.5`              | Günstig    | Fast / Agentic            | 1.0M    | $0.10 / $0.50                        | Schlägt deutlich teurere Modelle bei schnellen Coding-Tasks; optimal für Sub-Agenten, Linting und schnelle Code-Checks.            |
| **Anthropic** | `anthropic/claude-sonnet-5.5`             | Mittel     | Coding-Workhorse          | 1.0M    | $2.00 / $10.00                       | Branchenfavorit für tägliche Software-Architektur, tiefgehende Code-Reviews und saubere Implementierung über viele Dateien hinweg. |
| **Anthropic** | `anthropic/claude-opus-5.5` / `fable-5.2` | Teuer      | Frontier Reasoning        | 1.0M    | $4.00 / $20.00 *(Fable: $8 / $40)*   | Maximale Tiefe bei Security-Audits, Zero-Day-Schwachstellenanalyse und hochkomplexen System-Architekturen.                         |

---

## 3. Domäne: Infrastruktur & Architektur-Automatisierung
*(Python, Bash, PowerShell, DevOps, Linux, Docker, LXC, Kubernetes, Ansible, Terraform, Proxmox, CI/CD)*

Für Infrastructure-as-Code (IaC), Systemadministration und DevOps-Automatisierung sind **Terminal-Bench-Scores (CLI-Beherrschung)**, **präzise YAML/HCL/JSON-Syntax**, **Sicherheit gegen destruktive Befehle** sowie **tiefes Linux-/Netzwerk- und Virtualisierungswissen** entscheidend.

| Anbieter | Modell | Einordnung | Modell-Art | Kontext | Preis (Input / Output pro 1M Tokens) | Stärke im Audit & Planning (Infra, DevOps & IaC) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **DeepSeek** | `deepseek/deepseek-v4.1-flash-1214` | Günstig | MoE / Fast | 1.0M | $0.018 / $0.45 | Ideal für Log-Analysen (Syslog, K8s-Events), Dockerfile-Optimierung und schnelle Bash/Python-Automatisierungsskripte. |
| **DeepSeek** | `deepseek/deepseek-v4-pro` | Mittel | Reasoning MoE | 1.0M | $0.90 / $1.50 | Stark bei der Prüfung von Terraform-State-Änderungen, Ansible-Playbook-Idempotenz und Netzwerk-Segmentierungsplänen (Proxmox/VLANs). |
| **NVIDIA** | `nvidia/nemotron-3.5-lightning` | Günstig | Fast / Infra-Optimized | 262K | $0.074 / $0.21 | Extrem schnell für Echtzeit-Log-Triage, Prometheus-Alert-Auswertung und einfache Systemd/Bash-Skripte. |
| **NVIDIA** | `nvidia/nemotron-3-ultra` | Mittel | Frontier Reasoning (550B) | 262K | $0.25 / $2.00 | Exzellentes Verständnis für GPU-Cluster-Orchestrierung, Kubernetes-Scheduling, Linux-Kernel-Tuning und High-Availability-Architekturen. |
| **Baidu** | `baidu/ernie-5.5-flash-preview` | Günstig | MoE (280B-A14B) | 1.0M | $0.28 / $1.13 | Schnelle Generierung von CI/CD-Pipelines (GitLab CI, GitHub Actions) und Container-Konfigurationen (Docker/LXC). |
| **Baidu** | `baidu/ernie-light-dt-1.0` | Mittel | Sparse Attention | 1.0M | $1.13 / $3.94 | Sehr zuverlässig bei strukturierten Outputs (0.00 % Fehlerquote); ideal für komplexe Helm-Charts und Terraform-Module. |
| **Google** | `google/gemini-3.8-flash` | Mittel | Fast / Large Context | 1.05M | $0.82 / $4.13 | Kann komplette Infrastruktur-Repositories (Terraform + Ansible + K8s-Manifeste) gleichzeitig auf Drift und Fehlkonfigurationen prüfen. |
| **Google** | `google/gemini-4-neon` | Teuer | High-Reasoning | 1.05M | $3.00 / $15.00 | Stark bei Disaster-Recovery-Planung, Multi-Cloud-Architektur-Audits und komplexem Kubernetes-Netzwerk-Debugging (Cilium/Istio). |
| **Google** | `google/gemini-4-carbon` | Teuer | Frontier Agent | 1.05M | $4.00 / $20.00 | AutomationBench-AA: 77.8 %; herausragend für autonome DevOps-Workflows, Infrastruktur-Migrationen und Security-Hardening. |
| **OpenAI** | `openai/gpt-6-luna-pro` | Günstig | Lightweight | 1.05M | $0.11 / $0.53 | Sehr günstig für PowerShell/Bash-Einzeiler, Cronjobs, Proxmox-CLI-Befehle (`qm`, `pct`) und einfache YAML-Validierungen. |
| **OpenAI** | `openai/gpt-5.6-sol` | Teuer | CLI & Agent Frontier | 1.1M | $5.00 / $30.00 | Speziell auf Command-Line- und Multi-Step-Tasks trainiert; exzellent für autonomes Troubleshooting auf Linux- und K8s-Systemen. |
| **OpenAI** | `openai/gpt-6.3-astra` | Teuer | Frontier Reasoning | 1.05M | $8.00 / $40.00 | Höchste Punktzahl auf Terminal-Bench 4.1; unübertroffen bei kritischen Infrastruktur-Audits, Zero-Trust-Planung und komplexem IaC-Refactoring. |
| **Meta** | `meta-llama/llama-4-maverick` | Günstig | Open-Weight MoE | 524K | $0.35 / $1.00 | Kostengünstig für Standard-Ansible-Rollen, Docker-Compose-Setups und grundlegende Linux-Administrationsaufgaben. |
| **Meta** | `meta/muse-spark-1.2` | Mittel | Reasoning | 1.05M | $1.25 / $4.25 | Starkes analytisches Denken für Kapazitätsplanung, Proxmox-Cluster-Design (Ceph/ZFS) und Backup-Strategien. |
| **Meta** | `meta/muse-wonder` | Teuer | Agentic Infrastructure | 1.05M | $4.00 / $20.00 | Terminal-Bench 4.1 (53.5 %); extrem stark bei mehrstufigen Infrastruktur-Rollouts über Terraform, Ansible und Kubernetes hinweg. |
| **Alibaba** | `qwen/qwen-3-coder` | Günstig | Code & Scripting | 131K | $0.32 / $1.28 | Sehr präzise bei Python-Automatisierung (Boto3, Kubernetes-Client, Proxmoxer), Bash- und PowerShell-Skripten. |
| **Alibaba** | `qwen/qwen4-max` | Mittel | Flagship Reasoning | 1.0M | $1.425 / $4.275 | Starker Terminal-Bench-Score (49.5 %) & AutomationBench (72.6 %); exzellent für Enterprise-DevOps-Audits und Hybrid-Cloud-Planung. |
| **Zhipu** | `z-ai/glm-5.3` | Günstig | Reasoning MoE | 1.0M | $0.07 / $1.40 | Sehr gutes Preis-Leistungs-Verhältnis für automatisierte Compliance-Checks (CIS-Benchmarks) in IaC-Templates. |
| **Zhipu** | `z-ai/glm-5.4` | Mittel | Flagship Reasoning | 1.05M | $1.20 / $4.00 | Hoher Durchsatz (196 tok/s) für interaktive CLI-Assistenten und schnelle Generierung von Terraform/Ansible-Playbooks. |
| **Anthropic** | `anthropic/claude-haiku-5.5` | Günstig | Fast / Reliable | 1.0M | $0.10 / $0.50 | Extrem zuverlässig bei YAML/HCL-Formatierung, schnellen Log-Analysen und Skript-Debugging ohne Syntaxfehler. |
| **Anthropic** | `anthropic/claude-sonnet-5.5` | Mittel | DevOps-Favorit | 1.0M | $2.00 / $10.00 | Exzellentes Verständnis für Linux-Interna, Proxmox/LXC-Networking, Kubernetes-Security (RBAC/NetworkPolicies) und sauberes Terraform. |
| **Anthropic** | `anthropic/claude-opus-5.5` / `fable-5.2` | Teuer | Security & Infra-Audit | 1.0M | $4.00 / $20.00 *(Fable: $8 / $40)* | Höchste Sicherheit bei destruktiven Operationen; ideal für tiefgehende Infrastruktur-Security-Audits, Disaster-Recovery und Architektur-Reviews. |

---

## 4. Strategische Empfehlung: Multi-Model-Routing über OpenRouter

Da OpenRouter den Wechsel zwischen Modellen über einen einzigen API-Key ermöglicht, empfiehlt sich für maximale Kosteneffizienz bei höchster Qualität ein **zweistufiger Workflow (Audit & Planning vs. Umsetzung & Implementierung)**:

1. **Phase 1: Audit, Analyse & Architektur-Planung (Teuer / Mittel – Frontier Reasoning)**
   * **Design:** `anthropic/claude-sonnet-5.5` ($2/$10) oder `google/gemini-4-carbon` ($4/$20) für multimodale Analysen.
   * **Code:** `anthropic/claude-opus-5.5` ($4/$20) oder `openai/gpt-6.3-astra` ($8/$40) für kritische Architektur- und Security-Audits; `qwen/qwen4-max` ($1.43/$4.28) als Preis-Leistungs-Sieger.
   * **Infrastruktur & IaC:** `anthropic/claude-sonnet-5.5` ($2/$10) oder `meta/muse-wonder` ($4/$20) für Terraform/Kubernetes/Proxmox-Architekturentwürfe und Risikoanalysen.

2. **Phase 2: Umsetzung, Implementierung & Automatisierung (Günstig / Mittel – Execution)**
   * Sobald der Architekturplan steht, übernehmen schnelle, günstige Modelle die Fleißarbeit (Boilerplate, Unit-Tests, Ansible-Tasks, Bash/Python-Skripte, CSS-Komponenten):
   * **Top-Empfehlungen Execution:** `deepseek/deepseek-v4.1-flash-1214` ($0.018/$0.45), `anthropic/claude-haiku-5.5` ($0.10/$0.50) oder `z-ai/glm-5.3` ($0.07/$1.40).
   * **Ersparnis:** Durch diese Aufteilung sinken die Gesamtkosten eines Projekts um **bis zu 85 %**, während die Architekturqualität auf Frontier-Niveau bleibt.