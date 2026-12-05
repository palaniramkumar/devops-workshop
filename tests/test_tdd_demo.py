"""Starter file for Day 1 Live TDD Demo (Red -> Green -> Refactor).

During Session 1.3:
1. Uncomment `test_streak_bonus_points` below.
2. Run `pytest` -> RED (function doesn't exist yet!).
3. Implement `streak_bonus(streak)` in `coin_toss/engine.py` -> GREEN.
4. Refactor validation & edge cases -> GREEN again!
"""


def test_tdd_placeholder_passes_until_live_demo() -> None:
    """Keeps initial CI green before the live classroom TDD exercise."""
    assert True


# --- UNCOMMENT DURING LIVE DEMO (SESSION 1.3) ---
# import pytest
# from coin_toss.engine import streak_bonus
#
# @pytest.mark.parametrize(
#     ("streak", "expected_points"),
#     [
#         (0, 0),
#         (1, 10),
#         (2, 10),
#         (3, 25),
#         (5, 50),
#     ],
# )
# def test_streak_bonus_points(streak: int, expected_points: int) -> None:
#     assert streak_bonus(streak) == expected_points
#
# def test_streak_bonus_rejects_negative_streak() -> None:
#     with pytest.raises(ValueError):
#         streak_bonus(-1)
