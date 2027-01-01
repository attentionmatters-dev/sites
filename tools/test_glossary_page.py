"""The templates of glossary and journal with and without optional front matter (see README)."""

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
---

The explanation.
"""
PLAIN = """---
title: "Plain"
description: "Another description for search results."
---

Plain is a term without additions, next to {{< g "probe" >}}Probe{{< /g >}}.
"""


PATHS = ("glossar/probe", "glossar/plain", "journal/post-plain", "journal/post-figure")
POST = """---
title: "Post"
description: "A post for the test of its figure."
date: 2026-12-01
projects: ["klarflux"]
%s---

The text.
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
    journal = work / "sites/example/content/de/journal"
    (journal / "post-plain.md").write_text(POST % "", "utf-8")
    (journal / "post-figure.md").write_text(POST % 'figure: "skeptical"\n', "utf-8")
    command = [hugo, "--quiet", "--panicOnWarning", "--destination", str(work / "out")]
    subprocess.run(command, cwd=work / "sites/example", check=True)  # noqa: S603
    return {
        path.rsplit("/", 1)[-1]: (work / "out/de" / path / "index.html").read_text("utf-8")
        for path in PATHS
    }


def test_additions_are_shown(pages: dict[str, str]) -> None:
    html = pages["probe"]
    heading = 'Is this a &lt;sample&gt;, <em class="accent">or not?</em></h1>'
    assert heading in html
    assert html.count("<h1") == 1
    assert '<span itemprop="name">Probe</span>' in html
    assert "<mark>Probe</mark> is a sample." in html
    assert re.search(r'<img class="indi" src="/images/indi/skeptical\.webp"[^>]* alt="">', html)


def test_definition_stands_once(pages: dict[str, str]) -> None:
    main = pages["probe"].split("<main", 1)[1]
    assert len(re.findall("is a sample", main)) == 1
    assert main.count('itemprop="description"') == 1


def test_a_plain_entry_stays_whole(pages: dict[str, str]) -> None:
    html = pages["plain"]
    assert re.search(r'<h1[^>]* itemprop="name">Plain</h1>', html)
    assert "Plain is a term without additions," in html
    assert 'src="/images/indi/puzzling.webp"' in html
    for extra in ("<mark>", 'class="card"'):
        assert extra not in html


def test_references_stand_in_the_side_card(pages: dict[str, str]) -> None:
    side = pages["probe"].split('<div class="side">', 1)[1]
    assert "Kommt vor in" in side
    assert '<a class="row" href="/de/glossar/plain/">' in side


def test_a_post_can_choose_its_figure(pages: dict[str, str]) -> None:
    assert 'src="/images/indi/experimenting.webp"' in pages["post-plain"]
    assert 'src="/images/indi/skeptical.webp"' in pages["post-figure"]
