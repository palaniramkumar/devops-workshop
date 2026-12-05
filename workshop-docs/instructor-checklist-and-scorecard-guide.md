# Instructor Pre-Workshop Checklist, Student Prerequisites & Scorecard Guide

Everything you need to run a smooth, engaging, stress-free **2-day interactive workshop** for novice college students!

---

## 1. Prerequisites to Send Students BEFORE Day 1
*(Copy and paste this message to your college WhatsApp group, email, or Google Classroom 1–2 days before the workshop!)*

> **Welcome to the 2-Day Modern Software Engineering & DevOps Workshop!**
> You do **NOT** need any prior DevOps, Git, or cloud knowledge—we will learn everything together through live games and a fun **Toss the Coin** app!
>
> **Please complete these 2 quick steps before arriving:**
> 1. **Create a free GitHub account** at [https://github.com/signup](https://github.com/signup) and make sure you can log in.
> 2. **Bookmark our Workshop Links:**
>    - Live Coin Toss App: [https://toss-the-coin-workshop.onrender.com/](https://toss-the-coin-workshop.onrender.com/)
>    - GitHub Repo: [https://github.com/palaniramkumar/devops-workshop](https://github.com/palaniramkumar/devops-workshop)
>    - Student Portal (Slides & Lab Guide): [https://palaniramkumar.github.io/devops-workshop/](https://palaniramkumar.github.io/devops-workshop/)
>
> **What to bring:**
> - **Laptop (recommended):** No need to install Python or Git if your laptop has restricted permissions—you will get a free VS Code + Python environment right inside your browser via **GitHub Codespaces**! (If you already have Python 3.10+ & Git installed, great!)
> - **Smartphone:** We will play fast, interactive classroom quizzes and live Coin Toss games!

---

## 2. What YOU Should Do BEFORE Meeting Students

### One-Time Prep (Night Before Day 1)
- [ ] **Enable GitHub Pages (2 clicks):** Go to `https://github.com/palaniramkumar/devops-workshop/settings/pages` → **Build and deployment → Source: GitHub Actions** so `https://palaniramkumar.github.io/devops-workshop/` goes live.
- [ ] **Check Fork PR Actions Setting:** Go to **Settings → Actions → General → Fork pull request workflows from outside collaborators** (note: first-time contributors require clicking **"Approve and run"** on their PR—great 5-second security talking point on Day 2!).
- [ ] **Import Phone Quiz:** Upload [quiz-kahoot-import.csv](quiz-kahoot-import.csv) to Kahoot or Quizizz so the 12-question quiz is ready to launch.
- [ ] **Prepare Physical Props for Day 2 Game 3:** Print or write the 6 Station Role Cards + Code Cards A/B/C from [printable_role_cards.md](../activities/06-day2-human-pipeline-game/printable_role_cards.md), plus ~10 sticky notes and 2 markers.

### 15 Minutes Before Day 1 Starts
- [ ] Wake up the live Render app by visiting [https://toss-the-coin-workshop.onrender.com/health](https://toss-the-coin-workshop.onrender.com/health) (free-tier Render takes ~30s on cold wake-up).
- [ ] In terminal at `/Users/ramkumar/Documents/workshop`, activate `.venv`:
  ```bash
  source .venv/bin/activate
  pytest -q
  ```
- [ ] Open **4 browser tabs** on your laptop:
  1. [slides.html](slides.html) *(keep Presenter Notes `[N]` open while prepping; press `N` to hide when projecting, or keep notes on your laptop screen if using Extended Display!)*
  2. [scoreboard.html](scoreboard.html) *(live classroom team scoreboard)*
  3. [https://github.com/palaniramkumar/devops-workshop](https://github.com/palaniramkumar/devops-workshop)
  4. [http://127.0.0.1:8000](http://127.0.0.1:8000) *(for Activity 01 `DEMO_BUGS=1` & Activity 10)*

### 15 Minutes Before Day 2 Starts
- [ ] Start local Jenkins:
  ```bash
  brew services start jenkins-lts
  ```
  Open [http://127.0.0.1:8080](http://127.0.0.1:8080) (`admin` / `admin`) and confirm both `toss-the-coin` (Green) and `toss-the-coin-bugfix-demo` (Red) are ready.
- [ ] On GitHub, open the live Pull Request **`demo/live-bugfix-pr` → `main`** right before Block 2.2 ([Activity 07](../activities/07-day2-live-bugfix-ci-merge/README.md)) so the Red ❌ CI check is ready on screen.
- [ ] Run the **PR Verifier** 5 minutes before Block 2.4 so students' overnight PRs are scanned before projecting:
  ```bash
  python3 tools/verify_workshop.py --repo palaniramkumar/devops-workshop
  ```

---

## 3. What to Do During the Interactive Session
1. **First 5 Minutes — Form 4–6 Teams:** Divide the room into teams of 2–4 or 6 named groups (`Team Heads`, `Team Tails`, `Team Pipeline`, `Team Jenkins`, `Team Mock`, `Team Refactor`). Rename the cards in [scoreboard.html](scoreboard.html) to match!
2. **Use the `[Show Answer]` Toggles on Slides:** On every slide in `slides.html`, read the yellow **"Question to Students"** box out loud, wait 10–15 seconds for hands/shouts, award `+25` on the scoreboard, and *then* click **Show Answer**.
3. **Keep Novices Unblocked:** If a student says *"Python isn't installed on my college PC!"*, immediately point them to **Fork → `<> Code` → Codespaces → Create codespace on main** (or the GitHub Web Editor `.` key)—never let local environment issues stall the room!

---

## 4. How to Show & Run All 3 Scorecards

### Scorecard 1: Live Classroom Game Scoreboard (`workshop-docs/scoreboard.html`)
- **When to show it:** After **Game 1 (Bug Bounty)**, **Game 2A (Smell Bingo)**, **Game 2B (Coverage Hunter)**, **Game 3 (Human CI/CD Pipeline)**, **Quiz questions**, and **Game 4 (PR Showcase)**.
- **How to use it:**
  1. Open [scoreboard.html](scoreboard.html) (or `https://palaniramkumar.github.io/devops-workshop/scoreboard.html`).
  2. Click `+25`, `+50`, `+75`, or `+100` on the winning team's card—the leading team automatically glows with a **gold border**!
  3. Points save automatically in your browser's `localStorage` across refreshes (click **Reset All** only when starting a brand-new workshop).

### Scorecard 2: Verified GitHub PR & Anti-Copy Leaderboard (`reports/workshop-prs.html`)
- **When to show it:** Day 2 Block 2.4 (**Activity 09 — Team PR Showcase**), after students submit their overnight Fork Pull Requests.
- **How to run & project it:**
  ```bash
  python3 tools/verify_workshop.py --repo palaniramkumar/devops-workshop
  open reports/workshop-prs.html
  ```
- **What students see on screen:**
  - Every team's **PR `#`**, **`@github_username`**, **Commit Count** (`>= 2` proves Red→Green workflow!), **Cloud CI Status** (`success` / `failure`), and **Suggested Points** (`+100` for Green CI + `+25` for multi-commit TDD).
  - **AST Structural Clone Alerts (`>= 85%`):** If two teams copied each other's code (even after renaming variables), it flags them openly so you can award points only for original work (and teach Static Analysis!).
  - Transfer the verified PR points onto `scoreboard.html` to crown the final workshop champion!

### Scorecard 3: Distributed Microservice Leaderboard (`http://127.0.0.1:8001/api/leaderboard`)
- **When to show it:** During **Activity 10** (Distributed Architecture demo).
- **How to show it:**
  ```bash
  ./activities/10-distributed-architecture/run_distributed_demo.sh
  ```
  Flip coins on `http://127.0.0.1:8000` under `team-alpha` and `team-beta`, then open `http://127.0.0.1:8001/api/leaderboard` in the browser to show Service B ranking players live across processes!
