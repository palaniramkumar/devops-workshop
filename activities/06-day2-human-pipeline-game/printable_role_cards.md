# Printable Role & Code Cards — The Human CI/CD Pipeline

Cut or copy these onto A4 sheets / sticky notes for the 6 volunteers in Activity 06.

---

## Station Role Cards

1. **STATION 1 — DEVELOPER**
   *Your job:* Hand Code Cards A, B, and C down the pipeline one at a time.

2. **STATION 2 — GIT (Source Control)**
   *Your rule:* Check if the card has a **Branch Name** (`team-x/feature`). If missing or pushing straight to `main`, yell: **"REJECTED! Open a Pull Request!"**

3. **STATION 3 — LINTER (`ruff`)**
   *Your rule:* Check for ugly formatting or unused imports (`import os`). If messy, yell: **"BUILD FAILED AT LINT! Fail Fast!"**

4. **STATION 4 — JUNIT / PYTEST RUNNER**
   *Your rule:* Check the math/logic on the card. If the test fails, yell: **"RED BUILD! JUnit test failed!"**

5. **STATION 5 — COVERAGE GATE (`>= 80%`)**
   *Your rule:* Check if a **Test Case** is attached on the card. If no test is attached, yell: **"BLOCKED! Coverage < 80%!"**

6. **STATION 6 — JENKINS DEPLOYER (PRODUCTION)**
   *Your job:* Only if Stations 2–5 all shout **"PASS!"**, stamp the card **"DEPLOYED TO PROD!"**

---

## Code Cards (Give These to the Developer)

### Card A (Messy Style)
- **Branch:** `team-1/cleanup`
- **Code:** `import unused_os` + `def add(a,b):return a+b`
- **Test:** `assert add(2, 3) == 5`
*(Expected stop: Station 3 — Linter rejects!)*

### Card B (Missing Test)
- **Branch:** `team-1/bonus`
- **Code:** `def streak_bonus(s): return 50 if s >= 5 else 10`
- **Test:** *(NONE attached!)*
*(Expected stop: Station 5 — Coverage Gate blocks!)*

### Card C (Clean & Tested)
- **Branch:** `team-1/bonus-fixed`
- **Code:** `def streak_bonus(s): return 50 if s >= 5 else 10`
- **Test:** `assert streak_bonus(5) == 50`
*(Expected result: Station 6 — DEPLOYED TO PROD!)*
