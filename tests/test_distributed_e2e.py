"""Two-service distributed integration tests (Service A -> Service B)."""

import json
import threading
import urllib.error
import urllib.request

from coin_toss.audit_service import create_audit_server
from coin_toss.engine import HEADS, TAILS
from coin_toss.web import create_server


def _http_json(url: str, method: str = "GET", payload: dict | None = None) -> tuple[int, dict]:
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    headers = {"Content-Type": "application/json"} if payload is not None else {}
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=3) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as err:
        return err.code, json.loads(err.read().decode("utf-8"))


def test_distributed_toss_publishes_to_audit_leaderboard_and_fails_open() -> None:
    """Verify Service A publishes events to Service B and survives if Service B goes offline."""
    audit_server = create_audit_server("127.0.0.1", 0)
    audit_port = audit_server.server_address[1]
    audit_thread = threading.Thread(target=audit_server.serve_forever, daemon=True)
    audit_thread.start()

    outcomes = iter([HEADS, HEADS, TAILS])
    web_server = create_server(
        host="127.0.0.1",
        port=0,
        buggy=False,
        selector=lambda _s: next(outcomes),
        audit_url=f"http://127.0.0.1:{audit_port}/api/events",
    )
    web_port = web_server.server_address[1]
    web_thread = threading.Thread(target=web_server.serve_forever, daemon=True)
    web_thread.start()

    try:
        s_health, h_body = _http_json(f"http://127.0.0.1:{audit_port}/health")
        assert s_health == 200
        assert h_body == {"status": "ok", "service": "audit-leaderboard"}

        # Two distributed callers record flips via Service A -> Service B
        s1, r1 = _http_json(
            f"http://127.0.0.1:{web_port}/api/toss",
            method="POST",
            payload={"guess": "heads", "player": "team-alpha"},
        )
        assert s1 == 200
        assert r1["won"] is True
        assert r1["audit_status"] == "recorded"

        s2, r2 = _http_json(
            f"http://127.0.0.1:{web_port}/api/toss",
            method="POST",
            payload={"guess": "tails", "player": "team-beta"},
        )
        assert s2 == 200
        assert r2["won"] is False
        assert r2["audit_status"] == "recorded"

        # Service B aggregates leaderboard across callers
        s_lb, lb = _http_json(f"http://127.0.0.1:{audit_port}/api/leaderboard")
        assert s_lb == 200
        assert lb["events_received"] == 2
        assert lb["players"][0]["player"] == "team-alpha"
        assert lb["players"][0]["wins"] == 1

        # Kill Service B -> Service A MUST still work gracefully (Fail-Open resilience!)
        audit_server.shutdown()
        audit_server.server_close()

        s3, r3 = _http_json(
            f"http://127.0.0.1:{web_port}/api/toss",
            method="POST",
            payload={"guess": "tails", "player": "team-alpha"},
        )
        assert s3 == 200
        assert r3["won"] is True
        assert r3["audit_status"] == "offline"
    finally:
        web_server.shutdown()
        web_server.server_close()


def test_audit_service_validates_payloads_and_returns_404_for_unknown_routes() -> None:
    """Cover error validation and unknown endpoint paths in coin_toss.audit_service."""
    audit_server = create_audit_server("127.0.0.1", 0)
    port = audit_server.server_address[1]
    thread = threading.Thread(target=audit_server.serve_forever, daemon=True)
    thread.start()
    base = f"http://127.0.0.1:{port}"
    try:
        s_404, _ = _http_json(f"{base}/unknown")
        assert s_404 == 404

        s_post_404, _ = _http_json(f"{base}/api/other", method="POST", payload={})
        assert s_post_404 == 404

        s_bad_payload, err = _http_json(
            f"{base}/api/events",
            method="POST",
            payload={"player": "", "guess": "EDGE", "outcome": "HEADS", "won": True},
        )
        assert s_bad_payload == 400
        assert "player" in err["error"]
    finally:
        audit_server.shutdown()
        audit_server.server_close()
