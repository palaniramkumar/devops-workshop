# 2-Day Workshop Agenda — Modern Software Engineering (`26MCPC504`)

- **Audience:** College students with **zero prior DevOps experience**
- **Format:** 2 half-days (**3.5 hours / day** = 7 hours total)
- **Demo Project:** **Toss the Coin** (`coin_toss/`)
- **Syllabus Alignment:** Focus on **Module 4 (Software Testing & Refactoring)** & **Module 5 (DevOps & Automation Testing)**, bridging **Modules 1–3** (User Stories, Coupling/Cohesion, Dependency Injection, A/B Testing).

---

## Day 1: From Buggy Code to Bulletproof Tests (3.5 Hours)

| Time | Block | Duration | Topic & Syllabus Link | Activity / Demo / Game |
| :--- | :--- | :--- | :--- | :--- |
| 0:00 – 0:30 | **1.1** | 30 min | **The Software Story & Manual Testing Pitfalls** *(Modules 1, 3, 5)* | Introduce user story ("Fair Coin Toss Game"). Launch `DEMO_BUGS=1` Web UI. **Game 1: Rigged Coin Bug Bounty** — teams shout inputs to expose 3 planted bugs! |
| 0:30 – 1:10 | **1.2** | 40 min | **Code Smells, Testability & Refactoring** *(Module 4, CO4)* | Open `coin_toss/legacy.py`. **Game 2A: Code Smell Bingo** (60s team sprint). Contrast `legacy.py` vs refactored `engine.py` (Cohesion, Dependency Injection). |
| 1:10 – 2:00 | **1.3** | 50 min | **Unit Testing, Flaky Randomness, JUnit & TDD** *(Modules 4 & 5, CO4–CO5)* | Show why unmocked `random` causes a **flaky test**! Introduce `pytest` + **JUnit 5 ↔ pytest** translation + JUnit XML output (`--junitxml`). Live **TDD Red-Green-Refactor** (`test_tdd_demo.py`). |
| 2:00 – 2:15 | — | 15 min | **Break** | Informal Q&A / stretch break |
| 2:15 – 3:00 | **1.4** | 45 min | **Mocking External APIs & Test Coverage** *(Modules 4 & 5, CO4–CO5)* | Demo `FairnessAuditClient` + `unittest.mock` (`Mock`, `patch`, `TimeoutError` simulation). Run `pytest-cov` → **Game 2B: Coverage Hunter** (students turn red `htmlcov` lines green!). |
| 3:00 – 3:30 | **1.5** | 30 min | **Integration/E2E Tests & Team Lab Kickoff** *(Modules 4 & 5)* | Run `test_api_e2e.py` against live HTTP server (Testing Pyramid). 5-question rapid quiz. Form teams (2–4) & assign **Overnight Team Lab Workbook** (`team-lab-assignment.md`). |

---

## Day 2: Git Collaboration, CI/CD Pipelines & Jenkins (3.5 Hours)

| Time | Block | Duration | Topic & Syllabus Link | Activity / Demo / Game |
| :--- | :--- | :--- | :--- | :--- |
| 0:00 – 0:40 | **2.1** | 40 min | **What is DevOps? SCM & Issue Tracking** *(Module 5, CO5)* | **"It works on my machine!"** skit → **Game 3: The Human CI/CD Pipeline** (6–7 volunteers act out Dev, Git, Linter, JUnit, Coverage Gate, Jenkins). Demo GitHub Issues & `main` → feature branch → PR flow. |
| 0:40 – 1:25 | **2.2** | 45 min | **Continuous Integration with GitHub Actions** *(Module 5, CO5)* | Walk through `.github/workflows/ci.yml`. Intentionally break a test and drop coverage `< 80%` on a live PR → watch CI turn **Red** and protect `main`, then push fix → **Green**! |
| 1:25 – 1:40 | — | 15 min | **Break** | Teams finalize/push overnight lab PRs if needed |
| 1:40 – 2:30 | **2.3** | 50 min | **Jenkins Build Server, Plugins & Filesystem** *(Module 5, CO5)* | Run local Jenkins + `Jenkinsfile`. Tour installed plugins (`Git`, `Pipeline`, `JUnit`, `HTML Publisher`) and inspect `$JENKINS_HOME` (`jobs/`, `builds/`, `workspace/`, `junitResult.xml`) live on projector. |
| 2:30 – 3:15 | **2.4** | 45 min | **Game 4: Break vs Save the Build (Team PR Showcase & CD)** *(Module 5, CO5)* | Live review of student teams' overnight lab Pull Requests! Peer review checklist, **Workshop Leaderboard** points, merge green PRs to `main`, download CD release zip, final 5-question exam quiz & wrap-up. |

---

## Course Outcomes (`26MCPC504`) Coverage Check

- **CO1 (Agile / MVP / A/B Testing):** Covered via User Story MVP scoping in Block 1.1 and feature flags (`DEMO_BUGS` / A/B coin bias) in Block 1.1 & Team Lab Track 2.
- **CO2 (Design Principles & Coupling/Cohesion):** Demonstrated directly by refactoring `legacy.py` (tightly coupled global state) into `CoinTosser` + `GameStats` (high cohesion, Dependency Injection).
- **CO3 (Architecture & Interfaces):** Layered separation (`web.py` HTTP layer → `engine.py` domain → `audit.py` external adapter via `Protocol`).
- **CO4 (Testing & Refactoring):** Code smells, manual vs automated testing, TDD, Unit/Integration/E2E tests, Mocking, and Branch Coverage.
- **CO5 (DevOps, SCM, Jenkins, JUnit, CI/CD):** Git branches/PRs, Issue Tracking, GitHub Actions, Jenkins server/plugins/`$JENKINS_HOME` filesystem layout, JUnit XML reports, and Release Packaging.
