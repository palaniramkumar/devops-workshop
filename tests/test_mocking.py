"""Mocking tests demonstrating how to test randomness and external APIs deterministically."""

from unittest.mock import Mock, patch

from coin_toss.audit import AuditedCoinTosser
from coin_toss.engine import HEADS, TAILS, CoinTosser


def test_mock_random_choice_deterministically() -> None:
    """Equivalent to Mockito.when(rng.choice(...)).thenReturn("TAILS")."""
    with patch("coin_toss.engine.random.choice", return_value=TAILS) as mock_choice:
        tosser = CoinTosser()
        result = tosser.predict("tails")

    assert result["outcome"] == TAILS
    assert result["won"] is True
    mock_choice.assert_called_once()


def test_audited_tosser_calls_external_client_with_expected_payload() -> None:
    """Mocking an external HTTP audit service avoids real network calls in CI."""
    fake_selector = Mock(return_value=HEADS)
    fake_audit_client = Mock()
    fake_audit_client.record_toss.return_value = {"receipt_id": "abc-123"}

    tosser = CoinTosser(selector=fake_selector)
    audited = AuditedCoinTosser(tosser=tosser, audit_client=fake_audit_client)

    result = audited.play_round("heads")

    assert result["won"] is True
    assert result["audited"] is True
    assert result["audit_receipt"] == {"receipt_id": "abc-123"}
    fake_audit_client.record_toss.assert_called_once_with(
        guess=HEADS,
        outcome=HEADS,
        won=True,
    )


def test_audited_tosser_handles_audit_timeout_gracefully() -> None:
    """Simulate a network timeout using Mock(side_effect=TimeoutError)."""
    fake_selector = Mock(return_value=TAILS)
    failing_client = Mock()
    failing_client.record_toss.side_effect = TimeoutError("Connection timed out")

    audited = AuditedCoinTosser(
        tosser=CoinTosser(selector=fake_selector),
        audit_client=failing_client,
    )

    result = audited.play_round("heads")

    assert result["won"] is False
    assert result["audited"] is False
    assert "timed out" in result["audit_error"]
