"""End-to-End (E2E) HTTP tests against the live Toss the Coin web server."""

import json
import threading
import urllib.error
import urllib.request

import pytest

from coin_toss.engine import HEADS, TAILS
from coin_toss.web import create_server


def _request_json(url: str, method: str = "GET", payload: dict | None = None) -> tuple[int, dict]:
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    headers = {"Content-Type": "application/json"} if payload is not None else {}
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=3) as resp:
            return resp.status, json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as err:
        return err.code, json.loads(err.read().decode("utf-8"))


@pytest.fixture()
def live_base_url():
    outcomes = iter([HEADS, TAILS, HEADS])
    server = create_server(
        host="127.0.0.1",
        port=0,
        buggy=False,
        selector=lambda _s: next(outcomes),
    )
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{port}"
    finally:
        server.shutdown()
        server.server_close()


def test_homepage_and_health_endpoints(live_base_url: str) -> None:
    with urllib.request.urlopen(f"{live_base_url}/", timeout=3) as resp:
        assert resp.status == 200
        html = resp.read().decode("utf-8")
        assert "Toss the Coin" in html

    status, health = _request_json(f"{live_base_url}/health")
    assert status == 200
    assert health == {"status": "ok", "mode": "clean"}


def test_api_toss_predict_and_reset_flow(live_base_url: str) -> None:
    status, data = _request_json(
        f"{live_base_url}/api/toss",
        method="POST",
        payload={"guess": "heads"},
    )
    assert status == 200
    assert data["won"] is True
    assert data["stats"]["current_streak"] == 1

    # Invalid guess returns clean HTTP 400
    status_bad, err_body = _request_json(
        f"{live_base_url}/api/toss",
        method="POST",
        payload={"guess": "EDGE"},
    )
    assert status_bad == 400
    assert "Invalid coin choice" in err_body["error"]

    # Reset clears counters
    status_reset, reset_body = _request_json(f"{live_base_url}/api/reset", method="POST")
    assert status_reset == 200
    assert reset_body["stats"]["total"] == 0


def test_buggy_demo_mode_exposes_planted_bugs_for_game_1() -> None:
    """Verifies the 3 intentional Game 1 bugs only occur when buggy=True."""
    outcomes = iter([HEADS, TAILS])
    server = create_server(host="127.0.0.1", port=0, buggy=True, selector=lambda _s: next(outcomes))
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    base = f"http://127.0.0.1:{port}"
    try:
        _, health = _request_json(f"{base}/health")
        assert health["mode"] == "buggy"

        # Bug #1: lowercase 'heads' fails
        s1, err1 = _request_json(f"{base}/api/toss", method="POST", payload={"guess": "heads"})
        assert s1 == 400
        assert "BUG #1" in err1["error"]

        # Bug #2: win then lose leaves streak stuck at 1
        _request_json(f"{base}/api/toss", method="POST", payload={"guess": "HEADS"})
        _, loss = _request_json(f"{base}/api/toss", method="POST", payload={"guess": "HEADS"})
        assert loss["won"] is False
        assert loss["stats"]["current_streak"] == 1

        # Bug #3: toss_many(0) triggers 500 ZeroDivisionError
        s3, err3 = _request_json(f"{base}/api/toss", method="POST", payload={"count": 0})
        assert s3 == 500
        assert "ZeroDivisionError" in err3["error"]
    finally:
        server.shutdown()
        server.server_close()
