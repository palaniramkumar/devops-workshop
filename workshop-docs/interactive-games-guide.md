# Interactive Classroom Games & Quiz Playbook

Designed for college students with **zero DevOps background**—requires no extra software beyond the demo app and optional sticky notes/paper!

---

## Workshop Team Leaderboard (Keep Visible on Whiteboard / Slide)

Divide the room into **4 to 6 Teams** (e.g., *Team Heads*, *Team Tails*, *Team Pipeline*, *Team Jenkins*, *Team Mock*, *Team Refactor*). Track scores across both days:

| Activity / Badge | Points |
| :--- | :--- |
| Found a unique Bug Bounty in Game 1 | **+100 pts** |
| Per valid Code Smell spotted in Game 2A | **+25 pts** |
| Turned a red coverage line green in Game 2B | **+50 pts** |
| Survived the Human CI/CD Pipeline round in Game 3 | **+100 pts** |
| **Green on First Push** (Overnight Lab PR passes CI immediately) | **+100 pts** |
| **Pipeline Rescuer** (Fixed a failing CI PR live or overnight) | **+75 pts** |
| **Eagle-Eye Reviewer** (Caught a bug/missing edge case in peer PR) | **+50 pts** |
| Correct Rapid-Fire Quiz answer | **+25 pts** |

---

## Game 1: Rigged Coin Bug Bounty (Day 1 — Session 1.1, 10 mins)
**Goal:** Let students experience why manual testing is slow and unpredictable.

**Setup:**
Run `DEMO_BUGS=1 python3 -m coin_toss.web` and open `http://127.0.0.1:8000` on the projector.

**Rules:**
1. Tell students: *"Our junior dev built Toss the Coin v0.1-beta in 15 minutes and says 'It works on my machine!' There are **3 hidden bugs**. You have 3 minutes to call out inputs/actions for me to click on screen!"*
2. Teams raise hands and shout test ideas:
   - *"Try typing lowercase `heads`!"* → **BUG #1 triggered (100 pts!)**
   - *"Win once, then lose once and look at the streak!"* → **BUG #2 triggered (100 pts!)**
   - *"Try flipping `0` times!"* → **BUG #3 (`500 ZeroDivisionError`) triggered (100 pts!)**
3. **Debrief:** *"50 smart engineers took 3 minutes to find 3 bugs. Next, we'll make Python catch all 3 in 0.04 seconds."*

---

## Game 2A: Code Smell Bingo (Day 1 — Session 1.2, 7 mins)
**Goal:** Spot maintainability & testability problems before refactoring.

**Rules:**
1. Project `coin_toss/legacy.py` on screen.
2. Give teams **60 seconds** to write down every problem they notice.
3. Call on teams round-robin (+25 pts per distinct smell):
   - Global variables (`TOTAL`, `WINS`, `STREAK`, `HISTORY`)
   - Hardcoded `random.randint(0, 1)` (untestable!)
   - `print()` inside game logic (coupled to terminal)
   - Copy-pasted `if/elif` blocks for Heads and Tails
   - Magic numbers (`10`, `50`, `3`)
   - Bad input (`"banana"`) silently treated as a loss instead of raising an error!

---

## Game 2B: Coverage Hunter (Day 1 — Session 1.4, 8 mins)
**Goal:** Understand branch coverage visually via `htmlcov/index.html`.

**Rules:**
1. Temporarily comment out 2 edge-case tests in `tests/test_engine.py` (e.g., `GameStats().win_rate()` at 0 predictions and `toss_many(0)`), then run:
   ```bash
   pytest --cov=coin_toss --cov-report=html
   ```
2. Project the red/yellow uncovered lines in `htmlcov/engine_py.html`.
3. Ask teams: *"Give me ONE input or test scenario that executes that exact red line!"*
4. First team to name the exact edge case gets **+50 pts**, then uncomment the test and watch the line turn green!

---

## Game 3: The Human CI/CD Pipeline (Day 2 — Session 2.1, 15 mins)
**Goal:** Make Git, Linting, JUnit, Coverage Gates, and Jenkins unforgettable with zero laptops!

**Setup:**
Pick **6 volunteers** to stand in a row facing the class. Write their role on an A4 sheet/sticky note they hold up:
1. **Developer** (holds a marker & sticky notes)
2. **Git / Source Control**
3. **Linter (`ruff`)**
4. **Unit Test Runner (`pytest` / `JUnit`)**
5. **Coverage Gate (`>= 80%`)**
6. **Jenkins Deployer (`PROD`)**

### Round 1 — "The Old Way (No DevOps)" (3 mins)
- Developer writes a sticky note: `toss(0) -> 100/0` and hands it **straight** to the Jenkins Deployer (skipping everyone!).
- Deployer reads it aloud and yells: **"PRODUCTION CRASHED! ZERO DIVISION ERROR!"**
- Class laughs—explain *"That's what happens when you deploy without CI gates!"*

### Round 2 — "Live CI Pipeline Speedrun" (8 mins)
Give the Developer **3 prepared Code Cards** (pass them down the line one by one; each station takes 2 seconds to inspect and either shout **"PASS!"** or **"BUILD FAILED — REJECT!"**):

| Card | What's Written on the Sticky Note | Expected Station Result |
| :--- | :--- | :--- |
| **Card A (Messy Style)** | `def add(a,b):return a+b` + `import unused_os` | **Linter** shouts: *"FAIL! Unused import & ugly spacing!"* (Stopped early = **Fail Fast**!) |
| **Card B (No Tests)** | Clean code `streak_bonus(5)` — **no test sticky note attached** | Git: PASS → Linter: PASS → JUnit: PASS → **Coverage Gate** shouts: *"FAIL! Coverage 40% < 80%!"* |
| **Card C (Production Ready)** | Clean code + Test card (`assert streak_bonus(5) == 50`) | Git: PASS → Linter: PASS → JUnit: PASS → Coverage: PASS → **Jenkins Deployer** stamps: **"DEPLOYED v1.1!"** |

**Debrief:** Ask the audience: *"Notice how Card A never even wasted time reaching Testing or Production? That's **Fail Fast** in CI!"*

---

## Game 4: Rapid-Fire Exam Quiz (`26MCPC504` Modules 4 & 5)
Run 5 questions at the end of Day 1 and 5 questions at the end of Day 2 (+25 pts per team answer).

### Day 1 Questions (Testing & Refactoring)
1. **Q:** *Why did calling `random.choice` directly inside `CoinTosser` cause a problem for unit tests?*
   - **A:** It creates non-deterministic (**flaky**) tests. Fix via Dependency Injection or **Mocking**.
2. **Q:** *What are the 3 steps of TDD?*
   - **A:** **Red** (write failing test) → **Green** (minimal code to pass) → **Refactor** (clean up without changing behavior).
3. **Q:** *Name 2 code smells we found in `legacy.py`.*
   - **A:** Any two of: global mutable state, tight coupling to `random`/`print`, duplicated logic, magic numbers, missing validation.
4. **Q:** *In `unittest.mock`, how do we simulate an external API crashing with a timeout?*
   - **A:** `mock_client.method.side_effect = TimeoutError(...)` (Mockito equivalent: `when(...).thenThrow(...)`).
5. **Q:** *If a file has 100% line coverage, does that guarantee it has zero bugs?*
   - **A:** No! Coverage measures execution, not assertion quality or missing edge cases/requirements.

### Day 2 Questions (DevOps, Git, JUnit & Jenkins)
6. **Q:** *Why shouldn't developers push directly to `main`?*
   - **A:** Direct pushes bypass code review and automated CI checks, risking broken builds for the whole team. Use feature branches + Pull Requests.
7. **Q:** *What file format does `pytest --junitxml=reports/junit.xml` produce so Jenkins can graph test history?*
   - **A:** **JUnit XML** (consumed by the Jenkins **JUnit Plugin**).
8. **Q:** *In Jenkins' `$JENKINS_HOME` filesystem layout, what is the difference between `jobs/<name>/builds/` and `workspace/<name>/`?*
   - **A:** `workspace/` holds the active checked-out source code, while `builds/` stores historical logs, metadata, `junitResult.xml`, and archived artifacts per build number.
9. **Q:** *In the Testing Pyramid, which test type should we have the MOST of, and why?*
   - **A:** **Unit tests**, because they run in milliseconds, isolate bugs precisely, and cost very little to maintain compared to slow E2E tests.
10. **Q:** *What is the difference between Continuous Integration (CI) and Continuous Delivery (CD)?*
    - **A:** **CI** automatically builds, lints, and tests code on every commit/PR; **CD** ensures every passing build produces a deployable, release-ready artifact automatically.

> **Phone Quiz Option:** Import [quiz-kahoot-import.csv](quiz-kahoot-import.csv) into **Kahoot** or **Quizizz** so every student answers on their phone with shuffled question/answer order!

---

## Game 5: Sabotage & Rescue (Optional 15-Min Day 2 Team Exchange)
**Goal:** Teach adversarial edge-case testing & AST verification in a fun peer challenge.

1. Pair up two teams (**Team A** and **Team B**).
2. Team A picks one of Team B's functions in `coin_toss/challenges/` and secretly introduces **1 subtle bug** (without changing the function name!).
3. Team B has **5 minutes** to write a new `pytest` test that **catches Team A's sabotage** (**+75 Pipeline Rescuer** points!).
4. Run the instructor PR verifier (`python3 tools/verify_workshop.py`) on projector to show verified CI status + **AST Structural Clone Detection** across all student PRs!
   *(Instructor Note: If GitHub shows **"Approve and run"** on first-time contributor fork PRs, click it live or configure **Settings → Actions → General → Fork pull request workflows** before Day 2.)*
