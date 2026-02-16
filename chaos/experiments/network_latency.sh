#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/_common.sh"
DELAY_MS="${DELAY_MS:-200}"
JITTER_MS="${JITTER_MS:-50}"
docker compose exec -T "$TARGET" sh -lc "
  apk add --no-cache iproute2 >/dev/null 2>&1 || true
  tc qdisc add dev eth0 root netem delay ${DELAY_MS}ms ${JITTER_MS}ms
  sleep ${DURATION}
  tc qdisc del dev eth0 root
"
