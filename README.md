# Toss the Coin — 2-Day Modern Software Engineering & DevOps Workshop

Welcome to the interactive **2-Day Workshop** aligned with **Modern Software Engineering (`26MCPC504`)**—covering **Module 4 (Software Testing & Refactoring)** and **Module 5 (DevOps & Automation Testing)** using a simple, hands-on **Toss the Coin** Python application.

---

## Quick Start (Zero-Dependency Web App)

You don't need Docker, Maven, or external frameworks to run the app itself:

```bash
# 1. Start the clean v1.0 Web App
python3 -m coin_toss.web

# Or run the Day 1 "Bug Bounty" demo mode (with 3 planted bugs):
DEMO_BUGS=1 python3 -m coin_toss.web
```

Open [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser!

---

## Run Tests, JUnit XML & Code Coverage Locally

```bash
python3 -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Run linter + tests + JUnit XML report + 80% branch coverage gate
ruff check .
pytest --junitxml=reports/junit.xml --cov=coin_toss --cov-report=term-missing --cov-report=html --cov-fail-under=80
```

View the visual line-by-line coverage report by opening `htmlcov/index.html` in your browser!

---

## Repository Structure

```text
├── coin_toss/
│   ├── engine.py          # Clean, testable coin-toss domain logic
│   ├── legacy.py          # Intentionally smelly code for Refactoring demo
│   ├── audit.py           # External client wrapper for Mocking demo
│   ├── web.py             # Built-in HTTP server + JSON API + DEMO_BUGS mode
│   ├── static/index.html  # Interactive coin-toss Web UI
│   └── challenges/        # Conflict-free folder for student team lab PRs
├── tests/
│   ├── test_engine.py     # Deterministic unit & boundary tests (with JUnit 5 notes)
│   ├── test_mocking.py    # Mocking randomness & timeouts via unittest.mock
│   ├── test_api_e2e.py    # Live HTTP End-to-End tests
│   └── test_tdd_demo.py   # Live Red-Green-Refactor TDD starter
├── .github/
│   ├── workflows/ci.yml   # GitHub Actions CI/CD (Lint, Pytest, JUnit XML, 80% Coverage)
│   └── ISSUE_TEMPLATE/    # Issue Tracking template for team labs
├── Jenkinsfile            # Declarative Jenkins Pipeline (JUnit + Coverage + Archive)
├── activities/            # One self-contained folder per Day 1 & Day 2 activity (01-09)
└── workshop-docs/         # Full 2-day curriculum, games, labs & instructor guides
```

---

## Activity-by-Activity Folders (Run in Order!)

| Day | Folder | Activity / Demo |
| :--- | :--- | :--- |
| **Day 1** | [01-day1-bug-bounty](activities/01-day1-bug-bounty/README.md) | Game 1: Launch `DEMO_BUGS=1` Web UI & hunt 3 planted bugs |
| **Day 1** | [02-day1-code-smells-refactoring](activities/02-day1-code-smells-refactoring/README.md) | Game 2A: Code Smell Bingo on `legacy.py` → `engine.py` |
| **Day 1** | [03-day1-unit-tests-tdd](activities/03-day1-unit-tests-tdd/README.md) | Flaky randomness demo, JUnit XML, & Live TDD Red-Green-Refactor |
| **Day 1** | [04-day1-mocking-coverage](activities/04-day1-mocking-coverage/README.md) | Mocking external APIs + Game 2B: Coverage Hunter (`htmlcov`) |
| **Day 1** | [05-day1-e2e-and-team-labs](activities/05-day1-e2e-and-team-labs/README.md) | E2E HTTP tests, Day 1 Quiz & Overnight Team Lab kickoff |
| **Day 2** | [06-day2-human-pipeline-game](activities/06-day2-human-pipeline-game/README.md) | Game 3: The Human CI/CD Pipeline roleplay + printable cards |
| **Day 2** | [07-day2-live-bugfix-ci-merge](activities/07-day2-live-bugfix-ci-merge/README.md) | **Live Bug (`demo/live-bugfix-pr`) → Red CI → On-the-fly Fix → Push → Green → Merge** |
| **Day 2** | [08-day2-jenkins-filesystem](activities/08-day2-jenkins-filesystem/README.md) | Jenkins server, plugins, `Jenkinsfile` & `$JENKINS_HOME` tour |
| **Day 2** | [09-day2-team-pr-showcase](activities/09-day2-team-pr-showcase/README.md) | Game 4: Team Lab PR Showcase, Leaderboard & CD Release |

---

## Workshop Materials Index

| Document | Audience | Purpose |
| :--- | :--- | :--- |
| [Interactive Slide Deck (HTML)](workshop-docs/slides.html) | Instructor & Projector | 20-slide offline deck with links, activities, Q&A toggles & `N` Presenter Notes |
| [Live Team Scoreboard (HTML)](workshop-docs/scoreboard.html) | Instructor | Offline team points tracker for Games 1–4 & Rapid Quizzes |
| [2-Day Agenda](workshop-docs/agenda-2-days.md) | Instructor & Faculty | Minute-by-minute 3.5h/day schedule mapped to `26MCPC504` |
| [Slides & Presenter Notes (MD)](workshop-docs/slides-content.md) | Instructor | Printable/readable Markdown version of all 20 slides & speaker notes |
| [Live Demo Script](workshop-docs/live-demo-script.md) | Instructor | Exact terminal commands, expected outputs & "break-on-purpose" moments |
| [Interactive Games Guide](workshop-docs/interactive-games-guide.md) | Instructor | Rules & printable cards for 4 classroom games + 10-question exam quiz |
| [Overnight Team Lab Workbook](workshop-docs/team-lab-assignment.md) | Students | Day 1→Day 2 team challenge (5 tracks, TDD, Coverage, Git PRs) |
| [Lab Solutions Guide](workshop-docs/lab-solutions-instructor-guide.md) | Instructor | Reference solutions, tests, common student pitfalls & PR rubric |
| [Student Cheat Sheet](workshop-docs/student-cheatsheet.md) | Students | 1-page reference for Git, PRs, pytest/JUnit 5, Mocking & Jenkins |
| [Jenkins Local Setup](workshop-docs/jenkins-local-setup.md) | Instructor | How to run Jenkins locally on macOS & inspect `$JENKINS_HOME` live |
