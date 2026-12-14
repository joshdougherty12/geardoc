"""Shapes and hardware the front end's modules share."""

import math

from mathutils import Vector

from f150 import fasteners
from f150.solid import Solid

from ...common import kit

TAU = math.tau


def xrev(profile, segments=32, closed=False):
    """Lathe ``(radius, x)`` points round the X axis."""
    return Solid.revolve(profile, segments, closed).rot("y", 90)


def placed(shape, matrix):
    return shape.transform(matrix)


def inset(outline, d):
    """A closed outline (counter-clockwise) with every edge moved in by ``d``."""
    out = []
    n = len(outline)
    for i in range(n):
        p0, p1, p2 = Vector(outline[i - 1]), Vector(outline[i]), Vector(outline[(i + 1) % n])
        e0, e1 = (p1 - p0).normalized(), (p2 - p1).normalized()
        n0, n1 = Vector((-e0.y, e0.x)), Vector((-e1.y, e1.x))
        m = n0 + n1
        k = max(0.35, 1.0 + n0.dot(n1))
        out.append(tuple(p1 + m * (d / k)))
    return out


def torsion_free(points, steps=8):
    """Smooth curve (Catmull-Rom) through points, as a polyline."""
    pts = [Vector(p) for p in points]
    ends = [pts[0] * 2.0 - pts[1]] + pts + [pts[-1] * 2.0 - pts[-2]]
    out = []
    for i in range(1, len(ends) - 2):
        p0, p1, p2, p3 = ends[i - 1 : i + 3]
        for k in range(steps):
            t = k / steps
            out.append(0.5 * (2.0 * p1 + (p2 - p0) * t + (2.0 * p0 - 5.0 * p1 + 4.0 * p2 - p3) * t * t + (3.0 * p1 - p0 - 3.0 * p2 + p3) * t ** 3))
    out.append(pts[-1])
    return out


# ---- hardware: bearing face at z = 0, +Z the way it comes off ---------------------------------


def castle_nut(nominal, af=None, finish="zinc_plated"):
    """Slotted nut with its cotter pin."""
    key = ("fe_castle", nominal, af, finish)

    def build():
        flats, t = fasteners.HEX_NUT[nominal]
        flats = af or flats
        d = fasteners.nominal_inches(nominal)
        nut = fasteners._crowned_hex(flats, 0.0, t * 0.75)
        r0, r1 = d / 2.0 * 0.95, flats / 2.0 * 0.9
        for k in range(6):
            nut.join(Solid.block(r0, r1, -d * 0.20, d * 0.20, t * 0.7, t * 1.2).rot("z", 60.0 * k))
        pin = Solid.cyl(d * 0.08, -flats * 0.62, flats * 0.62, 6).rot("x", 90).rot("z", 30.0).move(0.0, 0.0, t * 0.98)
        return nut.join(pin)

    return kit.custom_mesh(key, f"fe_castle_nut_{nominal.replace('/', '-')}", build, finish)


def rivet(d=0.26, finish="steel_stamped"):
    def build():
        r = d * 0.95
        return Solid.revolve([(0.0, -0.3), (d / 2.0, -0.3), (d / 2.0, 0.0), (r, 0.0), (r * 0.82, d * 0.36), (r * 0.45, d * 0.56), (0.0, d * 0.62)], 14)

    return kit.custom_mesh(("fe_rivet", d), "fe_rivet", build, finish)


def tube_nut(d=0.31, af=0.625, length=0.55, finish="zinc_plated"):
    """Flare nut on a tube or hose: its thread goes into the port, the line comes out of its far end."""
    key = ("fe_tube_nut", d, af, length, finish)

    def build():
        return fasteners._crowned_hex(af, 0.0, length).join(Solid.cyl(af * 0.4, -0.3, 0.0, 12))

    return kit.custom_mesh(key, f"fe_tube_nut_{af:g}", build, finish)


def hose_clamp(r, finish="zinc_plated"):
    """Worm-screw clamp round a hose running along Y, its screw box up: origin on the hose's axis."""

    def build():
        ring = Solid.tube(r + 0.05, r, -0.2, 0.2, 20).rot("x", 90)
        return ring.join(Solid.block(-0.22, 0.22, -0.2, 0.2, r, r + 0.26, chamfer=0.03), Solid.cyl(0.13, 0.2, 0.42, 6).rot("y", 90).move(0.0, 0.0, r + 0.14))

    return kit.custom_mesh(("fe_hose_clamp", r), "fe_hose_clamp", build, finish)


def hole_mark(points, radius, axis, depth=0.04):
    """Nothing but a name for drilled holes that stay shallow dimples."""
    return [Solid.cyl(radius, -depth, depth, 10).aim(axis, p) for p in points]
