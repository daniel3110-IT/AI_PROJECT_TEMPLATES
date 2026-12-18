# OpenRouter API & Lokale KI-Workflows – Analyse- und Anforderungsplan

## 1. Kostenmodell & Preisstufen bei OpenRouter
Die **OpenRouter API** dient als zentrales Gateway zu zahlreichen LLM-Providern über eine einzige, OpenAI-kompatible Schnittstelle. Die Abrechnung erfolgt über Prepaid-Credits zum jeweiligen Anbieterpreis (zuzüglich einer Aufschlagsgebühr beim Credit-Kauf) oder per Bring-Your-Own-Key (BYOK). Zudem stehen Routing-Varianten wie `:floor` (günstigster Preis), `:nitro` (hoher Durchsatz), `:exacto` (zuverlässiges Tool-Calling) sowie Auto-Routing zur Verfügung.

* **Abrechnung nach Tokens:** Bezahlt wird pro Million Input- und Output-Tokens (sowie ggf. Cache-Reads/-Writes, Bild-, Audio- oder Video-Einheiten). Output- und Reasoning-Tokens sind in der Regel teurer als Input-Tokens.
* **Günstige Modelle (Low-Cost / Flash / Small / MoE):** Ideal für hohe Stückzahlen, schnelle Skripte, Routing, Klassifikation und Vorfilterung.
* **Mittlere Modelle (Mid-Tier / Balanced):** Ausgewogenes Verhältnis aus Code-Qualität, Tool-Calling, Kontextverständnis und Kosten für reguläre Feature-Arbeit, Refactorings und Agenten-Schritte.
* **Teure Modelle (Frontier / Heavy Reasoning):** Geeignet für tiefe Architektur-Audits, komplexe Sicherheits- und Fehleranalysen sowie schwierige Design-Entscheidungen.
* **Spezielle Medien-/Speech-Anbieter:** Anbieter wie ElevenLabs, Speechify, Runway, Krea oder Black Forest Labs werden je nach Anbindung über spezialisierte Medien-Endpoints oder eigene Plattformen genutzt und nach Bild-, Sekunden- oder Zeichen-Einheiten statt reiner Text-Tokens abgerechnet.

---

## 2. Themen- & Aufgabenanalyse (Punkte 1–7)

| Nr. | Thema / Tätigkeit | Günstig (Low-Cost) | Mittel (Mid-Tier) | Teuer (Frontier / Reasoning) |
| :--- | :--- | :--- | :--- | :--- |
| **1** | **Code-Review & Audit-Planung** | Syntax-, Stil-, Lint-Checks, einfache Diff-Zusammenfassungen | Logik-Review, PR-Checks, Testlücken, Priorisierung von Audit-Punkten | Tiefe Sicherheits-/Race-Condition-Audits, Architektur-Risiken, komplexe Abhängigkeiten |
| **2** | **Design-, Code-Review & Änderungsplanung** | Kleine UI-/Text-/Config-Anpassungen, Impact-Liste für Einzeldateien | Modulübergreifende Änderungspläne, Schnittstellen-Abgleich, Migrationsschritte | Systemweite Refactorings, Breaking Changes, komplexe Zustandsmaschinen |
| **3** | **Feature-Planung** | User Stories, Akzeptanzkriterien, grobe Aufgabenliste | Technische Spezifikation, Datenmodell-Entwurf, Edge-Cases & Testplan | End-to-End-Architektur, Skalierungs-/Sicherheitskonzepte, Trade-off-Matrix |
| **4** | **Code nach Plan generieren & Doku anpassen** | Boilerplate, einfache Funktionen, README-/Docstring-/Changelog-Entwürfe | Saubere Feature-Implementierung, Unit-Tests, API-/Architektur-Doku | Komplexe Algorithmen, hochgradig vernetzte Module, präzise Spec-Umsetzung |
| **5** | **Agenten (OpenCode / Terminal / n8n etc.)** | Routine-Schritte, Dateisuche, Log-Auswertung, einfache Webhook-Flows | Multi-Step-Agenten mit Tool-Calls, n8n-Automationen, Test-Schleifen | Langläufige autonome Agenten mit schwierigem Debugging & vielen Tool-Loops |
| **6** | **Config- & Skript-Generierung (Bash, PowerShell, Python)** | Standard-Skripte, Cron/Task-Vorlagen, JSON/YAML/TOML-Snippets | Robuste Skripte mit Error-Handling, Logging, CLI-Flags, Python-Tools | Komplexe System-/Deployment-Automationen, Security-Hardening, knifflige Parser |
| **7** | **Tool-Verbindung & Orchestrierung (Ollama, LM Studio, ComfyUI)** | Einfache API-Aufrufe, Health-Checks, Routing-Regeln | Bidirektionale Pipelines (z. B. LLM plant Prompt/Workflow -> ComfyUI rendert -> LLM prüft) | Fehlerrobuste Multi-Tool-Chains mit Retry-, Fallback- und State-Management |

---

## 3. Provider- & Modell-Einordnung (Beispiele & Einsatz)

* **DeepSeek:** Starkes Preis-Leistungs-Verhältnis für Code, Reasoning und schnelle Flash-/MoE-Varianten (günstig bis mittel).
* **Anthropic (Claude):** Sehr stark bei Code, strukturierten Änderungen und agentischen Workflows über längere Strecken (mittel bis teuer).
* **Google (Gemini):** Stark bei großem Kontextfenster und schnellen Flash-Modellen (günstig bis mittel/hoch je nach Flash- oder Pro-Variante).
* **Mistral:** Schlanke, schnelle Modelle und kompakte Varianten (z. B. Ministral-/Mistral-Linie) für günstige bis mittlere Aufgaben.
* **Groq:** Fokus auf extrem hohe Inferenz-Geschwindigkeit (Tokens/Sek.) – ideal für interaktive Loops, schnelle Agenten-Antworten und Echtzeit-Schritte.
* **MiniMax / Z.ai / Seed:** Je nach Modellreihe für Chat, Coding, Reasoning oder multimodale Aufgaben einsetzbar; vor dem Produktiveinsatz immer direkt im OpenRouter-Katalog auf Preis, Kontextfenster und Tool-Calling-Support prüfen.
* **Black Forest Labs / Krea (Bild), Runway (Video), ElevenLabs / Speechify (Audio/TTS):** Spezialanbieter für visuelle bzw. Sprach-/Audio-Generierung – nicht für Code-Reviews einsetzen, sondern gezielt als Medien-Nodes in Workflows einbinden.

---

## 4. Punkt 8: Lokale Workflows auf deiner Hardware

### Hardware-Einordnung
* **System:** AMD Ryzen 7 7735U mit integrierter Radeon 680M Grafik und 64 GB RAM.
* **Bewertung:** 64 GB System-RAM erlauben größere Modelle und Kontexte als klassische 16-GB-Systeme. Durch die integrierte GPU (Shared Memory) und die Speicherbandbreite sind jedoch Ausgabegeschwindigkeit und VRAM-Budget begrenzt. Hohe Token/s-Raten erreichst du vor allem mit kompakten bis mittelgroßen Modellen (ca. 3B–14B, teils kleine MoEs) und passender Quantisierung (z. B. Q4).

### Lokale Modell-Auswahl (Ollama & LM Studio)
* **Schnell & ressourcenschonend (ca. 3B–8B, Q4/Q5):** Für Bash-/PowerShell-/Python-Snippets, Commit-/Diff-Kurzfassungen, Klassifikation und schnelle Agenten-Schritte.
* **Ausgewogen (ca. 9B–14B, Q4 oder kleine MoE):** Für Code-Review-Entwürfe, Feature-/Änderungspläne, Doku-Anpassungen und Tool-Calling mit sauberem JSON.
* **Ressourcenhungrig (ca. 20B–32B+ oder großer Kontext):** Nur gezielt für anspruchsvolle Einzelanalysen starten – auf einer iGPU sinkt die Ausgabegeschwindigkeit deutlich und Speicher- sowie Wärmelast steigen.

### ComfyUI auf Radeon 680M & 64 GB RAM
* ComfyUI läuft auf Radeon-680M-Systemen (je nach Betriebssystem über ROCm, ZLUDA, DirectML oder CPU-Fallback), ist aber bei hohen Auflösungen und schweren Checkpoints spürbar langsamer als dedizierte GPUs.
* **Empfehlung:** Schlanke Checkpoints/Diffusion-Modelle, moderate Auflösungen sowie `--lowvram` bzw. angepasste Offload-Einstellungen verwenden. Bei schweren Video- oder Batch-Workflows bei Bedarf auf Cloud-APIs ausweichen.

### Ressourcen-Profile & Tool-Verbund (Ollama, LM Studio, ComfyUI, Loops)
1. **Profil „Ressourcenschonend“ (Alltag / Hintergrund / Loops):**
   * Nur **ein** kleines Textmodell (ca. 4B–8B) geladen halten, Kontextfenster begrenzen (z. B. 4k–8k) und `keep_alive` kurz halten, damit RAM/VRAM schnell wieder freigegeben wird.
2. **Profil „Ausgewogen“ (Aktives Coden / Agenten / n8n):**
   * Ein 7B–14B-Modell für Planung, Code und Tool-Calls nutzen; externe Tools über lokale APIs/Webhooks anbinden statt mehrere schwere Modelle gleichzeitig im Speicher zu halten.
3. **Profil „Ressourcenhungrig“ (Einzel-Audit oder Bild-Batch):**
   * Andere KI-Prozesse und speicherintensive Anwendungen schließen; bei ComfyUI erst den Text-/Planungsschritt abschließen und danach den Bild-Workflow starten.
4. **Tool-Verbund & Looping absichern:**
   * **Ollama** und **LM Studio** stellen lokale, OpenAI-kompatible HTTP-APIs bereit, die direkt aus Python, Bash, PowerShell, OpenCode oder **n8n** angesprochen werden können.
   * **Loop-Schutz:** Immer **Max-Iterations** (z. B. max. 3–5 Schleifen), **Abbruch-/Erfolgsbedingungen** (z. B. Tests bestanden oder JSON-Schema validiert) sowie **Timeouts und Logging** definieren.

---

## 5. Anforderungs- und Umsetzungsplan

1. **Phase 1 – Basis & Kostenleitplanken setzen:**
   * OpenRouter-Account einrichten, Spend-Limits und Key-Limits festlegen sowie feste Modell-Aliases für *Günstig*, *Mittel* und *Teuer* definieren.
2. **Phase 2 – Lokale Basis (Ollama & LM Studio) kalibrieren:**
   * Je ein schnelles (3B–8B) und ein mittleres Modell (9B–14B) lokal testen; Tokens/Sek., RAM-Verbrauch und Tool-Calling-Zuverlässigkeit messen.
3. **Phase 3 – ComfyUI & Medien-Workflows abstimmen:**
   * Einen schlanken Bild-Workflow mit moderater Auflösung testen und Lade- sowie Generierungszeiten auf der Radeon 680M dokumentieren.
4. **Phase 4 – Standard-Aufgaben (Punkte 1–4 & 6) standardisieren:**
   * Wiederverwendbare Prompt-Templates für Code-Review, Änderungs-/Feature-Planung, Code/Doku und Bash-/PowerShell-/Python-Skripte erstellen; standardmäßig günstig/lokal starten und bei komplexen Fällen auf *Mittel* oder *Teuer* eskalieren.
5. **Phase 5 – Agenten & Tool-Verbund (Punkte 5 & 7) aufbauen:**
   * n8n-/CLI-Agenten mit klaren Tool-Schemas, Retry-Limits und Logging verbinden; lokal oder hybrid testen und anhand von Kosten, Latenz und Ergebnisqualität nachjustieren.
