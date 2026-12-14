"""Radiator and heater hoses, the heater control valve and the heater core."""

import math

from mathutils import Vector

from f150.shapes import cyl_between, hex_bar, ycyl, ytube
from f150.solid import Solid, fillet_path

from ..accessories import hoses
from .layout import AHEAD, BACK


def rubber(L, a, mids, b, radius, bend, depth, reach, segments=16, steps=6):
    """(hose, clamp placements) between two necks ``(end, way the neck points, neck radius)`` through ``mids``."""
    ends, clamps = [], []
    for p, d, r in (a, b):
        ends.append([hoses.onto(p, d, depth), hoses.off(p, d, reach)])
        clamps.append((tuple(Vector(p) - Vector(d).normalized() * (depth * 0.55)), tuple(Vector(d).normalized())))
    points = ends[0] + [tuple(m) for m in mids] + ends[1][::-1]
    hose = hoses.hose(points, radius, bend, [(p, d, r, depth) for p, d, r in (a, b)], segments, steps)
    return hose, clamps


def valve_ends(L):
    """The heater valve's two hose ends: (point, way it points, radius), the engine's side first."""
    return [(L.valve + d * L.valve_half, d, L.heater_r) for d in (AHEAD, BACK)]


def core_end(L, tube):
    """A heater core tube's open end ahead of the firewall."""
    return Vector((tube.x, L.firewall - L.tube_end, tube.z)), AHEAD, L.heater_r


def heater_valve(L):
    """Vacuum-worked valve in the feed hose: round plastic body, two spigots, the diaphragm's can on top."""
    v = L.valve
    body = ycyl(0.62, v.y - 0.45, v.y + 0.45, v.x, v.z, 24, chamfer=0.1)
    for p, d, r in valve_ends(L):
        body.join(cyl_between(v, p, r - 0.02, 14), cyl_between(p - d * 0.22, p - d * 0.06, r + 0.04, 14))
    body.join(
        Solid.cyl(0.34, 0.4, 0.85, 14).move(v.x, v.y, v.z),
        Solid.revolve([(0.0, 0.8), (0.66, 0.8), (0.76, 0.88), (0.78, 1.04), (0.84, 1.04), (0.84, 1.12), (0.78, 1.12), (0.74, 1.32), (0.5, 1.46), (0.0, 1.46)], 28).move(v.x, v.y, v.z),
        cyl_between(nipple(L) - Vector((0.6, 0.0, 0.0)), nipple(L), 0.09, 8),
    )
    return body


def nipple(L):
    return L.valve + Vector((1.15, 0.0, 1.24))


def heater_core(L):
    """Copper and brass, standing in the shallow end of the case; its two tubes come forward through the firewall."""
    w, h, t = L.heater_core
    x1 = L.case_high.x - 0.5
    x0 = x1 - w
    z1 = L.case_high.z - 0.75
    z0 = z1 - h
    y0 = L.case_shallow - 1.0 - t
    y1 = y0 + t
    core = Solid.block(x0 + 0.6, x1 - 0.6, y0 + 0.07, y1 - 0.07, z0, z1)
    for k in range(13):
        z = z0 + 0.25 + (h - 0.5) * k / 12.0
        core.join(Solid.block(x0 + 0.6, x1 - 0.6, y0, y1, z - 0.06, z + 0.06))
    for k in range(34):
        x = x0 + 0.7 + (w - 1.4) * k / 33.0
        core.join(Solid.block(x - 0.035, x + 0.035, y0 + 0.03, y1 - 0.03, z0, z1))
    for a, c in ((x0, x0 + 0.6), (x1 - 0.6, x1)):
        core.join(Solid.rbox(c - a, t + 0.1, h + 0.2, 0.2, rt=0.15, rb=0.15, steps=3).move((a + c) / 2.0, (y0 + y1) / 2.0, z0 - 0.1))
    for tube in (L.tube_feed, L.tube_return):
        end, d, r = core_end(L, tube)
        path = fillet_path([(x0 + 0.3, y0 + 0.2, tube.z), (x0 + 0.3, y0 - 1.1, tube.z), (tube.x, y0 - 1.1, tube.z), tuple(end)], 0.6, 5)
        core.join(Solid.pipe(path, r - 0.02, 14), cyl_between(end - d * 0.2, end - d * 0.05, r + 0.04, 14))
    return core


def build(b, L):
    # radiator hoses
    mids = [(-5.2, -13.3, 31.4), (-8.6, -15.4, 30.6)]
    hose, clamps = rubber(L, L.port("outlet"), mids, (L.inlet, BACK, L.inlet_r), L.upper_r, 8.0, 0.85, 1.2, 22, 8)
    b.part("cooling.upper_hose", hose)
    b.fasteners("cooling.upper_hose.clamp", "Upper radiator hose clamp", hoses.wire_clamp_mesh(2.0 * L.upper_r), clamps)
    mids = [(-5.7, -11.9, 17.0), (-8.3, -13.7, 13.7)]
    hose, clamps = rubber(L, L.port("pump_inlet"), mids, (L.outlet, BACK, L.outlet_r), L.lower_r, 8.0, 0.85, 1.2, 22, 8)
    b.part("cooling.lower_hose", hose)
    b.fasteners("cooling.lower_hose.clamp", "Lower radiator hose clamp", hoses.wire_clamp_mesh(2.0 * L.lower_r), clamps)

    # heater: the feed keeps inboard along the intake manifold, the return beside it
    tower = hoses.tower_clamp_mesh(2.0 * L.heat_r)
    feed, out = valve_ends(L)
    mids = [L.eng(-4.75, -14.4, 13.05), L.eng(-4.8, -9.0, 12.95), L.eng(-4.8, -5.8, 13.2), (-6.3, 8.9, 29.4), (-8.9, 11.4, 29.1)]
    hose, clamps = rubber(L, L.port("heater_fitting"), mids, feed, L.heat_r, 6.0, 0.5, 0.75, 12, 6)
    b.part("cooling.heater_hose_intake", hose)
    b.fasteners("cooling.heater_hose_intake.clamp", "Heater hose clamp", tower, clamps)
    b.part("cooling.heater_valve", heater_valve(L), origin=tuple(L.valve))
    core = core_end(L, L.tube_feed)
    hose, clamps = rubber(L, out, [], core, L.heat_r, 1.0, 0.5, 0.05, 12, 4)
    b.part("cooling.heater_hose_core", hose)
    b.fasteners("cooling.heater_hose_core.clamp", "Heater hose clamp", tower, clamps)
    mids = [(-11.3, 14.3, 27.4), (-10.4, 11.4, 29.5), (-7.6, 8.2, 29.8), L.eng(-5.85, -6.0, 13.5), L.eng(-5.85, -14.0, 13.25), L.eng(-5.8, -20.9, 13.6), L.eng(-5.6, -22.9, 12.0)]
    hose, clamps = rubber(L, core_end(L, L.tube_return), mids, L.port("pump_heater"), L.heat_r, 6.0, 0.5, 0.9, 12, 6)
    b.part("cooling.heater_hose_return", hose)
    b.fasteners("cooling.heater_hose_return.clamp", "Heater hose clamp", tower, clamps)
    b.part("cooling.heater_core", heater_core(L))
