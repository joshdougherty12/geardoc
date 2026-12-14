"""The starter motor, low on the right, in the bellhousing."""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import cyl_between, gear, hex_bar, ycyl, yprism, yrevolve, ytube
from f150.solid import Solid, lugs


def ears(L):
    """The two bolt holes, from the shaft: square to the line from the starter to the crankshaft."""
    to_crank = math.atan2(-L.starter[1], -L.starter[0])
    return [(2.95 * math.cos(to_crank + s * math.pi / 2.0), 2.95 * math.sin(to_crank + s * math.pi / 2.0)) for s in (1.0, -1.0)]


def starter(L):
    """Round its own shaft. y = 0 is the mounting face; the motor runs forward from it."""
    r, n = L.starter_r, L.starter_len
    reg = L.starter_register_r
    flange = yprism(lugs([(0.0, 0.0, 1.9)] + [(x, z, 0.5) for x, z in ears(L)], 0.5, 8), -0.4, 0.0)
    nose = yrevolve([(0.0, -0.7), (r - 0.1, -0.9), (r - 0.12, -0.3), (reg, -0.15), (reg - 0.02, 0.25), (1.75, 0.9), (1.2, 1.45), (0.65, 1.6), (0.0, 1.6)], segments=36)
    body = flange.fuse(nose)
    to_crank = Vector((-L.starter[0], 0.0, -L.starter[1]))
    body.cut(ycyl(L.ring_gear_r + 0.2, -0.1, 2.2, to_crank.x, to_crank.z, 64), ycyl(1.5, -0.5, 1.25, segments=24), Solid.block(-4.0, -0.5, -3.0, 0.2, -L.starter[1] - 0.02, 8.0), *[ycyl(0.2, -0.6, 0.2, x, z, 12) for x, z in ears(L)])
    motor = yrevolve([(0.0, -0.85), (r, -0.85), (r, -n + 1.5), (0.0, -n + 1.5)], segments=40)
    end = yrevolve([(0.0, -n + 1.6), (r - 0.04, -n + 1.6), (r - 0.04, -n + 0.5), (r - 0.25, -n + 0.22), (0.95, -n + 0.12), (0.85, -n), (0.0, -n)], segments=36)
    band = ytube(r + 0.05, r - 0.05, -n + 0.75, -n + 1.75, segments=40)
    # the cover over the moving pole shoe and its lever, on top
    cover = Solid.rbox(1.9, 3.6, 0.6, 0.4, rt=0.28, steps=3).move(0.0, -2.9, r - 0.16)
    cover.rot("y", -28.0)
    lead = Solid.rbox(1.1, 1.2, 0.5, 0.25, rt=0.15, steps=3).move(0.0, -5.2, r - 0.12).rot("y", -80.0)
    body.join(motor, end, band, cover, lead)
    pinion = gear(9, 0.5, 0.75, bore=0.0).rot("x", 90).move(0.0, 0.3, 0.0)  # drawn back, clear of the ring gear
    shaft = ycyl(0.18, -0.2, 1.5, segments=12)
    post = Vector((-1.0, 0.0, 0.18)).normalized()
    at = Vector((0.0, -5.2, 0.0)) + post * (r + 0.3)
    stud = cyl_between(at, at + post * 0.6, 0.15, 8)
    stud.join(hex_bar(0.5, 0.0, 0.2).aim(post, at + post * 0.1))
    ends = None
    for k in range(2):  # the through bolts that hold the end plate
        a = math.radians(60.0 + 180.0 * k)
        head = ycyl(0.22, -n + 0.1, -n + 0.45, 1.75 * math.cos(a), 1.75 * math.sin(a), 6)
        ends = head if ends is None else ends.join(head)
    body.join(pinion, shaft, material=1)
    return body.join(stud, ends, material=1)


def build(b, L):
    x, z = L.starter
    b.part("eng.acc.starter", starter(L).move(x, 0.0, z), origin=(x, -L.starter_len / 2.0, z), material=["paint_satin_black", "steel_machined"])
    b.fasteners("eng.acc.starter.bolt", "Starter bolt", fasteners.bolt_mesh("3/8", 1.5, head="lock"), [((x + ex, -0.4, z + ez), (0.0, -1.0, 0.0)) for ex, ez in ears(L)])
