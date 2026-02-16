#!/usr/bin/env bash
set -euo pipefail

echo "Running Chaos Lab preflight checks..."

command -v docker >/dev/null 2>&1 || { echo "Missing required command: docker"; exit 1; }
docker compose version >/dev/null 2>&1 || { echo "docker compose not available. Install Docker Desktop / Docker Engine with Compose v2."; exit 1; }

if command -v python3 >/dev/null 2>&1; then
  echo "python3 found: $(python3 --version)"
else
  echo "WARNING: python3 not found. chaosctl/spec apply may not work."
fi

images=(
  "ghcr.io/shopify/toxiproxy:2.9.0"
  "prom/prometheus:v2.55.0"
  "grafana/grafana:11.3.0"
  "grafana/k6:0.53.0"
  "postgres:16-alpine"
  "nginx:alpine"
  "curlimages/curl:8.10.1"
)

for img in "${images[@]}"; do
  echo "Checking image: $img"
  docker pull "$img" >/dev/null
done

echo "Preflight complete ✅"
