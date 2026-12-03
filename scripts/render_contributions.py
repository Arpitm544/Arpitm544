"""Update generated regions while preserving the handwritten profile and archive."""

from collections import Counter, defaultdict
from datetime import date
from html import escape
from pathlib import Path
import re


OWNER = "Arpitm544"
REPO_NAME = re.compile(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+")
PROJECT_SLOT = re.compile(
    r"(<!-- profile:project ([^ ]+) -->)\n.*?(<!-- /profile:project -->)", re.S
)
STATE_LABEL = {"open": "open", "merged": "merged", "closed": "closed without merge"}


def region(text, name, value):
    start = f"<!-- profile:{name} -->"
    end = f"<!-- /profile:{name} -->"
    if text.count(start) != 1 or text.count(end) != 1:
        raise ValueError(f"Expected one pair of {name} markers")
    before, old = text.split(start)
    _, after = old.split(end)
    return f"{before}{start}\n{value}\n{end}{after}"


def link(pr, include_project=False):
    repo, number = pr["repo"], pr["number"]
    if not REPO_NAME.fullmatch(repo) or type(number) is not int or number < 1:
        raise ValueError("Invalid GitHub pull request identifier")
    # Titles are external text. Keep their punctuation literal inside the link label.
    title = escape(" ".join(pr["title"].split()), quote=False)
    title = re.sub(r"([\\\[\]*_`~|])", r"\\\1", title)
    prefix = f"{repo}#{number}" if include_project else f"#{number}"
    return f"[{prefix} {title}](https://github.com/{repo}/pull/{number})"


def project_pulls(prs, summary=None):
    if not prs:
        return ""
    lines = [
        f"- {link(pr)} · {STATE_LABEL[pr['state']]}"
        for pr in sorted(prs, key=lambda pr: pr["number"], reverse=True)
    ]
    summary = summary or f"Pull requests ({len(prs)})"
    return f"<details>\n<summary>{summary}</summary>\n\n" + "\n".join(lines) + "\n\n</details>"


def archive(text, prs):
    groups = defaultdict(list)
    for pr in prs:
        groups[pr["repo"].casefold()].append(pr)

    def populate(slot):
        items = groups.pop(slot[2].casefold(), [])
        return f"{slot[1]}\n{project_pulls(items)}\n{slot[3]}"

    text = PROJECT_SLOT.sub(populate, text)
    extra = []
    for key in sorted(groups):
        repo = groups[key][0]["repo"]
        extra.append(f"## [{repo}](https://github.com/{repo})\n\n{project_pulls(groups[key])}")
    return region(text, "more-projects", "\n\n".join(extra))


def render(prs, root):
    """Render a complete public PR snapshot. Leave unchanged files untouched."""
    root = Path(root)
    names = ["README.md", "CONTRIBUTIONS.md", "COLLABORATIONS.md"]
    original = {name: (root / name).read_text(encoding="utf-8") for name in names}
    profile, upstream, other = (original[name] for name in names)

    owned = defaultdict(list)
    external, collaborations = [], []
    for pr in prs:
        if pr["repo"].partition("/")[0].casefold() == OWNER.casefold():
            owned[pr["repo"]].append(pr)
        elif pr["licensed"]:
            external.append(pr)
        else:
            collaborations.append(pr)

    upstream = archive(upstream, external)
    other = archive(other, collaborations)
    groups = [project_pulls(owned[repo], f"{repo} ({len(owned[repo])})") for repo in sorted(owned, key=str.casefold)]
    own_text = "## Pull requests to my own projects\n\n" + "\n\n".join(groups) if groups else ""
    other = region(other, "personal-projects", own_text)

    counts = Counter(pr["state"] for pr in external)
    projects = len(set(re.findall(r"^## \[([^\]]+)\]\(https://github\.com/", upstream, re.M | re.I)))
    issues = sum(map(int, re.findall(r"<summary>Issues I opened \((\d+)\)</summary>", upstream)))
    reviews = sum(map(int, re.findall(r"<summary>Submitted reviews \((\d+)\)</summary>", upstream)))
    summary = (
        f"**{len(external)} pull requests** ({counts['merged']} merged, {counts['open']} open, "
        f"{counts['closed']} closed without merge) · **{issues} issues** · "
        f"**{reviews} submitted reviews** across **{projects} repositories**."
    )
    upstream = region(upstream, "summary", summary)
    profile = region(profile, "summary", (
        f"My work across **{projects} upstream projects** includes **{len(external)} pull requests** "
        f"({counts['merged']} merged), **{issues} issues**, and **{reviews} code reviews**."
    ))

    # Comment and label edits do not displace a newly opened or merged pull request.
    recent = sorted(prs, key=lambda pr: (pr["mergedAt"] or pr["createdAt"], pr["url"]), reverse=True)[:3]
    rows = []
    for pr in recent:
        event = date.fromisoformat((pr["mergedAt"] or pr["createdAt"])[:10])
        label = "Merged" if pr["mergedAt"] else "Opened"
        suffix = " · closed without merge" if pr["state"] == "closed" else ""
        rows.append(f"- {label} {event:%d %b %Y} · {link(pr, include_project=True)}{suffix}")
    recent_text = "### Recent public pull requests\n\n" + "\n".join(rows) if rows else ""
    profile = region(profile, "recent", recent_text)

    for name, content in zip(names, (profile, upstream, other)):
        if content != original[name]:
            (root / name).write_text(content, encoding="utf-8")
