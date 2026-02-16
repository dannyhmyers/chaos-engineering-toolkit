#!/usr/bin/env bash
set -euo pipefail
DURATION="${DURATION:-60}"
echo "Resetting Postgres connections via toxiproxy (reset-peer)"
docker compose exec -T postgres-proxy /toxiproxy-cli toxic add postgres -t reset_peer -n reset-peer >/dev/null
sleep "${DURATION}"
docker compose exec -T postgres-proxy /toxiproxy-cli toxic delete postgres --toxicName reset-peer >/dev/null 2>&1 || true
echo "DB reset-peer toxic removed."
