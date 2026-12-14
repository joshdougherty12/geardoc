"""Shapes the rear axle's modules share: split bearings, springs of wire, turned shapes along X."""

import math

from mathutils import Vector

from f150.solid import Solid

TAU = math.tau


def xrev(profile, segments=32, closed=False, y=0.0, z=0.0):
    """Lathe ``(radius, x)`` points about a line parallel to X."""
    return Solid.revolve(profile, segments, closed).rot("y", 90).move(0.0, y, z)


def cone_and_rollers(bore, od, width, rollers=14, segments=28):
    """Inner half of a taper roller bearing along Z, centered on z = 0; the rollers' big ends are toward -Z."""
    ri, ro, h = bore / 2.0, od / 2.0, width / 2.0
    w = ro - ri
    solid = Solid.revolve(
        [(ri, -h), (ri + w * 0.46, -h), (ri + w * 0.46, -h + width * 0.16), (ri + w * 0.30, -h + width * 0.2), (ri + w * 0.15, h * 0.84), (ri + w * 0.24, h * 0.84), (ri + w * 0.24, h), (ri, h)],
        segments,
        closed=True,
    )
    big, small = w * 0.20, w * 0.15
    cb, cs = ri + w * 0.54, ri + w * 0.35
    for i in range(rollers):
        a = TAU * i / rollers
        p0 = Vector((cb * math.cos(a), cb * math.sin(a), -h + width * 0.24))
        p1 = Vector((cs * math.cos(a), cs * math.sin(a), h * 0.8))
        solid.join(Solid.cyl(big, 0.0, (p1 - p0).length, 6, top_radius=small).aim(p1 - p0, p0))
    return solid


def cup(bore, od, width, segments=28):
    """Outer race of the same bearing."""
    ri, ro, h = bore / 2.0, od / 2.0, width / 2.0
    w = ro - ri
    return Solid.revolve([(ro, -h * 0.78), (ro, h), (ri + w * 0.54, h), (ri + w * 0.79, -h * 0.78)], segments, closed=True)


def wire(path, radius, segments=6):
    return Solid.pipe([tuple(p) for p in path], radius, segments)


def coil_spring(p0, p1, coil_r, wire_r, turns, coil_len, start, per_turn=8):
    """Extension spring from ``p0`` to ``p1``: straight wire, a coil ``coil_len`` long beginning ``start`` from p0, straight wire."""
    a, b = Vector(p0), Vector(p1)
    length = (b - a).length
    path = [(0.0, 0.0, 0.0), (0.0, 0.0, start * 0.7)]
    steps = int(turns * per_turn)
    for i in range(steps + 1):
        t = i / steps
        ang = TAU * turns * t
        path.append((coil_r * math.cos(ang), coil_r * math.sin(ang), start + coil_len * t))
    path += [(0.0, 0.0, start + coil_len + 0.25 * coil_r), (0.0, 0.0, length)]
    return Solid.pipe(path, wire_r, 5).aim(b - a, a)
