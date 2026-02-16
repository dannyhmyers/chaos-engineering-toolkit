#!/usr/bin/env bash
set -euo pipefail

OLD_DIR="${1:-}"
NEW_DIR="$(pwd)"

if [ -z "$OLD_DIR" ]; then
  echo "Usage: ./upgrade.sh <old-version-dir>"
  exit 1
fi

echo "Upgrading Chaos Lab from: $OLD_DIR -> $NEW_DIR"

cd "$OLD_DIR"
docker compose down -v || true

cd "$NEW_DIR"
./preflight.sh
docker compose up -d --build

echo "Upgrade complete ✅"
