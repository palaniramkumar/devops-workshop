# Activity 05 (Day 1): End-to-End Tests, Day 1 Quiz & Team Lab Kickoff

**Duration:** ~30 mins (Block 1.5)  
**Syllabus Link:** Modules 4 & 5 — Integration/E2E Tests, Testing Pyramid

---

## Step-by-Step Instructions
1. Run the E2E HTTP tests (`tests/test_api_e2e.py`) that spin up the real web server and send HTTP requests:
   ```bash
   .venv/bin/pytest tests/test_api_e2e.py
   ```
2. Walk through the **Testing Pyramid** (`slides-content.md` Slide 8): many fast Unit tests at the base, focused Mocking tests in the middle, few E2E HTTP tests at the top.
3. Run the **5 Day-1 Rapid-Fire Quiz Questions** (`workshop-docs/interactive-games-guide.md`).
4. Divide students into **Teams of 2–4** and walk through the Overnight Assignment:
   - Workbook: [team-lab-assignment.md](../../workshop-docs/team-lab-assignment.md)
   - Student Cheat Sheet: [student-cheatsheet.md](../../workshop-docs/student-cheatsheet.md)
   - Teams write their feature inside `coin_toss/challenges/<track>.py` and tests inside `tests/test_<track>.py`, claim a GitHub Issue, and open a PR before Day 2 Session 2.4!
