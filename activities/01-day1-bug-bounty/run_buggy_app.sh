#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/../.."
echo "Starting Toss the Coin in Bug Bounty mode (DEMO_BUGS=1)..."
echo "Open http://127.0.0.1:8000 in your browser (Ctrl+C to stop)."
DEMO_BUGS=1 python3 -m coin_toss.web
