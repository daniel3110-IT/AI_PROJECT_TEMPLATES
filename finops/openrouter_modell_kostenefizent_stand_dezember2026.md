# OpenRouter Kosteneffizienz-Empfehlungen (Ohne Anthropic – Fokus: Qwen, DeepSeek, Zhipu/GLM, NVIDIA, Google & Meta)

Optimierte Modell-Auswahl basierend auf dem Abgleich deiner OpenRouter-Nutzungsdaten (11.–15. Dez. 2026) und den aktuellen Markt-Listenpreisen (Stand: Dezember 2026). **Alle Anthropic-Modelle wurden vollständig entfernt** und durch kosteneffiziente Open-Weight- sowie Google/NVIDIA/Meta-Modelle ersetzt.

---

## 1. Design (UI/UX, Frontend, CSS, Screenshots)

| Aufgabentyp / Rolle | Empfohlenes Modell | Listenpreis (Input / Output) | Effektivpreis mit Cache (ca.) | Warum dieses Modell am effizientesten ist |
| :--- | :--- | :--- | :--- | :--- |
| **Günstige Umsetzung** (CSS, Tailwind, SVG, UI-Tweaks) | `qwen/qwen4-35b-a3b` | $0,029 / $0,175 | **~$0,007 / 1M** | Absoluter Preis-Leistungs-Sieger aus dem PDF-Report (multimodal + extrem günstig). |
| **Screenshot-zu-Code & Layout-Check** | `nvidia/nemotron-3.5-super-vl` | $0,06 / $0,35 | **~$0,015 / 1M** | Spezialisiertes Vision-Modell, das teure Modelle bei visuellen Checks ersetzt. |
| **Kostenloser UI-Sub-Agent** | `nvidia/nemotron-3-nano-omni` | **$0,00 / $0,00** | **$0,00 / 1M** | Komplett kostenlos für schnelle visuelle Regression-Checks (Text/Bild/Video). |
| **Komplexe Design-Planung & Audit** | `google/gemini-3.8-flash` oder `qwen/qwen3.6-plus` | $0,82 / $4,13 *(Qwen: $0,325 / $1,95)* | **~$0,08–$0,15 / 1M** | Ideal für Figma-Exports, Design-System-Audits & Frontend-Architektur-Planung. |
| **Hochkomplexe UI-Systeme & Video-Audits** *(Selten / Frontier)* | `qwen/qwen4-max` oder `google/gemini-4-carbon` | $1,425 / $4,275 *(Gemini: $4 / $20)* | **~$0,25–$0,45 / 1M** | `Qwen4 Max` (74 % Vibe Code Bench) als günstiger Top-Planer; `Gemini 4 Carbon` für ganzheitliche Video-/UX-Audits. |

---

## 2. Code (Entwicklung, Refactoring, Bugfixes, Audits)

| Aufgabentyp / Rolle                                                  | Empfohlenes Modell                            | Listenpreis (Input / Output)           | Effektivpreis mit Cache (ca.) | Warum dieses Modell am effizientesten ist                                                                                        |
| :------------------------------------------------------------------- | :-------------------------------------------- | :------------------------------------- | :---------------------------- | :------------------------------------------------------------------------------------------------------------------------------- |
| **Tägliches Coding & Bugfixes** (Hauptmodell)                        | `deepseek/deepseek-v4.1-flash-1214`           | $0,018 / $0,45                         | **~$0,005 / 1M**              | Günstigstes Modell im PDF-Report; übernimmt 90 % der täglichen Coding-Arbeit.                                                    |
| **Schnelle Code-Checks, TDD & Sub-Agent**                            | `z-ai/glm-5.3` oder `qwen/qwen3.8-27b`        | $0,07 / $1,40 *(Qwen: $0,06 / $1,96)*  | **~$0,015 / 1M**              | Ersetzt `Claude Haiku 5.5` komplett: extrem stark bei TDD-Loops & großen Code-Kontexten (1M).                                    |
| **Tiefes Refactoring & Security-Audit**                              | `deepseek/deepseek-v4-pro`                    | $0,90 / $1,50                          | **~$0,15 / 1M**               | Starkes Reasoning für Datenbank-Schemas & Security – extrem günstiger Output ($1,50).                                            |
| **Architektur-Planung** (Standard-Startplan)                         | `z-ai/glm-5.4` oder `nvidia/nemotron-3-ultra` | $1,20 / $4,00 *(Ultra: $0,25 / $2,00)* | **~$0,05–$0,20 / 1M**         | Schnelles Flagship-Reasoning (`GLM-5.4` mit 196 tok/s) für saubere Software-Architektur.                                         |
| **Kritische Core-Migrationen & Deep-Security** *(Selten / Frontier)* | `qwen/qwen4-max` oder `meta/muse-wonder`      | $1,425 / $4,275 *(Meta: $4 / $20)*     | **~$0,25–$0,45 / 1M**         | `Qwen4 Max` (Terminal-Bench 49,5 %) als extrem günstiges Top-Modell; `Muse Wonder` (53,5 %) für riesige Multi-File-Refactorings. |

---

## 3. Infrastruktur & Automatisierung (Docker, Proxmox, Ansible, Terraform, Bash)

| Aufgabentyp / Rolle | Empfohlenes Modell | Listenpreis (Input / Output) | Effektivpreis mit Cache (ca.) | Warum dieses Modell am effizientesten ist |
| :--- | :--- | :--- | :--- | :--- |
| **Skripte & Log-Analyse** (Python, Bash, Syslog) | `deepseek/deepseek-v4.1-flash-1214` | $0,018 / $0,45 | **~$0,005 / 1M** | Unschlagbar günstig für große Log-Dateien (1M Kontext) und Automatisierung. |
| **YAML, HCL, CIS-Checks & Config-Dateien** | `z-ai/glm-5.3` oder `qwen/qwen-3-coder` | $0,07 / $1,40 *(Qwen: $0,32 / $1,28)* | **~$0,015–$0,05 / 1M** | Ersetzt `Claude Haiku 5.5`: `GLM-5.3` für Compliance/YAML-Checks, `Qwen-3-Coder` für Python/Bash-Automatisierung. |
| **Terraform- & Netzwerk-Check** (Proxmox/VLAN) | `deepseek/deepseek-v4-pro` | $0,90 / $1,50 | **~$0,15 / 1M** | Prüft Terraform-State, Proxmox-Netzwerke & Playbook-Idempotenz zuverlässig auf Logikfehler. |
| **Kritische Infra-Architektur** (K8s / Cluster / HA) | `nvidia/nemotron-3-ultra` oder `z-ai/glm-5.4` | $0,25 / $2,00 *(GLM: $1,20 / $4,00)* | **~$0,05–$0,20 / 1M** | Ersetzt `Claude Sonnet 5.5`: `Nemotron-3-Ultra` (550B) ist extrem stark bei Linux-Kernel, K8s & HA – für nur $0,25 Input. |
| **Multi-Cluster Rollouts, DR & Zero-Trust** *(Selten / Frontier)* | `qwen/qwen4-max` oder `meta/muse-wonder` | $1,425 / $4,275 *(Meta: $4 / $20)* | **~$0,25–$0,45 / 1M** | `Qwen4 Max` (AutomationBench 72,6 %) als preiswerter Allrounder; `Muse Wonder` (53,5 % Terminal-Bench) für kritische Rollouts. |

---

## Goldene Regel für den Alltag (85 / 12 / 3 - Verteilung ohne Anthropic)

* **85 % Alltag (Arbeiter):** `deepseek/deepseek-v4.1-flash-1214` (Code/Infra), `qwen/qwen4-35b-a3b` (Design) und `z-ai/glm-5.3` (Configs/TDD).
* **12 % Planung & Audits (Mittel):** `deepseek/deepseek-v4-pro`, `nvidia/nemotron-3-ultra` oder `z-ai/glm-5.4`.
* **3 % Hochkomplexe Ausnahmefälle (Frontier):** Primär `qwen/qwen4-max` ($1,425 / $4,275 – extrem stark bei sehr niedrigem Preis) und nur in absoluten Spezialfällen `meta/muse-wonder` oder `google/gemini-4-carbon`.
