# Activity 02 (Day 1): Code Smells & Refactoring (`legacy.py` → `engine.py`)

**Duration:** ~40 mins (Block 1.2)  
**Syllabus Link:** Module 4 (`CO4`) — Code Smells, Testability & Refactoring; Module 2 (`CO2`) — Coupling & Cohesion

---

## What You Will Show
Students inspect `coin_toss/legacy.py` in **Game 2A: Code Smell Bingo**, run a quick script proving why `legacy.py` is untestable, and compare it to the refactored `coin_toss/engine.py`.

## Step-by-Step Instructions
1. Project `coin_toss/legacy.py` on screen and give teams **60 seconds** to spot Code Smells (+25 pts each):
   - Global mutable state (`TOTAL`, `WINS`, `STREAK`, `HISTORY`)
   - Hardcoded `random.randint(0, 1)` (cannot make tests deterministic!)
   - `print()` inside business logic (cannot reuse in a Web API)
   - Duplicated `if/elif` blocks & magic numbers (`10`, `50`, `3`)
   - Silently accepts `"banana"` as a loss instead of raising `ValueError`
2. Run the live demonstration script:
   ```bash
   python3 activities/02-day1-code-smells-refactoring/demo_legacy_smells.py
   ```
3. Open `coin_toss/engine.py` side-by-side and highlight how **Dependency Injection (`selector`)**, **`GameStats`**, and **`normalize_choice()`** make the code clean and testable.
