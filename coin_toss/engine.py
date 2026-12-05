"""Clean, testable Coin Toss domain engine (refactored from legacy.py)."""

import random
from dataclasses import dataclass
from typing import Callable, Sequence

HEADS = "HEADS"
TAILS = "TAILS"
SIDES = (HEADS, TAILS)


def normalize_choice(choice: str) -> str:
    """Validate and normalize a player's coin side prediction."""
    if not isinstance(choice, str):
        raise ValueError("Choice must be a string ('HEADS' or 'TAILS').")
    cleaned = choice.strip().upper()
    if cleaned not in SIDES:
        raise ValueError(f"Invalid coin choice '{choice}'. Expected 'HEADS' or 'TAILS'.")
    return cleaned


@dataclass
class GameStats:
    """Tracks cumulative coin tosses, predictions, and streak metrics."""

    total: int = 0
    heads: int = 0
    tails: int = 0
    predictions: int = 0
    wins: int = 0
    current_streak: int = 0
    best_streak: int = 0

    def record_flip(self, outcome: str) -> None:
        """Record a single coin flip result."""
        self.total += 1
        if outcome == HEADS:
            self.heads += 1
        else:
            self.tails += 1

    def record_prediction(self, won: bool) -> None:
        """Record whether a player's prediction matched the flip."""
        self.predictions += 1
        if won:
            self.wins += 1
            self.current_streak += 1
            if self.current_streak > self.best_streak:
                self.best_streak = self.current_streak
        else:
            self.current_streak = 0

    def win_rate(self) -> float:
        """Return win percentage (0.0 to 100.0), returning 0.0 if no predictions made."""
        if self.predictions == 0:
            return 0.0
        return round((self.wins / self.predictions) * 100, 2)

    def to_dict(self) -> dict:
        """Serialize stats to a JSON-friendly dictionary."""
        return {
            "total": self.total,
            "heads": self.heads,
            "tails": self.tails,
            "predictions": self.predictions,
            "wins": self.wins,
            "current_streak": self.current_streak,
            "best_streak": self.best_streak,
            "win_rate": self.win_rate(),
        }


class CoinTosser:
    """Coin-toss game engine with injectable randomness for deterministic unit tests."""

    def __init__(self, selector: Callable[[Sequence[str]], str] | None = None) -> None:
        self._selector = selector or random.choice
        self.stats = GameStats()

    def toss(self) -> str:
        """Flip the coin once and return HEADS or TAILS."""
        outcome = self._selector(SIDES)
        if outcome not in SIDES:
            raise ValueError(f"Selector returned invalid outcome: {outcome!r}")
        self.stats.record_flip(outcome)
        return outcome

    def predict(self, guess: str) -> dict:
        """Validate a user guess, flip the coin, update stats, and return the round result."""
        normalized_guess = normalize_choice(guess)
        outcome = self.toss()
        won = normalized_guess == outcome
        self.stats.record_prediction(won)
        return {
            "guess": normalized_guess,
            "outcome": outcome,
            "won": won,
            "stats": self.stats.to_dict(),
        }

    def toss_many(self, count: int) -> dict:
        """Flip the coin `count` times and return summary counts and percentages."""
        if not isinstance(count, int) or isinstance(count, bool) or count < 1:
            raise ValueError("Count must be a positive integer (>= 1).")
        if count > 10_000:
            raise ValueError("Count cannot exceed 10,000 per batch.")

        batch_heads = 0
        batch_tails = 0
        for _ in range(count):
            if self.toss() == HEADS:
                batch_heads += 1
            else:
                batch_tails += 1

        return {
            "count": count,
            "heads": batch_heads,
            "tails": batch_tails,
            "heads_pct": round((batch_heads / count) * 100, 2),
            "tails_pct": round((batch_tails / count) * 100, 2),
            "stats": self.stats.to_dict(),
        }
