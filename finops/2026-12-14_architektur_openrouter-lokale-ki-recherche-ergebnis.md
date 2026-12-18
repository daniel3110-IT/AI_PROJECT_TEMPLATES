# OpenRouter + Lokale KI – Architektur-, Recherche- & Reorganisations-Ergebnis

| Feld | Wert |
| :--- | :--- |
| **Stand** | 2026-12-14 |
| **Bezug** | `2026-12-14_anforderungen_openrouter-lokale-ki.md` (ehem. `00Wichtig/openrouter-lokale-ki-anforderungsplan.md`) |
| **Zielsystem** | AMD Ryzen 7 7735U (8C/16T), Radeon 680M (RDNA2, gfx1035, iGPU/UMA), 64 GB RAM (61 GiB nutzbar), Linux; VS Code läuft als **Flatpak** |
| **Datenquellen** | Dateisystem-Audit von `00Wichtig` (43 Dateien / 9 Ordner), OpenRouter-Doku (Provider Routing, Model Fallbacks, Limits, ZDR, Presets, Latest Resolution, FAQ), Live-Katalog `GET /api/v1/models` (469 Modelle, abgerufen 2026-12-14), LiteLLM-Doku (Reliability/Fallbacks, OpenRouter-Provider) |
| **Begleitdateien** | `config/litellm-config.yaml`, `config/ollama.env`, `scripts/bench_local.py`, `../../00_Meta/reorganize_00wichtig.py` |

> **Hinweis zur Belastbarkeit:** Preise und Modell-IDs stammen aus dem Live-Katalog vom 2026-12-14 und ändern sich laufend (bei DeepSeek gibt es z. B. tageszeitabhängige Preise per `pricing.overrides`). Token/s-Angaben für die lokale Hardware sind **physikalisch hergeleitete Schätzungen** (Speicherbandbreite ÷ aktive Modellgröße). Sie müssen in Roadmap-Phase 1 mit `scripts/bench_local.py` gemessen werden.

---

## 1. Management Summary

### 1.1 Kurzfazit

Der bestehende Anforderungsplan ist **inhaltlich solide bei der Aufgaben-/Tier-Einordnung** (7 Aufgabenfelder × 3 Kostenstufen). Für einen belastbaren Betrieb fehlen ihm aber vier Dinge:

1. **Ein zentraler Einstiegspunkt (Gateway).** Heute würde jedes Tool (OpenCode, n8n, Skripte, CINEHAUS-KI-Modul) separat mit OpenRouter, Ollama oder LM Studio sprechen. Folgen: keine einheitliche Kostenkontrolle, keine Fallbacks über die Grenze lokal ↔ Cloud und kein zentrales Logging.
2. **Datenklassifizierung & Datenschutz-Routing.** Der Plan sagt nichts darüber, *welche Daten* die Maschine verlassen dürfen. Das CINEHAUS-Projekt enthält Kundendaten, Secrets (`config.php`, `logindaten.txt`) und Zugangsdaten. Das ist DSGVO-relevant.
3. **Konkrete, gepinnte Modell-Aliase.** „Günstig / Mittel / Teuer“ ist bisher nur beschrieben und nicht technisch umgesetzt.
4. **Eine Hardware-Strategie, die zur iGPU passt.** Der Plan empfiehlt dichte 3B–14B-Modelle. Auf einer bandbreitenlimitierten iGPU mit 64 GB RAM sind **MoE-Modelle mit ca. 3–4 B aktiven Parametern** (z. B. `gpt-oss-20b`, `qwen3-coder-30b-a3b`, `gemma-4-26b-a4b`) deutlich überlegen. Sie liefern die Qualität eines 20–30B-Modells bei etwa der Geschwindigkeit eines 4B-Modells.

### 1.2 Wichtigste Entscheidungen (Empfehlung)

| #   | Entscheidung                                                                                                                                                                                                         | Begründung                                                                                                                                                                                              |
| :-- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| E1  | **LiteLLM Proxy** (Docker, `127.0.0.1:4000`) als einziges Gateway für alle Clients                                                                                                                                   | OpenAI-kompatibel, Fallbacks lokal → Cloud, Budgets pro Key, Spend-Logs, Caching; OpenRouter wird *ein* Backend unter mehreren                                                                          |
| E2  | **OpenRouter bleibt das einzige Cloud-Backend** (kein Direktvertrag je Anbieter nötig)                                                                                                                               | Eine Abrechnung, provider-übergreifende Fallbacks, `provider.zdr` / `data_collection: deny` pro Request erzwingbar; keine Aufschläge auf Inferenzpreise, nur 5,5 % (min. 0,80 $) Gebühr beim Kartenkauf |
| E3  | **Drei Datenklassen**: `C0 öffentlich`, `C1 intern`, `C2 vertraulich` → C2 **nur lokal**, C1 nur Cloud mit `zdr: true` + `data_collection: deny`, C0 frei                                                            | Datenschutz wird technisch erzwungen (eigene Gateway-Keys mit Modell-Whitelist) und nicht nur per Konvention                                                                                            |
| E4  | **Lokal-zuerst-Kaskade**: `lokal → cloud-günstig → cloud-mittel → cloud-teuer` mit expliziter Eskalation (nicht automatisch nach „teuer“)                                                                            | Kostenmodell (Kap. 4.6, ca. 2.500 Requests/Monat): ca. **7 $/Monat** hybrid mit Prompt-Cache, gegenüber ca. **134 $** bei durchgehend Frontier-Modell (Faktor ca. 20)                                   |
| E5  | **Lokale Inferenz über Ollama (Vulkan-Backend)** als Standard, llama.cpp-`llama-server` für Feintuning, LM Studio nur als GUI/Testbett; **vLLM nicht lokal** (benötigt dedizierte GPU, kein sinnvoller iGPU-Support) | Die 680M wird von ROCm nicht offiziell unterstützt; Vulkan ist der stabilste Pfad                                                                                                                       |
| E6  | **Modell-Pinning**: Produktiv nur konkrete Slugs (`deepseek/deepseek-v4.1-flash-1214`), `~…-latest` nur im Experimentier-Alias                                                                                       | `~latest` remappt Parameter stillschweigend (Reasoning-Effort) und ist damit nicht reproduzierbar                                                                                                       |
| E7  | **Observability**: LiteLLM-Spend-Logs (Postgres) + Langfuse (selbst gehostet, Phase 3)                                                                                                                               | Kosten, Latenz und Qualität pro Aufgabe messbar, als Grundlage für die Tier-Kalibrierung                                                                                                                |


### 1.3 Ergebnis Phase 1 (Reorganisation) – bereits umgesetzt

- 43 Dateien in eine **PARA-Struktur mit Nummernpräfixen** (`00_Meta`, `01_Projekte`, `02_Bereiche`, `03_Ressourcen`, `99_Archiv`) migriert; Namenskonvention `YYYY-MM-DD_kategorie_thema.ext`.
- **Backup** vor der Migration: `/home/daniel/Schreibtisch/Dokumenet_Material/00Wichtig_backup_20261214-173602.tar.gz`. **Manifest Alt → Neu**: `00_Meta/migration/manifest_20261214-173602.csv`.
- **56 interne Verweise** in 10 Dateien automatisch angepasst; Nachprüfung: 0 verwaiste Alt-Verweise. Rollback in einer Kopie getestet (`diff -rq` ergab „identisch“).


---
## 3. Detaillierte Anforderungs- & Lückenanalyse

### 3.1 Funktionale Anforderungen (aus dem Plan abgeleitet und präzisiert)

| ID | Anforderung | Quelle im Plan | Akzeptanzkriterium |
| :--- | :--- | :--- | :--- |
| FR-01 | Einheitliche OpenAI-kompatible Schnittstelle für alle Clients (OpenCode, n8n, Python/Bash, CINEHAUS-KI-Modul) | §1, §4 „Tool-Verbund“ | Alle Clients nutzen **eine** `base_url` (`http://127.0.0.1:4000/v1`); ein Wechsel lokal ↔ Cloud erfordert nur einen anderen Alias-Namen |
| FR-02 | Drei Kostenstufen + lokale Stufe als feste Aliase | §2, §5 Phase 1 | Aliase `local-fast`, `local-coder`, `cloud-cheap`, `cloud-mid`, `cloud-heavy` existieren und sind auf konkrete Slugs gepinnt |
| FR-03 | Aufgabenbasierte Modellauswahl für die 7 Aufgabenfelder | §2 Tabelle | Routing-Matrix (Kap. 4.5) ist als Default-Alias je Aufgabe dokumentiert und in Prompt-Templates hinterlegt |
| FR-04 | Eskalation von günstig nach teuer bei komplexen Fällen | §5 Phase 4 | Eskalation erfolgt **explizit** (Alias-Wechsel oder Tag), *nicht* durch Fehler-Fallback; Fehler-Fallback bleibt in derselben oder einer günstigeren Stufe |
| FR-05 | Agenten mit Tool-Calls (OpenCode, n8n) | §2 Nr. 5, §5 Phase 5 | Tool-Calling-Modelle mit `require_parameters: true`; JSON-Schema-Validierung jeder Tool-Antwort |
| FR-06 | Lokale Bildgenerierung (ComfyUI) als Pipeline-Schritt | §4 ComfyUI, §2 Nr. 7 | ComfyUI-API (`:8188`) per n8n ansprechbar; lokales LLM wird vor dem Render-Schritt entladen (VRAM/UMA-Konflikt) |
| FR-07 | Medien-Provider (TTS/Bild/Video) gezielt einbinden | §1, §3 | Eigene Aliase (`media-*`), getrennt von Text-Aliasen, mit eigenem Budget |
| FR-08 | Loop-Schutz für Agenten | §4 Punkt 4 | `max_iterations ≤ 5`, harte Timeouts, Abbruch bei Schema-Fehler × 2; im Gateway zusätzlich `max_tokens`- und Budget-Limit pro Key |
| FR-09 | Ressourcenprofile lokal (schonend / ausgewogen / hungrig) | §4 Profile | Umschaltbar per Skript (`OLLAMA_KEEP_ALIVE`, `OLLAMA_MAX_LOADED_MODELS`, `num_ctx`) |

### 3.2 Nicht-funktionale Anforderungen

| ID | Kategorie | Anforderung | Messgröße / Zielwert |
| :--- | :--- | :--- | :--- |
| NFR-01 | Latenz | Interaktive Agent-Schritte zügig | TTFT ≤ 2 s (Cloud-cheap), ≤ 5 s (lokal, warm geladen); Kaltstart lokal ≤ 30 s |
| NFR-02 | Durchsatz lokal | Brauchbare Geschwindigkeit | ≥ 15 tok/s Ausgabe für `local-fast`/`local-coder` (MoE ca. 3B aktiv), gemessen mit `bench_local.py` |
| NFR-03 | Verfügbarkeit | Arbeit trotz Ausfall eines Backends | Fallback-Kette mit ≥ 2 Zielen je Alias; Ollama aus → Cloud (nur C0/C1), OpenRouter aus → lokal |
| NFR-04 | Kosten | Planbare Ausgaben | Monatsbudget 10 $ (Gateway `max_budget`), OpenRouter-Key-Limit 15 $/Monat als zweite Linie, Warnung bei 80 % |
| NFR-05 | Datenschutz | DSGVO-konforme Verarbeitung | C2-Daten verlassen den Rechner nie (technisch per Key-Whitelist); C1 nur ZDR-Endpunkte |
| NFR-06 | Reproduzierbarkeit | Gleiche Eingabe → vergleichbares Verhalten | Konkrete Slugs gepinnt, `temperature` je Template fixiert, Versionierung der Prompt-Templates in Git |
| NFR-07 | Beobachtbarkeit | Kosten/Latenz/Fehler pro Aufgabe sichtbar | Jeder Request trägt `metadata.tags` (Aufgabe, Projekt); Spend-Report pro Tag/Alias |
| NFR-08 | Sicherheit | Secrets geschützt, Agenten eingehegt | Keine Keys in `~/.bashrc`/Repos; Gateway nur an `127.0.0.1`; OpenCode `bash: ask` |
| NFR-09 | Wartbarkeit | Konfiguration als Code | `litellm-config.yaml`, `ollama.env`, Templates in Git; Änderungen per PR/Commit nachvollziehbar |
| NFR-10 | Ressourcen | Rechner bleibt bedienbar | Lokale KI belegt ≤ 40 GB RAM; Profil „schonend“ ≤ 12 GB |

### 3.3 Technische Abhängigkeiten

| Komponente | Version / Status (Audit 2026-12-14) | Abhängigkeit / Risiko |
| :--- | :--- | :--- |
| Docker Engine + Compose v2 | in `Setup-Computer.txt` geplant; **im VS-Code-Flatpak-Sandbox nicht sichtbar** (`which docker` ohne Treffer) – auf dem Host prüfen | Basis für LiteLLM, Postgres, Langfuse, n8n |
| Ollama | **nicht installiert** (Host prüfen) | Vulkan-Backend für Radeon 680M; alternativ ROCm mit `HSA_OVERRIDE_GFX_VERSION=10.3.0` (inoffiziell) |
| `/dev/kfd`, `/dev/dri/renderD128` | **vorhanden** | Voraussetzung für ROCm bzw. Vulkan-GPU-Zugriff; Benutzer muss in den Gruppen `render` und `video` sein |
| LM Studio | in Setup-Liste | eigener Server `:1234`; konkurriert mit Ollama um UMA-Speicher, nie beide Modelle parallel laden |
| ComfyUI | geplant (Pinokio) | `--lowvram`; PyTorch-ROCm auf gfx1035 nur mit Override |
| OpenRouter-Account | vorhanden (Key in `~/.bashrc` laut Guide) | Credits + Key-Limit; Key auf Gateway umziehen |
| Python 3.14 + PyYAML | vorhanden | Bench- und Hilfsskripte |
| CINEHAUS KI-Modul | nutzt LM Studio `:1234` / Ollama `:11434` + `nomic-embed-text-v1.5` | auf Gateway-Alias `local-embed` umstellen |

### 3.4 Sicherheit & Datenschutz (DSGVO)

**Datenklassifizierung (neu, verbindlich):**

| Klasse | Beispiele | Erlaubtes Ziel | Technische Durchsetzung |
| :--- | :--- | :--- | :--- |
| **C0 öffentlich** | Open-Source-Code, Doku-Entwürfe, generische Skripte, Lernfragen | lokal + jeder Cloud-Alias | Gateway-Key `sk-c0-*` → alle Aliase |
| **C1 intern** | Eigener Projekt-Code (CINEHAUS ohne Secrets), Architektur, Logs ohne Personenbezug | lokal + Cloud **nur** mit `provider.zdr: true` und `data_collection: "deny"` | Gateway-Key `sk-c1-*` → nur Aliase mit ZDR-Parametern |
| **C2 vertraulich** | Personenbezogene Daten (Kunden, Buchungen, E-Mails), `config.php`, `.env`, `logindaten.txt`, DB-Dumps, Zugangsdaten | **nur lokal** | Gateway-Key `sk-c2-*` → `models: [local-*]` (jeder Cloud-Alias wird mit 401 abgelehnt); Fallbacks nur lokal |

**DSGVO-Bewertung:**

- **Art. 28 (Auftragsverarbeitung) / Art. 44 ff. (Drittlandtransfer):** OpenRouter ist ein US-Anbieter. Die nachgelagerten Provider sitzen teils in den USA, teils in China (DeepSeek-, Z.ai-, Moonshot-, MiniMax-Erstanbieter). Wer personenbezogene Daten an die Cloud schickt, braucht AVV/DPA und Standardvertragsklauseln **für jeden Provider in der Kette**. Für eine private oder Einzelentwickler-Nutzung ist das unverhältnismäßig. Deshalb gilt: **C2 bleibt lokal.**
- **ZDR richtig verstehen:** `zdr: true` beschränkt das Routing auf Endpunkte ohne Routine-Speicherung. Laut OpenRouter-Doku sind „Safety Retention“-Endpunkte für Self-Serve-Accounts **standardmäßig erlaubt**. Ab dem 27.10.2026 wird zudem jeder Request (auch ZDR) auf CSAM gescannt. → In den [Privacy-Settings](https://openrouter.ai/settings/privacy) „**ZDR only**“ wählen, damit Safety-Retention-Endpunkte ausgeschlossen sind.
- **`data_collection: "deny"`** schließt Provider aus, die Prompts speichern oder für Training nutzen dürfen. Das betrifft insbesondere viele **`:free`-Varianten**. → `:free`-Modelle nur für C0.
- **Regionale Datenhaltung** (EU-In-Region-Routing) gibt es bei OpenRouter laut Doku nur in den Business-/Enterprise-Tarifen. Der Auto-Router läuft ausschließlich in der globalen Region.
- **Logging im eigenen Gateway** ist selbst eine Verarbeitung: LiteLLM-Spend-Logs ohne Prompt-Inhalt speichern (`general_settings.disable_spend_logs: false`, aber `litellm_settings.turn_off_message_logging: true`). Langfuse (Phase 3) bekommt eine Aufbewahrungsfrist von 30 Tagen.

**Sicherheitsbefunde aus dem Audit (bestehende Dokumente):**

| Befund | Datei | Maßnahme |
| :--- | :--- | :--- |
| OpenRouter-Key per `echo 'export OPENROUTER_API_KEY=…' >> ~/.bashrc` | `03_Ressourcen/32_KI-Tools/…opencode…guide.md` §1.1 | Key in `~/.config/ki-gateway/secrets.env` (chmod 600), nur LiteLLM bekommt ihn; Clients erhalten virtuelle Gateway-Keys mit Budget |
| OpenCode `"permission": {"bash": "allow", "edit": "allow"}` | dito §1.2 | `bash: "ask"`, `edit: "ask"` bzw. allow-Listen. Ein Agent mit uneingeschränktem Shell-Zugriff und Cloud-Modell ist ein Prompt-Injection-Risiko (z. B. durch präparierte README-Dateien in Fremd-Repos) |
| Postgres-MCP mit `dev:dev@localhost` | dito | nur gegen Testdatenbank; nie gegen CINEHAUS-Produktiv-DB (C2) |
| Proxmox-Root/`admin` im Klartext | Archiv `_SENSIBEL` | Passwort rotieren, Datei löschen (Kap. 2.5) |

### 3.5 Kostenfaktoren

| Faktor | Detail (Stand 2026-12-14) | Auswirkung |
| :--- | :--- | :--- |
| Inferenzpreis | Durchgereicht ohne Aufschlag; Spanne im Katalog: 0,036 $/M Input (`glm-5.3-flash`) bis 8 $/40 $ pro M (`claude-fable-5.2`, `gpt-6.3-astra`) | Faktor > 100 zwischen den Tiers. Die Routing-Disziplin ist der größte Kostenhebel |
| Credit-Kaufgebühr | 5,5 % (min. 0,80 $) per Karte, 5 % per Krypto | Credits in 20–25-$-Tranchen kaufen (Mindestgebühr fällt dann nicht ins Gewicht) |
| Output- und Reasoning-Tokens | Output kostet das 4- bis 10-Fache von Input; Reasoning-Tokens werden als Output abgerechnet | `reasoning.effort: low` als Standard, `high` nur bei `cloud-heavy` |
| Prompt-Caching | `input_cache_read` z. B. 0,003 $/M bei DeepSeek V4.1 Flash (50× günstiger als Input) | Stabile System-Prompts + Repo-Kontext **vorne** im Prompt halten, damit der Cache greift |
| Tageszeit-Preise | DeepSeek `pricing.overrides`: werktags 01–04 und 06–10 UTC **doppelter Preis** | Batch-Jobs (n8n-Nachtläufe) außerhalb dieser Fenster planen |
| `:batch`-Varianten | z. B. `deepseek-v4.1-flash:batch` 0,05/0,15 $ statt 0,05/0,48 $ | Für nicht-interaktive Massenjobs (Doku-Generierung, Klassifikation) |
| Free-Modelle | 50 Requests/Tag, ≥ 10 $ gekaufte Credits → 1000 Requests/Tag | Nur C0, nicht als Produktiv-Fallback |
| Lokale Kosten | Strom: Notebook unter KI-Last ca. 35–45 W; 2 h/Tag ≈ 2,5 kWh/Monat ≈ **0,80 €** | Vernachlässigbar, Engpässe sind Zeit (tok/s) und Qualität |

### 3.6 Lückenanalyse & Lösungsvorschläge

| # | Lücke im Ursprungsplan | Risiko | Konkreter Lösungsvorschlag | Umsetzung (Kapitel / Datei) |
| :--- | :--- | :--- | :--- | :--- |
| L1 | **Kein Gateway**: jedes Tool spricht direkt mit OpenRouter, Ollama oder LM Studio | Kein Budget-, Fallback- oder Logging-Gesamtbild; Key in jedem Tool | LiteLLM Proxy als einzige `base_url` | 4.3, `config/litellm-config.yaml` |
| L2 | **Keine Datenklassifizierung** | DSGVO-Verstoß, Secret-Leak in die Cloud | C0/C1/C2 + Gateway-Keys mit Modell-Whitelist; Pre-Call-Secret-Scanner | 3.4, 4.4 |
| L3 | **Fehlerbehandlung** nur als „Retry-Limits“ erwähnt | Endlosschleifen, doppelte Kosten, Abbruch mitten im Stream | Fehlerklassen-Matrix (s. u.), `num_retries: 2`, exponentielles Backoff, `Retry-After` beachten, Cooldown für ausgefallene Deployments | 4.3, Tabelle unten |
| L4 | **Rate-Limits** nicht behandelt | 429 bei `:free` (50/Tag), Provider-429 | `:free` nicht als Fallback; OpenRouter-Provider-Fallback aktiv lassen (`allow_fallbacks: true`); Gateway `rpm`/`tpm` pro Key | 4.3 |
| L5 | **Kein Caching** | Gleiche Prompts (Lint, Klassifikation) werden mehrfach bezahlt | 2 Ebenen: Provider-Prompt-Cache (stabile Präfixe) + LiteLLM-Response-Cache (Redis, TTL 24 h, nur `temperature: 0`) | 4.3, 4.7 |
| L6 | **Prompt-Management** nur „Templates erstellen“ | Wildwuchs, keine Versionierung | Templates als Dateien in Git (`prompts/<aufgabe>/<version>.md` mit YAML-Frontmatter: Alias, Temperatur, Schema); optional OpenRouter-Presets (`@preset/code-review`) für Cloud-only | 4.8 |
| L7 | **Logging/Observability** nur „Logging definieren“ | Keine Grundlage für Tier-Kalibrierung | LiteLLM-Spend-Logs → Postgres; `metadata.tags` je Request; Phase 3: Langfuse (OTel) | 4.3, 5 |
| L8 | **Keine Modell-Pinning-Strategie** | Stilles Verhalten-Drift durch `~latest` | Produktiv: konkrete Slugs; `exp-latest`-Alias für Tests; monatliches Review | 4.5 |
| L9 | **Hardware-Strategie** setzt auf dichte 3B–14B-Modelle | Unterschätzt MoE-Vorteil auf UMA-iGPU | MoE mit ca. 3–4B aktiven Parametern als Standard (`gpt-oss:20b`, `qwen3-coder:30b-a3b`, `gemma4:26b-a4b`) | 4.2 |
| L10 | **ROCm vs. Vulkan** offen („ROCm, ZLUDA, DirectML“) | Stunden an Treiberproblemen | Linux: **Vulkan** (Ollama ≥ 0.12 `OLLAMA_VULKAN=1` bzw. llama.cpp-Vulkan-Build); ROCm nur mit `HSA_OVERRIDE_GFX_VERSION=10.3.0`. ZLUDA/DirectML sind Windows-Pfade | 4.2, `config/ollama.env` |
| L11 | **UMA-Speicher-Konflikt** LLM ↔ ComfyUI nur organisatorisch gelöst | OOM, Systemhänger | n8n-Workflow entlädt das LLM explizit (`keep_alive: 0`) vor dem ComfyUI-Call | 4.7 |
| L12 | **Kein Qualitäts-Gate / Evaluation** | Unklar, ob „günstig“ reicht | Mini-Eval-Set (20 Aufgaben je Feld) + `bench_local.py`; Erfolgsquote ≥ 80 % → Tier bleibt, sonst Eskalation | 5 |
| L13 | **Kein Kosten-Monitoring mit Alarm** | Böse Überraschung beim Credit-Stand | OpenRouter-Key-Limit (monatlicher Reset) + LiteLLM `max_budget`/`budget_duration` + wöchentlicher `GET /api/v1/key`-Check per n8n | 4.3, 4.9 |
| L14 | **Agent-Sicherheit** (Shell-Rechte, Prompt-Injection) fehlt | Datenverlust, Exfiltration | `bash: ask`, Sandbox (Docker-Webtop aus dem Guide), C2-Repos nur mit lokalem Agent | 3.4 |
| L15 | **Embedding-Modell / RAG** nur in Roadmap, nicht im Plan | CINEHAUS-KI hängt direkt an `:1234`/`:11434` | Alias `local-embed` (`nomic-embed-text`) im Gateway, CINEHAUS-Config auf Gateway umstellen | 4.3 |
| L16 | **Streaming-Fehler** (429 mitten im Stream, `finish_reason: "error"`) nicht berücksichtigt | Abgeschnittene Antworten werden als Erfolg gewertet | Clients prüfen `finish_reason`; bei `error` oder `length` Retry bzw. Fortsetzung | Tabelle unten |
| L17 | **Backup/Portabilität** der Konfiguration fehlt | Neuaufbau nach Rechnerwechsel | Projektordner = Git-Repo; `docker compose` + `.env.example` | 4.3 |

**Fehlerklassen-Matrix (für Gateway und Clients):**

| HTTP / Ereignis | Ursache (OpenRouter-Semantik) | Verhalten |
| :--- | :--- | :--- |
| `400` | ungültiger Request (z. B. Parameter vom Modell nicht unterstützt) | **kein** Retry; Fehler loggen, Template korrigieren |
| `401` / `403` | Key ungültig / Budget-Guardrail erreicht | kein Retry; Alarm |
| `402` | Credits bzw. Key-Limit erschöpft | **kein** Cloud-Retry → Fallback nur lokal (C0/C1) bzw. Abbruch |
| `408` / Timeout | Provider langsam | 1 Retry, dann Fallback-Alias |
| `429` | Rate-Limit OpenRouter (free) oder Provider | Backoff nach `Retry-After`, sonst 2ⁿ s (max. 2 Retries), danach Fallback |
| `5xx` / `502` / `503` | Provider down / kein Endpunkt verfügbar | OpenRouter versucht selbst andere Provider; Gateway: Cooldown 60 s, Fallback |
| Stream: `finish_reason: "error"` | Fehler nach Stream-Start | Teilantwort verwerfen, Retry mit Fallback |
| `finish_reason: "length"` | `max_tokens` erreicht | Fortsetzungs-Request oder höheres Limit (nur bei Agent-Budget-Reserve) |
| Content-Policy | Moderation (z. B. bei moderierten Endpunkten) | `content_policy_fallbacks` → anderes Modell der **gleichen** Stufe |
| Context-Window überschritten | Prompt zu lang | `context_window_fallbacks`: `local-*` (32k) → `cloud-cheap` (1M), nur C0/C1 |

---
## 4. Technische Recherche: Hybride KI-Architektur (OpenRouter & Lokal)

### 4.1 Vergleich der Routing-Strategien

| Strategie | Beschreibung | Lokal | Datenschutz durchsetzbar | Kostenkontrolle | Fallback lokal ↔ Cloud | Aufwand | Bewertung |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **A. Client → OpenRouter direkt** | Status quo im OpenCode-Guide | ❌ | ⚠️ pro Request, in jedem Tool einzeln | ⚠️ nur Key-Limit | ❌ | gering | Nur Einzeltests |
| **B. OpenRouter Auto Router** (`openrouter/auto`, `openrouter/auto-code`) | OpenRouter wählt Modell + Reasoning-Effort; `cost_tier`, `allowed_models`; keine Zusatzgebühr | ❌ | ✅ respektiert ZDR/Guardrails | ⚠️ `cost_tier` + `max_price` | ❌ | sehr gering | **Experimentier-Alias**; nicht reproduzierbar, nur globale Region |
| **C. OpenRouter `models`-Array + `provider`-Objekt** | Modell-Fallbacks + Provider-Filter (`zdr`, `data_collection`, `sort`, `max_price`, `require_parameters`) | ❌ | ✅ | ✅ `max_price` | ❌ | gering | **Baustein** innerhalb von D |
| **D. LiteLLM Proxy (selbst gehostet)** | Ein OpenAI-kompatibler Endpunkt; Aliase → Ollama / LM Studio / OpenRouter; Fallbacks, Retries, Cooldowns, Budgets, virtuelle Keys, Cache, Spend-Logs | ✅ | ✅ per Key-Whitelist (C2 nur lokal) | ✅ Budget pro Key/Zeitraum | ✅ | mittel (1 Docker-Stack) | **Empfohlen** |
| **E. Eigene Routing-Logik im Client** | Router-Funktion in jedem Skript | ✅ | ⚠️ | ⚠️ | ✅ | hoch, verteilt | Nicht empfohlen |
| **F. Nur lokal** | Ollama / LM Studio | ✅ | ✅ maximal | ✅ 0 $ | – | gering | Für C2 Pflicht |

**Entscheidung:** **D + C kombiniert.** LiteLLM ist die Steuerungsebene (welcher Alias, welche Datenklasse, welches Budget). Die OpenRouter-Parameter (`provider.zdr`, `data_collection`, `sort`, `max_price`) werden **pro Alias fest in der Gateway-Konfiguration** hinterlegt, damit kein Client sie vergessen kann. **B** steht als Alias `exp-auto-code` für Vergleichstests zur Verfügung.

### 4.2 Lokale Inferenz: Engines, Hardware, Quantisierung

#### 4.2.1 Engines im Vergleich (Radeon 680M / Linux)

| Engine | GPU-Backend für 680M (gfx1035) | API | Stärken | Schwächen | Rolle |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Ollama** | Vulkan (neuere Versionen; je nach Version `OLLAMA_VULKAN=1`), ROCm nur mit `HSA_OVERRIDE_GFX_VERSION=10.3.0` (inoffiziell) | `:11434/v1` (OpenAI) + `/api/*` (mit Timing-Metriken) | Modellverwaltung, `keep_alive`, von LiteLLM/n8n/OpenCode nativ unterstützt | Weniger Stellschrauben | **Standard-Backend** |
| **llama.cpp `llama-server`** | Vulkan (`-DGGML_VULKAN=ON`), ausgereift | `:8080/v1` | Volle Kontrolle (`-ngl`, `--ctx-size`, `--cache-type-k q8_0`, Speculative Decoding) | Ein Modell pro Prozess; Updates manuell | **Tuning / Benchmark-Referenz** |
| **LM Studio** | Vulkan (llama.cpp-Runtime) | `:1234/v1` | GUI, Modellsuche | Schlecht automatisierbar; zweiter Speicherkonsument | **Testbett**, CINEHAUS-Altintegration |
| **vLLM** | ROCm nur für offizielle dGPUs/Instinct, **keine iGPU** | OpenAI | Durchsatz, Batching, AWQ/GPTQ/FP8 | **Auf dieser Hardware nicht sinnvoll** | Nur auf gemieteter GPU (RunPod/Vast) |

**Hardware-Eigenschaft:** Die 680M hat keinen eigenen VRAM, sondern nutzt den System-RAM (UMA): BIOS-Carveout (typ. 512 MB–8 GB) plus dynamisch **GTT** (unter Linux standardmäßig ca. 50 % des RAM, also ca. 30 GB). Mehr ist per Kernelparameter möglich (je nach Kernel `amdgpu.gttsize` bzw. `ttm.pages_limit`). Erst messen, dann tunen.

#### 4.2.2 Leistungsabschätzung (Bandbreiten-Modell)

Die Generierung ist auf UMA **bandbreitenlimitiert**: `tok/s ≈ effektive Bandbreite ÷ (aktive Parameter × Bytes/Gewicht)`. Annahme: DDR5-4800 Dual-Channel, 76,8 GB/s theoretisch, **ca. 55–60 GB/s effektiv** (bei LPDDR5-6400 etwa +25 %). **Die Werte sind Schätzungen und müssen mit `scripts/bench_local.py` gemessen werden.**

| Modell (Ollama-Tag) | Typ | aktiv / gesamt | Quant | Datei ≈ | gen. tok/s | Prefill tok/s | Eignung |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `qwen3:4b` | dicht | 4 B | Q4_K_M | 2,6 GB | 18–22 | 250–400 | Klassifikation, Commit-Texte |
| `qwen3:8b` | dicht | 8 B | Q4_K_M | 5 GB | 9–11 | 120–200 | vom MoE überholt |
| `qwen3:14b` | dicht | 14 B | Q4_K_M | 9 GB | 5–6 | 70–110 | ❌ zu langsam für Loops |
| **`gpt-oss:20b`** | **MoE** | **3,6 / 21 B** | MXFP4 | 13 GB | **15–25** | 150–300 | Reasoning, Tool-Calling |
| **`qwen3-coder:30b`** (A3B) | **MoE** | **3,3 / 30,5 B** | Q4_K_M | 18,6 GB | **15–22** | 150–300 | **Code**, Diffs, Skripte |
| `qwen3:32b` | dicht | 32 B | Q4_K_M | 20 GB | 2,5–3 | 30–50 | ❌ besser Cloud |
| `nomic-embed-text` | Embedding | 0,14 B | F16 | 0,3 GB | – | > 1000 | RAG / CINEHAUS |

**Konsequenzen:**

1. **MoE statt dicht.** `qwen3-coder:30b` läuft ungefähr so schnell wie ein 4B-Modell, erreicht aber annähernd die Qualität eines 30B-Modells. 64 GB RAM fassen die *Gesamt*parameter, die Bandbreite muss nur für die *aktiven* reichen. Damit wird die Plan-Empfehlung „3B–14B dicht“ korrigiert.
2. **Der Prefill ist der Engpass für Agenten.** Ein Agent-Schritt mit 20k Token Kontext braucht lokal **ca. 70–130 s bis zum ersten Token**. → Agenten mit großem Kontext laufen in der Cloud (C0/C1). Lokal bleiben kurze Prompts (≤ 8k), Ollama-Präfix-Cache und C2.
3. **EXL2/EXL3, AWQ und GPTQ sind CUDA- bzw. vLLM-Formate** und auf der 680M nicht nutzbar. → Nur **GGUF** (Q4_K_M Standard, Q5_K_M/Q6_K für Code, IQ4_XS als Kompromiss) sowie MXFP4 für gpt-oss.
4. **Kontext explizit setzen.** KV-Cache `qwen3-coder:30b` ≈ 96 KB/Token (f16): 32k ≈ 3 GB, mit `q8_0`-KV ≈ 1,6 GB. Ohne explizites `num_ctx` schneidet Ollama lange Prompts **stillschweigend** auf den Standardwert ab.

#### 4.2.3 Ressourcen-Profile (64 GB)

| Profil | Geladen | RAM für KI | Einstellungen |
| :--- | :--- | :--- | :--- |
| **schonend** | `qwen3:4b` + `nomic-embed-text` | ca. 4 GB | `MAX_LOADED_MODELS=2`, `KEEP_ALIVE=5m`, `num_ctx=8192` |
| **ausgewogen** | `qwen3-coder:30b` **oder** `gpt-oss:20b` (+ Embed) | ca. 22 GB | `MAX_LOADED_MODELS=2`, `KEEP_ALIVE=30m`, `num_ctx=32768`, `NUM_PARALLEL=1` |
| **hungrig** | ein großes Modell **oder** ComfyUI (SDXL/Flux-schnell ca. 8–14 GB) | ≤ 40 GB | vorher `ollama stop <modell>`; ComfyUI `--lowvram` |

### 4.3 Hybrides Gateway- & Fallback-Modell

#### 4.3.1 Architektur-Diagramm

```mermaid
flowchart LR
    subgraph Clients["Clients (nur 127.0.0.1:4000/v1)"]
        OC["OpenCode / Hermes<br/>Key: sk-c0 / sk-c1"]
        N8N["n8n (Docker)<br/>Key: sk-c1"]
        PY["Python / Bash-Skripte<br/>Key: sk-c0"]
        CH["CINEHAUS KI-Modul<br/>Key: sk-c2 (nur lokal)"]
    end

    subgraph GW["LiteLLM Proxy :4000 (Docker)"]
        AUTH["Virtuelle Keys<br/>Modell-Whitelist je Datenklasse<br/>Budget / RPM je Key"]
        ROUTER["Router<br/>Aliase · Retries · Cooldown<br/>fallbacks · context_window_fallbacks"]
        CACHE[("Redis<br/>Response-Cache")]
        DB[("Postgres<br/>Keys · Spend-Logs")]
        AUTH --> ROUTER
        ROUTER <--> CACHE
        ROUTER --> DB
    end

    subgraph LOCAL["Lokal · Ryzen 7 7735U · Radeon 680M (Vulkan) · 64 GB UMA"]
        OLL["Ollama :11434<br/>qwen3:4b · qwen3-coder:30b<br/>gpt-oss:20b · nomic-embed-text"]
        LMS["LM Studio :1234<br/>(optional / Tests)"]
        COMFY["ComfyUI :8188<br/>(nicht via Gateway)"]
    end

    subgraph CLOUD["OpenRouter (US) · provider.zdr / data_collection=deny"]
        CHEAP["cloud-cheap<br/>DeepSeek V4.1 Flash · GLM-5.3 Flash"]
        MID["cloud-mid<br/>DeepSeek V4 Pro · Claude Haiku 5.5"]
        HEAVY["cloud-heavy<br/>Claude Sonnet 5.5 · GPT-6.2 Sol"]
        AUTO["exp-auto-code<br/>openrouter/auto-code"]
    end

    OC & N8N & PY & CH --> AUTH
    ROUTER -->|"C0/C1/C2"| OLL
    ROUTER -.->|optional| LMS
    ROUTER -->|"nur C0/C1"| CHEAP
    ROUTER -->|"nur C0/C1"| MID
    ROUTER -->|"nur C0/C1 · explizit"| HEAVY
    ROUTER -.->|"nur C0"| AUTO
    N8N -->|"HTTP · nach keep_alive=0"| COMFY

    OLL -. "Fehler / Kontext zu groß (C0/C1)" .-> CHEAP
    CHEAP -. "5xx / 429" .-> MID
    CHEAP -. "OpenRouter down / 402" .-> OLL
```

#### 4.3.2 Routing-Regeln (Entscheidungslogik)

```mermaid
flowchart TD
    A[Request] --> B{Datenklasse<br/>über Gateway-Key}
    B -->|C2 vertraulich| L[local-* only<br/>Fallback nur lokal]
    B -->|C0 / C1| C{Prompt > 24k Token<br/>oder Agent mit Repo-Kontext?}
    C -->|ja| D[cloud-cheap]
    C -->|nein| E{Aufgabe in Routing-Matrix<br/>als 'lokal' markiert?}
    E -->|ja| F[local-fast / local-coder]
    E -->|nein| D
    F -->|Fehler / Timeout / Kontext| D
    D -->|Qualität nicht ausreichend<br/>explizite Eskalation| G[cloud-mid]
    G -->|explizite Eskalation| H[cloud-heavy]
    D -->|5xx / 429| G2[cloud-cheap-alt → cloud-mid]
    D -->|402 Credits leer| F
```

**Grundsätze:**

1. **Fehler-Fallback ≠ Qualitäts-Eskalation.** Fallbacks bei Fehlern wechseln auf eine *gleichwertige* oder *günstigere* Stufe. Zu `cloud-heavy` geht es nur **explizit** per Alias, damit ein Ausfall nie zur Kostenfalle wird.
2. **Zwei Fallback-Ebenen ergänzen sich:** OpenRouter wechselt innerhalb eines Modells automatisch den Provider (`allow_fallbacks: true`, Standard). LiteLLM wechselt zwischen Modellen bzw. Aliasen und zwischen lokal und Cloud. Den OpenRouter-Parameter `models` (Modell-Fallback serverseitig) **nicht zusätzlich** setzen, sonst entstehen doppelte, schwer nachvollziehbare Ketten.
3. **Datenklasse vor Kosten:** Ein C2-Key kennt nur `local-*` (Whitelist). Fällt Ollama aus, bekommt der Client einen Fehler, aber **nie** eine Cloud-Antwort.

#### 4.3.3 Gateway-Konfiguration (Auszug `config/litellm-config.yaml`)

Die vollständige Datei liegt unter `01_Projekte/ki-hybrid-gateway/config/litellm-config.yaml`. Sie wurde mit PyYAML validiert: 12 Aliase, ZDR auf allen `cloud-*`, alle Fallback-Ziele existieren, kein automatischer Pfad nach `cloud-heavy`. Kernstellen:

```yaml
model_list:
  - model_name: local-coder
    litellm_params:
      model: ollama_chat/qwen3-coder:30b
      api_base: os.environ/OLLAMA_API_BASE
      num_ctx: 32768          # explizit! sonst stilles Abschneiden
      keep_alive: 30m
      timeout: 300            # lokaler Prefill großer Prompts dauert

  - model_name: cloud-cheap
    litellm_params:
      model: openrouter/deepseek/deepseek-v4.1-flash-1214
      api_key: os.environ/OPENROUTER_API_KEY
      extra_body: &or_private          # YAML-Anker -> alle cloud-* Aliase
        provider:
          zdr: true
          data_collection: deny
          allow_fallbacks: true        # OpenRouter-Provider-Fallback innerhalb des Modells
          require_parameters: true     # nur Provider, die tools/response_format können

router_settings:
  num_retries: 2
  allowed_fails: 3
  cooldown_time: 60
  fallbacks:                           # nie automatisch nach cloud-heavy
    - local-coder:  [cloud-cheap]
    - cloud-cheap:  [cloud-cheap-alt, local-coder]
    - cloud-mid:    [cloud-mid-alt, cloud-cheap]
    - cloud-heavy:  [cloud-heavy-alt, cloud-mid]
  context_window_fallbacks:
    - local-coder: [cloud-cheap]

litellm_settings:
  turn_off_message_logging: true       # DSGVO: keine Inhalte in Logs
  cache: true
  cache_params: { type: redis, host: os.environ/REDIS_HOST, port: 6379, ttl: 86400 }

general_settings:
  master_key: os.environ/LITELLM_MASTER_KEY
  database_url: os.environ/DATABASE_URL
  enforce_fallback_budget: true
```

**Äquivalenter Roh-Request an OpenRouter** (Debugging ohne Gateway):

```bash
curl -s https://openrouter.ai/api/v1/chat/completions \
  -H "Authorization: Bearer $OPENROUTER_API_KEY" -H "Content-Type: application/json" \
  -d '{
    "model": "deepseek/deepseek-v4.1-flash-1214",
    "messages": [{"role": "user", "content": "Erkläre set -euo pipefail in 3 Sätzen."}],
    "provider": { "zdr": true, "data_collection": "deny", "require_parameters": true,
                  "sort": "price", "max_price": { "prompt": 0.5, "completion": 2 } },
    "reasoning": { "effort": "low" },
    "max_tokens": 400
  }' | jq '{model, provider, usage}'
```

#### 4.3.4 Betrieb: Docker-Stack, Profile, Keys

```bash
cd /home/daniel/Schreibtisch/Dokumenet_Material/00Wichtig/01_Projekte/ki-hybrid-gateway
# 1) Ollama (Host, nativ) + Modelle
curl -fsSL https://ollama.com/install.sh | sh
sudo usermod -aG render,video "$USER"              # GPU-Zugriff, danach neu anmelden
./scripts/ollama_profile.sh ausgewogen             # systemd-Override aus config/ollama.env
ollama pull qwen3:4b && ollama pull qwen3-coder:30b && ollama pull gpt-oss:20b && ollama pull nomic-embed-text
journalctl -u ollama -b | grep -iE 'vulkan|gpu|offload'   # GPU wirklich aktiv?

# 2) Gateway
cd config && cp .env.example .env && chmod 600 .env && ${EDITOR:-nano} .env
docker compose up -d && docker compose ps
cd .. && ./scripts/create_keys.sh                  # Keys C0/C1/C2 -> KeePassXC

# 3) Smoke-Test
curl -s http://127.0.0.1:4000/v1/chat/completions -H "Authorization: Bearer $KEY_C1" \
  -H "Content-Type: application/json" \
  -d '{"model":"local-fast","messages":[{"role":"user","content":"ping"}]}' | jq .choices[0].message.content
```

Zum Netzwerk im Compose-File: LiteLLM läuft mit `network_mode: host` und `--host 127.0.0.1`. Ollama lauscht nur auf `127.0.0.1`; ein Bridge-Container würde es über `host.docker.internal` **nicht** erreichen. Die Alternative `OLLAMA_HOST=0.0.0.0` würde Ollama ohne Authentifizierung ins LAN öffnen. Postgres und Redis sind ebenfalls nur auf `127.0.0.1` veröffentlicht.

#### 4.3.5 Fallback-Test (Pflicht vor Produktivbetrieb)

```bash
sudo systemctl stop ollama
# C1-Key: local-coder muss auf cloud-cheap ausweichen (Header prüfen)
curl -si http://127.0.0.1:4000/v1/chat/completions -H "Authorization: Bearer $KEY_C1" \
  -H "Content-Type: application/json" -d '{"model":"local-coder","messages":[{"role":"user","content":"ping"}]}' \
  | grep -iE 'x-litellm-(model-group|attempted-fallbacks)|"model"'
# C2-Key: MUSS mit Fehler enden (kein Cloud-Fallback!)
curl -si http://127.0.0.1:4000/v1/chat/completions -H "Authorization: Bearer $KEY_C2" \
  -H "Content-Type: application/json" -d '{"model":"local-coder","messages":[{"role":"user","content":"ping"}]}' | head -1
sudo systemctl start ollama
```

> **Verifikationspflicht:** Wie streng LiteLLM die Modell-Whitelist eines Keys auch bei Fallbacks durchsetzt, hängt von der Version ab (Doku-Abschnitt „Enforce Key Model Access on Fallbacks“). Der C2-Test ist deshalb **Abnahmekriterium**. Schlägt er fehl, bekommt C2 eine **eigene LiteLLM-Instanz** (zweite Config ohne `cloud-*`, Port 4001). Das kostet etwa 5 Minuten und gibt eine harte Garantie.

### 4.4 Datenschutz-Durchsetzung im Detail (Defense in Depth)

| Ebene | Mechanismus | Schützt gegen |
| :--- | :--- | :--- |
| 1. Key → Datenklasse | Virtuelle Keys `c0/c1/c2` mit `models`-Whitelist (`scripts/create_keys.sh`) | Versehentliche Cloud-Nutzung für C2 |
| 2. Alias → Provider-Policy | `provider.zdr: true`, `data_collection: deny` fest pro `cloud-*` | Speichernde oder trainierende Provider |
| 3. Account | OpenRouter Privacy-Settings „ZDR only“, Training-Opt-out, Key-Limit mit Monats-Reset | Fehlkonfiguration im Gateway |
| 4. Inhaltsprüfung (Phase 2) | Pre-Call-Hook im Gateway: Regex auf `sk-or-v1-`, `-----BEGIN`, `password\s*=`, IBAN, E-Mail → blockieren | Secrets/PII in C1-Prompts |
| 5. Client | OpenCode-Ausschlüsse für `config.php`, `.env`, `logindaten.txt`, `*.sql`; `bash: ask` | Agent liest Secrets in den Kontext |

### 4.5 Modell-Katalog & Routing-Matrix

#### 4.5.1 Konkrete Alias-Belegung (Preise: Live-Katalog 2026-12-14, USD pro 1 M Token)

| Alias | Modell (Slug, gepinnt) | Input | Output | Kontext | Tools | ZDR-Endpunkte (Auszug) | Einsatz |
| :--- | :--- | ---: | ---: | ---: | :---: | :--- | :--- |
| `local-fast` | Ollama `qwen3:4b` | 0 | 0 | 8k (gesetzt) | ✅ | lokal | Klassifikation, Commit-Texte, Routing-Vorstufe |
| `local-coder` | Ollama `qwen3-coder:30b` (A3B) | 0 | 0 | 32k | ✅ | lokal | C2-Code, kurze Skripte, Diffs |
| `local-reason` | Ollama `gpt-oss:20b` | 0 | 0 | 32k | ✅ | lokal | C2-Planung, JSON/Tool-Calling |
| `cloud-cheap` | `deepseek/deepseek-v4.1-flash-1214` | 0,15¹ | 0,60¹ | 1 M | ✅ | Relace, Cloudflare, Inferact | **Standard** für Reviews, Agenten, Code |
| `cloud-cheap-alt` | `z-ai/glm-5.3-flash` | 0,074 | 0,24 | 1 M | ✅ | Fireworks, Together, Nebius … | Fallback / Massenjobs |
| `cloud-mid` | `deepseek/deepseek-v4-pro-0813` | 0,55 | 2,00 | 1 M | ✅ | DeepInfra, Parasail, Nebius … | Specs, modulübergreifende Pläne |
| `cloud-mid-alt` | `anthropic/claude-haiku-5.5` | 0,10 | 0,50 | 1 M | ✅ | Google Vertex, Bedrock | Strukturierte Änderungen, Tool-Loops |
| `cloud-heavy` | `anthropic/claude-sonnet-5.5` | 2,00 | 10,00 | 1 M | ✅ | Google Vertex, Bedrock | Tiefen-Audits, systemweite Refactorings |
| `cloud-heavy-alt` | `openai/gpt-6.2-sol` | 2,00 | 10,00 | 1,05 M | ✅ | OpenAI, Azure | Zweitmeinung bei Architekturentscheidungen |
| `exp-auto-code` | `openrouter/auto-code` | variabel | variabel | – | ✅ | respektiert ZDR | A/B-Vergleich gegen die Matrix (nur C0) |
| `exp-free` | `z-ai/glm-5.3:free` | 0 | 0 | 1 M | ✅ | ⚠️ Provider darf ggf. loggen | Nur C0-Experimente (50 bzw. 1000 Req/Tag) |

¹ DeepSeek-V4.1-Flash-1214 hat **tageszeitabhängige Preise**: werktags 01–04 und 06–10 UTC kostet es 0,30/1,20 $. Cache-Read 0,003 $/M.
**Bewusst nicht als Standard gewählt:** `claude-opus-5.5` (4/20 $) und `claude-fable-5.2` / `gpt-6.3-astra` (8/40 $). Sie sind gegenüber `cloud-heavy` doppelt bis vierfach so teuer und nur für Ausnahmefälle per Direkt-Slug gedacht. `~…-latest`-Aliase sind nicht reproduzierbar (Kap. 1.2 E6).

**Pflege:** einmal im Monat `scripts/bench_local.py --gateway …` gegen die Aliase laufen lassen und den Katalog prüfen:

```bash
curl -s https://openrouter.ai/api/v1/models | jq -r '.data[] | select(.id|test("deepseek-v4|glm-5.3-flash|claude-(haiku|sonnet)-5")) |
  "\(.id)\t\(.pricing.prompt|tonumber*1e6)\t\(.pricing.completion|tonumber*1e6)\t\(.context_length)"' | column -t
curl -s https://openrouter.ai/api/v1/endpoints/zdr | jq -r '.data[].model_id' | sort -u | grep -E 'deepseek-v4|glm-5.3|claude'
```

#### 4.5.2 Routing-Matrix: Aufgabenfelder 1–7 × Stufe (ersetzt Plan §2 operativ)

| Nr. | Aufgabe | Default-Alias | Eskalation (explizit) | Lokal-Pflicht bei C2 | `temperature` | Besonderheiten |
| :--- | :--- | :--- | :--- | :--- | :---: | :--- |
| 1 | Code-Review & Audit-Planung | `cloud-cheap` (Lint/Diff: `local-fast`) | `cloud-mid` → `cloud-heavy` (Security/Race-Conditions) | `local-coder` | 0,1 | Diff + betroffene Dateien in stabiler Reihenfolge (Cache) |
| 2 | Design-Review & Änderungsplanung | `cloud-cheap` | `cloud-mid` (modulübergreifend), `cloud-heavy` (Breaking Changes) | `local-reason` | 0,2 | Ausgabe als JSON-Impact-Liste (Schema) |
| 3 | Feature-Planung | `cloud-mid` | `cloud-heavy` (E2E-Architektur, Trade-off-Matrix) | `local-reason` | 0,4 | User Stories ggf. auf `local-fast` |
| 4 | Code nach Plan + Doku | `cloud-cheap` (Boilerplate/README: `local-coder`) | `cloud-mid` | `local-coder` | 0,2 | Tests mitgenerieren, Ausführung im Agent-Loop |
| 5 | Agenten (OpenCode/n8n) | `cloud-cheap` | `cloud-mid-alt` (Tool-Loop-Stabilität) | `local-coder` (kurze Kontexte) | 0,0–0,2 | `max_iterations ≤ 5`, `require_parameters: true` |
| 6 | Config/Skripte (Bash, PS, Python) | `local-coder` | `cloud-cheap` → `cloud-mid` (Security-Hardening) | `local-coder` | 0,1 | `shellcheck`/`ruff` als Erfolgsbedingung |
| 7 | Tool-Orchestrierung (Ollama/LM Studio/ComfyUI) | `local-reason` (Prompt-Planung) | `cloud-cheap` | `local-reason` | 0,3 | LLM entladen vor ComfyUI (4.7) |

### 4.6 Kostenmodell: Lokal vs. OpenRouter (Monatsrechnung)

Annahmen für einen aktiven Einzelentwickler: ca. 2.500 Requests/Monat, Preise siehe 4.5.1 (DeepSeek zum Standardpreis), 60 % Cache-Treffer auf Input bei Agenten und Reviews (stabiler Präfix). Berechnet mit einem reproduzierbaren Python-Skript, Ergebnisse gerundet.

| Aufgabe | Requests | Ø In / Out Token | Anteil lokal | Stufe | **Hybrid** | ohne Cache | alles `cloud-heavy` |
| :--- | ---: | :--- | ---: | :--- | ---: | ---: | ---: |
| Lint/Diff/Commit (1, 6 einfach) | 600 | 3k / 0,4k | 80 % | cheap | 0,08 $ | 0,08 $ | 6,00 $ |
| Code-Review/PR (1, 2) | 120 | 25k / 2k | 0 % | cheap | 0,33 $ | 0,59 $ | 8,40 $ |
| Feature-Plan/Spec (3) | 40 | 15k / 3k | 0 % | mid | 0,57 $ | 0,57 $ | 2,40 $ |
| Code + Doku (4) | 200 | 20k / 3k | 20 % | cheap | 0,77 $ | 0,77 $ | 14,00 $ |
| Agent-Schritte (5, 7) | 1.500 | 30k / 0,8k | 0 % | cheap | 3,50 $ | 7,47 $ | 102,00 $ |
| Tiefen-Audit (1, 3 teuer) | 8 | 60k / 6k | 0 % | heavy | 1,44 $ | 1,44 $ | 1,44 $ |
| **Summe** | **2.468** | | | | **6,69 $** (+5,5 % Gebühr = **7,06 $**) | 10,92 $ | **134,24 $** |

**Erkenntnisse:**

- **Agent-Schritte machen ca. 52 % der Kosten aus.** Prompt-Caching (stabiler System-Prompt plus Repo-Kontext vorn, variable Anteile hinten) halbiert diesen Posten. Das ist der größte einzelne Hebel nach der Tier-Wahl.
- **Lokal spart in Euro wenig** (ca. 0,30 $/Monat beim Lint-Anteil), weil `cloud-cheap` extrem günstig ist. **Lokal lohnt sich wegen Datenschutz (C2), Offline-Fähigkeit und Free-Tier-Unabhängigkeit, nicht wegen der Kosten.** Diese Erkenntnis korrigiert die implizite Annahme des Plans, lokal sei primär ein Sparwerkzeug.
- **Hardware-Upgrade vs. API:** Eine dedizierte GPU-Lösung (z. B. eGPU mit 24 GB oder ein Mini-PC mit großem UMA-Speicher) für ca. 1.000–2.000 € amortisiert sich bei ca. 7 $/Monat API-Kosten **nicht** (über 10 Jahre). Sie lohnt sich nur, wenn große Mengen C2-Daten verarbeitet werden müssen.
- **Budget-Empfehlung:** Gateway-Gesamtbudget 12 $/30 Tage (C1 8 $, C0 4 $), OpenRouter-Key-Limit 15 $/Monat als zweite Linie, Warnung bei 80 %.

### 4.7 Caching, Medien-Pipeline & Loop-Schutz

**Caching-Strategie (zwei Ebenen):**

| Ebene | Wo | Wann wirksam | Regel |
| :--- | :--- | :--- | :--- |
| Provider-Prompt-Cache | OpenRouter/Provider (automatisch bei DeepSeek/Gemini/OpenAI; Anthropic automatisch über OpenRouter) | Gleicher Präfix in kurzer Folge | Prompt-Aufbau: `[System-Prompt][Projektregeln][Repo-Kontext sortiert][Aufgabe]`, d. h. Variables ans Ende |
| Gateway-Response-Cache | LiteLLM + Redis (TTL 24 h) | Identische Anfrage (Lint, Klassifikation, Embeddings) | Nur bei `temperature: 0`; Agenten-Requests mit `cache: {"no-cache": true}` (Request-Parameter) ausnehmen |
| Ollama-Präfix-Cache | lokal (KV-Cache bleibt bei `keep_alive`) | Folge-Requests mit gleichem Präfix | `OLLAMA_NUM_PARALLEL=1`, damit der Cache nicht geteilt wird |

**ComfyUI-Pipeline mit UMA-Schutz (n8n- oder Bash-Logik):**

```bash
# 1) Prompt planen (lokal), 2) LLM sofort entladen, 3) rendern, 4) prüfen
PLAN=$(curl -s http://127.0.0.1:4000/v1/chat/completions -H "Authorization: Bearer $KEY_C1" -H 'Content-Type: application/json' \
  -d '{"model":"local-reason","temperature":0.3,"response_format":{"type":"json_object"},
       "messages":[{"role":"user","content":"Erzeuge JSON {positive, negative, steps<=25, width<=1024, height<=1024} für: Kinoplakat, Retro-Stil"}]}' \
  | jq -r .choices[0].message.content)
curl -s http://127.0.0.1:11434/api/generate -d '{"model":"gpt-oss:20b","keep_alive":0}' >/dev/null   # UMA freigeben
# ComfyUI: Workflow-JSON (API-Format) mit $PLAN befüllen und an /prompt senden
jq --argjson p "$PLAN" '.["6"].inputs.text=$p.positive | .["7"].inputs.text=$p.negative' workflow_api.json \
  | jq '{prompt: .}' | curl -s -X POST http://127.0.0.1:8188/prompt -H 'Content-Type: application/json' -d @-
```

**Loop-Schutz (verbindlich für Punkte 5 und 7):**

```yaml
# agent-policy.yaml – gilt für n8n-/Python-Agenten (OpenCode: entsprechende Settings)
max_iterations: 5            # Tool-Loop-Runden
max_wall_time_s: 600
max_tokens_per_run: 60000    # Summe In+Out über alle Schritte
on_schema_error: { retry: 1, then: abort }
success_when: ["tests_passed", "json_schema_valid"]
abort_when: ["same_tool_same_args_twice", "finish_reason in [error, content_filter]"]
escalate_to: cloud-mid       # nur nach Abbruch und mit menschlicher Bestätigung
```

### 4.8 Prompt-Management & Client-Anbindung

**Template-Struktur (in Git versioniert):**

```text
01_Projekte/ki-hybrid-gateway/prompts/
├── 01_code-review/v1.md
├── 02_aenderungsplan/v1.md
├── 03_feature-spec/v1.md
├── 04_code-doku/v1.md
├── 05_agent-system/v1.md
└── 06_skript/v1.md
```

```markdown
---
id: 01_code-review
version: 1
alias: cloud-cheap            # Default; Eskalation: cloud-mid -> cloud-heavy
datenklasse_min: C1           # C2-Inhalte -> alias local-coder
temperature: 0.1
max_tokens: 2500
response_schema: schemas/review.json
---
Du bist Senior-Reviewer. Prüfe den Diff auf: Logikfehler, Sicherheitslücken (OWASP),
fehlende Tests, Performance. Antworte als JSON nach Schema. Keine Prosa außerhalb des JSON.
## Projektregeln
{{projektregeln}}            # stabil -> Prompt-Cache
## Diff
{{diff}}                      # variabel -> ans Ende
```

**OpenCode an das Gateway anbinden** (ersetzt die direkte OpenRouter-Konfiguration aus dem Guide; Schema laut aktueller OpenCode-Doku `providers` + `package` + `settings.baseURL`. Feldnamen vor dem Einsatz mit `opencode --version` bzw. der Doku abgleichen, da sich das Schema zwischen V1 und V2 geändert hat):

```jsonc
// ~/.config/opencode/opencode.jsonc
{
  "$schema": "https://opencode.ai/config.json",
  "model": "gateway/cloud-cheap",
  "providers": {
    "gateway": {
      "name": "KI-Hybrid-Gateway",
      "env": ["KI_GATEWAY_KEY"],                     // C1-Key aus create_keys.sh
      "package": "@opencode/ai/providers/openai-compatible",
      "settings": { "baseURL": "http://127.0.0.1:4000/v1" },
      "models": {
        "local-coder": { "name": "Lokal · Qwen3-Coder 30B" },
        "cloud-cheap": { "name": "Cloud · DeepSeek V4.1 Flash" },
        "cloud-mid":   { "name": "Cloud · DeepSeek V4 Pro" },
        "cloud-heavy": { "name": "Cloud · Claude Sonnet 5.5 (teuer!)" }
      }
    }
  },
  "permission": { "bash": "ask", "edit": "ask" }   // statt "allow" (Kap. 3.4)
}
```

**n8n / Python / CINEHAUS:** OpenAI-Credential bzw. -Client mit `base_url=http://127.0.0.1:4000/v1` und dem passenden Key. Für CINEHAUS gilt: Embeddings über `local-embed` und den **C2-Key**. Das ist die einzige nötige Änderung in der Verwaltung → KI (`ki_embedding_modell = local-embed`, URL auf `:4000`).

```python
from openai import OpenAI
client = OpenAI(base_url="http://127.0.0.1:4000/v1", api_key=os.environ["KI_GATEWAY_KEY"])
r = client.chat.completions.create(
    model="cloud-cheap", temperature=0.1,
    messages=[{"role": "user", "content": "…"}],
    extra_body={"metadata": {"tags": ["aufgabe:01_code-review", "projekt:cinehaus"]}},  # -> Spend-Report
)
if r.choices[0].finish_reason in ("length", "error"):
    ...  # Fehlerklassen-Matrix Kap. 3.6
```

### 4.9 Observability & Kosten-Monitoring

| Signal | Quelle | Auswertung |
| :--- | :--- | :--- |
| Kosten je Alias/Tag/Key | LiteLLM Spend-Logs (Postgres) – UI unter `http://127.0.0.1:4000/ui` | Wöchentlich; Ziel: `cloud-heavy` < 25 % der Kosten |
| Fallback-Häufigkeit | Response-Header `x-litellm-attempted-fallbacks`, Spend-Logs | > 5 % → Primärmodell bzw. Provider prüfen |
| Latenz (TTFT, Gesamt) | LiteLLM-Metriken / Langfuse (Phase 3) | NFR-01 |
| Credit-Stand | `GET https://openrouter.ai/api/v1/key` (`limit_remaining`) | n8n-Cron täglich → Mail/Telegram bei < 20 % |
| Lokale Leistung | `scripts/bench_local.py` (CSV) | nach Ollama-/Treiber-Updates neu messen |
| Qualität | Eval-Set (20 Aufgaben je Feld), Erfolgsquote je Alias | monatlich; < 80 % → Default-Alias der Aufgabe anheben |

```bash
# Credit-Check (für n8n "Execute Command" oder Cron)
curl -s https://openrouter.ai/api/v1/key -H "Authorization: Bearer $OPENROUTER_API_KEY" \
  | jq '{label: .data.label, limit: .data.limit, rest: .data.limit_remaining, reset: .data.limit_reset}'
```

---
## 5. Konkreter Umsetzungs- & Roadmap-Plan

Die Roadmap fasst die fünf Plan-Phasen zu **drei priorisierten Phasen** zusammen (Ursprungsphasen jeweils in Klammern).

```mermaid
gantt
    title KI-Hybrid-Gateway – Roadmap (ab 2026-12-15)
    dateFormat  YYYY-MM-DD
    axisFormat  %d.%m.
    section Phase 1 · Fundament & Sicherheit
    Sofortmaßnahmen Sicherheit            :crit, p1a, 2026-12-15, 1d
    OpenRouter-Account härten             :p1b, after p1a, 1d
    Ollama + Vulkan + Benchmarks          :p1c, after p1a, 3d
    LiteLLM-Stack + Keys + Fallback-Test  :crit, p1d, after p1c, 3d
    section Phase 2 · Standardisierung
    Clients umstellen (OpenCode, CINEHAUS):p2a, after p1d, 3d
    Prompt-Templates 1-4, 6 + Schemas     :p2b, after p1d, 5d
    Secret-Guardrail + Eval-Set           :p2c, after p2b, 4d
    section Phase 3 · Agenten & Observability
    n8n-Agenten + Loop-Policy             :p3a, after p2c, 5d
    ComfyUI-Pipeline                      :p3b, after p3a, 3d
    Langfuse + Monats-Review              :p3c, after p3a, 4d
```

### Phase 1 – Fundament & Sicherheit (Woche 1) · **MUSS** · (Plan-Phasen 1 + 2)

| # | Aufgabe | Ergebnis / Abnahme | Aufwand |
| :--- | :--- | :--- | :--- |
| 1.1 | 🔴 Proxmox-Root-Passwort rotieren, in KeePassXC speichern; `shred -u 99_Archiv/_SENSIBEL/*` | Klartext-Datei weg, Login mit neuem Passwort ok | 15 min |
| 1.2 | OpenRouter-Key aus `~/.bashrc` entfernen und **rotieren**; neuen Key nur in `config/.env` | `grep -r sk-or-v1 ~` findet nur `config/.env` | 15 min |
| 1.3 | OpenRouter: Privacy „ZDR only“ + Training-Opt-out; Key-Limit 15 $/Monat; 20 $ Credits (≥ 10 $ → 1000 Free-Requests/Tag) | `GET /api/v1/key` zeigt Limit + Reset | 15 min |
| 1.4 | Ollama nativ, Gruppen `render`/`video`, `scripts/ollama_profile.sh ausgewogen`, Modelle pullen | `journalctl -u ollama` zeigt Vulkan-GPU; `ollama ps` zeigt einen hohen GPU-Anteil | 1–2 h |
| 1.5 | `scripts/bench_local.py --models qwen3:4b qwen3-coder:30b gpt-oss:20b` (8k und 32k) | CSV; NFR-02 (≥ 15 tok/s MoE) erfüllt, sonst Tabelle 4.2.2 korrigieren und Vulkan vs. ROCm vergleichen | 1 h |
| 1.6 | LiteLLM-Stack: `.env`, `docker compose up -d`, `scripts/create_keys.sh` | `/health/liveliness` ok, 3 Keys vorhanden | 1 h |
| 1.7 | **Fallback-Test** (4.3.5) | C1 fällt auf Cloud zurück, **C2 liefert einen Fehler** (Abnahmekriterium) | 30 min |

### Phase 2 – Standardisierung (Woche 2–3) · **SOLL** · (Plan-Phase 4, Teile von 3)

| # | Aufgabe | Ergebnis / Abnahme | Aufwand |
| :--- | :--- | :--- | :--- |
| 2.1 | OpenCode auf das Gateway umstellen (4.8), `permission: ask`, Secret-Dateien ausschließen | Session über `gateway/cloud-cheap`; Spend im LiteLLM-UI | 1 h |
| 2.2 | CINEHAUS-KI auf `local-embed` + C2-Key | Embedding-Neuaufbau ok; kein Cloud-Request im Spend-Log | 1 h |
| 2.3 | Prompt-Templates Felder 1, 2, 3, 4, 6 + JSON-Schemas | `prompts/*/v1.md` in Git | 1 Tag |
| 2.4 | Secret-/PII-Guardrail als Pre-Call-Hook (Regex aus 4.4) | Prompt mit `sk-or-v1-…` wird blockiert | 0,5 Tag |
| 2.5 | Eval-Set (10–20 echte Aufgaben je Feld) gegen `local-*`, `cloud-cheap`, `cloud-mid`, `exp-auto-code` | Erfolgsquote × Kosten × Latenz → Matrix 4.5.2 bestätigt bzw. angepasst | 1 Tag |
| 2.6 | Projektordner als Git-Repo, LiteLLM-Image-Tag pinnen | reproduzierbarer Start | 30 min |

### Phase 3 – Agenten, Medien & Observability (Woche 4–6) · **KANN** · (Plan-Phasen 3 + 5)

| # | Aufgabe | Ergebnis / Abnahme | Aufwand |
| :--- | :--- | :--- | :--- |
| 3.1 | n8n (Docker, `127.0.0.1:5678`), OpenAI-Credential → Gateway (C1); Agent-Policy (4.7) als Sub-Workflow | Beispiel-Agent stoppt nach ≤ 5 Iterationen | 1–2 Tage |
| 3.2 | ComfyUI (`--lowvram`) + Pipeline „planen → entladen → rendern → prüfen“ | SDXL 1024² ohne OOM; Zeiten dokumentiert | 1 Tag |
| 3.3 | Langfuse self-hosted + `callbacks: ["langfuse"]`, Retention 30 Tage | Traces mit Latenz/Kosten, ohne Inhalte | 0,5 Tag |
| 3.4 | n8n-Cron: Credit-Check täglich, Spend-Report wöchentlich | Benachrichtigung bei < 20 % Restbudget | 2 h |
| 3.5 | Monats-Review: Katalog-/ZDR-Check, Benchmarks, Eval, Pinning | Changelog-Eintrag im Projektordner | 1 h/Monat |

### Risiken & Gegenmaßnahmen

| Risiko | Wahrsch. | Auswirkung | Gegenmaßnahme |
| :--- | :---: | :---: | :--- |
| Vulkan/ROCm auf 680M instabil oder langsam | mittel | mittel | llama.cpp-Vulkan als Referenz; CPU-Fallback für MoE auf 8C/16T noch brauchbar; sonst mehr `cloud-cheap` |
| Fallback umgeht die Key-Whitelist | niedrig–mittel | **hoch** (C2-Leak) | Abnahmetest 1.7; notfalls separate C2-Instanz |
| Slug verschwindet / Preis ändert sich | hoch | niedrig | Alt-Alias je Stufe; Monats-Review |
| Provider verliert ZDR-Status | mittel | mittel | `zdr: true` filtert automatisch; Fehler → Fallback-Alias |
| Kostenexplosion durch Agent-Loop | mittel | mittel | `max_iterations`, Token-Budget pro Lauf, Key-Budget, OpenRouter-Key-Limit |
| Docker/Ollama im Flatpak-VS-Code nicht sichtbar | hoch | niedrig | Host-Terminal oder `flatpak-spawn --host` nutzen |

---
## Anhang A – Erzeugte & geänderte Dateien

| Pfad (relativ zu `00Wichtig/`) | Zweck | Prüfung |
| :--- | :--- | :--- |
| `00_Meta/reorganize_00wichtig.py` | Migrations-Skript (Dry-Run/Apply/Restore) | ✅ ausgeführt; in Kopie Apply + Restore + `diff -rq` |
| `00_Meta/migration/manifest_20261214-173602.csv` | Alt → Neu (43 Zeilen) | ✅ |
| `../00Wichtig_backup_20261214-173602.tar.gz` | Vollbackup vor der Migration | ✅ |
| `01_Projekte/ki-hybrid-gateway/2026-12-14_architektur_openrouter-lokale-ki-recherche-ergebnis.md` | dieses Dokument | ✅ |
| `01_Projekte/ki-hybrid-gateway/config/litellm-config.yaml` | Gateway (12 Aliase) | ✅ YAML + Konsistenzprüfung |
| `01_Projekte/ki-hybrid-gateway/config/docker-compose.yml` | LiteLLM + Postgres + Redis (nur 127.0.0.1) | ✅ YAML |
| `01_Projekte/ki-hybrid-gateway/config/.env.example`, `.gitignore` | Secrets-Vorlage, Git-Ausschluss | ✅ |
| `01_Projekte/ki-hybrid-gateway/config/ollama.env` | Ollama-Profile | ✅ Override-Erzeugung getestet |
| `01_Projekte/ki-hybrid-gateway/scripts/ollama_profile.sh` | Profilumschaltung | ✅ `bash -n` |
| `01_Projekte/ki-hybrid-gateway/scripts/create_keys.sh` | Virtuelle Keys C0/C1/C2 | ✅ `bash -n`, JSON-Bau getestet |
| `01_Projekte/ki-hybrid-gateway/scripts/bench_local.py` | Benchmark lokal/Gateway → CSV | ✅ `py_compile`, `--help` |

**Nicht live getestet** (in der VS-Code-Flatpak-Sandbox sind weder Ollama noch Docker verfügbar): Start des LiteLLM-Stacks, echte Benchmarks, der Fallback-Test und `create_keys.sh` gegen eine laufende Instanz. Diese Schritte sind in Roadmap Phase 1 (1.4–1.7) als Abnahmepunkte festgelegt.

## Anhang B – Quellen (abgerufen 2026-12-14)

- OpenRouter: Provider Routing – <https://openrouter.ai/docs/features/provider-routing>
- OpenRouter: Model Fallbacks – <https://openrouter.ai/docs/guides/routing/model-fallbacks>
- OpenRouter: Auto Router – <https://openrouter.ai/docs/features/model-routing>
- OpenRouter: Limits (402/403/429, `GET /api/v1/key`, Mid-Stream-Fehler) – <https://openrouter.ai/docs/api-reference/limits>
- OpenRouter: Zero Data Retention (Safety Retention, CSAM-Screening ab 27.10.2026) – <https://openrouter.ai/docs/guides/privacy/zdr>
- OpenRouter: Presets, Latest Model Resolution – <https://openrouter.ai/docs/guides/features/presets>, <https://openrouter.ai/docs/guides/features/latest-resolution>
- OpenRouter: FAQ (Gebühren 5,5 % / min. 0,80 $; Free-Limits 50 bzw. 1000 pro Tag) – <https://openrouter.ai/docs/faq>
- OpenRouter Live-API: `GET /api/v1/models` (469 Modelle), `GET /api/v1/endpoints/zdr` (1067 Endpunkte)
- LiteLLM: Fallbacks/Reliability – <https://docs.litellm.ai/docs/proxy/reliability>; Provider OpenRouter/Ollama – <https://docs.litellm.ai/docs/providers/openrouter>, <https://docs.litellm.ai/docs/providers/ollama>
- OpenCode: Providers – <https://opencode.ai/docs/providers/>
- Lokales System-Audit: `lspci` (Rembrandt Radeon 660M/680M), `free -h` (61 GiB), `/dev/kfd` + `/dev/dri/renderD128` vorhanden
