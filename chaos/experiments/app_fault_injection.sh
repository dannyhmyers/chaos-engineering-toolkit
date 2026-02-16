#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/_common.sh"
MODE="${MODE:-error_20pct}"
docker compose exec -T "$TARGET" sh -lc "
  apk add --no-cache curl >/dev/null 2>&1 || true
  curl -fsS -X POST http://localhost:8080/admin/faults -H 'Content-Type: application/json' -d '{"mode":"$MODE","target_route":"/orders"}' >/dev/null
"
sleep "${DURATION}"
docker compose exec -T "$TARGET" sh -lc "
  curl -fsS -X POST http://localhost:8080/admin/faults -H 'Content-Type: application/json' -d '{"mode":"off","target_route":"/orders"}' >/dev/null
"
