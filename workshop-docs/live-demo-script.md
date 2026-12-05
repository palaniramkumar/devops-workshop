# Instructor Live Demo Script (Step-by-Step Runbook)

Keep this file open in a split terminal/tab during the workshop. All commands run from `/Users/ramkumar/Documents/workshop`.

---

## Pre-Workshop Checklist (15 mins before Day 1)
- Follow [instructor-checklist-and-scorecard-guide.md](instructor-checklist-and-scorecard-guide.md) (wake [https://toss-the-coin-workshop.onrender.com/health](https://toss-the-coin-workshop.onrender.com/health), open [slides.html](slides.html) & [scoreboard.html](scoreboard.html), and open the Student Portal `https://palaniramkumar.github.io/devops-workshop/`).
```bash
cd /Users/ramkumar/Documents/workshop
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
pytest   # Confirm all baseline tests pass before class starts!
```
Verify your browser can open `http://127.0.0.1:8000` cleanly.

---

## DAY 1 LIVE DEMOS

### Demo 1.1 — Game 1: Rigged Coin Bug Bounty (10 mins)
Launch the app in **buggy mode**:
```bash
DEMO_BUGS=1 python3 -m coin_toss.web
```
Open `http://127.0.0.1:8000` on the projector. Notice the red badge: **`v0.1-beta (Untested!)`**.
- Invite students to shout inputs! Try:
  1. Clicking **Call HEADS** / **Call TAILS** until they lose after a win → **Bug #2:** Streak doesn't reset to `0`!
  2. Typing `heads` (lowercase) in the custom guess box and clicking **Test Input** → **Bug #1:** `HTTP 400: BUG #1 (Case Sensitivity)`!
  3. Changing Batch Count to `0` and clicking **Flip N Times** → **Bug #3:** `HTTP 500: Server crash: ZeroDivisionError`!
- Stop the server (`Ctrl+C`), switch to clean mode (`python3 -m coin_toss.web`) briefly or run `pytest`:
```bash
pytest tests/test_api_e2e.py
```
**Key Line:** *"Manual clicking took 50 people 5 minutes to catch 3 bugs. `pytest` checks all 3—plus 15 other rules—in less than half a second!"*

---

### Demo 1.2 — Game 2A: Code Smell Bingo & Refactoring (15 mins)
Open `coin_toss/legacy.py` in your editor and project it.
1. Run **Code Smell Bingo** (60 seconds—see `interactive-games-guide.md`).
2. Show `python3 -c` executing `legacy.flip_and_score("invalid")` — point out it silently returns `False` and prints to stdout!
3. Open `coin_toss/engine.py` side-by-side and highlight how refactoring fixed every smell:
   - Global variables → `GameStats` dataclass
   - `random.randint` hardcoded → `selector` injected into `CoinTosser.__init__`
   - `print()` → pure return `dict` (reusable in CLI, Web API, tests!)
   - Bad inputs → `normalize_choice()` raises clean `ValueError`

---

### Demo 1.3 — The "Flaky Test" Aha Moment + TDD Red-Green-Refactor (20 mins)
1. **Live Flaky Test Demo** (run in terminal or scratch snippet):
   ```bash
   python3 -c "from coin_toss.engine import CoinTosser; t = CoinTosser(); print([t.toss() for _ in range(5)])"
   ```
   Ask: *"If I write `assert t.toss() == 'HEADS'`, will CI pass?"* → No, 50% flaky!
   Show `tests/test_engine.py`: `CoinTosser(selector=lambda _sides: HEADS)` → 100% deterministic!

2. **Generate JUnit XML Live:**
   ```bash
   pytest --junitxml=reports/junit.xml
   cat reports/junit.xml
   ```
   Point out `<testsuite tests="..." failures="0" time="...">` — tell students: *"This exact XML file is what Jenkins reads!"*

3. **Live TDD (Red → Green → Refactor):**
   - Open `tests/test_tdd_demo.py` and uncomment the `streak_bonus` tests.
   - Run `pytest tests/test_tdd_demo.py` → **RED** (`ImportError: cannot import name 'streak_bonus'`).
   - Add `streak_bonus(streak: int) -> int` in `coin_toss/engine.py`:
     ```python
     def streak_bonus(streak: int) -> int:
         if streak < 0:
             raise ValueError("Streak cannot be negative")
         if streak == 0:
             return 0
         if streak >= 5:
             return 50
         if streak >= 3:
             return 25
         return 10
     ```
   - Export/verify and run `pytest` → **GREEN**!
   - *(Remember to `git checkout` or commit cleanly before Day 2 depending on whether you want it on `main`.)*

---

### Demo 1.4 — Mocking & Coverage Hunter (20 mins)
1. Open `tests/test_mocking.py` and run:
   ```bash
   pytest tests/test_mocking.py
   ```
   Explain: `Mock()` pretends to be the external `FairnessAuditClient`, and `side_effect = TimeoutError(...)` tests disaster recovery without unplugging Wi-Fi!

2. **Game 2B — Coverage Hunter:**
   ```bash
   pytest --cov=coin_toss --cov-report=term-missing --cov-report=html
   open htmlcov/index.html   # macOS; Linux: xdg-open; Windows: start htmlcov/index.html
   ```
   Point to any yellow/red partial branch lines in `htmlcov/` (or temporarily comment out one test in `test_engine.py`, re-run coverage, and let students guess which test input turns the red line green!).

---

## DAY 2 LIVE DEMOS

### Demo 2.1 — GitHub Issues & Branching Workflow (`activities/06-day2-human-pipeline-game/`) (15 mins)
1. Run **Game 3: The Human CI/CD Pipeline** using `activities/06-day2-human-pipeline-game/printable_role_cards.md`.
2. Show `.github/ISSUE_TEMPLATE/team-lab-task.md` on the GitHub Issues tab.

---

### Demo 2.2 — Live Bug → Red CI → On-the-Fly Fix → Push → Merge (`activities/07-day2-live-bugfix-ci-merge/`) (25 mins)
Use the pre-staged **`demo/live-bugfix-pr`** branch (or recreate it anytime with `./activities/07-day2-live-bugfix-ci-merge/prepare_buggy_branch.sh`):
1. Open `.github/workflows/ci.yml` and walk through each of the 8 steps in plain English.
2. Open the **Pull Request** `demo/live-bugfix-pr` → `main` on GitHub and show the **Red ❌ CI failure** (`ZeroDivisionError: division by zero` in `GameStats.win_rate()`).
3. Reproduce the bug locally (`git checkout demo/live-bugfix-pr`), then fix `win_rate()` **live on the fly** in `coin_toss/engine.py` (see `activities/07-day2-live-bugfix-ci-merge/fix_reference.md`).
4. Verify locally (`ruff check .` & `pytest`), then `git commit` and `git push`.
5. Watch the PR re-run CI and turn **Green ✅**, then click **Merge pull request** into `main` to trigger the CD release zip!

---

### Demo 2.3 — Local Jenkins Walkthrough (`activities/08-day2-jenkins-filesystem/`) (30 mins)
Follow `workshop-docs/jenkins-local-setup.md` to have Jenkins running on `http://localhost:8080`.
1. Open `Jenkinsfile` and compare it side-by-side with `.github/workflows/ci.yml`.
2. Click **Build Now** in Jenkins → view **Stage View** + **Test Result Trend (JUnit Plugin)**.
3. **Show Jenkins Filesystem Layout live in terminal** using the activity helper:
   ```bash
   ./activities/08-day2-jenkins-filesystem/inspect_jenkins_home.sh
   ```
   Students visually connect textbook terms (`JENKINS_HOME`, `plugins/`, `jobs/`, `builds/`, `workspace/`) to real files on disk!

---

### Demo 2.4 — Game 4: Overnight Team Lab PR Showcase (`activities/09-day2-team-pr-showcase/`) (35 mins)
1. Open the GitHub **Pull Requests** tab on the projector.
2. Pick 3–4 student team PRs live:
   - Check GitHub Actions status (Red or Green?).
   - If Red, read the CI log *together as a class* and help the team fix it live (**+75 Pipeline Rescuer points**!).
   - Walk through the **Peer Review Checklist** (`team-lab-assignment.md`).
   - Merge winning PRs into `main`, watch the `push` CI pipeline run and generate `toss-the-coin-release.zip`!
3. Tally the **Workshop Leaderboard** and run the final 5-question rapid-fire quiz (`interactive-games-guide.md`).
