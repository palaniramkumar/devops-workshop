"""Live demo script showing why coin_toss/legacy.py is hard to test and maintain."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from coin_toss import legacy  # noqa: E402

print("--- 1. Calling legacy.flip_and_score('banana') (invalid input!) ---")
result = legacy.flip_and_score("banana")
print("Returned:", result, "-> No error raised! Silently failed.\n")

print("--- 2. Global state leaks across calls ---")
legacy.flip_and_score("heads")
legacy.flip_and_score("heads")
print(f"Global TOTAL={legacy.TOTAL}, WINS={legacy.WINS}, STREAK={legacy.STREAK}")
print(f"Global HISTORY length={len(legacy.HISTORY)}")
print("Problem: Test #2 depends on what Test #1 left inside global variables!")
