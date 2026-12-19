# Runbook 01 — Deploy release «VERSION» (human operator)

> Executed by a human DevOps engineer / system administrator only. AI agents are not part
> of this execution (`AGENTS.md` §2e). Time-box: «30» min. Rollback: §7 below.

## 0. Preconditions

- [ ] Package verified: `sha256sum -c checksums.sha256` → all lines `OK`
- [ ] Maintenance window confirmed; on-call informed
- [ ] Backup / snapshot taken

## 1. Copy the package to the host

```bash
ssh <operator>@<PROD_HOST>
sudo install -d -m 0750 /opt/<project>/releases/«VERSION»
sudo rsync -a --delete <staging>/«VERSION»/ /opt/<project>/releases/«VERSION»/
```

Expected: no transfer errors. Stop if: permission or disk-space error.

## 2. Verify the checksums on the host

```bash
cd /opt/<project>/releases/«VERSION» && sha256sum -c checksums.sha256
```

Expected: every line ends with `OK`. Stop if: any `FAILED` line → reject the package.

## 3. Apply the database migration

```bash
sudo -u <db-owner> psql -d <db> -v ON_ERROR_STOP=1 -f migrations/0001_example.sql
```

Expected: `CREATE TABLE` / `CREATE INDEX`, or `already exists` notices (idempotent re-run).
Stop if: any SQL error → §7 Rollback.

## 4. Restart the service

```bash
sudo systemctl restart <service>
sudo systemctl is-active <service>
```

Expected: `active`. Stop if: not `active` → inspect `journalctl -u <service> -n 50` → §7 Rollback.

## 5. Verify

```bash
curl -fsS http://127.0.0.1:<port>/healthz
curl -fsS -o /dev/null -w '%{http_code}\n' http://127.0.0.1:<port>/
```

Expected: health check body OK and HTTP `200`. Stop if: any other result.

## 6. Record

- [ ] `RELEASE_CHECKLIST.md` signed: version, time, operator, package checksum.
- [ ] Release logged (version, time, operator, checksum).

## 7. Rollback

1. `sudo systemctl stop <service>`
2. Restore the pre-release configuration and the database snapshot taken in §0.
3. `sudo systemctl start <service>` and repeat §5.
4. Record the incident and root cause in `workflows/04-debugging-postmortem.md`.
