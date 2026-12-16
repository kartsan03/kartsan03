#!/usr/bin/env python3
"""Refresh the generated parts of README.md from the GitHub API.

Each generated part sits between <!-- name starts --> and <!-- name ends -->.
"""
import json
import os
import re
import urllib.parse
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

USER = "kartsan03"
README = Path(__file__).with_name("README.md")
RECENT = 6  # rows in "Recently merged"
TOP = 8  # projects in the table; the rest go on one line under it


def get(url):
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": f"{USER}-readme"})
    if token := os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", f"Bearer {token}")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def merged_prs():
    """Merged PRs by USER in repositories USER does not own."""
    q = urllib.parse.quote(f"author:{USER} is:pr is:merged -user:{USER}")
    items, page = [], 1
    while True:
        data = get(f"https://api.github.com/search/issues?q={q}&per_page=100&page={page}")
        items += data["items"]
        if not data["items"] or len(items) >= data["total_count"]:
            return items
        page += 1


def repo_of(pr):
    return pr["repository_url"].removeprefix("https://api.github.com/repos/")


def merged_at(pr):
    return (pr.get("pull_request") or {}).get("merged_at") or pr["closed_at"]


def clean_title(title):
    """'fix(core): keep x' -> 'Keep x'."""
    title = re.sub(r"[‎‏]", "", title).strip()
    title = re.sub(r"^[\w-]+(\([^)]*\))?!?:\s*", "", title)
    return title[:1].upper() + title[1:]


def stars(n):
    return f"{n / 1000:.0f}k" if n >= 10_000 else f"{n / 1000:.1f}k" if n >= 1000 else str(n)


def pulls_link(repo):
    return f"https://github.com/{repo}/pulls?q=is%3Apr+author%3A{USER}+is%3Amerged"


def replace(text, name, body, inline=False):
    pattern = re.compile(rf"(<!-- {name} starts -->).*?(<!-- {name} ends -->)", re.S)
    if not pattern.search(text):
        raise SystemExit(f"marker {name!r} not found in README.md")
    sep = "" if inline else "\n"
    return pattern.sub(lambda m: f"{m[1]}{sep}{body}{sep}{m[2]}", text)


def main():
    prs = sorted(merged_prs(), key=merged_at, reverse=True)
    counts = Counter(repo_of(pr) for pr in prs)

    recent = "\n\n".join(
        f"[{repo_of(pr)}#{pr['number']}]({pr['html_url']}): {clean_title(pr['title'])} - {merged_at(pr)[:10]}"
        for pr in prs[:RECENT]
    )

    ranked = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0].lower()))
    rows = ["| Project | Stars | Merged |", "| --- | --: | --: |"]
    for repo, n in ranked[:TOP]:
        rows.append(f"| [{repo}](https://github.com/{repo}) | {stars(get(f'https://api.github.com/repos/{repo}')['stargazers_count'])} | [{n}]({pulls_link(repo)}) |")
    rest = ranked[TOP:]
    table = "\n".join(rows)
    if rest:
        table += "\n\nAlso " + ", ".join(f"[{repo}]({pulls_link(repo)}) ({n})" for repo, n in rest) + "."

    old = README.read_text()
    text = replace(old, "total", f"{len(prs)} merged pull requests in {len(counts)} projects", inline=True)
    text = replace(text, "recent", recent)
    text = replace(text, "projects", table)
    if text == old:  # nothing new: keep the date, so there is nothing to commit
        return
    text = replace(text, "updated", datetime.now(timezone.utc).strftime("%-d %B %Y"), inline=True)
    README.write_text(text)


if __name__ == "__main__":
    main()
