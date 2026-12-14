"""Hoses, hard tubes and their small hardware, shared by the cooling, brake, steering and electrical modules."""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import cyl_between
from f150.solid import Solid, fillet_path

from ..common import kit


def run(points, bend, steps=5):
    """Centre line through ``points`` with every corner rounded to ``bend``."""
    return [tuple(p) for p in fillet_path([tuple(p) for p in points], bend, steps)]


def hose(points, radius, bend, sockets=(), segments=14, steps=5):
    """A rubber hose along ``points``.

    ``sockets`` lists the necks it is pushed over, each ``(end point, direction
    the neck points, neck radius, depth)``: the hose is bored out there so the
    neck sits inside it and not through it.
    """
    solid = Solid.pipe(run(points, bend, steps), radius, segments)
    cuts = []
    for point, direction, neck_r, depth in sockets:
        p, d = Vector(point), Vector(direction).normalized()
        # the bore is a polygon: size it so its flats, not its corners, clear the neck
        # (it starts a little beyond the hose's end so the end cap is opened too)
        cuts.append(cyl_between(p - d * (depth + 0.06), p + d * 0.05, (neck_r + 0.015) / math.cos(math.pi / segments), segments))
    if cuts:
        solid.cut(*cuts)
    return solid


def onto(point, direction, depth):
    """Where a hose pushed ``depth`` over a neck starts: back along the neck from its open end."""
    p, d = Vector(point), Vector(direction).normalized()
    return tuple(p - d * depth)


def off(point, direction, reach):
    """A point ``reach`` out from a neck's open end, along the way it points."""
    p, d = Vector(point), Vector(direction).normalized()
    return tuple(p + d * reach)


def tube(points, radius, bend, segments=8, steps=4):
    """A hard line (steel or nylon tube) along ``points``."""
    return Solid.pipe(run(points, bend, steps), radius, segments)


def clamp_mesh(hose_od):
    """Worm-drive hose clamp as a fastener: the band lies round local Z, the screw housing sits on +X."""
    key = ("hose_clamp", round(hose_od, 3))

    def build():
        r = hose_od / 2.0
        band = Solid.tube(r + 0.035, r, -0.25, 0.25, 28)
        housing = Solid.block(r - 0.02, r + 0.3, -0.34, 0.34, -0.27, 0.27, chamfer=0.03)
        screw = Solid.cyl(0.11, 0.0, 0.95, 8).rot("x", 90).move(r + 0.16, 0.6, 0.0)
        head = fasteners._crowned_hex(0.3125, 0.0, 0.16).rot("x", -90).move(r + 0.16, 0.5, 0.0)
        return band.join(housing, screw, head)

    return kit.custom_mesh(key, f"hose_clamp_{hose_od:g}", build, "zinc_plated")


def tube_nut_mesh(tube_od, across_flats=None):
    """Flare tube nut as a fastener: seat at z = 0, the hex stands out along +Z round the tube."""
    af = across_flats if across_flats is not None else tube_od * 2.3
    key = ("tube_nut", round(tube_od, 3), round(af, 3))

    def build():
        nut = fasteners._crowned_hex(af, 0.12, 0.12 + af * 0.75)
        nut.join(Solid.cyl(af * 0.42, 0.0, 0.12, 12))
        return nut

    return kit.custom_mesh(key, f"tube_nut_{tube_od:g}", build, "zinc_plated")


def grommet(point, direction, bore_r, outer_r, thickness=0.35):
    """Rubber grommet where a hose or harness passes through a panel; ``direction`` is the panel's normal."""
    ring = Solid.tube(outer_r, bore_r, -thickness / 2.0, thickness / 2.0, 20)
    lip = Solid.tube(outer_r + 0.14, bore_r, -0.05, 0.05, 20)
    return ring.join(lip.copy().move(0.0, 0.0, thickness / 2.0 - 0.05), lip.move(0.0, 0.0, -thickness / 2.0 + 0.05)).aim(Vector(direction), Vector(point))


def arc_points(centre, radius, start_deg, end_deg, steps, plane="xz"):
    """Points on an arc about ``centre`` in the XZ (default) plane."""
    cx, cy, cz = centre
    out = []
    for k in range(steps + 1):
        a = math.radians(start_deg + (end_deg - start_deg) * k / steps)
        out.append((cx + radius * math.cos(a), cy, cz + radius * math.sin(a)))
    return out
