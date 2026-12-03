"""Fetch public authored issues and submitted PR reviews."""
import json
import subprocess

from github_prs import ACCOUNT, VERIFIED_LICENSES


REPOSITORY = "nameWithOwner visibility licenseInfo { spdxId }"


def connection(query, variables, path):
    command = ["gh", "api", "--hostname", "github.com", "graphql", "--paginate", "--slurp",
               "-f", "query=" + query]
    for key, value in variables.items():
        command += ["-f", key + "=" + value]
    pages = json.loads(subprocess.check_output(command, text=True, timeout=240))
    nodes = {}
    for page in pages:
        if page.get("errors"):
            raise RuntimeError("Incomplete GitHub activity response")
        data = page["data"]
        for key in path:
            data = data[key]
        for node in data["nodes"]:
            nodes[node["id"]] = node
    if not pages or data["pageInfo"]["hasNextPage"]:
        raise RuntimeError("Incomplete activity pagination")
    expected = data.get("totalCount", data.get("issueCount"))
    if expected is not None and len(nodes) != expected:
        raise RuntimeError("Activity changed during pagination; retry")
    return list(nodes.values())


def classify(item, repo):
    name = repo["nameWithOwner"]
    license_id = (repo["licenseInfo"] or {}).get("spdxId")
    if license_id in {None, "NOASSERTION", "NONE"}:
        license_id = VERIFIED_LICENSES.get(name.casefold())
    return dict(item, repo=name, licensed=bool(license_id))


def fetch_activity():
    issues_query = """
    query($login:String!, $endCursor:String) {
      user(login:$login) {
        issues(first:100, after:$endCursor) {
          totalCount pageInfo { hasNextPage endCursor }
          nodes { id title url number state createdAt repository { %s } }
        }
      }
    }""" % REPOSITORY
    issues = connection(issues_query, {"login": ACCOUNT}, ["user", "issues"])
    result = []
    for issue in issues:
        repo = issue.pop("repository")
        if repo["visibility"] == "PUBLIC":
            result.append(classify(dict(issue, kind="issue"), repo))

    # Search discovers reviewed PRs. The count check rejects results at GitHub's search cap.
    search_query = """
    query($search:String!, $endCursor:String) {
      search(query:$search, type:ISSUE, first:100, after:$endCursor) {
        issueCount pageInfo { hasNextPage endCursor }
        nodes { ... on PullRequest { id number title url repository { %s } } }
      }
    }""" % REPOSITORY
    prs = connection(search_query, {
        "search": f"is:pr is:public reviewed-by:{ACCOUNT}"
    }, ["search"])
    review_query = """
    query($owner:String!, $name:String!, $number:Int!, $endCursor:String) {
      repository(owner:$owner,name:$name) {
        pullRequest(number:$number) {
          reviews(first:100,after:$endCursor) {
            totalCount pageInfo { hasNextPage endCursor }
            nodes { id url state submittedAt author { login } }
          }
        }
      }
    }"""
    for pr in prs:
        repo = pr["repository"]
        if repo["visibility"] != "PUBLIC":
            continue
        owner, name = repo["nameWithOwner"].split("/")
        # Int variables must use typed gh fields.
        query = review_query.replace("$number:Int!, ", "").replace(
            "number:$number", "number:" + str(pr["number"]))
        reviews = connection(query, {"owner": owner, "name": name},
                             ["repository", "pullRequest", "reviews"])
        for review in reviews:
            author = (review.get("author") or {}).get("login", "")
            if author.casefold() == ACCOUNT.casefold() and review["submittedAt"]:
                result.append(classify(dict(
                    review, kind="review", number=pr["number"], title=pr["title"]
                ), repo))
    return result
