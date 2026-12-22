# docs/guidelines/ — Project Engineering Guidelines

> Binding conventions for every AI agent and human contributor. **Load only the
> guideline relevant to your current task** — never the entire directory at once
> (`AGENTS.md` §3 context hygiene · `TEMPLATE_INDEX.md` §2 budgets).
> **Language: English only. ≤350 lines per file** (`AGENTS.md` §2d).

## 1. How to use

| When you are working on … | Load this file |
|---|---|
| Application code (any language) | `coding-guidelines.md` |
| Architecture, structure, state, tests, git workflow | `engineering-guidelines.md` |
| Security posture, auth, secrets, headers, audit | `security-guidelines.md` |
| Operational scripts, CI/CD, containers, ops tooling | `operational-guidelines.md` |
| UI components, design tokens, accessibility | `ui-ux-guidelines.md` |
| Rename identifiers / record deferred legacy names | `language-identity-map.md` |

**Agent loading rule (binding):**

1. Identify the task category (code · architecture · security · ops · ui).
2. Load **exactly one** guideline file from `docs/guidelines/` that matches.
3. Cross-reference the `TEMPLATE_INDEX.md` row for additional blueprints.
4. Do NOT load the other guideline files unless the task explicitly touches them.

## 2. Index

| File | Covers |
|---|---|
| `coding-guidelines.md` | Naming, style, modularity, error handling, per-language rules, anti-over-engineering |
| `engineering-guidelines.md` | Architecture patterns, state management, external service contracts, test strategy, git workflow |
| `security-guidelines.md` | Input validation, output encoding, session hardening, secrets, CSRF, audit trails |
| `operational-guidelines.md` | Scripting standards, CI/CD gates, container hygiene, log rotation, dry-run contracts |
| `ui-ux-guidelines.md` | Design tokens, component discipline, accessibility, no-inline-styles, responsive rules |
| `language-identity-map.md` | Rename-wave recording, deferred legacy names, identifier-namespace language rules |

## 3. Relationship to other template files

- **`AGENTS.md`** — the universal behaviour contract; guidelines must never contradict it.
- **`blueprints/`** — implementation blueprints; guidelines define *how*, blueprints define *which pattern to apply*.
- **`docs/anti-over-engineering-rules.md`** — scope guardrails; complementary to the coding guidelines.
- **`docs/lessons-learned-and-pitfalls.md`** — historical failure patterns; guidelines encode the prevention rules.

## 4. Maintenance

- When a guideline is added or split, update this index and register the file in
  `TEMPLATE_INDEX.md`.
- Any guideline file exceeding ~350 lines **must** be split by topic before merge.
