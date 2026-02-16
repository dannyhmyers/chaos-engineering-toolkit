#!/usr/bin/env bash
set -euo pipefail
DURATION="${DURATION:-60}"
TOXIC_MS="${TOXIC_MS:-300}"
JITTER_MS="${JITTER_MS:-50}"
echo "Adding latency to Postgres via toxiproxy: ${TOXIC_MS}ms +/- ${JITTER_MS}ms"
docker compose exec -T postgres-proxy /toxiproxy-cli toxic add postgres -t latency -a latency=${TOXIC_MS} -a jitter=${JITTER_MS} >/dev/null
sleep "${DURATION}"
docker compose exec -T postgres-proxy /toxiproxy-cli toxic delete postgres --toxicName latency >/dev/null 2>&1 || true
echo "DB latency toxic removed."
