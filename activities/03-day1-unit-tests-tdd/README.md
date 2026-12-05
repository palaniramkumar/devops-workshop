# Activity 03 (Day 1): Unit Testing, Flaky Randomness, JUnit & TDD

**Duration:** ~50 mins (Block 1.3)  
**Syllabus Link:** Modules 4 & 5 (`CO4`, `CO5`) — Unit Testing, JUnit, JUnit XML, Test-Driven Development

---

## Step-by-Step Instructions

### Part 1: The "Flaky Test" Aha Moment
Run the unmocked randomness demo:
```bash
python3 activities/03-day1-unit-tests-tdd/demo_flaky_test.py
```
Ask the class: *"If CI runs this test on every commit, how often will the build fail for no reason?"* → 50% of the time!
Now show `tests/test_engine.py`, where `CoinTosser(selector=lambda _sides: HEADS)` makes tests **100% deterministic**.

### Part 2: `pytest` ↔ `JUnit 5` & Generating JUnit XML
Run tests and inspect the generated **JUnit XML** report (consumed by Jenkins' JUnit Plugin):
```bash
.venv/bin/pytest tests/test_engine.py --junitxml=reports/junit.xml
cat reports/junit.xml
```

### Part 3: Live TDD (Red → Green → Refactor)
1. Open `tests/test_tdd_demo.py` and uncomment the `streak_bonus` tests.
2. Run `.venv/bin/pytest tests/test_tdd_demo.py` → **RED** (`ImportError`).
3. Implement `streak_bonus(streak: int) -> int` in `coin_toss/engine.py` (see `tdd_solution_snippet.py` if you want a quick copy-paste reference).
4. Re-run `.venv/bin/pytest` → **GREEN**!
*(Note: Revert or commit cleanly before starting Day 2 demos.)*
