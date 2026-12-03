"""Refresh the public profile and its pull request indexes."""

from pathlib import Path

from github_prs import fetch_prs
from render_contributions import render


if __name__ == "__main__":
    repository = Path(__file__).resolve().parents[1]
    pull_requests = fetch_prs()
    render(pull_requests, repository)
    print(f"Checked {len(pull_requests)} public pull requests.")
