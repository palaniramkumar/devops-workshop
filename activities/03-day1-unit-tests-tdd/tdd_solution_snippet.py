"""Reference snippet for the Day 1 Live TDD exercise (`streak_bonus`)."""


def streak_bonus(streak: int) -> int:
    """Return bonus points awarded for a winning prediction streak."""
    if streak < 0:
        raise ValueError("Streak cannot be negative")
    if streak == 0:
        return 0
    if streak >= 5:
        return 50
    if streak >= 3:
        return 25
    return 10
