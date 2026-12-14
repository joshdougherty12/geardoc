"""Bolt-on units and their brackets: alternator, power steering pump, starter, fuel pump, front mounts.

The units are modelled from the outside only. Bracket shapes and unit positions
are estimates: nothing dimensioned has been found for them.
"""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import cyl_between, gear, xcyl, ycyl, yprism, yrevolve, ytube, zprism
from f150.solid import Solid, arc, circle, lugs, rrect

from .layout import DRAWN


def belt(pulleys, y, width=0.36, thick=0.30):
    """V-belt round ``[(x, z, pitch_radius), ...]`` in the plane at ``y``."""
    outer = lugs([(x, z, r + thick * 0.35) for x, z, r in pulleys], 1.0, 14)
    inner = lugs([(x, z, r - thick * 0.65) for x, z, r in pulleys], 1.0, 14)
    return yprism(outer, y - width / 2.0, y + width / 2.0).cut(yprism(inner, y - width, y + width))


# --------------------------------------------------------------------------- alternator


def alt_ears(L):
    """Pivot ear (low, toward the block) and adjusting ear (top), as offsets from the alternator axis."""
    pivot = Vector((1.95, 0.0, -2.35))
    adjust = Vector((0.26, 0.0, 0.966)) * 3.30
    return pivot, adjust


def alternator(L):
    """Round its own axis, with y measured from the block's front face."""
    r = L.alt_r
    a = -3.95  # drawn with the belt here; build() slides the unit to the real belt plane
    body = yrevolve([(0.0, -3.42), (0.95, -3.42), (1.15, -3.3), (2.15, -3.0), (r, -2.4), (r, 1.0), (2.4, 1.7), (1.2, 1.9), (0.0, 1.9)], segments=40)
    pivot, adjust = alt_ears(L)
    extras = []
    for y0, y1 in ((-3.0, -2.3), (0.9, 1.6)):
        extras.append(ycyl(0.45, y0, y1, pivot.x, pivot.z, 16))
        extras.append(yprism([(pivot.x - 0.45, pivot.z), (pivot.x + 0.3, pivot.z + 0.35), (0.9, -1.2), (-0.2, -1.9)], y0, y1))
    extras.append(ycyl(0.42, -3.0, -2.5, adjust.x, adjust.z, 16))
    extras.append(yprism([(adjust.x - 0.42, adjust.z), (adjust.x + 0.42, adjust.z), (0.9, 2.3), (-0.3, 2.5)], -3.0, -2.5))
    body.fuse(*extras)
    cuts = [ycyl(0.21, -3.2, 1.8, pivot.x, pivot.z, 12), ycyl(0.17, -3.2, -2.3, adjust.x, adjust.z, 10)]
    for k in range(10):  # cooling slots in both end frames
        ang = 36.0 * k + 18.0
        cuts.append(Solid.block(1.35, 2.25, -3.5, -2.55, -0.16, 0.16).rot("y", ang))
        cuts.append(Solid.block(1.30, 2.20, 1.2, 2.0, -0.16, 0.16).rot("y", ang))
    body.cut(*cuts)
    # Stator laminations show as a band between the two end frames.
    band = ytube(r + 0.02, r - 0.1, -1.25, -0.45, segments=40)
    fan_disc = ytube(2.25, 0.4, -3.62, -3.54, segments=32)
    for k in range(12):
        fan_disc.join(Solid.block(1.5, 2.25, -3.54, -3.42, -0.03, 0.03).rot("y", 30.0 * k))
    pr = L.alt_pulley_r
    pulley = yrevolve([(0.32, a + 0.36), (pr, a + 0.30), (pr, a + 0.25), (pr - 0.40, a + 0.05), (pr - 0.40, a - 0.05), (pr, a - 0.25), (pr, a - 0.30), (0.55, a - 0.32), (0.32, a - 0.32)], segments=32, closed=True)
    nut = ycyl(0.3, a - 0.55, a - 0.32, segments=6)
    shaft = ycyl(0.32, a - 0.45, -3.4, segments=12)
    stud = ycyl(0.11, 1.9, 2.35, 1.1, 0.9, 8)
    body.join(band, fan_disc, pulley, nut, shaft, stud, material=1)
    return body


def alt_bracket(L):
    """Mounting bracket: a plate on the block's right wall, a shelf out from it and the pivot tube."""
    f = L.belt_a + 3.95
    pivot, _adjust = alt_ears(L)
    px, pz = L.alt_x + pivot.x, L.alt_z + pivot.z
    wall = Solid.block(-4.67, -4.55, f + 0.2, f + 2.4, pz - 0.54, 2.5)
    shelf = Solid.block(px - 0.45, -4.55, f - 2.25, f + 2.4, pz - 0.54, pz - 0.42)
    gusset = Solid.block(-4.67, -4.55, f - 2.25, f + 0.2, pz - 0.54, pz + 0.5)
    tube = ytube(0.42, 0.21, f - 2.25, f + 0.85, px, pz, 16)
    return wall.join(shelf, gusset, tube)


def alt_arm(L):
    """Adjusting arm: a foot on the block's front face, a joggle forward and the slotted end at the alternator."""
    f = L.front
    _pivot, adjust = alt_ears(L)
    ax, az = L.alt_x + adjust.x, L.alt_z + adjust.z
    y_arm = L.belt_a + 3.95 - 2.44
    foot = Solid.block(-3.75, -2.55, f - 0.12, f, az - 0.3, az + 0.5)
    foot.cut(ycyl(0.2, f - 0.3, f + 0.1, -3.05, az + 0.1, 10))
    joggle = yprism([(-3.75, az - 0.3), (-3.63, az - 0.3), (-3.63, az + 0.5), (-3.75, az + 0.5)], y_arm, f)
    blade = Solid.block(ax - 0.75, -3.63, y_arm, y_arm + 0.12, az - 0.4, az + 0.4)
    blade.cut(yprism([(ax - 0.45, az - 0.19), (ax + 1.6, az - 0.19), (ax + 1.6, az + 0.19), (ax - 0.45, az + 0.19)], y_arm - 0.1, y_arm + 0.3))
    return foot.join(joggle, blade)


# --------------------------------------------------------------------------- power steering


def ps_pump(L):
    """Ford C-II style pump round its own axis: housing, plastic reservoir with filler neck."""
    b_ = -4.60  # drawn with the belt here; build() slides the unit to the real belt plane
    body = yrevolve([(0.0, -3.5), (0.75, -3.5), (0.9, -3.3), (1.75, -3.1), (1.9, -2.6), (1.9, -0.8), (1.7, -0.6), (0.0, -0.6)], segments=36)
    # The reservoir is a box behind the housing, lapping over the back of it.
    reservoir = Solid.rbox(3.3, 2.9, 3.4, 0.9, rt=0.5, rb=0.4, steps=4).rot("x", 90)
    (_x0, _x1), (ry0, _ry1), (rz0, rz1) = reservoir.bounds()
    reservoir.move(0.0, -0.9 - ry0, 0.35 - (rz0 + rz1) / 2.0)
    neck = Solid.cyl(0.62, 1.6, 3.3, 20).move(0.6, 0.3, 0.0)
    cap = Solid.cyl(0.78, 3.3, 3.75, 20, chamfer=0.08).move(0.6, 0.3, 0.0)
    outlet = ycyl(0.33, 2.3, 3.0, -0.9, -0.5, 12)
    ret = cyl_between((1.0, 0.4, -0.9), (1.9, 0.4, -2.1), 0.26, 10)
    body.join(ycyl(0.33, b_ - 0.5, -3.4, segments=12), outlet, ret)
    body.join(reservoir, neck, cap, material=1)
    return body


def ps_pulley(L):
    b_ = -4.60
    r = L.ps_pulley_r
    profile = [(0.33, b_ + 0.75), (0.85, b_ + 0.75), (0.95, b_ + 0.2), (r - 0.62, b_ + 0.12), (r, b_ + 0.30), (r, b_ + 0.25), (r - 0.42, b_ + 0.06), (r - 0.42, b_ - 0.06), (r, b_ - 0.25), (r, b_ - 0.30)]
    profile += [(r - 0.60, b_ - 0.30), (r - 0.66, b_ + 0.03), (0.9, b_ + 0.05), (0.8, b_ - 0.45), (0.33, b_ - 0.45)]
    disc = yrevolve(profile, segments=56, closed=True)
    disc.cut(*[ycyl(0.42, b_ - 0.3, b_ + 0.3, 1.6 * math.cos(math.radians(60 * k)), 1.6 * math.sin(math.radians(60 * k)), 14) for k in range(6)])
    return disc


def ps_adjust_bracket(L):
    """Plate on the front of the pump with the pivot hole and the adjusting slot."""
    y1 = -3.5
    plate = yprism(lugs([(0.0, 0.0, 2.0), (-2.3, -1.0, 0.5), (-1.3, 2.2, 0.5)], 0.5, 10), y1 - 0.12, y1)
    cuts = [ycyl(0.95, y1 - 0.3, y1 + 0.2, segments=24), ycyl(0.2, y1 - 0.3, y1 + 0.2, -2.3, -1.0, 10)]
    slot = arc(2.62, 110.0, 132.0, 8, centre=(-0.35, -0.25)) + arc(2.26, 132.0, 110.0, 8, centre=(-0.35, -0.25))
    cuts.append(yprism(slot, y1 - 0.3, y1 + 0.2))
    return plate.cut(*cuts)


def ps_support_front(L):
    """Bracket from the two left water pump bolts out to the pump's pivot and slot."""
    px, pz = L.ps_x, L.ps_z
    wx, wz = L.wp_x, L.wp_z
    y0 = L.wp_face_y
    bx, bz = wx + 1.15, wz + 1.15
    foot = yprism(lugs([(bx, bz, 0.42), (bx, wz - 1.15, 0.42), (bx + 1.45, wz, 0.55)], 0.42, 8), y0 - 0.12, y0)
    foot.cut(ycyl(0.17, y0 - 0.3, y0 + 0.1, bx, bz, 10), ycyl(0.17, y0 - 0.3, y0 + 0.1, bx, wz - 1.15, 10))
    y_pl = L.belt_b + 4.60 - 3.38  # just behind the pump's adjusting bracket
    arm = Solid.block(bx + 1.1, bx + 1.8, y_pl, y0, wz - 0.4, wz + 0.4)
    arm.cut(Solid.block(bx + 1.22, bx + 2.0, y_pl + 0.12, y0 - 0.12, wz - 0.28, wz + 0.28))
    plate = yprism(lugs([(px - 2.3, pz - 1.0, 0.5), (px - 1.3, pz + 2.2, 0.5), (bx + 1.45, wz, 0.5)], 0.5, 8), y_pl, y_pl + 0.12)
    plate.cut(ycyl(0.2, y_pl - 0.1, y_pl + 0.3, px - 2.3, pz - 1.0, 10), ycyl(0.2, y_pl - 0.1, y_pl + 0.3, px - 1.3, pz + 2.2, 10))
    return foot.join(arm, plate)


def ps_support_rear(L):
    """Strap from the block's left side forward to the back of the front support bracket."""
    pz = L.ps_z
    y_pl = L.belt_b + 4.60 - 3.38 + 0.12  # rear face of the front support's plate
    x = L.cover_face_x
    z0, z1 = pz - 0.1, pz + 0.9
    # The pad sits on the block ahead of the pushrod cover.
    pad = Solid.block(x, x + 0.12, L.front + 0.08, L.front + 0.66, z0, z1)
    arm = Solid.block(x, x + 0.12, y_pl, L.front + 0.08, z0, z1)
    flange = Solid.block(x, x + 0.85, y_pl, y_pl + 0.12, z0, z1)
    return pad.join(arm, flange)


# --------------------------------------------------------------------------- starter, fuel pump, mounts


def starter(L):
    """Round its own axis. y = 0 is the engine rear plate's front face; the motor runs forward from it."""
    flange = yprism(lugs([(0.0, 0.0, 2.35), (2.3, 1.5, 0.5), (2.3, -1.5, 0.5)], 0.5, 10), -0.32, 0.0)
    motor = yrevolve([(2.2, -0.3), (2.2, -7.2), (2.05, -7.55), (0.9, -7.7), (0.0, -7.7)], segments=40)
    nose = yrevolve([(1.85, 0.0), (1.85, 1.2), (1.2, 1.85), (0.55, 1.95), (0.0, 1.95)], segments=32)
    band = ytube(2.26, 2.2, -6.9, -5.6, segments=40)
    cover = Solid.rbox(1.7, 3.6, 0.55, 0.3, rt=0.25, steps=3).move(0.0, -2.6, 2.0)
    body = flange.fuse(motor, nose, cover)
    # The nose is open toward the flywheel so the drive pinion can reach the ring gear.
    to_crank = Vector((-L.starter_x, 0.0, -L.starter_z))
    window = ycyl(L.ring_gear_od / 2.0 + 0.2, 0.2, 2.1, to_crank.x, to_crank.z, 72)
    hollow = ycyl(1.55, 0.1, 1.25, segments=24)
    body.cut(window, hollow)
    pinion = gear(10, 0.6, 0.42, bore=0.0).rot("x", 90).move(0.0, 0.47, 0.0)
    shaft = ycyl(0.3, -0.2, 1.9, segments=12)
    terminal = cyl_between((-1.2, -6.2, 1.8), (-1.6, -6.2, 2.5), 0.13, 8)
    body.join(band, pinion, shaft, terminal, material=1)
    return body


def fuel_pump(L):
    """Mechanical pump on its pad: flange, rocker arm in to the camshaft eccentric, diaphragm housing below."""
    y = L.fuel_pump_y
    z0 = L.cam_z - 0.2
    x0 = 5.01
    flange = Solid.rbox(2.6, 1.9, 0.30, 0.45, steps=3).rot("y", 90).move(x0, y, z0)
    neck = Solid.block(x0 + 0.2, x0 + 1.5, y - 0.55, y + 0.55, z0 - 1.1, z0 + 0.5, chamfer=0.12)
    arm = cyl_between((x0 + 0.3, y, z0 - 0.1), (L.cam_x + 0.15 + 0.88, y, L.cam_z + 0.02), 0.16, 8)
    pad = Solid.block(L.cam_x + 1.02, L.cam_x + 1.22, y - 0.22, y + 0.22, L.cam_z - 0.22, L.cam_z + 0.22)
    cx = x0 + 1.55
    upper = Solid.revolve([(0.0, 0.55), (0.85, 0.55), (1.3, 0.2), (1.3, -0.15), (1.5, -0.15), (1.5, -0.38), (1.3, -0.38), (1.25, -0.9), (0.8, -1.45), (0.0, -1.5)], 32).move(cx, y, z0 - 0.75)
    body = flange.fuse(neck, upper)
    fittings = None
    for dy in (-0.5, 0.5):
        fit = Solid.cyl(0.2, 0.0, 0.55, 6).move(cx, y + dy, z0 - 0.25)
        fit.join(Solid.cyl(0.13, 0.55, 0.9, 8).move(cx, y + dy, z0 - 0.25))
        fittings = fit if fittings is None else fittings.join(fit)
    body.join(arm, pad, material=1)
    body.join(fittings, material=2)
    return body


def mount(L, side):
    """Front mount insulator: a bracket on the block pad, the rubber and a stud down to the frame bracket."""
    y = L.mount_y
    plate = Solid.block(4.92, 5.10, y - 1.6, y + 1.6, 0.55, 3.25)
    shelf = yprism([(5.0, 2.6), (5.0, 0.7), (7.7, -0.55), (7.7, -0.35)], y - 1.5, y + 1.5)
    rubber = Solid.block(5.9, 7.7, y - 1.5, y + 1.5, -1.45, -0.45, chamfer=0.12)
    base = Solid.block(5.85, 7.75, y - 1.55, y + 1.55, -1.57, -1.45)
    stud = fasteners.stud(DRAWN["mount_stud_nut"], 1.25).rot("x", 180).move(6.8, y, -1.5)
    steel = plate.join(shelf, base, stud)
    rubber.join(steel, material=1)
    if side < 0:
        rubber.mirror("x")
    return rubber


# --------------------------------------------------------------------------- build


def build(b, L):
    f = L.front
    ax, az = L.alt_x, L.alt_z
    fa = L.belt_a + 3.95  # where the alternator's own y = 0 lands
    b.part("eng.alt.alternator", alternator(L).move(ax, fa, az), origin=(ax, fa - 0.6, az), material=["aluminum_cast", "steel_machined"])
    b.part("eng.alt.arm", alt_arm(L))
    b.part("eng.alt.bracket", alt_bracket(L))
    b.part("eng.alt.belt", belt([(0.0, 0.0, L.crank_pulley_r - 0.2), (L.wp_x, L.wp_z, L.wp_pulley_r - 0.2), (ax, az, L.alt_pulley_r - 0.2)], L.belt_a))

    px, pz = L.ps_x, L.ps_z
    fp = L.belt_b + 4.60  # where the pump's own y = 0 lands
    b.part("eng.ps.pump", ps_pump(L).move(px, fp, pz), origin=(px, fp - 2.0, pz), material=["aluminum_cast", "paint_chassis_black"])
    b.part("eng.ps.pulley", ps_pulley(L).move(px, fp, pz), origin=(px, L.belt_b, pz))
    b.part("eng.ps.adjust_bracket", ps_adjust_bracket(L).move(px, fp, pz))
    b.part("eng.ps.support_front", ps_support_front(L))
    b.part("eng.ps.support_rear", ps_support_rear(L))
    b.part("eng.ps.belt", belt([(0.0, 0.0, L.crank_pulley_r - 0.2), (px, pz, L.ps_pulley_r - 0.2)], L.belt_b))

    sx, sz = L.starter_x, L.starter_z
    b.part("eng.starter", starter(L).move(sx, L.rear, sz), origin=(sx, L.rear - 3.5, sz), material=["steel_machined", "steel_stamped"])

    b.part("eng.fuel_pump", fuel_pump(L), origin=(5.9, L.fuel_pump_y, L.cam_z - 0.5), material=["aluminum_cast", "steel_machined", "brass"])
    gasket = Solid.rbox(2.6, 1.9, 0.03, 0.45, steps=3)
    gasket.cut(Solid.block(-0.55, 0.55, -0.55, 0.55, -0.1, 0.2))
    b.part("eng.fuel_pump_gasket", gasket.rot("y", 90).move(4.98, L.fuel_pump_y, L.cam_z - 0.2))

    nut = fasteners.nut_mesh(DRAWN["mount_stud_nut"], style="lock")
    for side, name in ((1.0, "lh"), (-1.0, "rh")):
        b.part(f"eng.mount_{name}", mount(L, side), origin=(side * 6.2, L.mount_y, 0.8), material=["rubber_black", "steel_stamped"])
        b.fasteners(
            f"eng.mount_{name}.stud_nut",
            f"{'Left' if side > 0 else 'Right'} mount stud nut",
            nut,
            [((side * 6.8, L.mount_y, -2.05), (0.0, 0.0, -1.0))],
        )
