"""External audit service client used to demonstrate Mocking in unit tests."""

import json
import urllib.request
from typing import Protocol

from coin_toss.engine import CoinTosser


class AuditClientProtocol(Protocol):
    """Interface for reporting verified coin flips to an external leaderboard/audit API."""

    def record_toss(self, guess: str, outcome: str, won: bool) -> dict:
        ...


class FairnessAuditClient:
    """HTTP client that sends coin toss outcomes to a remote fairness audit server."""

    def __init__(self, endpoint_url: str, timeout_seconds: float = 2.0) -> None:
        self.endpoint_url = endpoint_url
        self.timeout_seconds = timeout_seconds

    def record_toss(self, guess: str, outcome: str, won: bool) -> dict:
        """POST toss telemetry to the remote audit service."""
        payload = json.dumps({"guess": guess, "outcome": outcome, "won": won}).encode("utf-8")
        request = urllib.request.Request(
            self.endpoint_url,
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(request, timeout=self.timeout_seconds) as response:
            return json.loads(response.read().decode("utf-8"))


class AuditedCoinTosser:
    """Wraps CoinTosser and forwards results to an external audit client gracefully."""

    def __init__(self, tosser: CoinTosser, audit_client: AuditClientProtocol) -> None:
        self.tosser = tosser
        self.audit_client = audit_client

    def play_round(self, guess: str) -> dict:
        """Execute a prediction round and log it via the audit client."""
        result = self.tosser.predict(guess)
        try:
            audit_ack = self.audit_client.record_toss(
                guess=result["guess"],
                outcome=result["outcome"],
                won=result["won"],
            )
            result["audited"] = True
            result["audit_receipt"] = audit_ack
        except TimeoutError:
            # Fail open so network timeouts never break gameplay
            result["audited"] = False
            result["audit_error"] = "Audit service timed out"
        return result
