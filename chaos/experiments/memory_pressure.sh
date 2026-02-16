#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/_common.sh"
VM_BYTES_PCT="${VM_BYTES_PCT:-90}"
VM_WORKERS="${VM_WORKERS:-1}"
docker compose exec -T "$TARGET" sh -lc "
  apk add --no-cache stress-ng >/dev/null 2>&1 || true
  stress-ng --vm $VM_WORKERS --vm-bytes ${VM_BYTES_PCT}% --vm-keep --timeout ${DURATION}s --metrics-brief
"
