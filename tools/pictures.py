"""Draw the architecture pictures from their models and check them against the code.

Usage:
  python3 tools/pictures.py                 draw all pictures again
  python3 tools/pictures.py --check         fail if a drawn picture is out of date
  python3 tools/pictures.py --code <dir>    compare the models with the checked-out
                                            repositories in <dir> (docs/pictures.md)
  python3 tools/pictures.py --code <dir> --write    also take over the figures and draw

A model (``pictures/<name>.toml``) says what a picture shows, in German and English.
Drawing needs no network and no model call, and gives the same file every time.
"""

from __future__ import annotations

import html
import json
import sys
import tomllib
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from picture_facts import READERS, Facts

ROOT = Path(__file__).resolve().parent.parent
MODELS = ROOT / "pictures"
VALUES = MODELS / "values.json"
TARGET = ROOT / "themes" / "attention-matters" / "layouts" / "partials" / "pictures"
LANGUAGES = ("de", "en")

WIDTH = 374
EDGE = 8  # outer margin
LANE = 22  # room for lines that run along the boundary
GAP = 34  # between two rows
COLUMNS = 6

Model = dict[str, Any]
Values = dict[str, str]


class DrawingError(ValueError):
    """The model asks for something that would be unreadable."""


@dataclass(frozen=True)
class Place:
    x: float
    y: float
    width: float
    height: float

    @property
    def right(self) -> float:
        return self.x + self.width

    @property
    def bottom(self) -> float:
        return self.y + self.height


@dataclass(frozen=True)
class Layout:
    places: dict[str, Place]
    top: float
    bottom: float
    height: float


def covers(box: Model) -> list[str]:
    return [c for part in [box, *box.get("parts", [])] for c in part.get("covers", [])]


def compare(model: Model, facts: Facts) -> list[str]:
    """Differences between a model and the code, one line each."""
    shown = {key: box["id"] for box in model["box"] for key in covers(box)}
    left_out = model.get("ignore", {})
    errors = [
        f"the box {box} shows {key}, which the code no longer has"
        for key, box in shown.items()
        if key not in facts.proofs
    ]
    errors += [
        f"{key} is new in the code ({where}) and missing in the picture"
        for key, where in facts.found.items()
        if key not in shown and key not in left_out
    ]
    errors += [
        f"{key} is left out of the picture, but gone from the code"
        for key in left_out
        if key not in facts.found
    ]
    errors += [
        f"the line {edge['from']} to {edge['to']} has no proof in the code: {edge['proof']}"
        for edge in model["edge"]
        if edge["proof"] not in facts.proofs
    ]
    return errors


def box_height(box: Model) -> float:
    lines = ("tech" in box) + ("text" in box)
    height = 32 + (18 if lines else 0) + (16 if lines == 2 else 0)
    parts = len(box.get("parts", []))
    return height + ((parts + 1) // 2 * 32 + 2 if parts else 0)


def arrange(model: Model) -> Layout:
    left = EDGE + LANE
    column = (WIDTH - 2 * left + 10) / COLUMNS
    first, last = model["boundary"]["rows"]
    rows: dict[int, list[Model]] = {}
    for box in model["box"]:
        rows.setdefault(box["row"], []).append(box)
    places: dict[str, Place] = {}
    y = top = bottom = 4.0
    for number in sorted(rows):
        if number == first:
            top = y - 6
            y += 8
        height = max(box_height(b) for b in rows[number])
        for box in rows[number]:
            x = left + box["col"] * column
            places[box["id"]] = Place(x, y, box["span"] * column - 10, height)
        y += height + GAP
        if number == last:
            bottom = y - GAP + 32
            y += 26
    return Layout(places, top, bottom, y - GAP + 6)


class Drawing:
    """One picture in one language, as SVG elements with the classes of the style sheet."""

    def __init__(self, model: Model, values: Values, language: str) -> None:
        self.model, self.values, self.language = model, values, language
        self.layout = arrange(model)
        self.out: list[str] = []

    def words(self, texts: dict[str, str]) -> str:
        return html.escape(texts[self.language].format(**self.values))

    def rect(self, kind: str, at: Place, radius: int) -> None:
        self.out.append(
            f'<rect class="{kind}" x="{at.x:.5g}" y="{at.y:g}" '
            f'width="{at.width:.5g}" height="{at.height:g}" rx="{radius}"/>'
        )

    def text(self, kind: str, x: float, y: float, words: str) -> None:
        self.out.append(f'<text class="{kind}" x="{x:.5g}" y="{y:g}">{words}</text>')

    def arrow(self, path: str, both: bool) -> None:
        start = ' marker-start="url(#pic-ar)"' if both else ""
        self.out.append(f'<path class="dg-a" d="{path}" marker-end="url(#pic-ar)"{start}/>')

    def parts(self, box: Model, place: Place, y: float) -> None:
        width = (place.width - 32) / 2
        for index, part in enumerate(box.get("parts", [])):
            at = Place(place.x + 12 + index % 2 * (width + 8), y + index // 2 * 32, width, 26)
            dark = bool(part.get("ai"))
            self.rect("dg-dark" if dark else "dg-sub", at, 6)
            kind = "dg-c dg-s dg-inv" if dark else "dg-c dg-s"
            self.text(kind, at.x + width / 2, at.y + 17, self.words(part))

    def box(self, box: Model) -> None:
        place, kind = self.layout.places[box["id"]], box["kind"]
        if "link" in box:
            self.out.append(f'<a href="{html.escape(box["link"][self.language])}">')
        shape = {"person": "dg-sub", "planned": "dg-plan"}.get(kind, "dg-box")
        self.rect(shape, place, 20 if kind == "person" else 8)
        middle = kind in ("person", "external") or box.get("middle", False)
        x = place.x + (place.width / 2 if middle else 12)
        end, y = (" dg-c" if middle else ""), place.y + 20
        self.text(f"dg-t{end}", x, y, self.words(box["name"]))
        if "tech" in box:
            y += 17
            self.text(f"dg-m{end}", x, y, html.escape(box["tech"]))
        if "text" in box:
            y += 17
            self.text(f"dg-x dg-s{end}", x, y, self.words(box["text"]))
        self.parts(box, place, y + 8)
        if "link" in box:
            self.out.append("</a>")

    def along(self, edge: Model, start: Place, end: Place) -> None:
        """A line in the lane between the boxes and the boundary."""
        left = edge["via"] == "left"
        lane = EDGE + LANE / 2 if left else WIDTH - EDGE - LANE / 2
        from_x, to_x = (start.x, end.x) if left else (start.right, end.right)
        from_y, to_y = start.y + start.height / 2, end.y + end.height / 2
        path = f"M{from_x:.5g} {from_y:g}H{lane:g}V{to_y:g}H{to_x:.5g}"
        self.arrow(path, edge.get("both", False))

    def straight(self, edge: Model, start: Place, end: Place) -> None:
        name = f"{self.model['name']}: the line {edge['from']} to {edge['to']}"
        low, high = max(start.x, end.x), min(start.right, end.right)
        if high - low < 20:
            raise DrawingError(f"{name} needs a lane (via)")
        x = low + 24 if "label" in edge else (low + high) / 2
        from_y, to_y = (start.bottom, end.y) if start.y < end.y else (start.y, end.bottom)
        upper, lower = sorted((from_y, to_y))
        for key, other in self.layout.places.items():
            inside = other.x < x < other.right and upper < other.bottom and lower > other.y
            if inside and key not in (edge["from"], edge["to"]):
                raise DrawingError(f"{name} crosses the box {key}")
        self.arrow(f"M{x:.5g} {from_y:g}V{to_y:g}", edge.get("both", False))
        if "label" in edge:
            if any(upper < line < lower for line in (self.layout.top, self.layout.bottom)):
                raise DrawingError(f"{name} has its label on the boundary")
            self.text("dg-m", x + 9, (from_y + to_y) / 2 + 4, self.words(edge["label"]))

    def svg(self) -> str:
        layout, model = self.layout, self.model
        frame = Place(EDGE, layout.top, WIDTH - 2 * EDGE, layout.bottom - layout.top)
        self.rect("dg-hl", frame, 12)
        self.text("dg-b", EDGE + LANE, layout.bottom - 11, self.words(model["boundary"]))
        for box in model["box"]:
            self.box(box)
        for edge in model["edge"]:
            ends = layout.places[edge["from"]], layout.places[edge["to"]]
            if "via" in edge:
                self.along(edge, *ends)
            else:
                self.straight(edge, *ends)
        # With links inside, role="img" would hide them from screen readers.
        role = "group" if any("link" in box for box in model["box"]) else "img"
        return "\n".join(
            [
                f'<svg class="picture" viewBox="0 0 {WIDTH} {layout.height:g}" '
                f'role="{role}" aria-label="{self.words(model["title"])}">',
                '<defs><marker id="pic-ar" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" '
                'markerHeight="7" orient="auto-start-reverse">'
                '<path class="dg-head" d="M0 0 8 4 0 8z"/></marker></defs>',
                *self.out,
                "</svg>\n",
            ]
        )


def models() -> list[Model]:
    return [tomllib.loads(p.read_text("utf-8")) for p in sorted(MODELS.glob("*.toml"))]


def drawn(values: dict[str, Values]) -> dict[Path, str]:
    """Every picture with its file."""
    return {
        TARGET / f"{model['name']}.{language}.html": Drawing(
            model, values.get(model["name"], {}), language
        ).svg()
        for model in models()
        for language in LANGUAGES
    }


def against_code(src: Path, values: dict[str, Values], write: bool) -> list[str]:
    """Compare every model with the code; ``write`` takes over the figures instead."""
    errors = []
    for model in models():
        name = model["name"]
        facts = READERS[model["facts"]](src)
        errors += [f"{name}: {line}" for line in compare(model, facts)]
        if write:
            values[name] = facts.values
        elif facts.values != values.get(name, {}):
            errors.append(f"{name}: the figures in the code are now {facts.values}")
    return errors


def outdated(pictures: dict[Path, str]) -> list[str]:
    return [
        f"{path.name} is out of date, run tools/pictures.py"
        for path, text in pictures.items()
        if not path.exists() or path.read_text("utf-8") != text
    ]


def main(arguments: list[str]) -> int:
    values: dict[str, Values] = json.loads(VALUES.read_text("utf-8")) if VALUES.exists() else {}
    errors: list[str] = []
    write = "--write" in arguments or not arguments
    if "--code" in arguments:
        src = Path(arguments[arguments.index("--code") + 1])
        errors = against_code(src, values, write)
        if write:
            VALUES.write_text(json.dumps(values, indent=2, sort_keys=True) + "\n", "utf-8")
    pictures = drawn(values)
    if write:
        TARGET.mkdir(exist_ok=True)
        for path, text in pictures.items():
            path.write_text(text, "utf-8")
    errors += outdated(pictures)
    print("\n".join(errors) if errors else f"{len(pictures)} pictures ok")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
