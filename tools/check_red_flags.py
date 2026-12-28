"""Hold page and journal changes that touch a red flag for the owner.

The red flags are listed in CLAUDE.md. The terms that point to them are never
stored in this public repository: CI reads them from the secret
SITES_RED_FLAGS, locally they come from the git-ignored file .redflags. One
term per line, optionally prefixed with its category number, e.g. "3: some
term"; lines starting with # are comments.

Only German content files and the editorial inventory changed against the base
are checked (the English pages are translated from the German ones), and in them
only newly written lines: a line that differs from the base by a shortcode, such
as an automatic glossary link, is not new. A finding names file, line and
category, never the matched term. A finding fails the check unless the pull
request carries the label red-flag-ok, which only the owner sets.

The terms find words, not meaning. The label owner-review therefore holds a pull
request for the owner without any finding, until red-flag-ok is set.

Usage: python3 tools/check_red_flags.py [BASE]   (default: origin/main; a full
commit SHA is compared directly, as CI does with the pull request's merge commit)
Environment: SITES_RED_FLAGS (terms), RED_FLAG_OK=true (owner's label),
OWNER_REVIEW=true (label owner-review),
RED_FLAGS_REQUIRED=true (fail when content changed but no terms are set).
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

ENV_VAR = "SITES_RED_FLAGS"
LOCAL_FILE = Path(".redflags")
SHORTCODE = re.compile(r"\{\{[<%].*?[%>]\}\}")
LINE = re.compile(r"^\s*(?:(\d+)\s*:\s*)?(.+?)\s*$")


def parse_terms(raw: str) -> list[tuple[str, str]]:
    """Return (category, term) pairs; category is "?" when none is given."""
    terms = []
    for line in raw.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        match = LINE.match(line)
        if match:
            terms.append((match.group(1) or "?", match.group(2)))
    return terms


def load_terms() -> list[tuple[str, str]]:
    raw = os.environ.get(ENV_VAR)
    if raw is None and LOCAL_FILE.is_file():
        raw = LOCAL_FILE.read_text(encoding="utf-8")
    return parse_terms(raw or "")


def find(text: str, terms: list[tuple[str, str]]) -> list[tuple[int, str]]:
    """Return (line number, category) for every line that contains a term."""
    patterns = [
        (category, re.compile(rf"(?<!\w){re.escape(term)}(?!\w)", re.IGNORECASE))
        for category, term in terms
    ]
    hits = []
    for number, line in enumerate(text.splitlines(), 1):
        for category, pattern in patterns:
            if pattern.search(line):
                hits.append((number, category))
    return hits


def plain(line: str) -> str:
    return SHORTCODE.sub("", line).strip()


def new_lines(text: str, before: str) -> set[int]:
    """Numbers of the lines whose wording is not in the version before."""
    known = {plain(line) for line in before.splitlines()}
    return {n for n, line in enumerate(text.splitlines(), 1) if plain(line) not in known}


def is_checked(path: str) -> bool:
    parts = Path(path).parts
    if parts[0] == "editorial":
        return True
    return (
        path.endswith(".md")
        and "content" in parts
        and "en" not in parts[parts.index("content") + 1 : parts.index("content") + 2]
    )


def changed_files(base: str) -> list[str]:
    out = subprocess.run(
        ["git", "diff", "--name-only", "--diff-filter=AM", base, "HEAD"]
        if re.fullmatch(r"[0-9a-f]{40}", base)
        # CI passes the base commit; HEAD is the pull request's merge commit,
        # so a plain diff is exactly the pull request (works in a shallow clone).
        else ["git", "diff", "--name-only", "--diff-filter=AM", f"{base}...HEAD"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    return [name for name in out.splitlines() if is_checked(name)]


def text_before(base: str, name: str) -> str:
    """The file at the base; empty when it is new."""
    if not re.fullmatch(r"[0-9a-f]{40}", base):
        base = subprocess.run(
            ["git", "merge-base", base, "HEAD"], check=True, capture_output=True, text=True
        ).stdout.strip()
    listed = subprocess.run(
        ["git", "ls-tree", "--name-only", base, "--", name],
        check=True,
        capture_output=True,
        text=True,
    ).stdout
    if not listed.strip():
        return ""
    return subprocess.run(
        ["git", "show", f"{base}:{name}"], check=True, capture_output=True, text=True
    ).stdout


def main(argv: list[str]) -> int:
    released = os.environ.get("RED_FLAG_OK") == "true"
    if os.environ.get("OWNER_REVIEW") == "true" and not released:
        print("Label owner-review: waiting for the owner's label red-flag-ok.")
        return 1
    base = argv[1] if len(argv) > 1 else "origin/main"
    try:
        files = changed_files(base)
    except subprocess.CalledProcessError:
        print(f"Base {base} not available (shallow clone?); nothing checked here.")
        return 0
    if not files:
        print("No changed content files.")
        return 0
    terms = load_terms()
    if not terms:
        print(f"No red flag terms configured ({ENV_VAR} or {LOCAL_FILE}).")
        return 1 if os.environ.get("RED_FLAGS_REQUIRED") == "true" else 0
    findings = 0
    for name in files:
        text = Path(name).read_text(encoding="utf-8")
        new = new_lines(text, text_before(base, name))
        for number, category in find(text, terms):
            if number not in new:
                continue
            findings += 1
            print(f"{name}:{number}: red flag, category {category}")
    print(f"Checked {len(files)} file(s), {findings} finding(s).")
    if findings and released:
        print("Label red-flag-ok set by the owner: passing.")
        return 0
    if findings:
        print("Waiting for the owner: check the findings, then set the label red-flag-ok.")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
