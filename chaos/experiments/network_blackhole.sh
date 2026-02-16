#!/usr/bin/env bash
set -euo pipefail
source "$(dirname "$0")/_common.sh"
docker compose exec -T "$TARGET" sh -lc "
  apk add --no-cache iptables >/dev/null 2>&1 || true
  iptables -I OUTPUT -j DROP
  sleep ${DURATION}
  iptables -D OUTPUT -j DROP
"
