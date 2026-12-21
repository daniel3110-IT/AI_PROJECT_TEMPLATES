<!-- tier: opt,T2,T3,T4 | deps: architecture/database-migrations.md, security/secrets-and-crypto.md | load-when: project needs a clean production install plus a separate demo/test dataset | acceptance: clean install creates schema + initial admin only; dev/test seed bundle lives outside the schema path and is never shipped -->

# Blueprint — Two-Mode Initialization (Clean Install vs. Dev/Test Seed Bundle)

> **Problem it solves:** one schema dump that mixes structure with demo rows ships
> test accounts, sample records and fixtures to production — or someone deletes rows by
> hand and breaks foreign keys. In the source project this was fixed in Rev. 70: the
> clean install skips every demo row and creates only the initial admin; the demo
> dataset lives in an explicit Dev/Test seed bundle that production never imports.
> **Rule:** exactly two initialization modes. Mode A (clean) is the only path allowed
> in production. Mode B (seed) is Dev/Test only and lives in its own directory.

## 1. The two modes

| Mode | Purpose | Creates | Production |
|---|---|---|---|
| **A — Clean install** | real deployment baseline | schema (DDL) + lookup/reference rows the app truly requires + one initial admin account | allowed — the only path |
| **B — Dev/Test seed bundle** | demo dataset for development, QA, screenshots | demo users, sample domain data, fixtures, fake history | never |

## 2. Directory layout (reference)

```
project/
├── app/sql/<schema>.sql            # the ONE idempotent schema (DDL only)
├── app/cli/install_clean.php       # Mode A: schema + first admin only
├── app/cli/seed_all.php            # Mode B orchestrator (calls the seeders)
├── database/seeds/dev_test/        # Mode B bundle — never shipped to production
│   ├── sql/                        #   SQL-only seed files (accounts, bulk, ...)
│   ├── seed_manifest.json          #   machine-readable seeder list + ID bands
│   ├── run_dev_test_seeds.sh       #   one-command runner
│   └── README.md
└── scripts/test_setup.sh           # one-command Dev/Test helper: --clean | --with-demo
```

## 3. Mode A — clean install (production path)

- Applies the schema (DDL) as the privileged DB user.
- Skips every demo/test row.
- Creates **only** the initial admin account (interactive prompt or env input;
  never a hardcoded default password).
- Prints an explicit summary: tables created, admin account, next steps.
- Must be idempotent: running it twice leaves a working state.

## 4. Mode B — Dev/Test seed bundle (never production)

- Lives in its own directory, outside the schema file.
- A **manifest** (`seed_manifest.json`) lists the seeders, their order and the
  **ID bands** they own, so seed files never collide:

   ```json
   {
     "seeds": [
       { "file": "sql/10_seed_accounts.sql", "id_band": [1000, 1999] },
       { "file": "sql/20_seed_films.sql",    "id_band": [2000, 2999] }
     ]
   }
   ```

- A one-command runner applies them in manifest order.
- Seed rows are idempotent (`INSERT IGNORE` / `ON DUPLICATE KEY UPDATE`).
- The bundle carries a README stating: **Dev/Test only — never import in production.**

## 5. Wiring the two modes into the Dev workflow

| Command | Effect |
|---|---|
| `scripts/test_setup.sh --clean` | clean baseline (schema + admin only) |
| `scripts/test_setup.sh --with-demo` | baseline + full demo dataset |
| `scripts/test_reset.sh --with-demo` | destructive: tear down + fresh seed |

- Keep the two compose stacks separate when needed: a production stack that mounts
  only the schema file, and a quick Dev/Test stack that also runs the seed runner.

## 6. Safety guards

- The seed bundle directory must be excluded from the production handover package
  (`blueprints/infrastructure/prod-handover-protocol.md`).
- The production Dockerfile / CI deploy must never copy `database/seeds/`.
- A secret scan over the seed bundle must still exit 0 — seed credentials are
  fictional and clearly marked, never real values.
- The clean install refuses to run when the schema already contains demo rows unless
  an explicit `--force` flag is given.

## 7. Acceptance

- [ ] Mode A creates the schema plus exactly one admin account; zero demo rows.
- [ ] Mode B lives in its own directory with a manifest and documented ID bands.
- [ ] Seed rows are idempotent; re-running the runner changes nothing.
- [ ] Production paths (Dockerfile, handover package, CI) exclude the seed bundle.
- [ ] No real credentials in the seed bundle; secret scan exits 0.
