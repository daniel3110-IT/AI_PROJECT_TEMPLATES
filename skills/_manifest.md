# skills/_manifest.md — Machine-readable skill index

> Format: `path | tier | trigger | outputs | acceptance`. Keep in sync with `README.md`.

```
spec-writing/SKILL.md  | all        | new feature / vague idea        | spec with ACs                  | every AC verifiable; sign-off recorded
report-audit/SKILL.md  | opt,T2,T3,T4 | audit / pre-release review    | findings register              | every finding has evidence+owner+severity
refactor/SKILL.md      | opt,T2,T3,T4 | code smell / structure change | behaviour-preserving diff+tests | full suite zero new failures; behaviour identical
testing/SKILL.md       | opt,T2,T3,T4 | need tests for a change       | unit/contract/integration tests | full suite green; new logic covered
debugging/SKILL.md     | all        | something broke                 | root cause + regression test   | regression test fails-before/passes-after; no side effects
finops/SKILL.md        | opt,T2,T3,T4 | cost concern / new AI feature | routing + budget + ledger      | ceiling set; ledger updated; routing documented
localization-i18n/SKILL.md | opt,T2,T3,T4 | multi-language UI / locale formatting (design-media + frontend only) | localized UI + text-expansion checks | all keys translated; longest locale fits; no missing keys; never infra
local-inference-routing/SKILL.md | opt,T2,T3,T4 | local text inference / endpoint health / security_mode check | normalised OpenAI-compatible request + latency | 2s health check passed; endpoint from PROJECT_PROFILE.yaml; num_ctx + max_tokens explicit; no cloud call in local-only
workflow-json-handling/SKILL.md  | opt,T2,T3,T4 | n8n / ComfyUI workflow JSON edit, export, import, audit | patched + sanitised workflow JSON | key-level diff inspected; no credential in the file; UI and API variants separated
cross-platform-scripting/SKILL.md | all       | new or changed PowerShell / Bash / Python script | deterministic script + dry-run evidence | fail-fast header; --dry-run / -WhatIf honoured; exit codes 0/1/2; idempotent re-run
desktop-ipc-security/SKILL.md  | opt,T2,T3,T4 | desktop client IPC change / renderer OS access | hardened main-process config + whitelisted API | contextIsolation on; nodeIntegration off; sandbox on; payload validated; children cleaned up
universal-tool-onboarding/SKILL.md | all    | new tool / runtime / setup script joins the project | custom_tools entry + adapter + availability check | declared in PROJECT_PROFILE.yaml; probe green; adapter isolated; idempotent dry-run; Dev/Test only
```

## Validate coverage (bash)

```bash
S="_ai_project_templates/skills"
while IFS='|' read -r path tier trigger outputs accept; do
  case "$path" in \#*|"") continue;; esac
  p="$S/$(echo "$path" | xargs)"
  [ -f "$p" ] || echo "MISSING: $p"
done < <(grep '^[a-z]' "$S/_manifest.md")
echo "skills manifest check done"
```

Expected: `skills manifest check done` with no `MISSING:` lines.

## OpenSkills interoperability

- `skills/` is the single source of truth: external agents and OpenSkills CLIs reference or symlink this directory directly — never copy or duplicate `SKILL.md` files into another repository.
- Every `skills/<name>/SKILL.md` carries YAML frontmatter with `name` (matching the directory) and `description`, plus the invariant body sections — the open SKILL.md layout.
- A consumer needs only the directory path, e.g. a symlink `skills` -> this repository's `skills/`; one edit here reaches every consumer.
- Activation rules travel with the skill: conditional skills (`localization-i18n`) keep their guardrails and `03_infrastructure_and_sysadmin` stays English-only.

