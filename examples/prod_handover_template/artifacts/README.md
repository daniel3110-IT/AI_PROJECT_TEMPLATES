# artifacts/ — Frozen Deployables

Everything in this folder is the **exact** content that a human operator deploys.
Built and verified in Dev/Test; never edited after `checksums.sha256` is generated.

## Expected contents (replace the examples)

| File | Purpose | Rules |
|---|---|---|
| `docker-compose.yml` | service definition | pinned image digests, non-root, `read_only`, `cap_drop`, loopback binds, CPU/RAM limits, healthchecks (`blueprints/infrastructure/docker-compose-hardened.yml`) |
| `release-manifest.yml` | machine-readable release description | fill the example in this folder |
| `env.example` | configuration keys with placeholders | no real values, no secrets |
| `*.conf` / systemd units / IaC | proxy config, units, Terraform/Ansible | pinned versions, no secrets, no production hostnames |

## Not allowed here

- real `.env` files, keys, tokens, passwords, private certificates
- `:latest` or other unpinned image tags
- test data, database dumps, production data
- anything edited after the checksums were generated
