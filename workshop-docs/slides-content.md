# Workshop Slides & Teaching Content (`26MCPC504`)

Use this deck as your visual talking points & board/projector reference. Every technical term is paired with a **real-world analogy** for students with zero DevOps background.

---

## Slide 1: Welcome — Why Are We Here?
**The Nightmare Scenario:**
> *"Prof, my project works perfectly on MY laptop! Why did it crash during the viva on YOUR laptop?!"*

- **Software Engineering** isn't just writing code that runs once—it's writing code that is:
  1. **Readable & Clean** (others can change it without breaking it)
  2. **Automatically Verified** (computers test it faster and more reliably than humans)
  3. **Automatically Delivered** (anyone can run or deploy it with confidence)

**Our App for the Next 2 Days:** **Toss the Coin** — simple enough to understand in 5 seconds, rich enough to learn every Modern SE & DevOps concept!

---

## Slide 2: From Agile User Story to MVP (Module 1 Bridge)
- **User Story:** *"As a player, I want to predict Heads or Tails, see my win streak, and check my win percentage so I can compete with friends."*
- **MVP (Minimum Viable Product):**
  - Web UI + JSON API (`/api/toss`, `/api/stats`, `/health`)
  - Core logic (`HEADS` / `TAILS`, win streak, batch toss)
- **A/B Testing Tie-In:** Want to test whether a "Best of 3" mode or "Streak Bonus" increases engagement? Clean modular design lets us ship Feature A vs Feature B safely behind tests!

---

## Slide 3: Manual Testing vs Automated Testing (Module 5)
**Analogy:** *Tasting soup with a spoon vs having a food-safety lab test every batch automatically.*

| Manual Testing (Game 1) | Automated Testing (`pytest` / `JUnit`) |
| :--- | :--- |
| Slow (minutes per click) | Instant (milliseconds per run) |
| Humans miss edge cases (`0`, `-1`, `"heads"`) | Tests every edge case every single time |
| Must be repeated after *every* edit | Runs automatically on every `git push` |

---

## Slide 4: Code Smells & Refactoring (Module 4)
**What is a Code Smell?** A warning sign in code—not necessarily a syntax error, but something that makes code fragile or untestable.

Look at `coin_toss/legacy.py` vs `coin_toss/engine.py`:
- **Smell 1 — Global Mutable State (`TOTAL`, `STREAK`):** Test #1 affects Test #2!
- **Smell 2 — Tight Coupling (`random.randint` inside logic):** Impossible to predict outcome in a test!
- **Smell 3 — Mixed Concerns (`print()` inside calculation):** Hard to reuse in a Web API.
- **Smell 4 — Magic Numbers (`0`, `1`, `10`, `50`) & Long Conditional Chains.**

**Refactoring Rule:** Improve internal structure **without changing external behavior**—and keep tests green at every step!

---

## Slide 5: How Do You Unit Test Randomness?! (Testability & Dependency Injection)
**Poll for Class:** *"If `toss()` flips a real random coin, what happens when our unit test asserts `assert tosser.toss() == 'HEADS'`?"*
- Answer: **It passes 50% of the time and fails 50% of the time!** That's called a **Flaky Test** (the #1 enemy of DevOps).
- **The Fix (Dependency Injection):**
  Instead of `CoinTosser` calling `random.choice` secretly inside, allow injecting a `selector`:
  - In **Production**: `CoinTosser()` uses `random.choice` (truly random).
  - In **Unit Tests**: `CoinTosser(selector=lambda _: "HEADS")` (100% deterministic!).

---

## Slide 6: JUnit vs `pytest` — Exam Translation Cheat Sheet (`26MCPC504`)
Because our workshop uses **Python** for fast beginner demos while your syllabus names **JUnit** (Java), here is how they map 1-to-1:

| Concept | Python (`pytest` + `unittest.mock` + `coverage`) | Java (`JUnit 5` + `Mockito` + `JaCoCo`) |
| :--- | :--- | :--- |
| **Test Method** | `def test_addition():` | `@Test void testAddition() {}` |
| **Assertion** | `assert result == "HEADS"` | `assertEquals("HEADS", result);` |
| **Exception Test** | `with pytest.raises(ValueError):` | `assertThrows(IllegalArgumentException.class, ...);` |
| **Parameterized Test** | `@pytest.mark.parametrize(...)` | `@ParameterizedTest @CsvSource(...)` |
| **Mock Object** | `mock_client = Mock()` | `AuditClient mockClient = Mockito.mock(AuditClient.class);` |
| **Stub Return Value** | `mock.record.return_value = {...}` | `when(mock.record(...)).thenReturn(...);` |
| **Verify Call** | `mock.record.assert_called_once_with(...)` | `verify(mock, times(1)).record(...);` |
| **Code Coverage** | `pytest --cov=coin_toss` (`coverage.py`) | JaCoCo (`mvn test jacoco:report`) |
| **CI Report Format** | **`--junitxml=reports/junit.xml`** | **`target/surefire-reports/*.xml` (JUnit XML)** |

> **Key Takeaway:** **JUnit XML** is the universal language that Jenkins and GitHub Actions read—regardless of whether your app is Java, Python, or JavaScript!

---

## Slide 7: TDD — Red, Green, Refactor (Module 4)
1. **RED:** Write a failing test for a feature that doesn't exist yet (`streak_bonus(3) == 25`).
2. **GREEN:** Write the simplest code to make the test pass.
3. **REFACTOR:** Clean up edge cases (negative streak validation, readable naming) while keeping tests green!

---

## Slide 8: Mocking & The Testing Pyramid (Modules 4 & 5)
**Analogy:** *Crash-testing a car airbag with a crash dummy (Mock) instead of hiring real passengers or crashing into real storefronts!*

```mermaid
flowchart TB
    E2E["End-to-End / HTTP Tests (Few, Slower) - test_api_e2e.py"]
    INT["Integration / Mock Boundary Tests - test_mocking.py"]
    UNIT["Unit Tests (Many, Milliseconds) - test_engine.py"]
    UNIT --- INT --- E2E
```

- **Why Mock `FairnessAuditClient`?**
  1. No internet needed in tests.
  2. Runs in 1 millisecond instead of 2 seconds.
  3. Lets us simulate rare failures like `TimeoutError` safely!

---

## Slide 9: Code Coverage — Beyond "My Code Runs" (Modules 4 & 5)
- **Line Coverage:** Did each line execute at least once?
- **Branch Coverage (`--cov` with `branch = true`):** Did we test BOTH the `if` AND the `else` paths?
- **Warning:** 100% coverage does *not* guarantee zero bugs if your assertions are weak—coverage tells you **where you forgot to test**, not whether your tests are smart!

---

## Slide 10: What is DevOps? (Module 5)
**Analogy:** *A Restaurant Kitchen:*
- **Dev (Chefs)** want to invent new dishes fast (new features).
- **Ops (Waiters & Kitchen Managers)** want zero food poisoning and fast, reliable service (stability).
- **DevOps** = Chefs and Kitchen Managers working together with **automated taste-tests & conveyor belts**!

```mermaid
flowchart LR
    Plan["1. Plan (GitHub Issues)"] --> Code["2. Code (Git Branch)"]
    Code --> Build["3. Build & Lint"]
    Build --> Test["4. Automated Tests (JUnit + Coverage)"]
    Test --> Release["5. Release Package"]
    Release --> Deploy["6. Deploy / Continuous Delivery"]
    Deploy --> Monitor["7. Monitor (/health)"]
    Monitor --> Plan
```

**DevOps vs Software Architecture (Module 5):**
Why did refactoring `legacy.py` into `engine.py`, `audit.py`, and `web.py` help DevOps?
- Loose coupling = fast isolated unit tests = fast CI pipelines = safer Continuous Delivery!

---

## Slide 11: Source Code Management & Issue Tracking (Module 5)
- **Issue Tracking System (GitHub Issues):** Every bug or feature starts with a ticket (`#12 Add streak bonus`).
- **Git Branching Rule:** Never push untested code straight to `main`!
  1. Create branch: `git checkout -b team-alpha/streak-bonus`
  2. Write code + tests & commit
  3. Open **Pull Request (PR)** referencing `Closes #12`
  4. **CI Gate** runs automatically before anyone merges!

---

## Slide 12: Jenkins Build Server, Plugins & Filesystem Layout (Module 5)
**What is Jenkins?** An open-source automation server that watches your Git repo and executes your `Jenkinsfile` pipeline step-by-step.

- **Key Jenkins Plugins:**
  - **Git Plugin:** Clones your repository on every change.
  - **Pipeline Plugin:** Reads `Jenkinsfile` (`stages`, `steps`, `post`).
  - **JUnit Plugin:** Parses `reports/junit.xml` to plot Pass/Fail trend graphs!
  - **HTML Publisher / Archive Artifacts:** Saves `htmlcov/` and release `.zip` files per build.

- **Jenkins Filesystem Layout (`$JENKINS_HOME`):**
```text
$JENKINS_HOME/
├── config.xml                 # Global Jenkins configuration
├── plugins/                   # Installed .jpi plugin binaries
├── jobs/
│   └── toss-the-coin/
│       ├── config.xml         # Job definition / Pipeline settings
│       └── builds/
│           └── 1/
│               ├── log        # Full console output of Build #1
│               ├── build.xml  # Metadata & pass/fail status
│               ├── junitResult.xml  # Parsed JUnit test report!
│               └── archive/   # Saved HTML coverage & release zip
└── workspace/
    └── toss-the-coin/         # Checked-out Git working directory
```

---

## Slide 13: Continuous Integration vs Continuous Delivery
- **Continuous Integration (CI):** Every developer commits frequently; automated build + lint + JUnit + coverage run on every PR.
- **Continuous Delivery (CD):** Every green build on `main` automatically produces a deployable, tested release artifact (`toss-the-coin-release.zip`), ready to ship at the click of a button!
