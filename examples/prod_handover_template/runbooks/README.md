# runbooks/ — Human Runbooks

A runbook is written for a **human operator**, not for an agent. Rules:

- One copy-paste command per step, with `<placeholders>` for host, path and port.
- Every step states the **expected output** and a **stop condition**.
- Rollback is a first-class section: trigger, exact reverse steps, verification.
- Commands were executed in Dev/Test and the observed output is recorded.
- No vague phrasing, no commands without expected output, no secrets inside the runbook.

| File | Purpose |
|---|---|
| `01-deploy.md` | example deploy runbook — copy and adapt it for your release |

Add one runbook per operation (deploy, migrate, rollback, restore) and keep the file
names stable across releases so operators can rely on them.
