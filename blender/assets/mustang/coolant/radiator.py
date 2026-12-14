"""Radiator, its cap, drain cock and saddles, the overflow hose and the fan shroud."""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import cyl_between, hex_bar, xprism, ycyl, yprism, ytube, zprism
from f150.solid import Solid, rrect

from ..accessories import hoses

CORE_FACE = "steel_black_oxide"


def radiator(L):
    """Black tanks, straps and necks (material 0); the core (material 1)."""
    x, y0, y1, z0, z1 = L.core_x, L.core_y0, L.core_y1, L.core_z0, L.core_z1
    core = Solid.block(-x, x, y0 + 0.07, y1 - 0.07, z0, z1)
    # tubes run up and down in three rows; the fins lie level between them
    for k in range(43):
        tx = -x + 0.3 + (2.0 * x - 0.6) * k / 42.0
        core.join(Solid.block(tx - 0.05, tx + 0.05, y0, y1, z0, z1))
    for k in range(40):
        z = z0 + (z1 - z0) * (k + 0.5) / 40.0
        core.join(Solid.block(-x, x, y0 + 0.03, y1 - 0.03, z - 0.05, z + 0.05))

    mid, depth = (L.tank_y0 + L.tank_y1) / 2.0, L.tank_y1 - L.tank_y0
    top = Solid.rbox(2.0 * x + 0.5, depth - 0.16, L.tank_h - 0.14, 0.5, rt=0.45, steps=4).move(0.0, mid, z1 + 0.14)
    bottom = Solid.rbox(2.0 * x + 0.5, depth - 0.16, L.tank_h - 0.14, 0.5, rb=0.45, steps=4).move(0.0, mid, L.bottom)
    for z in (z1, z0 - 0.14):  # the headers' turned edges, where the tanks are soldered on
        top.join(Solid.rbox(2.0 * x + 0.6, depth, 0.14, 0.5, steps=3).move(0.0, mid, z))
    body = top.join(bottom)
    for s in (-1.0, 1.0):  # side straps: flanged strips tank to tank
        a, b = sorted((s * x, s * L.strap_x))
        body.join(Solid.block(a, b, y1 + 0.1, y1 + 0.2, z0 - 0.3, z1 + 0.3), Solid.block(*sorted((s * x, s * (x + 0.1))), y0 - 0.1, y1 + 0.15, z0 - 0.2, z1 + 0.2), Solid.block(a, b, y0 - 0.2, y0 - 0.1, z0 - 0.3, z1 + 0.3))
    ry = L.tank_y1 - 0.3
    for p, r in ((L.inlet, L.inlet_r), (L.outlet, L.outlet_r)):
        neck = ytube(r, r - 0.07, ry, p.y, p.x, p.z, 28)
        neck.join(ytube(r + 0.06, r - 0.03, p.y - 0.28, p.y - 0.1, p.x, p.z, 28), ycyl(r + 0.16, ry, L.tank_y1 + 0.06, p.x, p.z, 28).cut(ycyl(r - 0.07, ry - 1.0, ry + 2.0, p.x, p.z, 16)))
        body.join(neck)
    c = L.cap
    body.join(
        Solid.cyl(0.86, L.top - 0.1, c.z - 0.14, 24).move(c.x, c.y, 0.0),
        Solid.cyl(1.0, c.z - 0.2, c.z - 0.12, 24).move(c.x, c.y, 0.0),
        cyl_between(overflow_start(L) - overflow_dir() * 1.3, overflow_start(L), 0.13, 10),
        ycyl(0.34, ry, L.tank_y1 + 0.12, L.drain.x, L.drain.z, 16),
    )
    return body.join(core, material=1)


def overflow_dir():
    return Vector((0.62, 0.78, 0.0)).normalized()


def overflow_start(L):
    return Vector((L.cap.x, L.cap.y, L.top + 0.22)) + overflow_dir() * 1.6


def cap(L):
    """z = 0 on the filler neck's rim."""
    body = Solid.revolve([(0.0, 0.3), (0.3, 0.3), (0.42, 0.2), (0.62, 0.17), (0.72, 0.24), (1.02, 0.24), (1.1, 0.16), (1.1, -0.18), (1.03, -0.18), (1.03, 0.1), (0.0, 0.1)], 32)
    for s in (-1.0, 1.0):  # the two ears
        body.join(Solid.block(s * 1.3 - 0.28, s * 1.3 + 0.28, -0.34, 0.34, -0.14, 0.0, chamfer=0.04))
    return body.rot("z", -38.0)


def drain_cock():
    """z = 0 on its boss: hexagon, barrel, T handle."""
    body = hex_bar(0.56, 0.0, 0.24)
    return body.join(Solid.cyl(0.18, -0.4, 0.0, 10), Solid.cyl(0.2, 0.24, 0.62, 14), Solid.cyl(0.1, 0.6, 0.9, 10), Solid.block(-0.5, 0.5, -0.08, 0.08, 0.86, 1.04, chamfer=0.03))


# --------------------------------------------------------------------------- mounting


def upper_bracket(L):
    """A strip along the support's top bar with a foot reaching back over each end of the tank."""
    z0, z1 = L.support_top - 0.01, L.support_top + 0.11
    front, back = L.support_y - 0.1, L.support_y + 1.15
    x = L.saddle_x
    solid = zprism(rrect(2.0 * x + 2.4, back - front, 0.25, 3, (0.0, (front + back) / 2.0)), z0, z1)
    solid.cut(zprism(rrect(5.0, 2.0, 0.3, 3, (0.0, L.support_y - 0.25)), z0 - 1.0, z1 + 1.0))  # round the hood latch's support
    solid.join(Solid.block(-x - 1.2, x + 1.2, back - 0.1, back, z0 + 0.02, z1 + 0.22))
    for s in (-1.0, 1.0):
        solid.join(zprism(rrect(2.1, L.tank_y1 - back + 0.75, 0.3, 3, (s * x, (back + L.tank_y1) / 2.0 + 0.125)), z0, z1))
        solid.join(Solid.block(s * x - 0.8, s * x + 0.8, L.tank_y1 + 0.18, L.tank_y1 + 0.28, z0 - 0.45, z0 + 0.05))
    for s in (-1.0, 1.0):
        solid.cut(Solid.cyl(0.17, z0 - 0.4, z1 + 0.1, 10).move(*upper_bolt(L, s)[:2], 0.0))
    return solid


def upper_bolt(L, s):
    return (s * 6.0, L.support_y + 0.5, L.support_top + 0.11)


def upper_insulator(L, s):
    """Rubber saddle on the top tank, under the bracket's foot."""
    z1 = L.support_top - 0.01
    y0, y1 = L.tank_y0, L.tank_y1 + 0.16
    outline = [(y0, L.top - 0.3), (y0, z1), (y1, z1), (y1, L.top - 0.6), (L.tank_y1, L.top - 0.6), (L.tank_y1, L.top - 0.35), (L.tank_y1 - 0.35, L.top), (L.tank_y0 + 0.35, L.top)]
    return xprism(outline, s * L.saddle_x - 0.95, s * L.saddle_x + 0.95)


def lower_bracket(L, s):
    """Up the back of the support's lower edge, and a shelf under the bottom tank."""
    y = L.support_y + 0.06
    z = L.bottom - 0.45
    end = L.tank_y1 + 0.28
    t = 0.12
    outline = [(y, z), (y, z + 3.05), (y + t, z + 3.05), (y + t, z + t), (end - t, z + t), (end - t, z + 0.85), (end, z + 0.85), (end, z)]
    x = s * L.lower_x
    solid = xprism(outline, x - 1.5, x + 1.5)
    for side in (-1.0, 1.0):  # gussets
        gx = x + side * 1.35
        solid.join(xprism([(y + t - 0.02, z + t - 0.02), (y + t - 0.02, z + 1.6), (y + 0.9, z + t - 0.02)], gx - 0.05, gx + 0.05))
    for p in lower_bolts(L, s):
        solid.cut(ycyl(0.17, y - 0.2, y + 0.4, p[0], p[2], 10))
    return solid


def lower_bolts(L, s):
    return [(s * L.lower_x + dx, L.support_y + 0.18, L.bottom + 2.2) for dx in (-0.9, 0.9)]


def lower_insulator(L, s):
    z = L.bottom - 0.45 + 0.12
    y0, y1 = L.tank_y0 - 0.14, L.tank_y1 + 0.14
    outline = [(y0, z), (y0, L.bottom + 0.5), (L.tank_y0, L.bottom + 0.5), (L.tank_y0 + 0.1, L.bottom + 0.28), (L.tank_y0 + 0.4, L.bottom), (L.tank_y1 - 0.4, L.bottom), (L.tank_y1 - 0.1, L.bottom + 0.28), (L.tank_y1, L.bottom + 0.5), (y1, L.bottom + 0.5), (y1, z)]
    return xprism(outline, s * L.lower_x - 1.2, s * L.lower_x + 1.2)


# --------------------------------------------------------------------------- shroud

PAN_X, PAN_Z0, PAN_Z1 = 12.1, 13.15, 28.35


def shroud_screws(L):
    y = L.core_y1 + 0.3
    return [(s * (L.core_x + 0.36), y, z) for s in (-1.0, 1.0) for z in (26.4, 15.2)]


def shroud(L):
    """A shallow pan against the core's rear face and a ring round the fan, which stands higher than the core."""
    r, t = L.shroud_d / 2.0, 0.11
    y0, face, y1 = L.core_y1 + 0.2, L.core_y1 + 1.2, L.shroud_y1
    mid = (PAN_Z0 + PAN_Z1) / 2.0
    h = PAN_Z1 - PAN_Z0

    def pan(grow, a, b):
        return yprism(rrect(2.0 * PAN_X + grow, h + grow, 0.9, 5, (0.0, mid)), a, b)

    solid = pan(0.0, y0, face)
    solid.bevel(0.22, 60.0, 2)
    ears = [yprism(rrect(0.95, 1.3, 0.3, 3, (math.copysign(L.core_x + 0.2, x), z)), y0, y0 + 0.1) for x, _y, z in shroud_screws(L)]
    ring = ycyl(r + t, face - 0.45, y1, L.fan_x, L.fan_z, 64)
    lip = ycyl(r + t + 0.14, y1 - 0.16, y1, L.fan_x, L.fan_z, 64)
    solid.fuse(ring, lip, *ears)
    solid.cut(pan(-2.0 * t, y0 - 1.0, face - t), ycyl(r, y0 - 1.0, y1 + 1.0, L.fan_x, L.fan_z, 64))
    solid.cut(*[ycyl(0.13, y - 0.5, y + 0.5, x, z, 10) for x, y, z in shroud_screws(L)])
    return solid


# --------------------------------------------------------------------------- overflow hose


def overflow(L):
    p = overflow_start(L)
    y = L.tank_y1 + 0.55
    x = L.strap_x + 0.28
    points = [p - overflow_dir() * 0.4, (p.x + 0.6, y, p.z), (L.saddle_x + 1.2, y, L.top - 0.1), (x, y - 0.1, L.top - 1.6), (x, L.core_y1 - 0.8, L.top - 4.0), (x, L.core_y1 - 0.8, L.bottom + 0.3)]
    return hoses.hose(points, 0.2, 0.8, [(p, overflow_dir(), 0.13, 0.4)], 10, 4)


def build(b, L):
    b.part("cooling.radiator", radiator(L), material=["paint_satin_black", CORE_FACE])
    b.part("cooling.cap", cap(L), at=(L.cap.x, L.cap.y, L.cap.z - 0.12))
    b.part("cooling.drain_cock", drain_cock(), at=(L.drain.x, L.tank_y1 + 0.12, L.drain.z), aim=(0.0, 1.0, 0.0))

    b.part("cooling.mount.upper", upper_bracket(L))
    for side, s in (("lh", 1.0), ("rh", -1.0)):
        b.part(f"cooling.mount.upper_insulator_{side}", upper_insulator(L, s))
        b.part(f"cooling.mount.lower_{side}", lower_bracket(L, s))
        b.part(f"cooling.mount.lower_insulator_{side}", lower_insulator(L, s))
    up, back = (0.0, 0.0, 1.0), (0.0, 1.0, 0.0)
    places = [(upper_bolt(L, s), up) for s in (1.0, -1.0)] + [(p, back) for s in (1.0, -1.0) for p in lower_bolts(L, s)]
    b.fasteners("cooling.mount.bolt", "Radiator saddle bracket bolt", fasteners.bolt_mesh("5/16", 0.75, head="flange"), places)

    b.part("cooling.shroud", shroud(L), origin=(L.fan_x, L.shroud_y1, L.fan_z))
    b.fasteners("cooling.shroud.screw", "Fan shroud screw", fasteners.bolt_mesh("1/4", 0.6, head="flange"), [(p, back) for p in shroud_screws(L)])
    b.part("cooling.overflow_hose", overflow(L))
