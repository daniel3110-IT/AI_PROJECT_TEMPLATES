# Engineering Guidelines — Structure, Patterns & Workflow

> Generalised from the lived architecture of a production multi-page web portal.
> Complements `coding-guidelines.md` (how to write) — this file covers **where things
> belong, how layers talk, and how work is gated**.

## 1. Project & folder structure

| Layer | Content | Rule |
|---|---|---|
| public web root | front controller + assets only | the **only** web-reachable directory |
| pages / routes | one file per route | reads input, calls domain modules, renders output |
| domain includes | reusable functions/classes | no output except layout partials; external calls only behind a guard |
| API | stateless JSON endpoints | no layout, uniform error format, token from env |
| CLI | seeds, cron, ops | CLI-only guard header (`if (PHP_SAPI !== 'cli') exit`) |
| tools | generators (idempotent) | generated files are committed |
| schema | one idempotent schema/sql file | **no** ad-hoc migration files |
| tests | unit · integration · smoke · e2e | one folder, one naming convention |

## 2. Where does new code go? (decision table)

| I want to … | Files | Also adjust |
|---|---|---|
| add a new public page | route file | route enum/table, nav, smoke test |
| add a new admin page | admin route file + permission guard | route enum, admin group, permission map |
| add domain logic | domain include | `require` from the page |
| add a client for an external service | `<service>_client` module (final class) | integration flag docs, example config, stack registry |
| add a REST endpoint | new router case | OpenAPI spec + API docs |
| add a table/column | the single schema file (`CREATE TABLE IF NOT EXISTS` or guarded ALTER) | data-model doc, seeder |
| add test data | seeder with a fixed ID band | seed runner entry |
| add a cron job | CLI file | cron example in the file header |
| add a UI component | component CSS (tokens only) | design-system doc |
| add JS behaviour | ES module `export function xInit(root = document)` | import in the main module |

## 3. Architecture patterns

### 3.1 Request pattern of a page (controller + view in one file)

```php
<?php
declare(strict_types=1);
require_role('admin');                              // 1. access guard
$errors = [];                                       // 2. state
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    csrf_verify($_POST['csrf_token'] ?? null);      // 3. CSRF
    $title = trim((string)($_POST['title'] ?? '')); // 4. validation
    if ($title === '' || mb_strlen($title) > 110) {
        $errors[] = 'Please provide a title (max. 110 characters).';
    }
    if ($errors === []) {
        pdo()->prepare('UPDATE items SET title = ? WHERE id = ?')
             ->execute([$title, $id]);              // 5. persistence
        audit('item_updated', 'item#' . $id, $title); // 6. audit
        redirect(route('admin_items', ['ok' => 1]));  // 7. PRG
    }
}
?>
<h1 class="ds-title"><?= e($pageTitle) ?></h1>       <!-- 8. output only with e() -->
```

### 3.2 Dependency resolution without a DI container

| Mechanism | Purpose |
|---|---|
| `require_once` at the file top | load module |
| request singletons via `static` | exactly one connection per request |
| constructor reads env | configuration without parameter chains |
| config store first, env fallback | admin panel beats env |
| `function_exists()` switches | loose coupling between modules |

**Recommendation:** clients accept their configuration optionally as a constructor
argument so they are testable without env.

### 3.3 State management

| State | Location | Access |
|---|---|---|
| login, role, activity | session keys | only via the auth helpers |
| CSRF | session key | `csrf_token()` / `csrf_verify()` |
| language | session + cookie | i18n helpers |
| redirect after login | session key | remember/restore helpers |
| system settings | settings table | `config(key, default)` (cached per request) |
| integrations | config file → env → default OFF | `integration_enabled()`, `integration_guard()` |

**Rule:** no new superglobals; new settings belong as keys in the settings table.

### 3.4 External API calls — the "client contract" pattern

```php
// return shape of every client
/** @return array{ok:bool,data:mixed,error:string} */
public function groups(): array
{
    if ($off = integration_guard('ldap')) {   // 1. flag OFF → immediately, without network
        return $off;
    }
    // 2. short connect timeout, 3. errors only to error_log, 4. structured response
}
```

| Rule | Implementation |
|---|---|
| No network when integration is off | `integration_guard('name')` at the method start |
| Short timeouts | connect ≤ 3 s, health 2–3 s, payment ≤ 6 s, webhook ≤ 15 s |
| Never throw | structured failure `['ok'=>false,…]` |
| Fallback chain | e.g. admin config → env → local endpoint → cloud |
| Degradation in UI | feature hidden; payment → offline; mail → outbox |
| Secrets | from env or decrypted store; never logged |

### 3.5 Error handling matrix

| Level | Pattern |
|---|---|
| DB | exception mode on; connection failure → `error_log` + generic 500 message |
| Business errors | collect in `$errors[]`, display as an error alert |
| Transactions | `begin` → `commit`; exception → `rollback`; duplicate-key → user message |
| Post-commit side effects | must never break the main action |
| Optional tables | `try/catch` → default |
| HTTP status | 400 invalid input, 401 token, 403 role, 404 route, 405 method, 422 validation, 429 limit, 503 service off |
| JSON error format | one uniform shape per API version |

### 3.6 Logging & audit

| Channel | Content | Destination |
|---|---|---|
| `error_log()` | technical details with a module prefix | dev: container/Apache log |
| `audit()` | business changes (login, settings, CRUD) | append-only DB table |
| integration logs | API/webhook/mail calls | dedicated tables |

Rule: **never** log passwords, tokens, API keys or complete personal payloads.

## 4. Git & testing workflow

### 4.1 Branching

- Trunk-based with short-lived branches: `feat/<topic>`, `fix/<id>-<topic>`, `chore/…`, `docs/…`.
- One commit per task; no drive-by changes.

### 4.2 Commit conventions

- Conventional Commits (`feat(scope): …`, `fix(scope): …`) enforced by a `commit-msg` hook.
- See `blueprints/cicd/commit-conventions.md`.

### 4.3 Linting & formatting gates

| Language | Command | Mandatory |
|---|---|---|
| PHP syntax | `php -l` on all changed files | yes |
| PHP style | `phpcs --standard=phpcs.xml.dist` (PSR-12, 120 cols) | recommended |
| Python | `ruff check` · `python3 -m py_compile` | yes |
| Shell | `bash -n <script>` | yes |
| Compose | `docker compose config --quiet` | yes |
| Project rules | the project's `code_audit` gate (exit 0) | yes |

### 4.4 Test strategy

```
Unit → Integration/probes → Smoke (HTTP) → E2E gates
```

| Level | Checks | Baseline |
|---|---|---|
| Unit | pure logic (prices, discounts, flags) | green |
| Integration | API smoke, DB probe | green |
| Smoke (HTTP) | status + markers of all routes, 403 for protected routes, 404, static assets | documented count |
| E2E | core-only stack, role × page matrix, feature gates | green |

**Rule:** documented deviations from the baseline are not "fixed away" silently; a red
gate blocks the next slice (`workflows/05-vertical-slice-protocol.md`).

### 4.5 Definition of Done (project slice)

1. Syntax gate clean on all changed files.
2. Relevant test green; documented baseline respected.
3. Live check: `curl` of the affected route returns the expected status/marker.
4. Project audit gate exits 0.
5. Docs updated (index, state docs, OpenAPI for API changes).
6. No real secrets outside the secret store; fixtures strictly fictional.
7. `git diff --stat` stays within the task scope.

## 5. Known pitfalls (pattern-level)

| Pitfall | Note |
|---|---|
| Webroot is a copy | if a host web server serves a copy, re-sync it after changes — the repo is the source of truth |
| Missing PHP extensions | install explicitly in the Dockerfile (`docker-php-ext-install`) |
| Missing optional config file | Docker may create a **directory** where a file was expected → preflight check first |
| Seeder redeclare | run each seeder in its own process |
| Missing optional schema | the page must degrade instead of failing |
