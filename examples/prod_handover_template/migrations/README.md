# migrations/ — Idempotent Migrations

Rules (`blueprints/architecture/database-migrations.md`):

1. **Numbered, forward-only** — `0001_<short-name>.sql`, `0002_…`; never renumber.
2. **Idempotent** — safe to re-run; guarded statements (`IF NOT EXISTS`, existence checks).
3. **Rollback in the header** — a comment block with the exact reverse steps.
4. **Tested** — applied forward and rolled back on a clean DB copy in Dev/Test.
5. **No secrets, no data dumps** — schema and reference data only.
6. **Order recorded** — list the migration files in `artifacts/release-manifest.yml`.

## Apply (human operator, in production)

```bash
sudo -u <db-owner> psql -d <db> -v ON_ERROR_STOP=1 -f migrations/0001_example.sql
```

`0001_example.sql` is a minimal example showing the header + idempotent style.
