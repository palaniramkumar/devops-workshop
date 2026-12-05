#!/usr/bin/env bash
set -euo pipefail

JENKINS_HOME_DIR="${JENKINS_HOME:-$HOME/.jenkins}"
JOB_NAME="${1:-toss-the-coin}"

echo "=== Inspecting JENKINS_HOME: $JENKINS_HOME_DIR ==="
if [[ ! -d "$JENKINS_HOME_DIR" ]]; then
  echo "JENKINS_HOME directory not found at $JENKINS_HOME_DIR."
  echo "Start Jenkins first (see workshop-docs/jenkins-local-setup.md) or set JENKINS_HOME=/path/to/jenkins."
  exit 1
fi

echo ""
echo "--- 1. Top-level JENKINS_HOME layout ---"
ls -la "$JENKINS_HOME_DIR"

echo ""
echo "--- 2. Installed Jenkins Plugins (sample) ---"
ls "$JENKINS_HOME_DIR/plugins" 2>/dev/null | grep -E "git|junit|workflow|html" || ls "$JENKINS_HOME_DIR/plugins" | head -n 15

echo ""
echo "--- 3. Job directory: jobs/$JOB_NAME ---"
ls -la "$JENKINS_HOME_DIR/jobs/$JOB_NAME" 2>/dev/null || echo "Job '$JOB_NAME' not created yet."

echo ""
echo "--- 4. Active Git Checkout Workspace: workspace/$JOB_NAME ---"
ls -la "$JENKINS_HOME_DIR/workspace/$JOB_NAME" 2>/dev/null || echo "Workspace not created yet."

echo ""
echo "--- 5. Build #1 JUnit Result XML (if present) ---"
head -n 25 "$JENKINS_HOME_DIR/jobs/$JOB_NAME/builds/1/junitResult.xml" 2>/dev/null || echo "Build #1 junitResult.xml not found yet."
