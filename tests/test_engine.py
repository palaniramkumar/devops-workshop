"""Unit tests for coin_toss.engine (with JUnit 5 syntax comparison comments)."""

import pytest

from coin_toss.engine import HEADS, TAILS, CoinTosser, GameStats, normalize_choice


# JUnit 5 equivalent:
# @ParameterizedTest
# @CsvSource({"heads,HEADS", "'  tails ',TAILS", "HeAdS,HEADS"})
@pytest.mark.parametrize(
    ("raw_input", "expected"),
    [
        ("heads", HEADS),
        ("HEADS", HEADS),
        ("  tails ", TAILS),
        ("TaIlS", TAILS),
    ],
)
def test_normalize_choice_accepts_valid_inputs(raw_input: str, expected: str) -> None:
    assert normalize_choice(raw_input) == expected


# JUnit 5 equivalent:
# @Test void invalidChoiceThrows() { assertThrows(IllegalArgumentException.class, ...); }
@pytest.mark.parametrize("bad_input", ["", "   ", "EDGE", "coin", 123])
def test_normalize_choice_rejects_invalid_inputs(bad_input) -> None:
    with pytest.raises(ValueError):
        normalize_choice(bad_input)


def test_stats_win_rate_is_zero_before_any_predictions() -> None:
    stats = GameStats()
    assert stats.win_rate() == 0.0


def test_deterministic_toss_with_fake_selector() -> None:
    # Dependency Injection lets us test without randomness!
    tosser = CoinTosser(selector=lambda _sides: HEADS)
    assert tosser.toss() == HEADS
    assert tosser.stats.total == 1
    assert tosser.stats.heads == 1
    assert tosser.stats.tails == 0


def test_toss_rejects_invalid_selector_value() -> None:
    tosser = CoinTosser(selector=lambda _sides: "SIDEWAYS")
    with pytest.raises(ValueError, match="invalid outcome"):
        tosser.toss()


def test_predict_win_and_loss_updates_streak() -> None:
    outcomes = iter([HEADS, HEADS, TAILS])
    tosser = CoinTosser(selector=lambda _sides: next(outcomes))

    r1 = tosser.predict("heads")
    assert r1["won"] is True
    assert r1["stats"]["current_streak"] == 1
    assert r1["stats"]["best_streak"] == 1

    r2 = tosser.predict("HEADS")
    assert r2["won"] is True
    assert r2["stats"]["current_streak"] == 2
    assert r2["stats"]["best_streak"] == 2

    # Third flip is TAILS while guessing HEADS -> streak resets, best_streak preserved
    r3 = tosser.predict("HEADS")
    assert r3["won"] is False
    assert r3["stats"]["current_streak"] == 0
    assert r3["stats"]["best_streak"] == 2
    assert r3["stats"]["win_rate"] == 66.67


def test_toss_many_summarizes_counts_and_percentages() -> None:
    sequence = iter([HEADS, TAILS, HEADS, HEADS])
    tosser = CoinTosser(selector=lambda _sides: next(sequence))

    summary = tosser.toss_many(4)
    assert summary["count"] == 4
    assert summary["heads"] == 3
    assert summary["tails"] == 1
    assert summary["heads_pct"] == 75.0
    assert summary["tails_pct"] == 25.0


@pytest.mark.parametrize("invalid_count", [0, -3, True, "10", 10_001])
def test_toss_many_validates_count(invalid_count) -> None:
    tosser = CoinTosser()
    with pytest.raises(ValueError):
        tosser.toss_many(invalid_count)
