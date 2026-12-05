# Overnight / Day 2 Team Lab Assignment — "Toss the Coin"

**Work in Teams of 2–4 Students** | **Due Before Day 2 Session 2.4**  
**Goal:** Build one clean feature for the **Toss the Coin** app using **TDD, Unit Testing, Mocking, Code Coverage (>= 85%), Issue Tracking, and a GitHub Pull Request**—so GitHub Actions & Jenkins verify your team's work live in class!

---

## Step 0: Setup (Choose the Easiest Option for You!)

### Option A: 1-Click GitHub Codespaces (Easiest — Zero Local Install!)
1. Click **Fork** at the top-right of `https://github.com/palaniramkumar/devops-workshop`.
2. On **your fork**, click the green **`<> Code` → Codespaces → Create codespace on main** button!
3. After ~30 seconds, VS Code opens in your browser with Python 3.12, `pytest`, and `ruff` ready—just run:
   ```bash
   pytest
   ```

### Option B: Fork & Clone Locally (If you have Python 3 + Git)
1. Click **Fork** at the top-right of `https://github.com/palaniramkumar/devops-workshop` (creates `<YOUR_USERNAME>/devops-workshop` under **your own** GitHub account!).
2. Clone **your fork** and verify tests pass:
```bash
git clone https://github.com/<YOUR_GITHUB_USERNAME>/devops-workshop.git
cd devops-workshop
python3 -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest
```

### Option C: Browser-Only Quick Edit (No Terminal Needed!)
No Codespaces quota or local Python? No problem!
1. Click **Fork** on `https://github.com/palaniramkumar/devops-workshop` in your browser.
2. On **your fork**, click **Add file → Create new file** (or press `.` to open GitHub's web editor).
3. Create your file under `coin_toss/challenges/` and your test under `tests/`, commit to a **new branch**, and click **Contribute → Open Pull Request** back to **`palaniramkumar/devops-workshop` (`main`)**—GitHub Actions will run `ruff` and `pytest`!

---

## Step 1: Claim a GitHub Issue (Module 5 — Issue Tracking)
1. Go to the repository's **Issues** tab → **New Issue** → choose **Team Lab Task**.
2. Title it `[TEAM-<yourname>] Implement <Track Name>` and note your team members.
3. Remember your Issue number (e.g., `#4`)—you will link it in your Pull Request!

---

## Step 2: Pick ONE Team Feature Track (Zero Merge Conflicts!)

Create your code inside **`coin_toss/challenges/<track_file>.py`** and tests inside **`tests/test_<track_file>.py`** so different teams never overwrite each other's files!

### Track 1 — Best-of-N Series (`coin_toss/challenges/series.py`)
Implement `play_best_of(rounds: int, guesses: list[str], selector=None) -> dict`:
- `rounds` must be an odd positive integer (`3`, `5`, `7`, ...); raise `ValueError` for even/zero/negative numbers.
- Stop early as soon as one side reaches majority (`rounds // 2 + 1` wins), OR play through `guesses`!
- Return `{"winner": "PLAYER" | "COIN", "player_wins": int, "coin_wins": int, "rounds_played": int}`.
- **Mocking requirement:** Inject `selector` (or mock `random.choice`) in tests to verify both an early 2-0 Player sweep and a 2-1 Coin victory!

### Track 2 — Weighted / Biased Coin (`coin_toss/challenges/weighted.py`) *(A/B Testing Tie-in!)*
Implement `weighted_toss(heads_probability: float, rng_value: float | None = None) -> str`:
- Validate `0.0 <= heads_probability <= 1.0`; raise `ValueError` otherwise.
- Return `"HEADS"` if random roll `< heads_probability`, else `"TAILS"`.
- **Mocking requirement:** Mock `random.random` (or inject `rng_value`) to test boundary probabilities (`0.0`, `1.0`, `0.7` with roll `0.69` vs `0.70`).

### Track 3 — Streak Combo Scorer (`coin_toss/challenges/scoring.py`)
Implement `calculate_round_points(won: bool, current_streak: int, multiplier: int = 1) -> int`:
- Raise `ValueError` if `current_streak < 0` or `multiplier < 1`.
- If `won` is `False`, return `0`.
- Base win = `10` pts; streak `>= 3` adds `+15` bonus; streak `>= 5` adds `+40` bonus; multiply total by `multiplier`.
- **Testing requirement:** Use `@pytest.mark.parametrize` to cover all streak tiers and error cases.

### Track 4 — Run-Length & Fairness Analyzer (`coin_toss/challenges/analyzer.py`)
Implement `analyze_history(outcomes: list[str]) -> dict`:
- Validate every item is `"HEADS"` or `"TAILS"` (case-insensitive via `normalize_choice`); raise `ValueError` on invalid items.
- Handle empty list `[]` safely (all zeros, `fairness_diff: 0.0`).
- Return `{"total": int, "longest_heads_run": int, "longest_tails_run": int, "heads_pct": float}`.
- **Testing requirement:** Achieve **>= 90% branch coverage** on `analyzer.py`.

### Track 5 — Player Rank Badge (`coin_toss/challenges/ranking.py`)
Implement `assign_player_rank(wins: int, total_games: int) -> str`:
- Raise `ValueError` if `wins < 0`, `total_games < 0`, or `wins > total_games`.
- If `total_games < 5`: return `"Unranked"` (minimum games guard!).
- Otherwise compute win rate: `>= 75%` → `"Coin Master"`, `>= 55%` → `"Pro"`, `>= 40%` → `"Lucky"`, `< 40%` → `"Rookie"`.
- **Testing requirement:** Test every rank boundary (`39.9%`, `40.0%`, `55.0%`, `75.0%`) and invalid inputs!

---

## Step 3: Code Smell Check & Local Verification

1. Also write a quick 2-line comment in your PR description naming **2 Code Smells** you spotted in `coin_toss/legacy.py`.
2. Run lint, tests, JUnit XML, and coverage locally:
   ```bash
   ruff check .
   pytest --junitxml=reports/junit.xml --cov=coin_toss --cov-report=term-missing --cov-fail-under=80
   ```
3. Check that your new module has **>= 85% coverage** in the terminal output!

---

## Step 4: Push to Your Fork, Show Red→Green Commits & Open Pull Request

> **Originality & Proof-of-Work Rule:** Write your team's own code! On Day 2, the instructor runs an **AST Structural Clone Detector** (`tools/verify_workshop.py`) across all Pull Requests—renaming variables or deleting comments won't hide copied code! Make at least **2 commits** (Commit 1: initial test/stub, Commit 2: passing fix & coverage).

```bash
git checkout -b team-<yourname>/<track>
git add coin_toss/challenges/<file>.py tests/test_<file>.py
git commit -m "feat(<track>): add <feature> with unit tests"
git push -u origin team-<yourname>/<track>
```

Open a **Pull Request** on GitHub from **your fork's branch** targeting **`palaniramkumar/devops-workshop` (`main`)** and include `Closes #<issue-number>` in the PR description!

---

## Bonus Challenge (+75 "Pipeline Rescuer" Leaderboard Points!)
Want to see CI protect `main`?
1. First commit your feature **with an unused import or missing edge-case test** and push → watch GitHub Actions turn **Red**!
2. Screenshot or note the error, fix it in a second commit, push again → watch your PR turn **Green**!

---

## Day 2 Peer Review Checklist (For Reviewing Another Team's PR)
When reviewing another team on Day 2, earn **+50 Eagle-Eye Reviewer** points by checking:
- [ ] Are function names clear and docstrings present?
- [ ] Are invalid inputs (`-1`, `""`, out-of-range values) rejected with `ValueError`?
- [ ] Are tests **deterministic** (no flaky unmocked randomness)?
- [ ] Did `ruff` and `pytest` (with `>= 80%` coverage) pass in GitHub Actions?
