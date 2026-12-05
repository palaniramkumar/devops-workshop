# Activity 07 (Day 2): Live Bug → CI Failure → On-the-Fly Fix → Push → Merge!

**Duration:** ~45 mins (Block 2.2)  
**Syllabus Link:** Module 5 (`CO5`) — Continuous Integration, Pull Requests, Quality Gates, Continuous Delivery

---

## Goal of This Live Demo
Show students the **full real-world DevOps lifecycle** on stage:
1. A broken feature branch (`demo/live-bugfix-pr`) has a **real bug** in `coin_toss/engine.py`.
2. Opening a Pull Request triggers **GitHub Actions CI (and/or Jenkins)** → **CI FAILS (RED ❌)** and blocks the merge!
3. You inspect the bug in the running app & CI logs, **fix it live on the fly**, verify `pytest` locally, `git commit` + `git push`.
4. The Pull Request automatically re-runs CI → **TURNS GREEN ✅**!
5. You click **Merge Pull Request** into `main` → `main` CD pipeline runs and packages the new release zip!

---

## Before Class (Already Prepared or Re-Run Anytime)
Ensure branch `demo/live-bugfix-pr` is pushed to GitHub alongside `main`:
```bash
# If you ever need to recreate the buggy branch cleanly:
./activities/07-day2-live-bugfix-ci-merge/prepare_buggy_branch.sh

# Push both main and the buggy PR branch to GitHub:
git push -u origin main demo/live-bugfix-pr
```
Then on GitHub, open a **Pull Request** from `demo/live-bugfix-pr` → `main` right before or during Block 2.2!

---

## Live Stage Steps (Follow in Order!)

### Step 1: Show the Failing PR on GitHub
- Open the PR (`demo/live-bugfix-pr` → `main`) on the projector.
- Point out the **Red ❌**: *"GitHub Actions ran `pytest` automatically and caught a bug before it could ruin `main`!"*
- Click into the failing CI job log and read:
  `FAILED tests/test_engine.py::test_stats_win_rate_is_zero_before_any_predictions - ZeroDivisionError: division by zero`

### Step 2: Reproduce the Bug Locally
Switch to the buggy branch in your terminal:
```bash
git checkout demo/live-bugfix-pr
python3 -c "from coin_toss.engine import GameStats; print(GameStats().win_rate())"
```
Watch `ZeroDivisionError: division by zero` crash live! (Or run `python3 -m coin_toss.web` and visit `/api/stats` before any tosses—the server crashes with `ZeroDivisionError`!)

### Step 3: Provide the Fix On the Fly!
Open `coin_toss/engine.py` around `GameStats.win_rate()` and restore the zero guard live in front of students (see [fix_reference.md](fix_reference.md)):
```python
    def win_rate(self) -> float:
        """Return win percentage (0.0 to 100.0), returning 0.0 if no predictions made."""
        if self.predictions == 0:
            return 0.0
        return round((self.wins / self.predictions) * 100, 2)
```

### Step 4: Verify Locally, Commit & Push!
```bash
.venv/bin/ruff check .
.venv/bin/pytest --junitxml=reports/junit.xml --cov=coin_toss --cov-report=term-missing --cov-fail-under=80

git add coin_toss/engine.py
git commit -m "fix(engine): guard against ZeroDivisionError when predictions is 0"
git push
```

### Step 5: Watch CI Turn Green & Merge!
1. Refresh the Pull Request on GitHub → watch the **GitHub Actions** workflow run automatically and switch from **Red ❌** to **Green ✅**!
2. Click **Merge pull request** → **Confirm merge**!
3. Click the **Actions** tab on `main` → show Step 7 & 8 packaging `toss-the-coin-release.zip` (**Continuous Delivery!**).
4. Switch your local terminal back to `main` and pull:
   ```bash
   git checkout main && git pull
   ```
