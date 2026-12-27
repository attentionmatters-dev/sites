"""Is every journal post whose publishDate has passed on the live website?

Hugo leaves out a post until its ``publishDate``, so it appears only with an
image built after that moment. The workflow *Publish due posts* runs this check
and builds the image again when a post is missing.

- 404: the post is missing. With GITHUB_OUTPUT set, ``missing`` and ``overdue``
  are "true" or "false"; overdue means missing for more than OVERDUE.
- Any other answer than 200: the website has another problem, which a new image
  does not solve. The check fails.

Usage: python3 tools/check_due.py
"""

from __future__ import annotations

import os
import re
import sys
import urllib.error
import urllib.request
from collections.abc import Callable
from datetime import UTC, datetime, timedelta
from pathlib import Path

SITES = Path(__file__).resolve().parent.parent / "sites"
OVERDUE = timedelta(hours=18)
DATE = re.compile(r'^publishDate: *"?([0-9T:+Z-]+)"?\s*$', re.M)
DRAFT = re.compile(r"^draft: *true\s*$", re.M)

Status = Callable[[str], int]


def due(sites: Path, now: datetime) -> list[tuple[str, datetime]]:
    """Address and publishDate of every post that should be visible now."""
    found = []
    for path in sorted(sites.glob("*/content/*/journal/*.md")):
        front = path.read_text("utf-8").split("\n---\n", 1)[0]
        match = DATE.search(front)
        if not match or DRAFT.search(front):
            continue
        date = datetime.fromisoformat(match[1])
        if date.tzinfo is None:
            date = date.replace(tzinfo=UTC)
        if date <= now:
            host, _, language, folder, _ = path.relative_to(sites).parts
            found.append((f"https://{host}/{language}/{folder}/{path.stem.lower()}/", date))
    return found


def status(address: str) -> int:
    request = urllib.request.Request(
        address, method="HEAD", headers={"User-Agent": "publish-due-check"}
    )
    try:
        with urllib.request.urlopen(request, timeout=20) as answer:
            return int(answer.status)
    except urllib.error.HTTPError as error:
        return error.code
    except OSError:
        return 0


def check(
    posts: list[tuple[str, datetime]], now: datetime, fetch: Status = status
) -> tuple[bool, bool, list[str]]:
    """(missing, overdue, addresses with another problem)"""
    missing = overdue = False
    broken = []
    for address, date in posts:
        code = fetch(address)
        if code == 404:
            missing = True
            overdue = overdue or now - date > OVERDUE
            print(f"Missing: {address}, due since {date.isoformat()}")
        elif code != 200:
            broken.append(f"{address}: {code or 'no answer'}")
    return missing, overdue, broken


def main() -> int:
    now = datetime.now(UTC)
    posts = due(SITES, now)
    missing, overdue, broken = check(posts, now)
    print(f"{len(posts)} due post(s) checked, missing: {missing}, overdue: {overdue}")
    for problem in broken:
        print(problem, file=sys.stderr)
    if output := os.environ.get("GITHUB_OUTPUT"):
        with open(output, "a", encoding="utf-8") as file:
            file.write(f"missing={str(missing).lower()}\noverdue={str(overdue).lower()}\n")
    return 1 if broken else 0


if __name__ == "__main__":
    sys.exit(main())
