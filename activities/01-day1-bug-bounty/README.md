# Activity 01 (Day 1): Rigged Coin Bug Bounty

**Duration:** ~30 mins (Block 1.1)  
**Syllabus Link:** Modules 1, 3, & 5 — User Stories, MVP, Manual Testing vs Automation

---

## What You Will Show
Students play **Toss the Coin** in the browser (`DEMO_BUGS=1`) and hunt for **3 planted bugs** using manual testing before learning how automated tests catch them in milliseconds.

## Step-by-Step Instructions
1. Launch the buggy demo version of the app:
   ```bash
   ./activities/01-day1-bug-bounty/run_buggy_app.sh
   ```
   *(Or run `DEMO_BUGS=1 python3 -m coin_toss.web` from repo root.)*
2. Open [http://127.0.0.1:8000](http://127.0.0.1:8000) — point out the red **`v0.1-beta (Untested!)`** badge.
3. Give teams **3 minutes** to call out inputs to break the app (+100 Bug Bounty points per bug):
   - **Bug #1 (Case Sensitivity):** Type lowercase `heads` in *Custom guess* → `HTTP 400: BUG #1`
   - **Bug #2 (Streak Reset):** Win once, then lose once → `Streak` stays `1` instead of resetting to `0`!
   - **Bug #3 (Batch Crash):** Enter `0` in *Flip N Times* → `HTTP 500: ZeroDivisionError`!
4. Stop the server (`Ctrl+C`) and run the automated E2E test to contrast manual speed vs automated speed:
   ```bash
   .venv/bin/pytest tests/test_api_e2e.py
   ```
