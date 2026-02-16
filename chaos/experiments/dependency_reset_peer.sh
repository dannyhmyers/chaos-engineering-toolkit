#!/usr/bin/env bash
set -euo pipefail
DURATION="${DURATION:-60}"

echo "Adding toxiproxy reset-peer toxic for inventory dependency"
docker compose exec -T inventory-proxy /toxiproxy-cli toxic add inventory -t reset_peer -n reset-peer >/dev/null
sleep "${DURATION}"
docker compose exec -T inventory-proxy /toxiproxy-cli toxic delete inventory --toxicName reset-peer >/dev/null 2>&1 || true
echo "reset-peer toxic removed."
