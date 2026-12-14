"""Hoses, tubes, clamps and tube nuts for the Mustang's cooling and air conditioning."""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import cyl_between
from f150.solid import Solid, fillet_path

from ...common import kit


def run(points, bend, steps=5):
    """Centre line through ``points`` with every corner rounded to ``bend``."""
    return [tuple(p) for p in fillet_path([tuple(p) for p in points], bend, steps)]


def hose(points, radius, bend, sockets=(), segments=14, steps=5):
    """A rubber hose along ``points``.

    ``sockets`` lists the necks it is pushed over, each ``(end point, direction the neck points, neck
    radius, depth)``: the hose is bored out there so the neck sits inside it and not through it.
    """
    solid = Solid.pipe(run(points, bend, steps), radius, segments)
    cuts = []
    for point, direction, neck_r, depth in sockets:
        p, d = Vector(point), Vector(direction).normalized()
        cuts.append(cyl_between(p - d * (depth + 0.06), p + d * 0.05, (neck_r + 0.02) / math.cos(math.pi / segments), segments))
    if cuts:
        solid.cut(*cuts)
    return solid


def onto(point, direction, depth):
    """Where a hose pushed ``depth`` over a neck starts: back along the neck from its open end."""
    return tuple(Vector(point) - Vector(direction).normalized() * depth)


def off(point, direction, reach):
    """A point ``reach`` out from a neck's open end, along the way it points."""
    return tuple(Vector(point) + Vector(direction).normalized() * reach)


def tube(points, radius, bend, segments=10, steps=4):
    """A hard line along ``points``."""
    return Solid.pipe(run(points, bend, steps), radius, segments)


def clamp_mesh(hose_od):
    """Worm-drive clamp: the band lies round local Z, the screw housing on +X."""

    def build():
        r = hose_od / 2.0
        band = Solid.tube(r + 0.035, r - 0.01, -0.2, 0.2, 24)
        housing = Solid.block(r - 0.02, r + 0.26, -0.3, 0.3, -0.22, 0.22, chamfer=0.03)
        screw = Solid.cyl(0.1, 0.0, 0.8, 8).rot("x", 90).move(r + 0.13, 0.5, 0.0)
        head = fasteners._crowned_hex(0.3125, 0.0, 0.16).rot("x", -90).move(r + 0.13, 0.45, 0.0)
        return band.join(housing, screw, head)

    return kit.custom_mesh(("mustang_worm_clamp", round(hose_od, 3)), f"worm_clamp_{hose_od:g}", build, "zinc_plated")


def wire_clamp_mesh(hose_od):
    """Ford's double-wire clamp: two rings of wire pinched by one screw through a nut and a saddle."""

    def build():
        r = hose_od / 2.0
        rings = None
        for z in (-0.13, 0.13):
            ring = Solid.torus(r + 0.045, 0.055, 28, 6).move(0.0, 0.0, z)
            rings = ring if rings is None else rings.join(ring)
        rings.join(
            Solid.block(r - 0.03, r + 0.34, -0.22, -0.1, -0.2, 0.2, chamfer=0.02),
            Solid.block(r - 0.03, r + 0.34, 0.12, 0.3, -0.16, 0.16, chamfer=0.02),
            Solid.cyl(0.09, -0.62, 0.42, 8).rot("x", 90).move(r + 0.2, 0.0, 0.0),
            fasteners._crowned_hex(0.34, 0.0, 0.17).rot("x", 90).move(r + 0.2, -0.22, 0.0),
        )
        return rings

    return kit.custom_mesh(("mustang_wire_clamp", round(hose_od, 3)), f"wire_clamp_{hose_od:g}", build, "zinc_plated")


def tower_clamp_mesh(hose_od):
    """Tower clamp: a flat band whose end loops up into a square bridge, with the screw across it."""

    def build():
        r = hose_od / 2.0
        band = Solid.tube(r + 0.03, r - 0.01, -0.17, 0.17, 22)
        bridge = Solid.block(r - 0.02, r + 0.3, -0.2, 0.2, -0.17, 0.17)
        bridge.cut(Solid.block(r + 0.04, r + 0.24, -0.4, 0.4, -0.12, 0.12))
        band.join(
            bridge,
            Solid.cyl(0.07, -0.45, 0.35, 8).rot("x", 90).move(r + 0.14, 0.0, 0.0),
            fasteners._crowned_hex(0.25, 0.0, 0.12).rot("x", -90).move(r + 0.14, 0.42, 0.0),
        )
        return band

    return kit.custom_mesh(("mustang_tower_clamp", round(hose_od, 3)), f"tower_clamp_{hose_od:g}", build, "zinc_plated")


def tube_nut_mesh(tube_od, across_flats):
    """Tube nut: seat at z = 0, the hex standing out along +Z round the tube."""

    def build():
        nut = fasteners._crowned_hex(across_flats, 0.12, 0.12 + across_flats * 0.7)
        nut.join(Solid.cyl(across_flats * 0.43, 0.0, 0.12, 14), Solid.cyl(across_flats * 0.36, 0.12 + across_flats * 0.7, 0.2 + across_flats * 0.7, 14))
        return nut

    return kit.custom_mesh(("mustang_tube_nut", round(tube_od, 3), across_flats), f"tube_nut_{tube_od:g}", build, "aluminum_machined")
