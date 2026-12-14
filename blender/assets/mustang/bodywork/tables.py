"""The shape tables of the body's reference section (docs/vehicles/1969_ford_mustang_gt/70-body.md).

Three Markdown tables, known by their first header cell: ``Curve`` (points along named lines of the
car), ``Section`` (the outside skin at nine stations) and ``Plan`` (half widths from above).
Everything is the car's left half, in inches, in the car's frame.
"""

from pathlib import Path

SECTION = Path(__file__).resolve().parents[4] / "docs" / "vehicles" / "1969_ford_mustang_gt" / "70-body.md"


def _number(text):
    try:
        return float(text)
    except ValueError:
        return None  # a dash: the body has no such edge there


class Tables:
    def __init__(self, path=SECTION):
        self.curves = {}  # name -> [(x, y, z), ...]
        self.sections = {}  # y -> [(x, z), ...] from the centre line to the sill
        self.plan = {}  # column -> [(y, value), ...]
        header = None
        for line in path.read_text(encoding="utf-8").splitlines():
            if not line.startswith("|"):
                header = None
                continue
            cells = [cell.strip().strip("`") for cell in line.strip().strip("|").split("|")]
            if header is None:
                header = cells
                continue
            if set(cells[0]) <= set("-: "):
                continue
            if header[0] == "Curve":
                self.curves.setdefault(cells[0], []).append(tuple(float(c) for c in cells[1:4]))
            elif header[0] == "Section":
                self.sections.setdefault(float(cells[2]), []).append((float(cells[3]), float(cells[4])))
            elif header[0] == "Plan":
                for name, cell in zip(header[1:], cells[1:]):
                    value = _number(cell)
                    if value is not None:
                        self.plan.setdefault(name, []).append((float(cells[0]), value))
        if not (self.curves and self.sections and self.plan):
            raise ValueError(f"{path} has lost its Curve, Section or Plan table")

    def curve(self, name):
        return list(self.curves[name])
