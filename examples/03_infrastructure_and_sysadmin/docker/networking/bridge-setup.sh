#!/usr/bin/env bash
# bridge-setup.sh — idempotent Docker network / bridge helper ({{PROJECT_NAME}})
# Usage:  bash bridge-setup.sh <net-name> [subnet]
# Safe: prints what it will do; never flushes host networking.
set -euo pipefail

NET_NAME="${1:-app_net}"
SUBNET="${2:-172.30.0.0/24}"

echo "[bridge-setup] network: ${NET_NAME}  subnet: ${SUBNET}"

if docker network inspect "${NET_NAME}" >/dev/null 2>&1; then
  echo "[bridge-setup] docker network '${NET_NAME}' already exists — no-op"
else
  echo "[bridge-setup] creating docker user-defined bridge network"
  docker network create \
    --driver bridge \
    --subnet "${SUBNET}" \
    --label "project={{PROJECT_NAME}}" \
    "${NET_NAME}"
  echo "[bridge-setup] created."
fi

echo "[bridge-setup] current members:"
docker network inspect "${NET_NAME}" \
  --format '{{range .Containers}}{{.Name}} {{end}}' || true

cat <<'NOTE'

# --- Linux bridge recipe (host-level, run manually with sudo) ---
# Prefer Docker's own bridge networks for containers. Only create a raw Linux
# bridge when attaching VMs/host services:
#   sudo ip link add name br-{{PROJECT_NAME}} type bridge
#   sudo ip addr add 172.31.0.1/24 dev br-{{PROJECT_NAME}}
#   sudo ip link set br-{{PROJECT_NAME}} up
#   # rollback: sudo ip link del br-{{PROJECT_NAME}}
NOTE
