#!/usr/bin/env bash
# vm-provision.sh — VirtualBox VM provisioning template ({{PROJECT_NAME}})
# Usage:  bash vm-provision.sh <vm-name> [iso-path]
# Idempotent-ish: refuses to re-create an existing VM. Requires VBoxManage.
set -euo pipefail

VM_NAME="${1:-{{VM_NAME}}}"
ISO="${2:-}"
VMS_DIR="${VBOX_VM_FOLDER:-$HOME/VirtualBox VMs}"

if ! command -v VBoxManage >/dev/null 2>&1; then
  echo "ERROR: VBoxManage not found on PATH." >&2
  exit 1
fi

if VBoxManage showvminfo "${VM_NAME}" >/dev/null 2>&1; then
  echo "[vbox] '${VM_NAME}' already exists — no-op"
  exit 0
fi

echo "[vbox] creating VM '${VM_NAME}' (4 GiB RAM, 2 vCPU, 40 GiB disk)"
VBoxManage createvm --name "${VM_NAME}" --ostype Ubuntu_64 --register

VBoxManage modifyvm "${VM_NAME}" \
  --memory 4096 --cpus 2 --vram 128 \
  --nic1 nat --audio-driver none

VBoxManage createmedium disk \
  --filename "${VMS_DIR}/${VM_NAME}/${VM_NAME}.vdi" \
  --size 40960 --format VDI

VBoxManage storagectl "${VM_NAME}" --name SATA --add sata --controller IntelAhci
VBoxManage storageattach "${VM_NAME}" --storagectl SATA --port 0 --device 0 \
  --type hdd --medium "${VMS_DIR}/${VM_NAME}/${VM_NAME}.vdi"

if [ -n "${ISO}" ] && [ -f "${ISO}" ]; then
  VBoxManage storageattach "${VM_NAME}" --storagectl SATA --port 1 --device 0 \
    --type dvddrive --medium "${ISO}"
fi

echo "[vbox] done. Start with: VBoxManage startvm '${VM_NAME}'"
