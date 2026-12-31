"""The glossary template with and without its optional front matter (see README)."""

from __future__ import annotations

import re
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SITE = ROOT / "sites/attentionmatters.dev"
RICH = """---
title: "Probe"
description: "Description of the sample for search results."
question: "Is this a <sample>, or not?"
questionAccent: "or not?"
short: "Probe is a sample."
figure: "skeptical"
try:
  - text: "Ask."
  - say: "Is it?"
---

The explanation.
"""
PLAIN = """---
title: "Plain"
description: "Another description for search results."
---

Plain is a term without additions.
"""


@pytest.fixture(scope="module")
def pages(tmp_path_factory: pytest.TempPathFactory) -> dict[str, str]:
    hugo = shutil.which("hugo")
    if not hugo:
        pytest.skip("hugo is not installed")
    work = tmp_path_factory.mktemp("site")
    shutil.copytree(ROOT / "themes", work / "themes")
    shutil.copytree(SITE, work / "sites/example")
    glossary = work / "sites/example/content/de/glossar"
    (glossary / "probe.md").write_text(RICH, "utf-8")
    (glossary / "plain.md").write_text(PLAIN, "utf-8")
    command = [hugo, "--quiet", "--panicOnWarning", "--destination", str(work / "out")]
    subprocess.run(command, cwd=work / "sites/example", check=True)  # noqa: S603
    return {
        name: (work / f"out/de/glossar/{name}/index.html").read_text("utf-8")
        for name in ("probe", "plain")
    }


def test_additions_are_shown(pages: dict[str, str]) -> None:
    html = pages["probe"]
    heading = 'Is this a &lt;sample&gt;, <em class="accent">or not?</em></h1>'
    assert heading in html
    assert html.count("<h1") == 1
    assert '<span itemprop="name">Probe</span>' in html
    assert "<mark>Probe</mark> is a sample." in html
    assert re.search(r'<img class="indi" src="/indi/skeptical\.webp"[^>]* alt="">', html)
    assert "<p>Ask.</p>" in html and "<blockquote>Is it?</blockquote>" in html


def test_definition_stands_once(pages: dict[str, str]) -> None:
    main = pages["probe"].split("<main", 1)[1]
    assert len(re.findall("is a sample", main)) == 1
    assert main.count('itemprop="description"') == 1


def test_a_plain_entry_stays_whole(pages: dict[str, str]) -> None:
    html = pages["plain"]
    assert re.search(r'<h1[^>]* itemprop="name">Plain</h1>', html)
    assert "Plain is a term without additions." in html
    for extra in ('class="indi"', "<mark>", "<blockquote>", 'class="card"'):
        assert extra not in html
