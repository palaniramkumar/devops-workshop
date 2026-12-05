# 2-Day Workshop Slide Deck & Presenter Guide (`26MCPC504`)

> **Tip:** Open [slides.html](slides.html) in Chrome/Safari for the full-screen interactive projector deck (press `←`/`→` to navigate, `N` to show/hide **Presenter Notes**, `F` for fullscreen), and [scoreboard.html](scoreboard.html) in a second tab for live team scoring!

---

## Essential Workshop Links (Keep Open in Browser Tabs)
- **Live Deployed Coin Toss App (Render.com):** https://toss-the-coin-workshop.onrender.com/
- **Workshop Student Portal (GitHub Pages):** https://palaniramkumar.github.io/devops-workshop/
- **GitHub Repository:** https://github.com/palaniramkumar/devops-workshop
- **GitHub Issues:** https://github.com/palaniramkumar/devops-workshop/issues
- **GitHub Actions (CI/CD):** https://github.com/palaniramkumar/devops-workshop/actions
- **GitHub Pull Requests:** https://github.com/palaniramkumar/devops-workshop/pulls
- **Local Coin Toss Web App:** http://127.0.0.1:8000 (`python3 -m coin_toss.web` or `DEMO_BUGS=1 python3 -m coin_toss.web`)
- **Local Jenkins Server:** http://127.0.0.1:8080 (`admin` / `admin`)
- **Syllabus Links (`26MCPC504`):**
  - SWEBOK: https://www.computer.org/education/bodies-of-knowledge/software-engineering
  - DevOps Roadmap: https://roadmap.sh/devops
  - Official Git Docs: https://git-scm.com/docs

---

## Slide 1: Welcome & Workshop Links
- **Day 1:** User Story → Toss the Coin App → Bug Bounty → Code Smells & Refactoring → Unit Tests, JUnit ↔ `pytest`, TDD → Mocking & Coverage.
- **Day 2:** Human CI/CD Pipeline Game → Git Branches & Issues → Live Bug → Red CI → Fix → Push → Merge → Jenkins & `$JENKINS_HOME` → Team PR Showcase.
- **Question to Students:** *"Has your code ever worked perfectly on your laptop and crashed on your friend's or professor's laptop during viva?"*
  - **Answer:** That gap ("works on my machine" vs "works everywhere automatically") is why Automated Testing & DevOps exist.
> **Presenter Notes (0:00–0:05):** Welcome students warmly! Ask who has heard "DevOps" or "CI/CD" before (expect few hands). Keep the GitHub URL visible so students can bookmark it, and keep `scoreboard.html` open in another tab.

---

## Slide 2: Agile User Story, MVP & Toss the Coin App *(Modules 1 & 3)*
- **User Story:** *"As a player, I want to predict Heads or Tails, track my win streak, and see my win percentage so I can compete with friends."*
- **MVP:** Web UI + JSON REST API (`/api/toss`, `/api/stats`, `/health`), single flip & batch flip (`Flip N Times`), plus A/B testing readiness.
- **Data Model (`GameStats`):** `total`, `heads`, `tails`, `predictions`, `wins`, `current_streak`, `best_streak`, `win_rate`.
- **Question to Students:** *"Look at `win_rate = wins / predictions`: what happens if `predictions == 0` when a brand-new user opens the app?"*
  - **Answer:** `0 / 0` raises `ZeroDivisionError` unless guarded!
> **Presenter Notes (0:05–0:15):** Tie Module 1 (User Stories, MVP, A/B Testing) to our simple app. Explain why we start small instead of building an overly complex app.

---

## Slide 3: Activity 01 — Game 1: Rigged Coin Bug Bounty *(Module 5)*
- **What We Are Doing Now:** Launch `./activities/01-day1-bug-bounty/run_buggy_app.sh` (`DEMO_BUGS=1`) and open http://127.0.0.1:8000 (`v0.1-beta (Untested!)`). Teams get 3 minutes to break it (**+100 pts per bug**).
- **3 Planted Bugs:**
  1. Lowercase `heads` in Custom Guess → HTTP 400 crash
  2. Win once, lose once → Streak stays `1` instead of `0`
  3. Batch Count `0` → HTTP 500 `ZeroDivisionError`
- **Question to Students:** *"50 people just spent 3 minutes finding 3 bugs manually. Should we repeat those manual clicks after every 1-line edit tomorrow?"*
  - **Answer:** No—manual regression doesn't scale! `pytest tests/test_api_e2e.py` checks all 3 rules in `< 0.5s`.
> **Presenter Notes (0:15–0:30):** Point out the red `v0.1-beta (Untested!)` badge, award points live on `scoreboard.html`, then stop the server and run `pytest tests/test_api_e2e.py` to contrast manual vs automated speed.

---

## Slide 4: Activity 02 — Code Smells & Refactoring *(Module 4)*
- **What We Are Doing Now (Game 2A: Code Smell Bingo):** Project `coin_toss/legacy.py` for 60s (**+25 pts per smell**), then run `python3 activities/02-day1-code-smells-refactoring/demo_legacy_smells.py` and compare with `coin_toss/engine.py`.
- **Smells Fixed:** Global mutable state → `GameStats`, hardcoded `random.randint` → injectable `selector`, `print()` → pure `dict` returns, duplicated branches → `normalize_choice()`, silent `"banana"` failure → `ValueError`.
- **Question to Students:** *"What is the golden rule of Refactoring—does refactoring add new features?"*
  - **Answer:** No! Refactoring improves internal structure without changing external behavior.
> **Presenter Notes (0:30–1:10):** Emphasize that `legacy.py` is hard to test *because* randomness and global state are glued together—clean architecture comes before easy testing.

---

## Slide 5: Activity 03 — Unit Testing & Flaky Randomness *(Modules 4 & 5)*
- **What We Are Doing Now:** Run `python3 activities/03-day1-unit-tests-tdd/demo_flaky_test.py`, then inspect `tests/test_engine.py`.
- **Flaky Test vs Dependency Injection & AAA:** Unmocked `random.choice` passes/fails randomly; using **Arrange–Act–Assert (AAA)** with `CoinTosser(selector=lambda _: "HEADS")` makes tests 100% deterministic.
- **Question to Students:** *"If a CI pipeline fails randomly 1 out of 5 runs due to an unmocked random test, what will developers eventually do?"*
  - **Answer:** They ignore red builds ("just the flaky test again!") and real bugs slip into production.
> **Presenter Notes (1:10–1:30):** Students watch `demo_flaky_test.py` print alternating PASS/FAIL runs—this visual makes Dependency Injection click immediately.

---

## Slide 6: Exam Bridge — `pytest` ↔ Java `JUnit 5` & JUnit XML *(Module 5)*
- **What We Are Doing Now:** Run `.venv/bin/pytest tests/test_engine.py --junitxml=reports/junit.xml && cat reports/junit.xml`.
- **1-to-1 Translation:** `def test_*()` ↔ `@Test`, `assert` ↔ `assertEquals`, `pytest.raises` ↔ `assertThrows`, `@pytest.mark.parametrize` ↔ `@ParameterizedTest`, `Mock()` ↔ `Mockito.mock()`, `--junitxml` ↔ Surefire XML.
- **Question to Students:** *"Why can Jenkins' JUnit Plugin graph Python tests even though JUnit is a Java framework?"*
  - **Answer:** JUnit XML became the universal test-report standard across languages!
> **Presenter Notes (1:30–1:45):** Highlight that this table maps directly to `26MCPC504` Module 5 exam questions on JUnit, Mocking, and Coverage.

---

## Slide 7: Live TDD — Red → Green → Refactor *(Module 4)*
- **What We Are Doing Now:** Uncomment `streak_bonus` tests in `tests/test_tdd_demo.py` → run `pytest` (**RED**) → add `streak_bonus()` in `coin_toss/engine.py` (backup in `activities/03-day1-unit-tests-tdd/tdd_solution_snippet.py`) → run `pytest` (**GREEN**).
- **Question to Students:** *"Why write the test BEFORE writing the function? Doesn't that feel backwards?"*
  - **Answer:** Writing the test first forces a clean API, catches edge cases early, and proves the test fails when the feature is missing.
> **Presenter Notes (1:45–2:00):** Keep the implementation short and clean, then take a 15-minute break after turning TDD Green.

---

## Slide 8: Activity 04 — Mocking External APIs & Testing Pyramid *(Modules 4 & 5)*
- **What We Are Doing Now:** Run `.venv/bin/pytest tests/test_mocking.py` and trace `Mock` + `side_effect = TimeoutError(...)`.
- **Testing Pyramid & Stubs vs. Mocks:** Stubs return canned values (`lambda _: "HEADS"`); Mocks also verify call interactions (`assert_called_once_with(...)`). Many fast Unit tests (`test_engine.py`) → Mock/Integration tests (`test_mocking.py`) → Few E2E HTTP tests (`test_api_e2e.py`).
- **Question to Students:** *"How can you reliably test how your app handles a 30-second external payment API timeout without a Mock?"*
  - **Answer:** You can't! `Mock(side_effect=TimeoutError)` tests production outages in 1ms.
> **Presenter Notes (2:15–2:35):** Welcome students back from break; use the crash-test dummy analogy for Mocks.

---

## Slide 9: Game 2B — Code Coverage Hunter *(Modules 4 & 5)*
- **What We Are Doing Now:** Run `./activities/04-day1-mocking-coverage/run_coverage_demo.sh` and open `htmlcov/index.html`. Award **+50 pts** per uncovered line students turn green!
- **Concepts:** Line coverage vs Branch coverage (`branch = true`), CI threshold `--cov-fail-under=80` (currently `83.46%`), and why `100% coverage ≠ 0 bugs`.
- **Question to Students:** *"For `if b == 0: raise ZeroDivisionError`, if I only test `divide(10, 2)`, what does branch coverage show?"*
  - **Answer:** Partial branch (yellow/red) until you also test `divide(10, 0)`!
> **Presenter Notes (2:35–3:00):** Temporarily comment out 1–2 edge-case tests in `test_engine.py`, re-run coverage, let teams call out inputs, then uncomment!

---

## Slide 10: Activity 05 — E2E Tests & Day 1 Rapid-Fire Quiz
- **What We Are Doing Now:** Run `.venv/bin/pytest tests/test_api_e2e.py`, then run the 5 Day-1 quiz questions (**+25 pts each**).
- **5 Questions:** (1) Why unmocked `random` causes flaky tests, (2) 3 steps of TDD, (3) 2 smells in `legacy.py`, (4) Simulating timeout with `unittest.mock`, (5) Does 100% coverage guarantee 0 bugs?
> **Presenter Notes (3:00–3:15):** Use `slides.html` `[Reveal All 5 Answers]` after teams answer, and update `scoreboard.html`.

---

## Slide 11: Overnight Team Lab Assignment *(Due Before Day 2 Session 2.4)*
- **What We Are Doing Now:** Form teams of 2–4, **Fork** `https://github.com/palaniramkumar/devops-workshop` onto their own GitHub account, launch **GitHub Codespaces** (`<> Code → Codespaces` — zero local install!) or local `.venv`, build 1 conflict-free track in `coin_toss/challenges/` (`>= 85%` coverage, `>= 2` Red→Green commits), and open a PR back!
- **Anti-Copy Check:** Instructor runs `tools/verify_workshop.py` (AST structural clone detection across all PRs).
> **Presenter Notes (3:15–3:30):** Remind novice students that **GitHub Codespaces** (`.devcontainer/devcontainer.json`) gives them Python 3.12 + `pytest` right in the browser in 30 seconds, and Option C (GitHub web editor) needs zero terminal at all!

---

## Slide 12: Activity 10 — Distributed Architecture (`:8000` → `:8001` & Student Forks) *(Modules 3 & 5)*
- **What We Are Doing Now:** Run `./activities/10-distributed-architecture/run_distributed_demo.sh`, toss as `team-alpha` & `team-beta` on `:8000`, view `http://127.0.0.1:8001/api/leaderboard`, kill Service B to observe `[Audit: offline]` (Fail-Open resilience!), and run `.venv/bin/pytest tests/test_distributed_e2e.py`.
- **Distributed DevOps Parallel:** Every student's GitHub Fork runs CI independently, while `tools/verify_workshop.py` aggregates PRs & AST clones.
- **Question to Students:** *"Why must Service A fail open instead of crashing when Service B goes offline?"*
  - **Answer:** Fault isolation—one non-critical service outage must never take down the primary user experience.
> **Presenter Notes (Day 2 Architecture Tie-in):** Great visual bridge between Module 3 (Microservices & Pub/Sub) and Module 5 (DevOps vs Software Architecture).

---

## Slide 12: Day 2 Kickoff — What is DevOps & Architecture? *(Module 5)*
- **Analogy:** Restaurant Kitchen — Dev (Chefs) + Ops (Managers) connected by automated taste-tests & conveyor belts.
- **DevOps Loop:** Plan (Issues) → Code (Branch) → Lint & Build → Test (JUnit + Coverage) → Package (CD) → Monitor (`/health`).
- **Question to Students:** *"How did refactoring `legacy.py` into modular files on Day 1 help our DevOps pipeline on Day 2?"*
  - **Answer:** Loose coupling enables fast isolated unit tests, quick CI feedback, and safe releases.
> **Presenter Notes (Day 2 0:00–0:15):** Directly covers syllabus topic *DevOps Vs Software Architecture*.

---

## Slide 13: Activity 06 — Game 3: The Human CI/CD Pipeline *(Module 5)*
- **What We Are Doing Now:** 6 volunteers hold role cards (`activities/06-day2-human-pipeline-game/printable_role_cards.md`): Dev → Git → Linter → JUnit Runner → Coverage Gate → Jenkins PROD. Process Cards A (lint fail), B (coverage fail), and C (deployed!).
- **Question to Students:** *"Why did Station 3 (Linter) reject Card A before it ever reached Station 4 (Testing)?"*
  - **Answer:** **Fail Fast!** Cheap fast checks first save pipeline time.
> **Presenter Notes (0:15–0:35):** Always run Round 1 ("no DevOps — hand buggy note straight to PROD") first for laughs before Round 2!

---

## Slide 15: Source Code Management & Issue Tracking *(Module 5)*
- **Branching & Traceability:** Trunk-Based vs. GitFlow branching; full traceability (`Issue → Commit → Build → Test`).
- **Links:** Issues (`https://github.com/palaniramkumar/devops-workshop/issues`), PRs (`.../pulls`), Git Docs (`https://git-scm.com/docs`).
- **Question to Students:** *"What happens if 5 teammates all push directly to `main` without branches or PRs?"*
  - **Answer:** One broken commit breaks everyone's build and puts unverified code on `main`.
> **Presenter Notes (0:35–0:45):** Show `.github/ISSUE_TEMPLATE/team-lab-task.md` on GitHub and explain `Closes #<issue>`.

---

## Slide 15: Activity 07 — Live Bug → Red CI → Fix → Push → Merge! *(Module 5)*
- **What We Are Doing Now:** Open PR `demo/live-bugfix-pr` → `main` on GitHub (Red ❌), reproduce `ZeroDivisionError` locally, fix `win_rate()` live in `coin_toss/engine.py` (`activities/07-day2-live-bugfix-ci-merge/fix_reference.md`), run `pytest`, `git commit && git push`, watch PR turn Green ✅, and Merge!
- **Question to Students:** *"When we push our fix commit, do we need to close and reopen a new Pull Request?"*
  - **Answer:** No—pushing to the same branch automatically re-triggers CI on the existing PR!
> **Presenter Notes (0:45–1:25):** Highlight the GitHub Actions JUnit Summary table on the PR page, then break for 15 minutes after merging.

---

## Slide 17: Activity 08 — Jenkins Server, Controller/Agent & `$JENKINS_HOME` *(Module 5)*
- **What We Are Doing Now:** Explain **Controller / Agent** architecture, open http://127.0.0.1:8080 (`admin` / `admin`), compare `toss-the-coin` (Green) vs `toss-the-coin-bugfix-demo` (Red with 3 JUnit failures!), inspect installed plugins (71 total), and run `./activities/08-day2-jenkins-filesystem/inspect_jenkins_home.sh`.
- **Question to Students:** *"In `$JENKINS_HOME`, what is the difference between `workspace/` and `jobs/<name>/builds/`?"*
  - **Answer:** `workspace/` holds active checked-out code; `builds/` stores historical logs, `junitResult.xml`, and archived artifacts.
> **Presenter Notes (1:40–2:30):** Point out `junitResult.xml` inside `builds/1/`—students connect textbook diagrams to live files on disk.

---

## Slide 18: CI vs. Continuous Delivery vs. Continuous Deployment *(Module 5)*
- **CI:** Every commit/PR runs lint + JUnit + 80% coverage gate.
- **Continuous Delivery:** Passing `main` packages `toss-the-coin-release.zip` ready for release.
- **Continuous Deployment:** Passing `main` auto-deploys live to https://toss-the-coin-workshop.onrender.com/ (`render.yaml` + `/health`).
- **Question to Students:** *"Why package the release zip only on `main` and not on unmerged Pull Requests?"*
  - **Answer:** Only reviewed, green code on `main` should become a release artifact.
> **Presenter Notes (2:30–2:40):** Show the downloadable zip in GitHub Actions or Jenkins Build `#1` archive.

---

## Slide 19: Activity 09 — Game 4: Team PR Showcase & Leaderboard
- **What We Are Doing Now:** Run `python3 tools/verify_workshop.py` → open `reports/workshop-prs.html`, review 3–4 team PRs on GitHub (`.../pulls`), award badges on `scoreboard.html`, and merge green PRs!
> **Presenter Notes (2:40–3:05):** Keep reviews encouraging; if a team's PR is Red, debug the CI log together and award Pipeline Rescuer points when fixed!

---

## Slide 20: Day 2 Rapid-Fire Exam Quiz (`26MCPC504`)
- **Phone Quiz:** Import `workshop-docs/quiz-kahoot-import.csv` into Kahoot/Quizizz OR use these 5 rapid questions (**+25 pts each**): (1) Why protect `main`? (2) Report format for Jenkins (`JUnit XML`), (3) `workspace/` vs `builds/`, (4) Largest layer in Testing Pyramid (`Unit Tests`), (5) Difference between CI and CD.
> **Presenter Notes (3:05–3:12):** Reveal answers on `slides.html` and crown the winning team on `scoreboard.html`!

---

## Slide 21: Wrap-Up, Self-Study Pointers & Syllabus References (`26MCPC504`)
- **Self-Study Exam Pointers:** *DevOps & ITIL* (bridging change governance), *Release Management* (versioned artifacts), *IoT & DevOps* (automated OTA firmware testing/delivery).
- **Live App:** https://toss-the-coin-workshop.onrender.com/ | **Agenda:** https://palaniramkumar.github.io/devops-workshop/agenda.html
- **Student Portal:** https://palaniramkumar.github.io/devops-workshop/
- **Repo:** https://github.com/palaniramkumar/devops-workshop
- **Cheat Sheet:** [student-cheatsheet.md](student-cheatsheet.md)
- **Syllabus Links:** SWEBOK (`https://www.computer.org/education/bodies-of-knowledge/software-engineering`), DevOps Roadmap (`https://roadmap.sh/devops`), Git Docs (`https://git-scm.com/docs`).
> **Presenter Notes (3:12–3:15):** Thank students & faculty! Remember to run `brew services stop jenkins-lts` after packing up.
