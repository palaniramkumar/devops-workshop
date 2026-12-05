# Activity 04 (Day 1): Mocking & Code Coverage Hunter

**Duration:** ~45 mins (Block 1.4)  
**Syllabus Link:** Modules 4 & 5 (`CO4`, `CO5`) — Mocks, Branch Coverage

---

## Step-by-Step Instructions

### Part 1: Mocking External APIs (`FairnessAuditClient`)
Open `coin_toss/audit.py` and `tests/test_mocking.py`, then run:
```bash
.venv/bin/pytest tests/test_mocking.py
```
Highlight:
- `Mock()` fakes `FairnessAuditClient.record_toss` without network calls.
- `side_effect = TimeoutError(...)` tests network failures deterministically.

### Part 2: Game 2B — Coverage Hunter
Run the coverage script:
```bash
./activities/04-day1-mocking-coverage/run_coverage_demo.sh
```
Open `htmlcov/index.html` in your browser!
For **Game 2B**, temporarily comment out 1–2 edge-case tests in `tests/test_engine.py`, re-run the script, project the red lines in `htmlcov/`, and award **+50 pts** to teams who call out the exact input needed to cover the red branch!
