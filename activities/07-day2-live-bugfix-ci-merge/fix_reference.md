# On-the-Fly Fix Reference (`coin_toss/engine.py`)

During **Activity 07**, replace the buggy `win_rate` method in `coin_toss/engine.py` with:

```python
    def win_rate(self) -> float:
        """Return win percentage (0.0 to 100.0), returning 0.0 if no predictions made."""
        if self.predictions == 0:
            return 0.0
        return round((self.wins / self.predictions) * 100, 2)
```

Then verify locally, commit, and push to the PR branch:
```bash
.venv/bin/ruff check .
.venv/bin/pytest --junitxml=reports/junit.xml --cov=coin_toss --cov-report=term-missing --cov-fail-under=80

git add coin_toss/engine.py
git commit -m "fix(engine): guard against ZeroDivisionError when predictions is 0"
git push -u origin demo/live-bugfix-pr
```
