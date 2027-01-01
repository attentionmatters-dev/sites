"""Drawing the architecture pictures and comparing their models with the code."""

from __future__ import annotations

import copy
from pathlib import Path
from typing import Any

import picture_facts
import pytest
from picture_facts import Facts

import pictures

MODEL: dict[str, Any] = {
    "name": "sample",
    "facts": "sample",
    "title": {"de": "Bild", "en": "Picture"},
    "boundary": {"de": "läuft hier", "en": "runs here", "rows": [1, 1]},
    "box": [
        {
            "id": "user", "kind": "person", "row": 0, "col": 0, "span": 6,
            "name": {"de": "Nutzer", "en": "User"},
        },
        {
            "id": "app",
            "kind": "container",
            "row": 1,
            "col": 0,
            "span": 6,
            "name": {"de": "App & Co, {runs}-mal", "en": "App & Co, {runs} times"},
            "tech": "Python",
            "text": {"de": "rechnet", "en": "computes"},
            "parts": [
                {"de": "1 Lesen", "en": "1 Read", "covers": ["module:app"]},
                {"de": "2 KI", "en": "2 AI", "ai": True},
            ],
            "covers": ["space/app"],
        },
        {
            "id": "ai",
            "kind": "external",
            "row": 2,
            "col": 0,
            "span": 2,
            "name": {"de": "KI", "en": "AI"},
            "link": {"de": "/de/ki/", "en": "/en/ai/"},
            "covers": ["host:ai.example.com"],
        },
    ],
    "edge": [
        {"from": "user", "to": "app", "proof": "ingress:space/app"},
        {"from": "app", "to": "ai", "via": "left", "both": True, "proof": "host:ai.example.com"},
    ],
    "ignore": {"host:links.example.com": "builds links only"},
}  # fmt: skip


def facts() -> Facts:
    found = ("space/app", "module:app", "host:ai.example.com", "host:links.example.com")
    result = Facts(proofs={"ingress:space/app"}, values={"runs": "3"})
    for key in found:
        result.add(key, "somewhere")
    return result


def test_model_that_fits_the_code() -> None:
    assert pictures.compare(MODEL, facts()) == []


def test_differences_are_named() -> None:
    code = facts()
    code.add("host:new.example.com", "app/new.py")
    code.proofs -= {"space/app", "ingress:space/app"}
    del code.found["host:links.example.com"]
    errors = "\n".join(pictures.compare(MODEL, code))
    assert "host:new.example.com is new in the code (app/new.py)" in errors
    assert "the box app shows space/app" in errors
    assert "host:links.example.com is left out of the picture, but gone" in errors
    assert "the line user to app has no proof" in errors


def test_drawing() -> None:
    svg = pictures.Drawing(MODEL, {"runs": "3"}, "de").svg()
    assert "App &amp; Co, 3-mal" in svg
    assert '<a href="/de/ki/">' in svg
    assert 'role="group"' in svg
    assert "marker-start" in svg
    assert "<script" not in svg
    assert svg == pictures.Drawing(MODEL, {"runs": "3"}, "de").svg()


@pytest.mark.parametrize(
    ("edge", "message"),
    [
        ({"from": "user", "to": "ai", "proof": ""}, "crosses the box app"),
        ({"from": "app", "to": "ai", "proof": "", "label": {"de": "x", "en": "x"}}, "boundary"),
    ],
)
def test_unreadable_lines_are_refused(edge: dict[str, Any], message: str) -> None:
    model = copy.deepcopy(MODEL)
    model["edge"] = [edge]
    with pytest.raises(pictures.DrawingError, match=message):
        pictures.Drawing(model, {"runs": "3"}, "de").svg()


def test_boxes_side_by_side_need_a_lane() -> None:
    model = copy.deepcopy(MODEL)
    model["box"][2] |= {"row": 1, "col": 6}
    model["edge"] = [{"from": "app", "to": "ai", "proof": ""}]
    with pytest.raises(pictures.DrawingError, match="needs a lane"):
        pictures.Drawing(model, {"runs": "3"}, "de").svg()


def test_command_line(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    monkeypatch.setattr(pictures, "TARGET", tmp_path / "drawn")
    monkeypatch.setattr(pictures, "VALUES", tmp_path / "values.json")
    monkeypatch.setattr(pictures, "models", lambda: [MODEL])
    monkeypatch.setitem(picture_facts.READERS, "sample", lambda _: facts())
    source = str(tmp_path)
    assert pictures.main(["--code", source, "--write"]) == 0
    assert pictures.main(["--check"]) == 0
    assert pictures.main(["--code", source]) == 0
    (tmp_path / "drawn" / "sample.de.html").write_text("edited", "utf-8")
    (tmp_path / "values.json").write_text('{"sample": {"runs": "2"}}', "utf-8")
    capsys.readouterr()
    assert pictures.main(["--code", source]) == 1
    printed = capsys.readouterr().out
    assert "sample.de.html is out of date" in printed
    assert "the figures in the code are now" in printed


def test_models_of_the_website_are_drawn() -> None:
    assert pictures.main(["--check"]) == 0
