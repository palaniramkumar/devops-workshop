#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/../.."

python3 -m coin_toss.audit_service &
AUDIT_PID=$!

cleanup() {
  kill "$AUDIT_PID" 2>/dev/null || true
}
trap cleanup EXIT

sleep 1
echo "Service B (Audit Leaderboard) -> http://127.0.0.1:8001/api/leaderboard"
echo "Service A (Coin Toss Web UI)  -> http://127.0.0.1:8000"
echo "Press Ctrl+C to stop both services."

AUDIT_URL="http://127.0.0.1:8001/api/events" python3 -m coin_toss.web
