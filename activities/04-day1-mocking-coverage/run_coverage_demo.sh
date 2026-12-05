#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/../.."
mkdir -p reports
.venv/bin/pytest \
  --junitxml=reports/junit.xml \
  --cov=coin_toss \
  --cov-report=term-missing \
  --cov-report=html \
  --cov-fail-under=80

echo ""
echo "HTML coverage report ready: $(pwd)/htmlcov/index.html"
echo "JUnit XML report ready:     $(pwd)/reports/junit.xml"
