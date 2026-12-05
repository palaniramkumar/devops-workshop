"""Standalone Audit & Distributed Leaderboard Microservice (Service B).

Demonstrates Microservices and Event-Driven / Pub-Sub architecture (Module 3 & 5)
using only Python's standard library.
"""

import json
import os
import threading
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from coin_toss.engine import SIDES


class AuditLedger:
    """Thread-safe in-memory ledger aggregating coin-toss events across callers."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self.events_received = 0
        self._players: dict[str, dict] = {}

    def record_event(self, player: str, guess: str, outcome: str, won: bool) -> dict:
        """Validate and record a TossCompleted event."""
        if not isinstance(player, str) or not player.strip():
            raise ValueError("player must be a non-empty string.")
        if guess not in SIDES or outcome not in SIDES:
            raise ValueError("guess and outcome must be 'HEADS' or 'TAILS'.")
        if not isinstance(won, bool):
            raise ValueError("won must be a boolean.")

        clean_player = player.strip()
        with self._lock:
            self.events_received += 1
            entry = self._players.setdefault(
                clean_player,
                {"player": clean_player, "tosses": 0, "wins": 0, "win_rate": 0.0},
            )
            entry["tosses"] += 1
            if won:
                entry["wins"] += 1
            entry["win_rate"] = round((entry["wins"] / entry["tosses"]) * 100, 2)
            return {"events_received": self.events_received, "player_stats": dict(entry)}

    def leaderboard(self) -> dict:
        """Return players sorted by wins (descending), then win_rate."""
        with self._lock:
            ranked = sorted(
                (dict(item) for item in self._players.values()),
                key=lambda row: (-row["wins"], -row["win_rate"], row["player"]),
            )
            return {
                "events_received": self.events_received,
                "players": ranked,
            }


def make_audit_handler(ledger: AuditLedger) -> type[BaseHTTPRequestHandler]:
    """Create an HTTP handler bound to an AuditLedger instance."""

    class AuditHandler(BaseHTTPRequestHandler):
        def log_message(self, format: str, *args) -> None:  # noqa: A002
            if os.environ.get("VERBOSE") == "1":
                super().log_message(format, *args)

        def _send_json(self, status: int, payload: dict) -> None:
            body = json.dumps(payload).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self) -> None:  # noqa: N802
            if self.path == "/health":
                self._send_json(
                    HTTPStatus.OK,
                    {"status": "ok", "service": "audit-leaderboard"},
                )
                return

            if self.path == "/api/leaderboard":
                self._send_json(HTTPStatus.OK, ledger.leaderboard())
                return

            self._send_json(HTTPStatus.NOT_FOUND, {"error": "Not found"})

        def do_POST(self) -> None:  # noqa: N802
            if self.path != "/api/events":
                self._send_json(HTTPStatus.NOT_FOUND, {"error": "Not found"})
                return

            length = int(self.headers.get("Content-Length", "0"))
            raw = self.rfile.read(length) if length > 0 else b"{}"
            try:
                data = json.loads(raw.decode("utf-8"))
            except json.JSONDecodeError:
                self._send_json(HTTPStatus.BAD_REQUEST, {"error": "Invalid JSON body"})
                return

            try:
                ack = ledger.record_event(
                    player=data.get("player", ""),
                    guess=data.get("guess", ""),
                    outcome=data.get("outcome", ""),
                    won=data.get("won"),
                )
                self._send_json(HTTPStatus.CREATED, ack)
            except ValueError as exc:
                self._send_json(HTTPStatus.BAD_REQUEST, {"error": str(exc)})

    return AuditHandler


def create_audit_server(host: str = "127.0.0.1", port: int = 8001) -> ThreadingHTTPServer:
    """Create and return the Audit & Leaderboard HTTP server."""
    ledger = AuditLedger()
    return ThreadingHTTPServer((host, port), make_audit_handler(ledger))


def main() -> None:
    """CLI entrypoint for Service B (Audit & Leaderboard)."""
    host = os.environ.get("AUDIT_HOST", "127.0.0.1")
    port = int(os.environ.get("AUDIT_PORT", "8001"))
    server = create_audit_server(host=host, port=port)
    print(f"Audit & Leaderboard Microservice (Service B) running at http://{host}:{port}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down Audit service...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
