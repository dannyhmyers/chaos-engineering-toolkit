#!/usr/bin/env bash
set -euo pipefail
DURATION="${DURATION:-60}"
TARGET="${TARGET:-orders-api}"
echo "Target: $TARGET"
echo "Duration: ${DURATION}s"
