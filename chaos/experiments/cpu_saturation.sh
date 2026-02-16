#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/_common.sh"
WORKERS="${WORKERS:-2}"
docker compose exec -T "$TARGET" sh -lc "
  apk add --no-cache stress-ng >/dev/null 2>&1 || true
  stress-ng --cpu $WORKERS --timeout ${DURATION}s --metrics-brief
"
