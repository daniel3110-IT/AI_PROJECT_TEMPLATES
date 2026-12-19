---
name: workflow-json-handling
description: Inspect and patch machine-generated n8n and ComfyUI workflow JSON programmatically. Use when a workflow export must be edited, diffed, sanitised, or split into UI vs API variants; carries the controlled exemption from the manual 350-line edit cap for generated workflow graphs only.
---

<!-- tier: opt,T2,T3,T4 | trigger: n8n / ComfyUI workflow JSON edit, export, import, audit | outputs: patched + sanitised workflow JSON | acceptance: key-level diff inspected; no credential in the file; UI and API variants separated -->

# SKILL — Workflow JSON Handling

Edit machine-generated node graphs with tooling, never by hand.

## Controlled exemption (`AGENTS.md` §2d)
A generated n8n or ComfyUI workflow routinely exceeds 350 lines and is **not**
hand-authored code. The 350-line manual-edit cap therefore does not block reading or
writing these files **while every change follows the procedure below**:

- The file is **inspected and patched programmatically** (`python3` stdlib `json`, or `jq`) —
  never a manual line-by-line LLM rewrite of the graph.
- The change is a **key-level patch**, verified against a normalised JSON diff.
- The exemption covers `workflows_external/**/*.json` only — never a hand-written script,
  never a source module.
- **Cross-platform:** the Python stdlib path works identically on Linux, macOS and Windows;
  `jq` is optional, and GNU-only `sed -i` is never used (macOS ships BSD `sed`).

## When
Exporting or importing an n8n workflow · patching a ComfyUI graph · splitting a ComfyUI UI
JSON from its API JSON · auditing an exported workflow for credentials.

## Inputs
The workflow JSON, its contract note, and `PROJECT_PROFILE.yaml`
(`capabilities.automation`, `constraints.sanitize_exported_workflows`,
`constraints.require_error_trigger`).

## Steps
1. **Never open-and-edit by hand** — and never paste the graph back through the model.
   Parse it first: `python3 -m json.tool <file>` · `jq . <file> | head -80`.
2. **Identify the variant.** ComfyUI **UI** JSON (`nodes`, `links`, `extra`) is not the
   **API** JSON (`<node-id>` → `class_type` + `inputs`); store and patch them separately.
3. **Patch one key path** with `python3` or `jq`, then re-normalise and diff:
   `jq -S . before.json > a.json && jq -S . after.json > b.json && diff -u a.json b.json`.
4. **Strip credentials before the file reaches git** — API keys, webhook secrets, instance
   IDs and personal URLs become `${ENV_VAR}` placeholders; then run
   `python3 scripts/audit/secret_scanner.py`.
5. **Validate the result** — JSON parses, node ids are unique, every node `type` exists in the
   installed node pack, the `connections` / `links` table still resolves.
6. **Confirm the guardrails** — Error Trigger present
   (`constraints.require_error_trigger`), retry ceiling set, no unbounded loop.
7. **Record the import steps** — node-pack versions, credentials to re-attach by hand,
   workflow version and the executed variant.

## Patch pattern (stdlib only)

```python
import json, pathlib
p = pathlib.Path("workflows_external/n8n/example.workflow.json")
doc = json.loads(p.read_text(encoding="utf-8"))
doc.setdefault("settings", {})["executionOrder"] = "v1"
p.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
```

```bash
jq '(.nodes[] | select(.name == "Webhook") | .parameters.responseMode) = "responseNode"' \
  workflows_external/n8n/example.workflow.json > /tmp/patched.json
jq -S . /tmp/patched.json > /tmp/a.json && diff -u /tmp/normalised_before.json /tmp/a.json
```

## Acceptance
- [ ] Change applied programmatically; the normalised `diff -u` shows only the intended key.
- [ ] JSON parses; node ids and links resolve; node types exist in the installed pack.
- [ ] No credential, token, instance ID or personal URL left in the file.
- [ ] ComfyUI UI JSON and API JSON stored separately and labelled.
- [ ] Error Trigger present; retry ceiling and backoff set.
- [ ] Import steps, node-pack versions and executed variant documented.
- [ ] The exemption was used for `workflows_external/**/*.json` only.

## Anti-patterns
Hand-editing a 2 000-line JSON · asking an LLM to rewrite the graph from scratch · committing a
raw export with a live webhook URL or bearer token · running a UI JSON as if it were an API
JSON · storing credentials inside the graph · `sed -i` on macOS · "the diff is too big, I
rewrote the whole file" · treating the exemption as licence to hand-edit code.
