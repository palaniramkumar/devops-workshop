# Student 1-Page Cheat Sheet — Modern SE & DevOps (`26MCPC504`)

Keep this handy during the workshop, your overnight team lab, and for exam revision!

---

## 1. Git & GitHub Fork Workflow (Use Your Own GitHub Account!)
*Workshop Portal:* `https://palaniramkumar.github.io/devops-workshop/` | *Zero-Install:* Click **Fork → `<> Code` → Codespaces**!
```bash
# If working locally after clicking "Fork" on https://github.com/palaniramkumar/devops-workshop:
git clone https://github.com/<YOUR_USERNAME>/devops-workshop.git  # Clone YOUR fork
cd devops-workshop
git checkout -b team-a/my-feature     # Create a safe feature branch
git status                            # See modified files
git add coin_toss/challenges/ tests/  # Stage your changes
git commit -m "feat: add track"       # Save snapshot with clear message
git push -u origin team-a/my-feature  # Push to YOUR fork -> Open PR to palaniramkumar/devops-workshop!
```
*Tip: Write `Closes #5` in your Pull Request description to auto-close GitHub Issue `#5` when merged.*

---

## 2. Testing, Mocking & Coverage Commands
```bash
# Activate virtual environment
source .venv/bin/activate             # Windows: .venv\Scripts\activate

# Run linter (style & unused import check)
ruff check .

# Run tests + generate JUnit XML + check 80% coverage gate
pytest --junitxml=reports/junit.xml --cov=coin_toss --cov-report=term-missing --cov-fail-under=80
```

---

## 3. Python (`pytest`) ↔ Java (`JUnit 5`) Quick Translation
| What You Want to Do | Python (`pytest` + `unittest.mock`) | Java (`JUnit 5` + `Mockito`) |
| :--- | :--- | :--- |
| Mark a test function | `def test_something():` | `@Test void testSomething() {}` |
| Check equality | `assert actual == "HEADS"` | `assertEquals("HEADS", actual);` |
| Check exception thrown | `with pytest.raises(ValueError):` | `assertThrows(IllegalArgumentException.class, ...)` |
| Run same test with many inputs | `@pytest.mark.parametrize(...)` | `@ParameterizedTest @CsvSource(...)` |
| Fake an external API | `m = Mock(); m.call.return_value = 5` | `when(m.call()).thenReturn(5);` |
| Simulate a crash/timeout | `m.call.side_effect = TimeoutError()` | `when(m.call()).thenThrow(new TimeoutException());` |
| CI report output | `--junitxml=reports/junit.xml` | `target/surefire-reports/*.xml` |

---

## 4. Core Definitions (`26MCPC504` Modules 4 & 5)
- **Code Smell:** A symptom of poor design (global state, tight coupling, magic numbers, duplicated code).
- **Refactoring:** Improving code structure without changing external behavior.
- **TDD Cycle:** **Red** (failing test) → **Green** (pass test) → **Refactor** (clean code).
- **Mocking:** Replacing a slow, random, or external dependency with a controllable fake object during unit tests.
- **Continuous Integration (CI):** Automatically linting, building, and running JUnit + coverage tests on every commit/PR.
- **Continuous Delivery (CD):** Automatically packaging verified builds so they are always ready to release.
- **Jenkins `$JENKINS_HOME` Key Folders:** `config.xml` (settings), `plugins/` (Git, Pipeline, JUnit), `workspace/` (checked-out code), `jobs/<name>/builds/` (build logs, `junitResult.xml`, archived artifacts).
