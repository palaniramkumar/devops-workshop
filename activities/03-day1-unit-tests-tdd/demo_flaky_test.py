"""Demonstrates why testing unmocked randomness produces a Flaky Test."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from coin_toss.engine import HEADS, CoinTosser  # noqa: E402

tosser = CoinTosser()  # Uses real random.choice!
passes = 0
trials = 10

for i in range(1, trials + 1):
    outcome = tosser.toss()
    ok = outcome == HEADS
    passes += int(ok)
    status = "PASS" if ok else "FAIL (Flaky!)"
    print(f"Run #{i:02d}: got {outcome:<5} -> {status}")

print(f"\nSummary: Passed {passes}/{trials} runs. A test like this breaks CI randomly!")
