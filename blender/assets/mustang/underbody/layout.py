"""Where everything in ``mustang_chassis`` sits.

Frame (inches): the car's own. X = 0 on the centreline with +X the car's left, Y = 0 at the front wheels with
+Y to the rear, Z = 0 on the ground. Positions and routes are read from ``80-chassis.md``; the plain numbers in
the other modules of this package are drawing proportions, not specifications.
"""

import re
from pathlib import Path

from mathutils import Vector

from ... import vehicle_layout

SECTION = Path(__file__).resolve().parents[4] / "docs" / "vehicles" / "1969_ford_mustang_gt" / "80-chassis.md"
NUMBER = re.compile(r"-?\d+(?:\.\d+)?")


def routes():
    """The section's Routes table: centre lines by part id (the H-pipe's two halves as ``...left`` and ``...right``)."""
    found, inside = {}, False
    for line in SECTION.read_text(encoding="utf-8").splitlines():
        if line.startswith("| Route |"):
            inside = True
        elif inside and not line.startswith("|"):
            break
        elif inside and line.startswith("| `"):
            cells = [cell.strip() for cell in line.strip("| ").split("|")]
            name = re.match(r"`([^`]+)`", cells[0]).group(1)
            for half in ("left", "right"):
                if f"{half} half" in cells[0]:
                    name += "." + half
            found.setdefault(name, []).append(Vector([float(c) for c in cells[1:4]]))
    return found


class Layout:
    def __init__(self, spec):
        self.spec = spec
        self.car = vehicle_layout(spec)
        self.route = routes()
        self.firewall = self.car.firewall_y
        self.cabin_wall = self.row("cabin.layout.firewall")[0]  # inside face, behind the sound deadener

    def row(self, dim_id):
        """Every number in a row's value cell."""
        return [float(n) for n in NUMBER.findall(self.spec.dims[dim_id]["text"])]

    def point(self, dim_id, start=0):
        return Vector(self.row(dim_id)[start : start + 3])


class Side:
    """Left or right of the car: things are drawn for the left, and mirrored for the right."""

    def __init__(self, name):
        self.name = name
        self.sign = 1.0 if name == "lh" else -1.0

    def solid(self, shape):
        return shape if self.sign > 0.0 else shape.mirror("x")

    def p(self, point):
        return (self.sign * point[0], point[1], point[2])

    def spots(self, placements):
        return [(self.p(a), self.p(b)) for a, b in placements]


SIDES = (Side("lh"), Side("rh"))
