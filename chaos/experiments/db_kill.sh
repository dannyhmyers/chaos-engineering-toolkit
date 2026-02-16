#!/usr/bin/env bash
set -euo pipefail
DURATION="${DURATION:-60}"
echo "Stopping Postgres for ${DURATION}s (simulates DB outage)"
docker compose stop postgres
sleep "${DURATION}"
docker compose start postgres
echo "Postgres restarted."
