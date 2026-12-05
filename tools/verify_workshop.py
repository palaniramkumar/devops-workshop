"""Instructor PR Verifier & AST Structural Clone Detector for multi-student GitHub PRs.

Uses only Python standard library modules so it works with zero extra installs.
Usage:
    python3 tools/verify_workshop.py --repo palaniramkumar/devops-workshop
"""

import argparse
import ast
import difflib
import html
import json
import os
import shutil
import ssl
import subprocess
import urllib.error
import urllib.request
from pathlib import Path


class _AstNormalizer(ast.NodeTransformer):
    """Normalizes variable, argument, and function names while stripping docstrings."""

    def __init__(self) -> None:
        self._mapping: dict[str, str] = {}
        self._counter = 0

    def _norm(self, original: str, prefix: str) -> str:
        if original not in self._mapping:
            self._mapping[original] = f"{prefix}_{self._counter}"
            self._counter += 1
        return self._mapping[original]

    def _strip_docstring(self, body: list[ast.stmt]) -> list[ast.stmt]:
        if (
            body
            and isinstance(body[0], ast.Expr)
            and isinstance(body[0].value, ast.Constant)
            and isinstance(body[0].value.value, str)
        ):
            return body[1:]
        return body

    def visit_Module(self, node: ast.Module) -> ast.AST:  # noqa: N802
        node.body = self._strip_docstring(node.body)
        return self.generic_visit(node)

    def visit_FunctionDef(self, node: ast.FunctionDef) -> ast.AST:  # noqa: N802
        node.name = self._norm(node.name, "fn")
        node.body = self._strip_docstring(node.body)
        return self.generic_visit(node)

    def visit_arg(self, node: ast.arg) -> ast.AST:
        node.arg = self._norm(node.arg, "arg")
        return self.generic_visit(node)

    def visit_Name(self, node: ast.Name) -> ast.AST:  # noqa: N802
        # Keep common built-in exception/type names recognizable, normalize user symbols
        preserved = {"ValueError", "TypeError", "ZeroDivisionError", "True", "False", "None"}
        if node.id not in preserved:
            node.id = self._norm(node.id, "var")
        return node


def normalize_ast_source(source: str) -> str:
    """Parse Python code and return a structurally normalized AST string."""
    tree = ast.parse(source)
    normalized = _AstNormalizer().visit(tree)
    ast.fix_missing_locations(normalized)
    return ast.dump(normalized, include_attributes=False)


def ast_similarity(source_a: str, source_b: str) -> float:
    """Compute structural similarity [0.0, 1.0] between two Python source strings."""
    try:
        norm_a = normalize_ast_source(source_a)
        norm_b = normalize_ast_source(source_b)
    except SyntaxError:
        return 0.0
    return round(difflib.SequenceMatcher(None, norm_a, norm_b).ratio(), 4)


def detect_clones(submissions: list[dict], threshold: float = 0.85) -> list[dict]:
    """Compare challenge submissions pairwise across different PRs and flag high similarity."""
    alerts: list[dict] = []
    for idx, left in enumerate(submissions):
        if len(left.get("code", "").strip()) < 50:
            continue
        for right in submissions[idx + 1 :]:
            if left["pr_number"] == right["pr_number"]:
                continue
            if len(right.get("code", "").strip()) < 50:
                continue
            ratio = ast_similarity(left["code"], right["code"])
            if ratio >= threshold:
                alerts.append(
                    {
                        "pr_a": left["pr_number"],
                        "author_a": left["author"],
                        "file_a": left["filename"],
                        "pr_b": right["pr_number"],
                        "author_b": right["author"],
                        "file_b": right["filename"],
                        "similarity_pct": round(ratio * 100, 1),
                    }
                )
    return alerts


def _http_get(url: str, headers: dict[str, str]) -> str:
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=10) as resp:
            return resp.read().decode("utf-8", errors="replace")
    except urllib.error.URLError as exc:
        # On macOS python.org builds without Install Certificates.command, fall back to
        # system curl which verifies TLS against macOS System Keychain roots.
        if isinstance(exc.reason, ssl.SSLCertVerificationError) and shutil.which("curl"):
            cmd = ["curl", "-fsSL"]
            for k, v in headers.items():
                cmd.extend(["-H", f"{k}: {v}"])
            cmd.append(url)
            res = subprocess.run(cmd, capture_output=True, text=True, check=False)
            if res.returncode == 0:
                return res.stdout
            raise urllib.error.URLError(res.stderr.strip() or "curl request failed") from exc
        raise


def _gh_get_json(url: str, token: str | None = None):
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "devops-workshop-verifier",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return json.loads(_http_get(url, headers))


def _gh_get_text(url: str, token: str | None = None) -> str:
    headers = {"User-Agent": "devops-workshop-verifier"}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return _http_get(url, headers)


def fetch_pr_summaries(
    repo: str,
    state: str = "all",
    token: str | None = None,
) -> tuple[list[dict], list[dict]]:
    """Fetch PRs, CI check-run status, and challenge files from GitHub REST API."""
    base = f"https://api.github.com/repos/{repo}"
    prs = _gh_get_json(f"{base}/pulls?state={state}&per_page=50", token=token)
    summaries: list[dict] = []
    submissions: list[dict] = []

    for pr in prs:
        num = pr["number"]
        author = pr["user"]["login"]
        head_sha = pr["head"]["sha"]
        title = pr["title"]
        pr_state = "merged" if pr.get("merged_at") else pr["state"]

        commits = _gh_get_json(f"{base}/pulls/{num}/commits?per_page=30", token=token)
        files = _gh_get_json(f"{base}/pulls/{num}/files?per_page=30", token=token)
        checks = _gh_get_json(f"{base}/commits/{head_sha}/check-runs", token=token)

        conclusions = [c.get("conclusion") or c.get("status") for c in checks.get("check_runs", [])]
        if not conclusions:
            ci_status = "pending"
        elif all(c == "success" for c in conclusions):
            ci_status = "success"
        elif any(c in {"failure", "timed_out", "action_required"} for c in conclusions):
            ci_status = "failure"
        else:
            ci_status = conclusions[0]

        changed_py = [
            f for f in files if f["filename"].endswith(".py") and f.get("status") != "removed"
        ]
        for f in changed_py:
            if "coin_toss/challenges/" in f["filename"]:
                raw_url = f.get("raw_url")
                code = _gh_get_text(raw_url, token=token) if raw_url else ""
                submissions.append(
                    {
                        "pr_number": num,
                        "author": author,
                        "filename": f["filename"],
                        "code": code,
                    }
                )

        points = 0
        if ci_status == "success":
            points += 100
        if len(commits) >= 2:
            points += 25

        summaries.append(
            {
                "pr_number": num,
                "author": author,
                "title": title,
                "state": pr_state,
                "commits": len(commits),
                "ci_status": ci_status,
                "files": [f["filename"] for f in changed_py],
                "suggested_points": points,
                "url": pr["html_url"],
            }
        )

    clones = detect_clones(submissions)
    return summaries, clones


def render_html_report(summaries: list[dict], clones: list[dict], repo: str) -> str:
    """Render an offline-viewable HTML PR & Clone Verification report."""
    rows = []
    for item in summaries:
        badge_color = (
            "#22c55e"
            if item["ci_status"] == "success"
            else ("#ef4444" if item["ci_status"] == "failure" else "#f59e0b")
        )
        url = html.escape(item["url"])
        ci_text = html.escape(item["ci_status"])
        rows.append(
            "<tr>"
            f"<td><a href='{url}' target='_blank'>#{item['pr_number']}</a></td>"
            f"<td>@{html.escape(item['author'])}</td>"
            f"<td>{html.escape(item['title'])}</td>"
            f"<td>{html.escape(item['state'])}</td>"
            f"<td>{item['commits']}</td>"
            f"<td style='color:{badge_color};font-weight:700;'>{ci_text}</td>"
            f"<td>{item['suggested_points']}</td>"
            "</tr>"
        )

    clone_items = "".join(
        f"<li><strong>PR #{c['pr_a']} (@{html.escape(c['author_a'])})</strong> ↔ "
        f"<strong>PR #{c['pr_b']} (@{html.escape(c['author_b'])})</strong>: "
        f"<code>{c['similarity_pct']}%</code> AST similarity "
        f"({html.escape(c['file_a'])} vs {html.escape(c['file_b'])})</li>"
        for c in clones
    )
    clone_section = (
        f"<ul>{clone_items}</ul>"
        if clones
        else "<p style='color:#22c55e;'>No high-similarity structural clones detected.</p>"
    )

    table_body = "".join(rows) or "<tr><td colspan='7'>No Pull Requests found yet.</td></tr>"
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <title>Workshop PR Verification Report — {html.escape(repo)}</title>
  <style>
    body {{ font-family: system-ui, sans-serif; background:#0b1120; color:#f8fafc; padding:28px; }}
    h1 {{ margin-top:0; }}
    a {{ color:#38bdf8; }}
    table {{ width:100%; border-collapse:collapse; margin:16px 0; background:#111827; }}
    th, td {{ border:1px solid #334155; padding:9px 12px; text-align:left; }}
    th {{ background:#1e293b; color:#38bdf8; }}
    .panel {{ background:#1e293b; border:1px solid #334155; border-radius:12px; padding:16px; }}
  </style>
</head>
<body>
  <h1>Verified Student Pull Requests — {html.escape(repo)}</h1>
  <table>
    <thead>
      <tr>
        <th>PR</th><th>Author</th><th>Title</th><th>State</th>
        <th>Commits</th><th>CI Status</th><th>Suggested Pts</th>
      </tr>
    </thead>
    <tbody>{table_body}</tbody>
  </table>
  <div class="panel">
    <h2>AST Structural Clone Alerts (&gt;= 85% match)</h2>
    {clone_section}
  </div>
</body>
</html>
"""


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify workshop student PRs & detect AST clones.")
    parser.add_argument(
        "--repo",
        default="palaniramkumar/devops-workshop",
        help="GitHub owner/repo (default: palaniramkumar/devops-workshop)",
    )
    parser.add_argument("--state", default="all", choices=["open", "closed", "all"])
    parser.add_argument("--output", default="reports/workshop-prs.html")
    args = parser.parse_args()

    token = os.environ.get("GITHUB_TOKEN")
    try:
        summaries, clones = fetch_pr_summaries(args.repo, state=args.state, token=token)
    except urllib.error.URLError as exc:
        hint = (
            " (Note: if the repo is Private, make it Public on GitHub or export GITHUB_TOKEN=...)"
            if "404" in str(exc)
            else ""
        )
        raise SystemExit(f"GitHub API request failed: {exc}{hint}") from exc

    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(render_html_report(summaries, clones, args.repo), encoding="utf-8")

    print(f"Scanned {len(summaries)} PR(s) on {args.repo}. Clone alerts: {len(clones)}")
    for item in summaries:
        print(
            f"  #{item['pr_number']} @{item['author']} | {item['ci_status']} | "
            f"commits={item['commits']} | pts={item['suggested_points']}"
        )
    print(f"HTML report written to: {out_path}")


if __name__ == "__main__":
    main()
