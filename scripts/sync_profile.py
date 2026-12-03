"""Refresh the public profile and its pull request indexes."""

from pathlib import Path

from github_prs import fetch_prs
from github_activity import fetch_activity
from render_contributions import render


if __name__ == "__main__":
    repository = Path(__file__).resolve().parents[1]
    pull_requests = fetch_prs()
    activity = fetch_activity()
    render(pull_requests, repository, activity)
    print(f"Checked {len(activity)} public issues and submitted reviews.")
    print(f"Checked {len(pull_requests)} public pull requests.")
