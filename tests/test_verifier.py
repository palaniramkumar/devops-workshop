"""Unit tests for tools/verify_workshop.py (AST clone detection & HTML reporting)."""

from tools.verify_workshop import ast_similarity, detect_clones, render_html_report


def test_ast_similarity_catches_renamed_variables_and_stripped_comments() -> None:
    student_a = '''
def calculate_round_points(won: bool, current_streak: int) -> int:
    """Compute player score."""
    if current_streak < 0:
        raise ValueError("negative streak")
    if not won:
        return 0
    bonus = 40 if current_streak >= 5 else 10
    return 10 + bonus
'''
    # Student B copied Student A's code and renamed every identifier & removed docstrings!
    student_b = """
def score_calc(is_win: bool, s: int) -> int:
    # my own work :)
    if s < 0:
        raise ValueError("bad")
    if not is_win:
        return 0
    extra = 40 if s >= 5 else 10
    return 10 + extra
"""
    score = ast_similarity(student_a, student_b)
    assert score >= 0.90


def test_detect_clones_ignores_distinct_features() -> None:
    submissions = [
        {
            "pr_number": 10,
            "author": "alice",
            "filename": "coin_toss/challenges/scoring.py",
            "code": (
                "def calculate_round_points(won, streak):\n"
                "    if streak < 0:\n"
                "        raise ValueError('bad')\n"
                "    return 0 if not won else 10 + (40 if streak >= 5 else 0)\n"
            ),
        },
        {
            "pr_number": 11,
            "author": "bob",
            "filename": "coin_toss/challenges/scoring.py",
            "code": (
                "def calc(w, st):\n"
                "    if st < 0:\n"
                "        raise ValueError('oops')\n"
                "    return 0 if not w else 10 + (40 if st >= 5 else 0)\n"
            ),
        },
        {
            "pr_number": 12,
            "author": "charlie",
            "filename": "coin_toss/challenges/analyzer.py",
            "code": (
                "def analyze_history(items):\n"
                "    heads = sum(1 for x in items if x == 'HEADS')\n"
                "    tails = len(items) - heads\n"
                "    for idx, val in enumerate(items):\n"
                "        if idx > 0 and val == items[idx - 1]:\n"
                "            pass\n"
                "    return {'total': len(items), 'heads': heads, 'tails': tails}\n"
            ),
        },
    ]

    alerts = detect_clones(submissions, threshold=0.85)
    assert len(alerts) == 1
    assert alerts[0]["pr_a"] == 10
    assert alerts[0]["pr_b"] == 11
    assert alerts[0]["similarity_pct"] >= 85.0


def test_render_html_report_includes_pr_and_clone_warning() -> None:
    html_out = render_html_report(
        summaries=[
            {
                "pr_number": 5,
                "author": "alice",
                "title": "Add scoring",
                "state": "open",
                "commits": 2,
                "ci_status": "success",
                "suggested_points": 125,
                "url": "https://github.com/palaniramkumar/devops-workshop/pull/5",
            }
        ],
        clones=[],
        repo="palaniramkumar/devops-workshop",
    )
    assert "@alice" in html_out
    assert "No high-similarity structural clones detected" in html_out
