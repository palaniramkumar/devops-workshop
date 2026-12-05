# Activity 07 (Day 2): Live Bug → CI Failure → On-the-Fly Fix → Push → Merge!

**Duration:** ~45 mins (Block 2.2)  
**Syllabus Link:** Module 5 (`CO5`) — Continuous Integration, Pull Requests, Quality Gates, Continuous Delivery

---

## Goal of This Live Demo
Show students the **full real-world DevOps lifecycle** on stage:
1. A broken feature branch (`demo/live-bugfix-pr`) has a **real bug** in `coin_toss/engine.py`.
2. Opening a Pull Request triggers **GitHub Actions CI** (and **Jenkins** `toss-the-coin-bugfix-demo`) → **CI FAILS (RED ❌)** and blocks the merge!
3. You reproduce the crash locally, **fix it live on the fly**, verify `pytest` locally, and `git push`.
4. Both **GitHub Actions** and **Jenkins** re-run → **TURN GREEN ✅**!
5. You click **Merge Pull Request** into `main` → `main` CD pipeline packages the new release zip, and you verify the merged app!

---

## Before Class (Already Prepared)
Branch `demo/live-bugfix-pr` is already pushed to GitHub alongside `main` (`https://github.com/palaniramkumar/devops-workshop`).
Before Block 2.2, open a **Pull Request** on GitHub from **`demo/live-bugfix-pr` → `main`**.

---

## Live Stage Steps (Follow in Order!)

### Step 1: Show the Failing Pipelines (GitHub Actions & Jenkins)
1. **GitHub PR (`demo/live-bugfix-pr` → `main`):** Point out the **Red ❌** check and click **Summary** to show the **JUnit Test Summary** (`3 Failed` out of `26`) and the error log:
   `FAILED tests/test_engine.py::test_stats_win_rate_is_zero_before_any_predictions - ZeroDivisionError: division by zero`
2. **Local Jenkins (`http://127.0.0.1:8080`):** Show `toss-the-coin-bugfix-demo` Build `#1` (**Red**) alongside `toss-the-coin` (**Green**), and click **Test Result** to show the 3 JUnit failures recorded by Jenkins.

### Step 2: Reproduce the Error Locally
Switch to the buggy branch in your terminal and trigger the exact crash:
```bash
git checkout demo/live-bugfix-pr

# 1. Trigger directly in Python (1 second):
python3 -c "from coin_toss.engine import GameStats; print(GameStats().win_rate())"

# 2. Or reproduce via the Web API (/api/stats crashes on a fresh server):
python3 -m coin_toss.web &
sleep 1
curl -i http://127.0.0.1:8000/api/stats
kill %1
```
Watch `ZeroDivisionError: division by zero` crash live!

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
git push -u origin demo/live-bugfix-pr
```

### Step 5: Re-Run Pipelines, Verify Green & Merge!
1. **Verify GitHub Actions PR:** Refresh the Pull Request → watch **GitHub Actions** re-run automatically and switch from **Red ❌** to **Green ✅** (**JUnit Test Summary**: `26 Passed, 0 Failed`, coverage `>= 80%`).
2. **Verify Jenkins Pipeline:** In `http://127.0.0.1:8080` → `toss-the-coin-bugfix-demo`, click **Build Now** → Build `#2` turns **Green ✅** and Jenkins' **Test Result Trend** graph drops from 3 failures to 0!
3. **Merge into `main`:** On GitHub, click **Merge pull request** → **Confirm merge**.
4. **Verify Continuous Delivery & Live App:**
   - Check the **Actions** tab on `main` (`Steps 8 & 9`) or run **Build Now** on Jenkins `toss-the-coin` (`dist/toss-the-coin-*.zip` archived!).
   - Pull `main` locally and verify the live app:
     ```bash
     git checkout main && git pull
     python3 -m coin_toss.web &
     sleep 1
     curl -s http://127.0.0.1:8000/health && echo ""
     curl -s http://127.0.0.1:8000/api/stats && echo ""
     kill %1
     ```

---

## Rehearsing Before Class? How to Reset Cleanly
If you practice this workflow before the workshop, reset `demo/live-bugfix-pr` back to its buggy state in two commands:
```bash
git checkout main && git pull
./activities/07-day2-live-bugfix-ci-merge/prepare_buggy_branch.sh
git push --force-with-lease origin demo/live-bugfix-pr
```
*(Then close any practice PR on GitHub so you can open a fresh one live on stage.)*
