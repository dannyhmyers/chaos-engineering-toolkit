#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/_common.sh"
LOSS_PCT="${LOSS_PCT:-20}"
docker compose exec -T "$TARGET" sh -lc "
  apk add --no-cache iproute2 >/dev/null 2>&1 || true
  tc qdisc add dev eth0 root netem loss ${LOSS_PCT}%
  sleep ${DURATION}
  tc qdisc del dev eth0 root
"
