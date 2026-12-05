"""Zero-dependency HTTP web server and JSON API for Toss the Coin."""

import json
import os
import urllib.error
import urllib.request
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Callable, Sequence

from coin_toss.engine import HEADS, CoinTosser

STATIC_DIR = Path(__file__).resolve().parent / "static"


class DemoBuggyTosser(CoinTosser):
    """Subclasses CoinTosser with 3 intentional bugs for Day 1 Game 1 (Bug Bounty Speedrun).

    Activated ONLY when DEMO_BUGS=1 is set in the environment.
    Planted bugs:
      1. Case-sensitivity bug: lowercase guesses like 'heads' raise ValueError.
      2. Streak bug: losing a guess fails to reset current_streak back to 0.
      3. Multi-toss crash: toss_many(0) divides by zero instead of clean 400 validation.
    """

    def predict(self, guess: str) -> dict:
        if guess != guess.upper():
            raise ValueError(
                "BUG #1 (Case Sensitivity): Only UPPERCASE guesses accepted in v0.1-beta!"
            )
        outcome = self.toss()
        won = guess == outcome
        self.stats.predictions += 1
        if won:
            self.stats.wins += 1
            self.stats.current_streak += 1
            if self.stats.current_streak > self.stats.best_streak:
                self.stats.best_streak = self.stats.current_streak
        else:
            # BUG #2: Forgot to reset self.stats.current_streak = 0 on loss!
            pass
        return {
            "guess": guess,
            "outcome": outcome,
            "won": won,
            "stats": self.stats.to_dict(),
        }

    def toss_many(self, count: int) -> dict:
        # BUG #3: No validation for count <= 0 -> ZeroDivisionError (500 crash)!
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


class AppState:
    """Holds server-wide game state and demo mode configuration."""

    def __init__(
        self,
        buggy: bool = False,
        selector: Callable[[Sequence[str]], str] | None = None,
        audit_url: str | None = None,
    ) -> None:
        self.buggy = buggy
        self.selector = selector
        self.audit_url = audit_url
        self.tosser = self._make_tosser()

    def _make_tosser(self) -> CoinTosser:
        if self.buggy:
            return DemoBuggyTosser(selector=self.selector)
        return CoinTosser(selector=self.selector)

    def reset(self) -> dict:
        self.tosser = self._make_tosser()
        return self.tosser.stats.to_dict()

    def publish_audit_event(self, player: str, guess: str, outcome: str, won: bool) -> str:
        """Publish toss outcome to Service B (fail-open if Service B is offline)."""
        if not self.audit_url:
            return "disabled"
        payload = json.dumps(
            {"player": player, "guess": guess, "outcome": outcome, "won": won}
        ).encode("utf-8")
        req = urllib.request.Request(
            self.audit_url,
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=1.5) as resp:
                return "recorded" if 200 <= resp.status < 300 else "offline"
        except (OSError, TimeoutError, urllib.error.URLError, ValueError):
            return "offline"


def make_handler(app_state: AppState) -> type[BaseHTTPRequestHandler]:
    """Create a request handler bound to a specific AppState instance."""

    class CoinTossHandler(BaseHTTPRequestHandler):
        def log_message(self, format: str, *args) -> None:  # noqa: A002
            # Silence noisy stdout logs during automated tests unless VERBOSE=1
            if os.environ.get("VERBOSE") == "1":
                super().log_message(format, *args)

        def _send_json(self, status: int, payload: dict) -> None:
            body = json.dumps(payload).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def _read_json_body(self) -> dict:
            length = int(self.headers.get("Content-Length", "0"))
            raw = self.rfile.read(length) if length > 0 else b"{}"
            return json.loads(raw.decode("utf-8"))

        def do_GET(self) -> None:  # noqa: N802
            if self.path == "/" or self.path == "/index.html":
                html_path = STATIC_DIR / "index.html"
                content = html_path.read_bytes()
                self.send_response(HTTPStatus.OK)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(content)))
                self.end_headers()
                self.wfile.write(content)
                return

            if self.path == "/health":
                self._send_json(
                    HTTPStatus.OK,
                    {"status": "ok", "mode": "buggy" if app_state.buggy else "clean"},
                )
                return

            if self.path == "/api/stats":
                self._send_json(
                    HTTPStatus.OK,
                    {
                        "mode": "buggy" if app_state.buggy else "clean",
                        "stats": app_state.tosser.stats.to_dict(),
                    },
                )
                return

            self._send_json(HTTPStatus.NOT_FOUND, {"error": "Not found"})

        def do_POST(self) -> None:  # noqa: N802
            if self.path == "/api/reset":
                stats = app_state.reset()
                self._send_json(HTTPStatus.OK, {"message": "Stats reset", "stats": stats})
                return

            if self.path == "/api/toss":
                try:
                    data = self._read_json_body()
                except json.JSONDecodeError:
                    self._send_json(HTTPStatus.BAD_REQUEST, {"error": "Invalid JSON body"})
                    return

                try:
                    if "guess" in data:
                        result = app_state.tosser.predict(data["guess"])
                        player = str(data.get("player") or "anonymous")
                        result["audit_status"] = app_state.publish_audit_event(
                            player=player,
                            guess=result["guess"],
                            outcome=result["outcome"],
                            won=result["won"],
                        )
                        self._send_json(HTTPStatus.OK, result)
                    elif "count" in data:
                        result = app_state.tosser.toss_many(data["count"])
                        self._send_json(HTTPStatus.OK, result)
                    else:
                        outcome = app_state.tosser.toss()
                        self._send_json(
                            HTTPStatus.OK,
                            {
                                "outcome": outcome,
                                "stats": app_state.tosser.stats.to_dict(),
                            },
                        )
                except ValueError as exc:
                    self._send_json(HTTPStatus.BAD_REQUEST, {"error": str(exc)})
                except Exception as exc:  # noqa: BLE001
                    self._send_json(
                        HTTPStatus.INTERNAL_SERVER_ERROR,
                        {"error": f"Server crash: {type(exc).__name__}: {exc}"},
                    )
                return

            self._send_json(HTTPStatus.NOT_FOUND, {"error": "Not found"})

    return CoinTossHandler


def create_server(
    host: str = "127.0.0.1",
    port: int = 8000,
    buggy: bool = False,
    selector: Callable[[Sequence[str]], str] | None = None,
    audit_url: str | None = None,
) -> ThreadingHTTPServer:
    """Create and return an HTTP server instance without starting the forever loop."""
    state = AppState(buggy=buggy, selector=selector, audit_url=audit_url)
    handler_cls = make_handler(state)
    return ThreadingHTTPServer((host, port), handler_cls)


def main() -> None:
    """CLI entrypoint for launching the Toss the Coin web server."""
    host = os.environ.get("HOST", "127.0.0.1")
    port = int(os.environ.get("PORT", "8000"))
    buggy = os.environ.get("DEMO_BUGS", "0") == "1"
    audit_url = os.environ.get("AUDIT_URL")
    server = create_server(host=host, port=port, buggy=buggy, audit_url=audit_url)
    mode_label = "v0.1-beta (DEMO_BUGS=1)" if buggy else "v1.0 (Clean)"
    print(f"Toss the Coin [{mode_label}] running at http://{host}:{port}")
    if audit_url:
        print(f"Publishing TossEvents -> {audit_url}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down Toss the Coin server...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
