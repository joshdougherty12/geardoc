"""The console between the seats, and the shift boot."""

import math

import numpy as np
from mathutils import Vector

from f150 import shapes
from f150.solid import Solid, rrect

from . import forms
from .forms import interp


def _plate_z(L, y):
    y0, y1 = L.row("console")[:2]
    z0, z1 = L.row("console_plate")
    return interp(y, [38.0, 54.0], [z0, z1])


def _base(L):
    y0, y1, wide = L.row("console")
    top = [(y, z) for y, z in L.yz("console.top")]
    half = wide / 2.0
    rows = []
    stations = [35.2, 35.9, 36.8, 38.0, 41.0, 44.0, 47.0, 50.0, 53.0, 54.35, 54.4, 55.5, 60.0, 65.0, 68.0, 68.6]
    box_top = 22.0
    rings = []
    for y in stations:
        if y < 54.38:
            z = interp(y, [35.2, 35.9, 36.8, 38.0, 54.0], [17.9, 18.8, 19.35, 19.5, 18.8])
        else:
            z = box_top - (0.5 if y > 68.3 else 0.0)
        z = max(z, L.crown_z(y) + 1.0)
        ring = []
        # from the carpet on the left, up the side, over and down the right
        foot = L.carpet_z(half + 0.15, y) - 0.1
        for x, drop in ((half + 0.15, None), (half + 0.08, 2.2), (half - 0.05, 0.5), (half - 0.3, 0.0)):
            ring.append((x, y, foot if drop is None else max(z - drop, foot + 0.1 * (3.0 - drop))))
        ring += [(-x, yy, zz) for x, yy, zz in reversed(ring)]
        # back along the inside, for a wall with some thickness
        inner = []
        for x, drop in ((half + 0.02, None), (half - 0.07, 2.2), (half - 0.2, 0.6), (half - 0.45, 0.14)):
            inner.append((x, y, foot if drop is None else max(z - drop, foot + 0.1 * (3.0 - drop))))
        inner += [(-x, yy, zz) for x, yy, zz in reversed(inner)]
        rings.append(ring + inner[::-1])
    return Solid.loft(rings)


def build(B, L):
    y0, y1, wide = L.row("console")
    half = wide / 2.0
    bx, by, bz, long, across = L.row("boot_opening")
    ash0, ash1 = L.row("ash_tray")[:2]
    arm0, arm1, arm_top = L.row("armrest")
    hx, hz = L.row("armrest_hinge")

    base = _base(L)
    plate_top = lambda y: _plate_z(L, y)
    opening = Solid.prism(rrect(across, long, 1.0, 5, (bx, by)), 15.0, 24.0)
    base.cut(opening, Solid.block(-2.4, 2.4, ash0 + 0.1, ash1 - 0.1, 15.0, 24.0), Solid.block(-half + 0.55, half - 0.55, arm0 + 0.7, arm1 - 0.7, 14.0, 24.0))
    B.part("cabin.console.base", base)
    screws = L.row("console_screws")
    spots = []
    for side in (1, -1):
        for y in screws[:4]:
            z = L.carpet_z(half + 0.2, y) + 0.75
            spots.append(((side * (half + 0.12), y, z), (side, 0, 0.0)))
    B.fasteners("cabin.console.screw", "Console screw", forms.screw_mesh(0.2, 0.7, "steel_black_oxide"), spots)

    def lying(outline, t0, t1):
        """A plate on the console's sloping top, from t0 to t1 above it."""
        s = Solid.prism(outline, t0, t1)
        slope = np.degrees(np.arctan2(plate_top(54.0) - plate_top(38.0), 16.0))
        return s.rot("x", slope, (0.0, 46.0, 0.0)).move(0.0, 0.0, plate_top(46.0) - 0.1)

    outer = rrect(wide - 1.0, 54.1 - 37.4, 0.6, 5, (0.0, (54.1 + 37.4) / 2.0))
    plate = lying(outer, 0.0, 0.08)
    rim = lying(outer, 0.0, 0.14)
    rim.cut(lying(rrect(wide - 1.3, 54.1 - 37.7, 0.5, 5, (0.0, (54.1 + 37.4) / 2.0)), -1.0, 1.0))
    plate.cut(opening.copy(), Solid.block(-2.5, 2.5, ash0, ash1, 15.0, 24.0))
    plate.join(rim, material=1)
    ring = lying(rrect(across + 0.24, long + 0.24, 1.1, 5, (bx, by)), 0.05, 0.16)
    ring.cut(lying(rrect(across, long, 1.0, 5, (bx, by)), -1.0, 1.0))
    plate.join(ring, material=1)
    B.part("cabin.console.trim_plate", plate, material=["woodgrain", "chrome"])

    tray = Solid.block(-2.4, 2.4, ash0 + 0.1, ash1 - 0.1, 17.4, plate_top(50.0) - 0.02, 0.1)
    tray.cut(Solid.block(-2.3, 2.3, ash0 + 0.2, ash1 - 0.2, 17.5, 24.0))
    frame = lying(rrect(5.1, ash1 - ash0 + 0.2, 0.3, 4, (0.0, (ash0 + ash1) / 2.0)), 0.06, 0.2)
    frame.cut(Solid.block(-2.35, 2.35, ash0 + 0.15, ash1 - 0.15, 15.0, 24.0))
    tray.join(frame)
    # the sliding lid, drawn shut but for a finger's width
    lid = lying(rrect(4.7, 3.2, 0.1, 2, (0.0, ash0 + 2.2)), 0.02, 0.1)
    for k in range(6):
        lid.join(lying(rrect(4.4, 0.1, 0.04, 2, (0.0, ash0 + 1.0 + 0.48 * k)), 0.09, 0.15))
    tray.join(lid, material=1)
    B.part("cabin.console.ash_tray", tray, material=["chrome", "plastic_black"])
    B.fasteners("cabin.console.ash_tray.screw", "Ash tray screw", forms.screw_mesh(0.12, 0.3), [((side * 1.6, 50.5, 17.5), (0, 0, 1)) for side in (1, -1)])

    liner = Solid.block(-half + 0.6, half - 0.6, arm0 + 0.75, arm1 - 0.75, 15.6, 21.9)
    liner.cut(Solid.block(-half + 0.7, half - 0.7, arm0 + 0.85, arm1 - 0.85, 15.7, 24.0))
    lip = Solid.prism(rrect(wide - 0.5, arm1 - arm0 - 0.6, 0.4, 4, (0.0, (arm0 + arm1) / 2.0)), 21.95, 22.06)
    lip.cut(Solid.block(-half + 0.7, half - 0.7, arm0 + 0.85, arm1 - 0.85, 15.0, 24.0))
    liner.join(lip)
    B.part("cabin.console.box", liner)
    mid = (arm0 + arm1) / 2.0
    spots = [((side * (half - 0.7), mid + dy, 21.4), (-side, 0, 0)) for side in (1, -1) for dy in (-4.6, 0.0, 4.6)]
    B.fasteners("cabin.console.box.screw", "Console box liner screw", forms.screw_mesh(0.13, 0.35), spots)

    length = arm1 - arm0
    pad = Solid.rbox(wide + 0.15, length + 0.1, arm_top - hz - 0.06, 0.7, 0.45, 0.12, 4).move(0.0, mid, hz + 0.08)
    crown = Solid.rbox(wide - 1.4, length - 1.4, 0.2, 0.9, 0.16, 0.0, 4).move(0.0, mid, arm_top - 0.02)
    pad.join(crown)
    pad.join(Solid.block(hx - 0.06, hx + 0.1, mid - 5.4, mid + 5.4, hz - 0.9, hz + 0.1), shapes.ycyl(0.12, mid - 5.4, mid + 5.4, hx + 0.05, hz + 0.05, 8), material=1)
    B.part("cabin.console.lid", pad, origin=(hx, mid, hz), material=["leather_black", "chrome"])
    B.fasteners("cabin.console.lid.screw", "Armrest lid to hinge screw", forms.screw_mesh(0.13, 0.4), [((hx + 0.1, mid + dy, hz - 0.5), (1, 0, 0)) for dy in (-4.4, 0.0, 4.4)])

    # Shift boots, shaped round the Toploader's lever as 40-transmission.md draws it in neutral: it rises from
    # the floor leaning back, cranks rearward just above the console's plate, and runs on up to the knob.
    # Each boot is open where the lever passes.
    def stack(levels):
        return Solid.stack([(z, rrect(w, l, r, 4, (x, y))) for z, w, l, r, x, y in levels])

    # The lower one, screwed to the tunnel round the hole and tilted with it.
    fx, fy, flong, fwide, hlong, hwide = L.row("boot_floor")
    tilt = math.degrees(math.atan2(L.crown_z(fy + 2.0) - L.crown_z(fy - 2.0), 4.0))
    floor = L.crown_z(fy) + 0.06

    def lean(levels):
        """Levels given as height over the floor and centres in the car, into the tilted boot's own frame."""
        k = math.tan(math.radians(-tilt))
        return [(dz, w, l, r, x, y - fy - k * dz) for dz, w, l, r, x, y in levels]

    lower = stack(lean([(0.0, fwide, flong, 0.9, fx, fy), (0.08, fwide, flong, 0.9, fx, fy), (0.09, hwide - 0.4, hlong - 0.4, 0.8, 1.6, fy), (0.6, hwide - 0.4, hlong - 0.4, 0.8, 1.6, fy + 0.1), (0.65, 2.5, 2.9, 0.8, 1.66, fy + 0.15), (1.1, 2.4, 2.8, 0.7, 1.64, fy + 0.25), (1.15, 2.0, 2.3, 0.6, 1.62, fy + 0.35), (1.7, 1.9, 2.0, 0.5, 1.6, fy + 0.55)]))
    lower.cut(stack(lean([(-0.6, 2.0, 2.6, 0.5, 1.7, fy), (0.5, 2.0, 2.6, 0.5, 1.7, fy + 0.05), (1.4, 1.35, 1.5, 0.4, 1.6, fy + 0.45), (2.2, 1.35, 1.5, 0.4, 1.6, fy + 0.65)])))
    lower.rot("x", tilt).move(0.0, fy, floor)

    # The upper one, from the plate's opening up to a neck round the lever: heights over the plate.
    upper = stack([(-1.0, across - 0.3, long - 0.3, 0.9, bx, by), (-0.25, across - 0.1, long - 0.1, 1.0, bx, by), (0.0, across - 0.04, long - 0.04, 1.0, bx, by), (0.1, across - 0.2, long - 0.5, 1.0, bx, by), (0.15, 2.7, 5.6, 1.0, 1.6, 41.95), (0.5, 2.6, 4.9, 1.0, 1.55, 42.0), (0.55, 2.3, 4.1, 0.9, 1.5, 42.15), (0.95, 2.2, 3.6, 0.9, 1.45, 42.3), (1.0, 1.8, 2.8, 0.8, 1.4, 42.5), (1.4, 1.7, 2.4, 0.7, 1.33, 42.65), (1.45, 1.35, 1.7, 0.6, 1.28, 42.75), (1.9, 1.25, 1.35, 0.5, 1.2, 43.0), (2.3, 1.05, 0.95, 0.42, 1.16, 43.2), (2.35, 0.95, 0.85, 0.38, 1.16, 43.22)])
    upper.cut(stack([(-1.5, 1.4, 1.6, 0.4, 1.6, 40.1), (0.0, 1.4, 1.8, 0.4, 1.55, 40.6), (0.5, 1.3, 1.6, 0.4, 1.45, 41.35), (1.0, 1.15, 1.3, 0.35, 1.35, 42.1), (1.6, 1.0, 0.85, 0.3, 1.22, 42.68), (2.7, 0.9, 0.62, 0.28, 1.13, 43.35)]))
    slope = np.degrees(np.arctan2(plate_top(54.0) - plate_top(38.0), 16.0))
    upper.rot("x", slope, (0.0, 46.0, 0.0)).move(0.0, 0.0, plate_top(46.0) - 0.02)
    lower.join(upper)
    B.part("cabin.shift_boot", lower)
    k = math.tan(math.radians(tilt))
    spots = [(fx + sx * (fwide / 2.0 - 0.35), fy + sy * (flong / 2.0 - 0.4)) for sx in (1, -1) for sy in (1, -1)]
    B.fasteners("cabin.shift_boot.screw", "Shift boot to floor screw", forms.screw_mesh(0.16, 0.5, "zinc_plated"), [((x, y, floor + 0.08 + k * (y - fy)), (0, -math.sin(math.radians(tilt)), math.cos(math.radians(tilt)))) for x, y in spots])

def lerp(a, b, t):
    return a + (b - a) * t
