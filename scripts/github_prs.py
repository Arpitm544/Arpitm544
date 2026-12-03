"""Read Arpit's public pull requests using the GitHub CLI's current credentials."""

import json
import subprocess


ACCOUNT = "Arpitm544"
QUERY = """
query($login: String!, $endCursor: String) {
  user(login: $login) {
    pullRequests(first: 100, after: $endCursor, orderBy: {field: CREATED_AT, direction: ASC}) {
      totalCount
      pageInfo { hasNextPage endCursor }
      nodes {
        id number title url state updatedAt createdAt mergedAt
        repository { nameWithOwner visibility licenseInfo { spdxId } }
      }
    }
  }
}
"""

# OpenML's root license includes BSD-3-Clause alongside third-party notices.
# https://github.com/openml/openml-python/blob/main/LICENSE
VERIFIED_LICENSES = {"openml/openml-python": "BSD-3-Clause"}


def fetch_prs():
    """Return public PRs with their base repository and current state."""
    command = ["gh", "api", "--hostname", "github.com", "graphql", "--paginate",
               "--slurp", "-f", "query=" + QUERY, "-f", "login=" + ACCOUNT]
    pages = json.loads(subprocess.check_output(command, text=True, timeout=180))
    collected = {}
    for page in pages:
        if page.get("errors"):
            raise RuntimeError("GitHub returned incomplete pull request data")
        connection = page["data"]["user"]["pullRequests"]
        for pr in connection["nodes"]:
            collected[pr["id"]] = pr
    if not pages or connection["pageInfo"]["hasNextPage"] or len(collected) != connection["totalCount"]:
        raise RuntimeError("Pull request pagination was incomplete; retry the refresh")

    result = []
    for pr in collected.values():
        repo = pr["repository"]
        if repo["visibility"] != "PUBLIC":
            continue
        name = repo["nameWithOwner"]
        spdx = (repo["licenseInfo"] or {}).get("spdxId")
        if spdx in {None, "NOASSERTION", "NONE"}:
            spdx = VERIFIED_LICENSES.get(name.casefold())
        result.append({
            "repo": name,
            "licensed": bool(spdx),
            "number": pr["number"],
            "title": pr["title"],
            "url": pr["url"],
            "state": pr["state"].lower(),
            "updatedAt": pr["updatedAt"],
            "createdAt": pr["createdAt"],
            "mergedAt": pr["mergedAt"],
        })
    return result
