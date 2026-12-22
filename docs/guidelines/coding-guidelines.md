# Coding Guidelines — Hard Rules for AI-Written Code

> Generalised engineering rules for every code change. Binding alongside `AGENTS.md`
> (behaviour contract) and `docs/anti-over-engineering-rules.md` (scope guardrails).

## 1. Universal rules

| Rule | Value |
|---|---|
| Indentation / width | 4 spaces, no tabs · ≤ 120 columns |
| Encoding | UTF-8, LF, final newline, no trailing whitespace |
| Strict typing | language-appropriate strict mode from the first line (e.g. `declare(strict_types=1);` in PHP) |
| Language | code, comments, commits, docs = **English** |
| Secrets | env / secret store only — never in code, SQL, fixtures, docs or tests |
| Dependencies | standard library / extensions first; no CDN, no bundler without an ADR |
| Dead code | delete it — no commented-out blocks, no "reserved for later" |
| Copy-paste | a second usage → extract a shared helper (once), not a third copy |

## 2. Per-language quick rules

| Language | Do | Never |
|---|---|---|
| PHP | prepared statements with `?` placeholders · `e($v)` on every output · CSRF token + verify on POST · role/permission guard before output · `audit()` on writes | raw `echo $_GET[…]`, `die('detail')`, `error_reporting` fiddling, string-concatenated SQL |
| Python | type hints on public functions · `from __future__ import annotations` · pure logic in testable modules | `shell=True`, direct container-socket access, blocking calls on a GUI thread |
| Shell | `#!/usr/bin/env bash` + `set -euo pipefail` · quote every variable · tool flags **before** the subcommand | global `export`, `cd` without an explicit exit guard, unquoted globs |
| SQL | `CREATE TABLE IF NOT EXISTS` · guarded `ALTER` via `information_schema` · `INSERT IGNORE` with fixed ID bands | DDL from application code, unknown ID ranges, interpolated values |
| YAML / Compose | 2-space indent · anchors for repeated blocks · pinned image tags · published ports on `127.0.0.1` | `:latest`, `privileged:`, tabs |
| JS / CSS | vanilla ES modules · design-system classes · tokens from the token stylesheet | frameworks or bundlers without an ADR · inline style stacks |

## 3. Where new code goes

| Intent | Target |
|---|---|
| New page / route | route file + enum/route table entry + permission-map entry |
| Shared logic used ≥ 2× | shared include / module for the domain |
| New REST endpoint | API router `case` + OpenAPI entry |
| Ops / seed task | CLI tool under the project's `cli/` equivalent, registered in the seed runner |
| Schema / seed data | the single schema file, matching block |
| Dev tooling | `tools/` (host-side scripts) |
| Tests | `tests/<type>_<scope>.{sh,php,py}` |

> Rule: putting code in the wrong layer is a defect even if it "works".

## 4. Error handling & external calls

```php
$res = ldap_client()->search($filter);           // never throws
if (!$res['ok']) { error_log('[ldap] ' . $res['error']); /* degrade, keep page alive */ }
```

- Client contract: `['ok'=>bool,'data'=>mixed,'error'=>string]`, **timeout ≤ 3 s**, no exceptions, no `die()`.
- Guard every optional integration with `integration_guard('<name>')` — OFF means **no network call at all**
  (`blueprints/architecture/decoupling-core-integrations.md`).
- User-visible errors: generic message; details go to `error_log()` (never to the browser).
- DB failures: let the exception bubble to the front controller; wrap multi-step writes in a transaction.
- Never swallow an error silently — log it, then degrade.

## 5. Modularity & size limits (soft limits — flag if exceeded)

| Unit | Target | Over limit → |
|---|---|---|
| Function | ≤ 40 lines, one job, ≤ 3 params | extract helper |
| Page / controller file | ≤ 600 lines | move logic to a shared include |
| Shared include / module | ≤ 700 lines | split by domain |
| Query | explicit columns, ≤ 2 joins | helper function instead of inline SQL |
| Comment | explains **why**, never **what** | delete |

## 6. Security checklist (every change touching input or output)

- [ ] SQL: prepared statement only (`?` placeholders)
- [ ] Output: escape helper on every DB/request value (including attributes and JS strings)
- [ ] POST: CSRF token field + constant-time verification
- [ ] Access: role/permission guard before any output
- [ ] Path/upload: whitelist extension + `basename()`, never concatenate user input
- [ ] No secret printed, logged, committed or echoed back
- [ ] Write action: `audit('<action>','<object>','<detail>')`

## 7. Anti-over-engineering (do not)

- No new abstraction layer, repository pattern, DI container, event bus or "manager" class for one call site.
- No helper file for a single consumer, no generic util module, no config for a value that never changes.
- No defensive `try/catch` around code that cannot throw; no duplicate validation on both sides.
- No refactor outside the task scope; no renamed symbols inside a bug-fix diff.
- No speculative flags, "future" parameters or unused getters.
- Full rule set: `docs/anti-over-engineering-rules.md`.

## 8. Gates & commits

```bash
php -l <file> ; bash -n <script> ; python3 -m py_compile <file>
python3 <project>/tools/code_audit.py       # must exit 0
# optional if installed: phpcs (PSR-12, 120 cols) · ruff check
```

- Commit format (project convention, e.g.): `<scope>(<TASK-ID>): <imperative title>` — one commit per task, no drive-by changes.
- Full Definition of Done: `AGENTS.md` §5.

## 9. Definition of Done (code-level)

- [ ] Strict types + typed signatures on new code.
- [ ] No dead code, no debug output, no TODO without an issue reference.
- [ ] Function/file size limits respected (§5) and 350-line cap honoured (`AGENTS.md` §2d).
- [ ] Security checklist (§6) fully ticked.
- [ ] Syntax gate clean; project audit gate exits 0.
- [ ] Tests exist for new/changed logic; full existing suite still green.
