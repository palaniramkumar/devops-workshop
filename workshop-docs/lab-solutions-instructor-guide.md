# Instructor Guide: Lab Solutions, Troubleshooting & PR Rubric

*(Keep for instructor reference during Day 2 PR reviews.)*

---

## Reference Solutions for Overnight Team Lab Tracks

### Track 1: `coin_toss/challenges/series.py`
```python
import random
from coin_toss.engine import normalize_choice, SIDES


def play_best_of(rounds: int, guesses: list[str], selector=None) -> dict:
    """Play a best-of-N coin toss series, stopping once majority is reached."""
    if not isinstance(rounds, int) or isinstance(rounds, bool) or rounds < 1 or rounds % 2 == 0:
        raise ValueError("rounds must be a positive odd integer (e.g., 3, 5, 7).")
    needed = rounds // 2 + 1
    if len(guesses) < needed:
        raise ValueError(f"Need at least {needed} guesses for best-of-{rounds}.")

    choose = selector or random.choice
    player_wins = 0
    coin_wins = 0
    rounds_played = 0

    for raw_guess in guesses[:rounds]:
        guess = normalize_choice(raw_guess)
        outcome = choose(SIDES)
        rounds_played += 1
        if guess == outcome:
            player_wins += 1
        else:
            coin_wins += 1
        if player_wins == needed or coin_wins == needed:
            break

    winner = "PLAYER" if player_wins > coin_wins else "COIN"
    return {
        "winner": winner,
        "player_wins": player_wins,
        "coin_wins": coin_wins,
        "rounds_played": rounds_played,
    }
```

### Track 2: `coin_toss/challenges/weighted.py`
```python
import random
from coin_toss.engine import HEADS, TAILS


def weighted_toss(heads_probability: float, rng_value: float | None = None) -> str:
    """Flip a biased coin where `heads_probability` is in [0.0, 1.0]."""
    if not 0.0 <= heads_probability <= 1.0:
        raise ValueError("heads_probability must be between 0.0 and 1.0.")
    roll = random.random() if rng_value is None else rng_value
    if not 0.0 <= roll <= 1.0:
        raise ValueError("rng_value must be between 0.0 and 1.0.")
    return HEADS if roll < heads_probability else TAILS
```

### Track 3: `coin_toss/challenges/scoring.py`
```python
def calculate_round_points(won: bool, current_streak: int, multiplier: int = 1) -> int:
    """Calculate round score with streak bonuses and multiplier validation."""
    if current_streak < 0:
        raise ValueError("current_streak cannot be negative.")
    if multiplier < 1:
        raise ValueError("multiplier must be at least 1.")
    if not won:
        return 0
    bonus = 40 if current_streak >= 5 else (15 if current_streak >= 3 else 0)
    return (10 + bonus) * multiplier
```

### Track 4: `coin_toss/challenges/analyzer.py`
```python
from coin_toss.engine import HEADS, TAILS, normalize_choice


def analyze_history(outcomes: list[str]) -> dict:
    """Compute longest Heads/Tails runs and Heads percentage from flip history."""
    if not outcomes:
        return {
            "total": 0,
            "longest_heads_run": 0,
            "longest_tails_run": 0,
            "heads_pct": 0.0,
        }

    heads_count = 0
    longest_h = 0
    longest_t = 0
    cur_h = 0
    cur_t = 0

    for item in outcomes:
        side = normalize_choice(item)
        if side == HEADS:
            heads_count += 1
            cur_h += 1
            cur_t = 0
            longest_h = max(longest_h, cur_h)
        else:
            cur_t += 1
            cur_h = 0
            longest_t = max(longest_t, cur_t)

    total = len(outcomes)
    return {
        "total": total,
        "longest_heads_run": longest_h,
        "longest_tails_run": longest_t,
        "heads_pct": round((heads_count / total) * 100, 2),
    }
```

### Track 5: `coin_toss/challenges/ranking.py`
```python
def assign_player_rank(wins: int, total_games: int) -> str:
    """Assign a tier badge based on win rate once minimum 5 games are played."""
    if wins < 0 or total_games < 0 or wins > total_games:
        raise ValueError("Invalid wins/total_games counts.")
    if total_games < 5:
        return "Unranked"
    pct = (wins / total_games) * 100
    if pct >= 75:
        return "Coin Master"
    if pct >= 55:
        return "Pro"
    if pct >= 40:
        return "Lucky"
    return "Rookie"
```

---

## Common Beginner Pitfalls & Fast Fixes on Day 2

| Symptom in Student PR | Root Cause | 10-Second Fix to Demo Live |
| :--- | :--- | :--- |
| `pytest` collects `0 items` | File named `series_test.py` instead of `test_series.py` | Rename to `tests/test_series.py` (`test_*.py` convention) |
| `ModuleNotFoundError: No module named 'coin_toss'` | Student ran `pytest` inside `tests/` or without venv | Run `python -m pytest` from repo root |
| `ruff` fails with `F401 unused import` | Student left `import random` unused after mocking | Delete the unused import line |
| Coverage gate fails `< 80%` | Missing tests for `ValueError` branches | Add `with pytest.raises(ValueError):` test |
| Merge conflict on `engine.py` | Team edited `engine.py` instead of `coin_toss/challenges/` | Move their function into `coin_toss/challenges/` |

---

## Quick Day 2 PR Evaluation Rubric (Out of 10)
- **Clean Modular Code & Validation (3 pts):** Lives in `coin_toss/challenges/`, validates bad inputs.
- **Deterministic Tests & Mocking (3 pts):** No flaky randomness; boundary cases covered.
- **Coverage & Lint Gate (2 pts):** `ruff` clean and `>= 85%` coverage on new module.
- **Git & Issue Hygiene (2 pts):** Feature branch, clear commit message, `Closes #<issue>` in PR.
