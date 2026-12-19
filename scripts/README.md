# Scripts

Deterministic, dependency-free helpers for the template system.

## `asset_generator/` — Tier-1 deterministic asset generators (stdlib-only)

Zero third-party packages; optional accelerators (Pillow/numpy) used only when
importable. No external APIs.

| Script | Output | Example |
|---|---|---|
| `generate_icon.py` | SVG placeholders + PNG placeholders | `python3 generate_icon.py --out icon.svg --label KU` |
| `generate_audio.py` | WAV cues (tone/sweep/noise/chime/click/pad) | `python3 generate_audio.py --out cue.wav --type sweep --dur 1.5` |
| `generate_diagram.py` | SVG block/flow diagram from JSON | `python3 generate_diagram.py --out d.svg --demo` |
| `generate_3d_placeholder.py` | Wavefront `.obj` mesh | `python3 generate_3d_placeholder.py --out box.obj --shape cube` |

Run all four in one shot:

```bash
cd scripts/asset_generator
python3 generate_icon.py --out /tmp/icon.svg --label KU
python3 generate_icon.py --out /tmp/icon.png --size 256 --label KU
python3 generate_audio.py --out /tmp/cue.wav --type chime --dur 1.0
python3 generate_diagram.py --out /tmp/diagram.svg --demo
python3 generate_3d_placeholder.py --out /tmp/box.obj --shape cube
```

## `project_init/init_project.py` — bootstrap a new project

```bash
python3 scripts/project_init/init_project.py \
  --name MY_PROJECT --domain software|media|infra --target /path/to/new/project
```

Copies the domain example, substitutes `{{PROJECT_NAME}}`, and symlinks
`SYSTEM_INVENTORY.md` into `<target>/docs/`.

## `audit/` — dual-mode audit & decision suite (stdlib only)

Every script runs non-interactively for CI/agents (exit codes `0`/`1`) and offers an
`--interactive` human mode that falls back safely when stdin is not a TTY.

| Script | Purpose | Example |
|---|---|---|
| `verify_repo_integrity.py` | broken relative links, role-count consistency, English-only heuristic, TEMPLATE_INDEX coverage | `python3 scripts/audit/verify_repo_integrity.py --strict` |
| `secret_scanner.py` | leaked API keys, PEM keys, hardcoded secrets; honours `# secret-scan: ignore` | `python3 scripts/audit/secret_scanner.py --staged` |
| `token_budget_estimator.py` | chars/words/tokens + USD cost across cheap/medium/frontier vs budgets | `python3 scripts/audit/token_budget_estimator.py README.md --tier 2 --cost` |
| `decision_advisor.py` | Human-in-the-Loop Decision Gate menus (`AGENTS.md` §2c) → constraint snippet | `python3 scripts/audit/decision_advisor.py --category ai --json` |

```bash
python3 scripts/audit/verify_repo_integrity.py --interactive   # [y/N] role-count auto-sync
python3 scripts/audit/secret_scanner.py --interactive          # [1] ignore · [2] append ignore comment · [3] abort
python3 scripts/audit/token_budget_estimator.py --interactive  # numbered bundle menu + cost table
python3 scripts/audit/decision_advisor.py --interactive        # ai / infra / tier decision menu
```
