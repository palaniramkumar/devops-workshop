"""LEGACY CODE (Intentionally contains Code Smells for Day 1 Refactoring Demo).

Spot the smells in this file during Game 2A (Code Smell Bingo):
1. Global mutable state (TOTAL, STREAK, HISTORY) makes tests order-dependent.
2. Tightly coupled randomness (random.randint called directly inside business logic).
3. Mixed concerns (prints directly to stdout while computing game state).
4. Magic numbers (0, 1, 10, 50) without named constants or clear intent.
5. Missing input validation (unexpected values silently count as a loss).
6. Long/duplicated conditional branches instead of clean helper functions.
"""

import random

TOTAL = 0
WINS = 0
STREAK = 0
HISTORY = []


def flip_and_score(g, bonus_mode=False):
    """Legacy procedural coin flip function with intentional code smells."""
    global TOTAL, WINS, STREAK
    n = random.randint(0, 1)
    if n == 0:
        res = "H"
    else:
        res = "T"
    TOTAL = TOTAL + 1
    if g == "h" or g == "H" or g == "heads" or g == "HEADS":
        if res == "H":
            WINS = WINS + 1
            STREAK = STREAK + 1
            if bonus_mode:
                pts = 10 + (STREAK * 50 if STREAK >= 3 else 0)
            else:
                pts = 10
            HISTORY.append((g, res, True, pts))
            print("YOU WIN! Outcome:", res, "Points:", pts)
            return True
        else:
            STREAK = 0
            HISTORY.append((g, res, False, 0))
            print("YOU LOSE! Outcome:", res)
            return False
    elif g == "t" or g == "T" or g == "tails" or g == "TAILS":
        if res == "T":
            WINS = WINS + 1
            STREAK = STREAK + 1
            if bonus_mode:
                pts = 10 + (STREAK * 50 if STREAK >= 3 else 0)
            else:
                pts = 10
            HISTORY.append((g, res, True, pts))
            print("YOU WIN! Outcome:", res, "Points:", pts)
            return True
        else:
            STREAK = 0
            HISTORY.append((g, res, False, 0))
            print("YOU LOSE! Outcome:", res)
            return False
    else:
        STREAK = 0
        print("Bad input maybe? Treated as loss:", g)
        return False
