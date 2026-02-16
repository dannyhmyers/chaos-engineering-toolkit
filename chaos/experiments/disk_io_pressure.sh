#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/_common.sh"
HDD_WORKERS="${HDD_WORKERS:-1}"
docker compose exec -T "$TARGET" sh -lc "
  apk add --no-cache stress-ng >/dev/null 2>&1 || true
  stress-ng --hdd $HDD_WORKERS --hdd-bytes 2G --timeout ${DURATION}s --metrics-brief
"
