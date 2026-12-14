"""Under the hood: battery, tray and hold-down, starter relay, regulator with its shield and capacitor, horn relay, horns."""

import math

import numpy as np

from mathutils import Vector

from f150 import fasteners
from f150.shapes import cyl_between, xcyl, ycyl
from f150.solid import Solid, rrect

from ...common import kit
from . import forms

TAP = "steel_black_oxide"


def tapping_screw(across=0.3125, length=0.4, finish="zinc_plated"):
    """Hex washer head sheet-metal screw, bearing face at z = 0."""

    def build():
        s = Solid.revolve([(0.0, 0.0), (across * 0.78, 0.0), (across * 0.78, 0.03), (across * 0.5, 0.06)], 16)
        s.join(fasteners._crowned_hex(across, 0.05, 0.2))
        s.join(Solid.revolve([(0.0, -length), (0.085, -length + 0.14), (0.085, 0.0)], 10))
        return s

    return kit.custom_mesh(("tapping", across, length, finish), f"tapping_{across:g}x{length:g}_{finish}", build, finish)


def battery(L):
    c = L.p["battery"]
    sx, sy, sz = L.battery_size
    case = Solid.stack([(c.z - sz / 2.0, rrect(sx - 0.3, sy - 0.3, 0.25, 2)), (c.z + sz / 2.0 - 1.1, rrect(sx - 0.1, sy - 0.1, 0.25, 2)), (c.z + sz / 2.0 - 1.1, rrect(sx, sy, 0.3, 2)), (c.z + sz / 2.0 - 0.15, rrect(sx, sy, 0.3, 2)), (c.z + sz / 2.0, rrect(sx - 0.2, sy - 0.2, 0.25, 2))])
    # ribs down the long sides
    for k in range(7):
        y = (k - 3) * 1.4
        case.join(Solid.block(-sx / 2.0 + 0.02, sx / 2.0 - 0.02, y - 0.12, y + 0.12, c.z - sz / 2.0 + 0.5, c.z + sz / 2.0 - 1.15))
    case.move(c.x, c.y, 0.0)
    top = c.z + sz / 2.0
    # raised bar with the six filler caps, outboard of the posts
    bar_x = c.x - 0.6
    case.join(Solid.rbox(1.5, sy - 1.6, 0.2, 0.2, rt=0.06, steps=2).move(bar_x, c.y, top - 0.02))
    for k in range(6):
        y = c.y + (k - 2.5) * 1.42
        case.join(Solid.cyl(0.46, top + 0.1, top + 0.36, 16, chamfer=0.05).move(bar_x, y, 0.0), Solid.block(bar_x - 0.3, bar_x + 0.3, y - 0.05, y + 0.05, top + 0.3, top + 0.42))
    # posts, with their collars and the clamps of the two cables on them
    for key in ("battery_pos", "battery_neg"):
        p = L.p[key]
        case.join(Solid.cyl(0.55, top - 0.05, top + 0.1, 20).move(p.x, p.y, 0.0))
        case.join(Solid.cyl(0.34, top, top + 0.72, 16, top_radius=0.31).move(p.x, p.y, 0.0), material=1)
        out = Vector((0.0, 1.0, 0.0))
        clamp = Solid.tube(0.52, 0.33, -0.2, 0.2, 18)
        clamp.join(Solid.block(-0.24, -0.07, -0.95, -0.4, -0.2, 0.2), Solid.block(0.07, 0.24, -0.95, -0.4, -0.2, 0.2))
        clamp.join(xcyl(0.11, -0.4, 0.4, -0.75, 0.0, 10), xcyl(0.2, 0.24, 0.4, -0.75, 0.0, 6), xcyl(0.2, -0.36, -0.24, -0.75, 0.0, 6))
        clamp.join(Solid.block(-0.28, 0.28, 0.4, 0.75, -0.2, 0.2), ycyl(0.3, 0.7, 1.15, 0.0, 0.0, 14))
        case.join(forms.oriented(clamp, (p.x, p.y, top + 0.42), (0.0, 0.0, 1.0), out), material=1)
    # a plus and a minus cast into the top
    p, n = L.p["battery_pos"], L.p["battery_neg"]
    case.join(Solid.block(p.x - 1.15, p.x - 0.75, p.y - 0.05, p.y + 0.05, top - 0.01, top + 0.05), Solid.block(p.x - 1.0, p.x - 0.9, p.y - 0.2, p.y + 0.2, top - 0.01, top + 0.05))
    case.join(Solid.block(n.x - 1.15, n.x - 0.75, n.y - 0.05, n.y + 0.05, top - 0.01, top + 0.05))
    return case, ["plastic_black", "steel_machined"]


def tray(B, L):
    c = L.p["battery_tray"]
    z, w, d = c.z, 7.5, 11.0
    pan = Solid.prism(rrect(w, d, 0.4, 3), z - 0.08, z)
    lip = Solid.prism(rrect(w, d, 0.4, 3), z - 0.08, z + 1.0)
    lip.cut(Solid.prism(rrect(w - 0.16, d - 0.16, 0.33, 3), z - 1.0, z + 2.0))
    pan.join(lip)
    # ribs pressed in the floor
    for k in (-1, 0, 1):
        pan.join(Solid.block(k * 2.0 - 0.35, k * 2.0 + 0.35, -d / 2.0 + 0.9, d / 2.0 - 0.9, z - 0.18, z - 0.02))
    pan.move(c.x, c.y, 0.0)
    # front leg to the radiator support; feet on the apron's shelf under the two upright bolts
    y0, back = c.y - d / 2.0, -23.94
    pan.join(Solid.block(c.x - 2.2, c.x + 2.6, back, y0 + 0.4, z - 0.1, z), Solid.block(c.x - 2.2, c.x + 2.6, back, back + 0.1, z - 1.6, z))
    feet = [(c.x - 2.2, c.y - 4.2), (c.x - 2.2, c.y + 4.2)]
    for x, y in feet:
        pan.join(Solid.cyl(0.55, z - 0.42, z - 0.02, 16).move(x, y, 0.0))
    B.part("elec.battery_tray", pan)
    bolt = fasteners.bolt_mesh("5/16", 0.75, head="flange")
    B.fasteners("elec.battery_tray.bolt", "Battery tray bolt", bolt, [((x, back + 0.1, z - 1.05), (0, 1, 0)) for x in (c.x + 1.7, c.x - 1.3)] + [((x, y, z), (0, 0, 1)) for x, y in feet])


def clamp(B, L):
    """A bar over the battery's rear and front ends is a later car's: this one is a frame round the top on two hook bolts."""
    c = L.p["battery"]
    sx, sy, sz = L.battery_size
    top = c.z + sz / 2.0
    z0, z1 = top - 0.3, top + 0.06
    frame = Solid.prism(rrect(sx + 0.24, sy + 0.24, 0.4, 3), z0, z1)
    frame.cut(Solid.prism(rrect(sx + 0.06, sy + 0.06, 0.33, 3), z0 - 1.0, z1 + 1.0))
    ledge = Solid.prism(rrect(sx + 0.24, sy + 0.24, 0.4, 3), z1 - 0.06, z1 + 0.02)
    ledge.cut(Solid.prism(rrect(sx - 0.7, sy - 0.7, 0.3, 3), z0 - 1.0, z1 + 1.0))
    frame.join(ledge).move(c.x, c.y, 0.0)
    floor = L.p["battery_tray"].z
    spots = []
    for y, s in ((c.y - sy / 2.0, -1.0), (c.y + sy / 2.0, 1.0)):
        at = y + s * 0.22
        frame.join(Solid.block(c.x - 0.55, c.x + 0.55, min(y, y + s * 0.62), max(y, y + s * 0.62), z1 - 0.06, z1 + 0.04))
        frame.join(Solid.cyl(0.13, floor + 0.35, top + 0.75, 10).move(c.x, at, 0.0))
        # the hook, through the tray's lip
        frame.join(Solid.pipe([(c.x, at, floor + 0.4), (c.x, at, floor + 0.1), (c.x, at - s * 0.15, floor - 0.05), (c.x, at - s * 0.4, floor - 0.12)], 0.13, 8))
        spots.append(((c.x, at, z1 + 0.04), (0, 0, 1)))
    B.part("elec.battery_clamp", frame)
    B.fasteners("elec.battery_clamp.nut", "Battery hold-down nut", fasteners.nut_mesh("1/4", style="washer"), spots)


def relay(B, L):
    c = L.p["relay"]
    r, h = 1.0, 2.2
    wall = c.x - 1.3  # the bracket's plate, flat on the apron
    s = Solid.revolve([(0.0, c.z - h / 2.0), (r - 0.08, c.z - h / 2.0), (r, c.z - h / 2.0 + 0.08), (r, c.z + h / 2.0 - 0.45), (r + 0.06, c.z + h / 2.0 - 0.4), (r + 0.06, c.z + h / 2.0 - 0.2), (r - 0.1, c.z + h / 2.0), (0.0, c.z + h / 2.0)], 28).move(c.x, c.y, 0.0)
    b, m = L.p["relay_stud_b"], L.p["relay_stud_m"]
    for stud, d in ((b, -1.0), (m, 1.0)):
        y0, y1 = stud.y - d * 0.15, stud.y + d * 0.7
        s.join(ycyl(0.42, min(y0, stud.y + d * 0.1), max(y0, stud.y + d * 0.1), c.x, c.z, 16))
        s.join(ycyl(0.16, min(stud.y, y1), max(stud.y, y1), c.x, c.z, 10), material=1)
        n0, n1 = stud.y + d * 0.385, stud.y + d * 0.585
        s.join(Solid.prism([(0.29 * math.cos(math.radians(60 * k)), 0.29 * math.sin(math.radians(60 * k))) for k in range(6)], 0.0, abs(n1 - n0)).rot("x", -90 if d > 0 else 90).move(c.x, n0, c.z), material=1)
    for key in ("s", "i"):
        p = L.p[f"relay_small_{key}"]
        s.join(Solid.cyl(0.16, c.z + h / 2.0 - 0.05, c.z + h / 2.0 + 0.08, 10).move(p.x, p.y, 0.0))
        s.join(Solid.cyl(0.085, c.z + h / 2.0, p.z + 0.1, 8).move(p.x, p.y, 0.0), material=1)
    # bracket: a strap round the can and an ear fore and aft
    strap = Solid.tube(r + 0.07, r - 0.02, c.z - 0.75, c.z - 0.05, 28).move(c.x, c.y, 0.0)
    plate = Solid.block(wall, wall + 0.08, c.y - 1.6, c.y + 1.6, c.z - 0.75, c.z - 0.05)
    web = Solid.block(wall, c.x - r + 0.1, c.y - 0.5, c.y + 0.5, c.z - 0.75, c.z - 0.05)
    s.join(strap, plate, web, material=2)
    B.part("elec.starter_relay", s, material=["plastic_black", "brass", "zinc_plated"])
    B.fasteners("elec.starter_relay.screw", "Starter relay screw", tapping_screw(), [((wall + 0.08, c.y + k * 1.32, c.z - 0.4), (1, 0, 0)) for k in (-1, 1)])


def regulator(B, L):
    c = L.p["regulator"]
    sy, sz, sx = L.regulator_size
    x0, x1 = c.x - sx / 2.0, c.x + sx / 2.0
    s = Solid.block(x0, x0 + 0.1, c.y - sy / 2.0, c.y + sy / 2.0, c.z - sz / 2.0, c.z + sz / 2.0)
    lid = Solid.rbox(sy - 0.9, sz - 0.3, sx - 0.05, 0.22, rt=0.18, steps=3).rot("x", 0.0)
    s.join(forms.oriented(lid, (x0 + 0.05, c.y, c.z + 0.1), (1.0, 0.0, 0.0)))
    # the resistors' bulge low on the cover and the terminal block under it
    s.join(Solid.block(x0 + 0.05, x1 - 0.5, c.y - 1.1, c.y + 1.1, c.z - sz / 2.0 - 0.02, c.z - sz / 2.0 + 0.5))
    # pressed ribs across the cover
    for k in (-1, 0, 1):
        s.join(Solid.block(x1 - 0.06, x1 + 0.03, c.y - sy / 2.0 + 0.95, c.y + sy / 2.0 - 0.95, c.z + 0.1 + k * 0.6 - 0.07, c.z + 0.1 + k * 0.6 + 0.07))
    # standing off the apron, which leans in toward its top (its wall, 70-body's drawing: x by height)
    def wall(z):
        return -float(np.interp(z, [22.2, 27.5, 29.6], [24.2, 24.2, 23.4])) + 0.04

    for y in (c.y - sy / 2.0 + 0.22, c.y + sy / 2.0 - 0.22):
        s.join(xcyl(0.2, wall(c.z + sz / 2.0 - 0.3), x0 + 0.02, y, c.z + sz / 2.0 - 0.3, 12))
    s.join(xcyl(0.2, wall(c.z - sz / 2.0 + 0.3), x0 + 0.02, c.y - sy / 2.0 + 0.22, c.z - sz / 2.0 + 0.3, 12))
    spots = [(c.y - sy / 2.0 + 0.22, c.z + sz / 2.0 - 0.3), (c.y + sy / 2.0 - 0.22, c.z + sz / 2.0 - 0.3), (c.y - sy / 2.0 + 0.22, c.z - sz / 2.0 + 0.3)]
    B.part("elec.regulator", s)
    B.fasteners("elec.regulator.screw", "Voltage regulator screw", tapping_screw(), [((x0 + 0.1, y, z), (1, 0, 0)) for y, z in spots])
    # the splash shield: a rubber flap hung over the regulator's plug
    shield = Solid.block(x1 - 0.02, x1 + 0.06, c.y - sy / 2.0 - 0.1, c.y + sy / 2.0 + 0.1, c.z - sz / 2.0 - 0.9, c.z - sz / 2.0 + 0.25)
    B.part("elec.regulator_shield", shield)


def capacitor(L):
    c = L.p["capacitor"]
    s = Solid.cyl(0.4, -0.7, 0.7, 20, chamfer=0.06).move(c.x, c.y, c.z)
    s.join(Solid.cyl(0.12, 0.7, 0.85, 8).move(c.x, c.y, c.z))
    # its strap to the apron
    s.join(Solid.tube(0.45, 0.38, -0.25, 0.25, 20).move(c.x, c.y, c.z), Solid.block(c.x - 0.66, c.x - 0.35, c.y - 0.25, c.y + 0.25, c.z - 0.25, c.z + 0.25), Solid.block(c.x - 0.7, c.x - 0.62, c.y - 0.25, c.y + 0.25, c.z - 0.25, c.z + 0.9))
    return s


def horn_relay(L):
    c = L.p["horn_relay"]
    back = -23.94  # the radiator support's rear face
    s = Solid.block(c.x - 0.8, c.x + 0.8, back, back + 0.07, c.z - 1.1, c.z + 1.2)
    s.join(forms.oriented(Solid.rbox(1.4, 1.7, 1.35, 0.15, rt=0.12, steps=2), (c.x, back + 0.05, c.z + 0.1), (0.0, 1.0, 0.0)))
    for k in (-1, 0, 1):
        s.join(Solid.block(c.x + k * 0.42 - 0.12, c.x + k * 0.42 + 0.12, back + 0.5, back + 0.56, c.z - 1.2, c.z - 0.7), material=1)
    return s, ["zinc_plated", "brass"]


def horn(L, side):
    """A snail horn: a round shell with its trumpet wound once round, mouth forward and down, on a strap to the support."""
    c = L.p[f"horn_{side}"]
    k = 1.0 if side == "lh" else -1.0
    s = Solid.revolve([(0.0, -0.75), (0.9, -0.75), (1.35, -0.45), (1.75, -0.2), (1.75, 0.12), (1.3, 0.4), (0.8, 0.8), (0.0, 0.8)], 32)
    s.join(Solid.cyl(0.35, 0.75, 1.15, 16))
    turns = []
    radii = []
    for i in range(22):
        a = math.radians(-60.0 + 300.0 * i / 21.0)
        turns.append((1.5 * math.cos(a) * 0.86, 1.5 * math.sin(a) * 0.86, -0.8 - 0.35 * i / 21.0))
        radii.append(0.3 + 0.42 * i / 21.0)
    end = Vector(turns[-1])
    run = (end - Vector(turns[-2])).normalized()
    for t, r in ((0.6, 0.85), (1.3, 1.15), (1.6, 1.4)):
        turns.append(tuple(end + run * t))
        radii.append(r)
    s.join(Solid.pipe(turns, 0.3, 14, radii=radii))
    s.mirror("x") if k < 0 else None
    s.rot("y", 90.0 * k).rot("z", 0.0)
    s.move(c.x, c.y, c.z)
    # strap back to the radiator support
    s.join(Solid.block(c.x - 0.1, c.x + 0.02, -27.0, -24.06, c.z - 0.5, c.z + 0.5).move(k * 0.95, 0.0, 0.0), Solid.block(c.x - 0.1 + k * 0.95 - 0.5, c.x + k * 0.95 + 0.5, -24.16, -24.06, c.z - 0.5, c.z + 0.5))
    s.join(xcyl(0.22, c.x + min(0.8 * k, 1.2 * k), c.x + max(0.8 * k, 1.2 * k), c.y, c.z, 12))
    # spade terminal at the hub
    s.join(Solid.block(c.x + k * 0.55 - 0.03, c.x + k * 0.55 + 0.03, c.y + 0.5, c.y + 0.62, c.z + 0.5, c.z + 1.0), material=1)
    return s, ["paint_satin_black", "brass"]


def build(B, L):
    s, mats = battery(L)
    B.part("elec.battery", s, material=mats)
    tray(B, L)
    clamp(B, L)
    relay(B, L)
    regulator(B, L)
    B.part("elec.capacitor", capacitor(L))
    s, mats = horn_relay(L)
    B.part("elec.horn_relay", s, material=mats)
    for side in ("lh", "rh"):
        s, mats = horn(L, side)
        B.part(f"elec.horn_{side}", s, material=mats)
