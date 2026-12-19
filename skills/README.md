# skills/ — Reusable Operator Skills

Self-contained, executable procedures an agent can run for a class of task. Each skill
lives in its own folder as `SKILL.md` with a metadata header (`tier`, `trigger`,
`inputs`, `outputs`, `acceptance`).

## Catalog

| Skill | Trigger | Output |
|---|---|---|
| `spec-writing/` | vague idea / new feature | an unambiguous spec with acceptance criteria |
| `report-audit/` | audit / pre-release review | a findings register (ID, severity, evidence, owner) |
| `refactor/` | code smell / structural change | a scoped, behaviour-preserving refactor + tests |
| `testing/` | need tests for a change | unit/contract/integration tests + green result |
| `debugging/` | something broke | root cause + regression test + (post-mortem) |
| `finops/` | cost concern / new AI feature | routing + budget + ledger entries |
| `localization-i18n/` | multi-language UI / locale formatting — **Design/Media + frontend only** | localized UI strings + locale/text-expansion checks |
| `local-inference-routing/` | local text inference / endpoint health / `security_mode` check | normalised OpenAI-compatible request + measured latency |
| `workflow-json-handling/` | n8n / ComfyUI workflow JSON edit, export, import, audit | patched + sanitised workflow JSON (UI vs API variants separated) |
| `cross-platform-scripting/` | new or changed PowerShell / Bash / Python script | deterministic script + dry-run evidence |
| `desktop-ipc-security/` | desktop client IPC change / renderer OS access | hardened main-process config + whitelisted API |
| `universal-tool-onboarding/` | a new tool, runtime or setup script joins the project | `custom_tools` entry + adapter + availability check |

`localization-i18n/` is a **conditional skill** — never a persona, and never activated for
pure infrastructure projects (`examples/03_infrastructure_and_sysadmin/` stays English-only).

## How a skill is used
1. Confirm the trigger matches.
2. Load **only** that `SKILL.md`.
3. Follow the steps; produce the declared output.
4. Run the acceptance check; if red, fix within the skill (no scope creep).

## Adding a skill
- Create `skills/<name>/SKILL.md` with the metadata header + steps + acceptance.
- Register it in `_manifest.md` and the catalog above.
- Keep it single-purpose; if it needs another skill, link it rather than inline it.
