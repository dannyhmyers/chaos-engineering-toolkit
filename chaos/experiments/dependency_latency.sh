#!/usr/bin/env bash
set -euo pipefail
DURATION="${DURATION:-60}"
TOXIC_MS="${TOXIC_MS:-300}"
JITTER_MS="${JITTER_MS:-50}"

echo "Adding toxiproxy latency toxic: ${TOXIC_MS}ms +/- ${JITTER_MS}ms for inventory dependency"
docker compose exec -T inventory-proxy /toxiproxy-cli toxic add inventory -t latency -a latency=${TOXIC_MS} -a jitter=${JITTER_MS} >/dev/null
sleep "${DURATION}"
docker compose exec -T inventory-proxy /toxiproxy-cli toxic delete inventory --toxicName latency >/dev/null 2>&1 || true
echo "Latency toxic removed."
