"""Count the merged pull requests of the public projects for the footer.

Writes ``sites/attentionmatters.dev/data/pulls.json``. Only the public
repositories in ``REPOSITORIES`` count, and only pull requests that are not
automated updates: none opened by a bot, and none of the daily figures, which
carried the owner's account before the GitHub App took over.

Usage: ``GH_TOKEN=<token> python3 tools/count_pulls.py``
"""

from __future__ import annotations

import json
import os
import sys
import urllib.request
from pathlib import Path
from typing import Any

OUTPUT = Path("sites/attentionmatters.dev/data/pulls.json")
OWNER = "attentionmatters-dev"
REPOSITORIES = ("fruehlux", "klarflux", "halokline", "dogbot", "sites")
AUTOMATED_TITLE = "chore: update outcome figures"
PAGE_SIZE = 100


def fetch(repository: str, page: int, token: str) -> list[dict[str, Any]]:
    request = urllib.request.Request(
        f"https://api.github.com/repos/{OWNER}/{repository}/pulls"
        f"?state=closed&per_page={PAGE_SIZE}&page={page}",
        headers={"Accept": "application/vnd.github+json", "Authorization": f"Bearer {token}"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        result: list[dict[str, Any]] = json.load(response)
    return result


def counts(pull: dict[str, Any]) -> bool:
    """True for a merged pull request that is not an automated update."""
    return (
        pull["merged_at"] is not None
        and (pull["user"] or {}).get("type") != "Bot"
        and pull["title"] != AUTOMATED_TITLE
    )


def count(repository: str, token: str) -> int:
    total, page = 0, 1
    while True:
        pulls = fetch(repository, page, token)
        total += sum(counts(pull) for pull in pulls)
        if len(pulls) < PAGE_SIZE:
            return total
        page += 1


def main() -> int:
    token = os.environ.get("GH_TOKEN")
    if not token:
        print("GH_TOKEN is not set", file=sys.stderr)
        return 2
    merged = sum(count(repository, token) for repository in REPOSITORIES)
    OUTPUT.write_text(json.dumps({"merged": merged}, indent=2) + "\n")
    print(f"wrote {OUTPUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
