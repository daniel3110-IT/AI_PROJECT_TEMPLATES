<!-- tier: all | deps: - | load-when: before every commit / setting up CI gates | acceptance: syntax sweep exits 0; audit sweep exits 0; malformed config files parse cleanly -->

# Blueprint — Quality Gate Sweep

> **Problem it solves:** one syntax error or leftover debug statement reaches the main
> branch and breaks every consumer of the app. In the source project a single
> `quality_gate.sh` runs a multi-language syntax sweep plus a repo-wide audit and
> must exit 0 before any commit.
> **Rule:** one command, deterministic, exit code 0/1/2 — run it before every commit
> and wire it into CI as a blocking gate.

## 1. The one-command gate

```
bash scripts/quality_gate.sh          # example path — pick one canonical location
```

- Exit 0 only when every sub-gate is green.
- Runs in seconds, uses only stdlib / already-installed tools.
- Prints one line per failed file so an agent can fix without re-reading.

## 2. Multi-language syntax sweep

| Language | Command | Scope |
|---|---|---|
| PHP | `php -l <file>` over changed files | required |
| Shell | `bash -n <script>` | required |
| Python | `python3 -m py_compile <file>` | required |
| YAML / JSON | parse with the stdlib (`json.tool`, a YAML loader) | required when present |
| SQL | optional: apply the idempotent schema to a scratch DB | T3+ |

- A fallback linter in Python (when the native binary is absent on the host) is
  acceptable — but the canonical gate still runs the real binary in CI.

## 3. Repo-wide audit sweep

- Style/secret audit script (e.g. `code_audit.py`) must exit 0.
- Secret scanner (`scripts/audit/secret_scanner.py`) must exit 0.
- Broken-link / index check (`scripts/audit/verify_repo_integrity.py`) must exit 0.

## 4. Exit-code contract

| Exit | Meaning |
|---|---|
| 0 | clean — safe to commit |
| 1 | findings — the failing file/line is printed |
| 2 | usage / tooling error — fix the toolchain first |

## 5. CI wiring

- The gate is a blocking step on push / pull request (see `blueprints/cicd/pipeline-and-gates.md`).
- A red gate blocks the merge — same as a failing test.
- Keep the gate list in one file so adding a language means editing one line.

## 6. Acceptance

- [ ] One command runs every syntax gate and the audit sweep.
- [ ] Exit codes follow the 0/1/2 contract.
- [ ] A deliberately broken file makes the gate exit 1 with a clear line.
- [ ] CI runs the same command as the local gate.
