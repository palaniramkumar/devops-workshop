# Toss the Coin — 2-Day Modern Software Engineering & DevOps Workshop

Welcome to the interactive **2-Day Workshop** aligned with **Modern Software Engineering (`26MCPC504`)**—covering **Module 4 (Software Testing & Refactoring)** and **Module 5 (DevOps & Automation Testing)** using a simple, hands-on **Toss the Coin** Python application.

---

### Live Deployed App (Open on Phone or Browser!)
- **Production Demo (Render.com):** https://toss-the-coin-workshop.onrender.com/ (health check: `/health`)

### Zero-Install Cloud Coding (Novice Students)
Click **Fork** on GitHub, then click **`<> Code` → Codespaces → Create codespace on main** (`.devcontainer/devcontainer.json` installs Python 3.12, `pytest`, and `ruff` automatically!).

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
│   ├── audit_service.py   # Service B: Audit & Distributed Leaderboard Microservice (:8001)
│   ├── web.py             # Service A: HTTP server + JSON API + DEMO_BUGS + AUDIT_URL
│   ├── static/index.html  # Interactive coin-toss Web UI
│   └── challenges/        # Conflict-free folder for student team lab PRs
├── tools/
│   └── verify_workshop.py # GitHub PR Verifier & AST Clone Detector (writes reports/workshop-prs.html)
├── tests/
│   ├── test_engine.py     # Deterministic unit & boundary tests (with JUnit 5 notes)
│   ├── test_mocking.py    # Mocking randomness & timeouts via unittest.mock
│   ├── test_api_e2e.py    # Live HTTP End-to-End tests
│   ├── test_distributed_e2e.py # Two-service integration & fail-open resilience tests
│   ├── test_verifier.py   # AST clone detector & HTML report unit tests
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
| **Day 2** | [10-distributed-architecture](activities/10-distributed-architecture/README.md) | Distributed Microservices (`:8000` → `:8001`) & Fail-Open Resilience Demo |

---

## Instructor PR Verifier & AST Clone Check

Run anytime to scan all student Fork Pull Requests, verify CI status, and flag structural code copies (`>= 85%` AST match):
```bash
python3 tools/verify_workshop.py --repo palaniramkumar/devops-workshop
# Opens reports/workshop-prs.html
```

---

## Workshop Materials Index

| Document | Audience | Purpose |
| :--- | :--- | :--- |
| [2-Day Printable Agenda (HTML)](workshop-docs/agenda.html) | Faculty & Students | Print/PDF-ready agenda (`https://palaniramkumar.github.io/devops-workshop/agenda.html`) |
| [Workshop Student Portal (HTML)](workshop-docs/index.html) | Students & Novices | GitHub Pages homepage (`https://palaniramkumar.github.io/devops-workshop/`) |
| [Instructor Checklist & Scorecard Guide](workshop-docs/instructor-checklist-and-scorecard-guide.md) | Instructor | Pre-class setup, student prerequisites message, & how to show all 3 scorecards |
| [Hosting Guide (Pages/Codespaces/Render)](workshop-docs/hosting-guide.md) | Instructor | 5-minute zero-cost hosting setup & Render.com CD instructions |
| [Interactive Slide Deck (HTML)](workshop-docs/slides.html) | Instructor & Projector | 21-slide offline deck with links, activities, Q&A toggles & `N` Presenter Notes |
| [Live Team Scoreboard (HTML)](workshop-docs/scoreboard.html) | Instructor | Offline team points tracker for Games 1–4 & Rapid Quizzes |
| [Kahoot / Quizizz Bank (CSV)](workshop-docs/quiz-kahoot-import.csv) | Instructor & Students | 12-question importable phone quiz (shuffled answers prevent copying) |
| [2-Day Agenda](workshop-docs/agenda-2-days.md) | Instructor & Faculty | Minute-by-minute 3.5h/day schedule mapped to `26MCPC504` |
| [Slides & Presenter Notes (MD)](workshop-docs/slides-content.md) | Instructor | Printable/readable Markdown version of all 20 slides & speaker notes |
| [Live Demo Script](workshop-docs/live-demo-script.md) | Instructor | Exact terminal commands, expected outputs & "break-on-purpose" moments |
| [Interactive Games Guide](workshop-docs/interactive-games-guide.md) | Instructor | Rules & printable cards for 4 classroom games + 10-question exam quiz |
| [Overnight Team Lab Workbook](workshop-docs/team-lab-assignment.md) | Students | Day 1→Day 2 team challenge (5 tracks, TDD, Coverage, Git PRs) |
| [Lab Solutions Guide](workshop-docs/lab-solutions-instructor-guide.md) | Instructor | Reference solutions, tests, common student pitfalls & PR rubric |
| [Student Cheat Sheet](workshop-docs/student-cheatsheet.md) | Students | 1-page reference for Git, PRs, pytest/JUnit 5, Mocking & Jenkins |
| [Jenkins Local Setup](workshop-docs/jenkins-local-setup.md) | Instructor | How to run Jenkins locally on macOS & inspect `$JENKINS_HOME` live |
