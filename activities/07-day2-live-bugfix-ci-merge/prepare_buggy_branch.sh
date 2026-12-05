#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/../.."

if [[ -n "$(git status --porcelain)" ]]; then
  echo "Error: working tree has uncommitted changes. Commit or stash before resetting demo/live-bugfix-pr."
  exit 1
fi

CURRENT_BRANCH="$(git branch --show-current)"
if [[ "$CURRENT_BRANCH" != "main" ]]; then
  git checkout main
fi

if git show-ref --verify --quiet refs/heads/demo/live-bugfix-pr; then
  git branch -D demo/live-bugfix-pr
fi

git checkout -b demo/live-bugfix-pr main

python3 - <<'PY'
from pathlib import Path

engine_path = Path("coin_toss/engine.py")
text = engine_path.read_text(encoding="utf-8")
target = """    def win_rate(self) -> float:
        \"\"\"Return win percentage (0.0 to 100.0), returning 0.0 if no predictions made.\"\"\"
        if self.predictions == 0:
            return 0.0
        return round((self.wins / self.predictions) * 100, 2)"""
buggy = """    def win_rate(self) -> float:
        \"\"\"Return win percentage (0.0 to 100.0) - BUG: missing zero guard!\"\"\"
        return round((self.wins / self.predictions) * 100, 2)"""

if target not in text:
    raise SystemExit("Expected clean win_rate() method not found in coin_toss/engine.py")

engine_path.write_text(text.replace(target, buggy, 1), encoding="utf-8")
PY

git add coin_toss/engine.py
git commit -m "feat(stats): simplify win_rate calculation (planted ZeroDivisionError for live CI demo)"

if git show-ref --verify --quiet refs/remotes/origin/demo/live-bugfix-pr; then
  git branch --set-upstream-to=origin/demo/live-bugfix-pr demo/live-bugfix-pr >/dev/null
fi

git checkout main

echo ""
echo "Ready! Branch 'demo/live-bugfix-pr' created with a real ZeroDivisionError bug."
echo "Next: push with: git push --force-with-lease origin demo/live-bugfix-pr"
