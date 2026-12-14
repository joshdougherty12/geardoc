"""Coil springs, the seats they stand on, shock absorbers, jounce bumpers and spring covers."""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import cyl_between, xprism, ycyl, ytube, yprism, zprism
from f150.solid import Solid, circle, lugs, rrect

from . import forms

# Sizes the sources do not print, drawn at these sizes.
DRAWN = {
    "seat_nut": "7/16",
    "cover_screw": ("1/4", 0.5),
    "bumper_nut": "3/8",
    "bracket_nut": "5/16",
    "shock_upper_nut": "3/8",
    "shock_lower_nut": "5/16",
}

SEAT_T = 0.12
CENTER_Z = 6.62  # underside of the seat's flat middle
COVER_X = 22.95


def _seat(L):
    """Spring seat: a dished plate (slot 0) on a rubber-bushed pivot (slot 1) with an ear and stud at each end."""
    x, z = L.seat
    z0, z1 = CENTER_Z, L.spring_lo.z
    r0 = L.spring_r - L.spring_wire - 0.06
    r1 = L.spring_r + L.spring_wire
    dish = Solid.revolve(
        [(0.42, z0), (r0 - 0.34, z0), (r0 - 0.12, z1 - SEAT_T), (r1 + 0.08, z1 - SEAT_T), (r1 + 0.22, z1 + 0.14), (r1 + 0.10, z1 + 0.14), (r1 + 0.02, z1), (r0, z1), (r0 - 0.20, z0 + SEAT_T), (0.42, z0 + SEAT_T)],
        32,
        closed=True,
    )
    off = L.spring_lo.x - x
    dish.move(off, 0.0, 0.0)
    for s in (-1.0, 1.0):
        dish.cut(Solid.cyl(0.18, z0 - 0.2, z0 + 0.4, 12).move(s * L.shock_stud_half, 0.0, 0.0))
    h = L.seat_bolt_half
    rel = z - L.seat[1]
    saddle = yprism([(-0.55, z0 + 0.05), (-0.42, L.up_top + 0.10), (0.42, L.up_top + 0.10), (0.55, z0 + 0.05)], -h + 0.62, h - 0.62)
    tube = ytube(0.42, 0.27, -h + 0.62, h - 0.62, 0.0, z - 0.03, 22)
    dish.join(saddle.cut(ycyl(0.41, -3.0, 3.0, 0.0, z - 0.03, 22)), tube)
    for s in (-1.0, 1.0):
        bar = Solid.block(-0.36, 0.36, s * h - 0.42, s * h + 0.42, L.up_top, L.up_top + 0.44, chamfer=0.08)
        bar.join(ycyl(0.26, s * (h - 0.75) - 0.35, s * (h - 0.75) + 0.35, 0.0, z - 0.03, 16))
        bar.join(Solid.cyl(0.20, L.up_top - 0.85, L.up_top + 0.1, 12, chamfer=0.03).move(0.0, s * h, 0.0))
        dish.join(bar)
    for s in (-1.0, 1.0):
        y0, y1 = sorted((s * (h - 0.66), s * (h - 0.48)))
        dish.join(ytube(0.44, 0.25, y0, y1, 0.0, z - 0.03, 20), material=1)
    return dish.move(x, 0.0, 0.0)


def _spring(L):
    """The coil along Z from its lower end, wound to the installed height with closed ends."""
    wire, turns, per = L.spring_wire, L.spring_turns, 16
    height = (L.spring_hi - L.spring_lo).length

    def rise(pitch):
        z = 2.0 * wire
        for i in range(1, int(turns * per) + 1):
            t = i / per
            z += max(pitch * min(1.0, max(min(t, turns - t), 0.0) / 0.75), 2.0 * wire) / per
        return z

    lo, hi = 2.0 * wire, 6.0
    for _ in range(40):
        mid = (lo + hi) / 2.0
        lo, hi = (mid, hi) if rise(mid) < height else (lo, mid)
    return Solid.helix(L.spring_r, wire, (lo + hi) / 2.0, turns, per, 8)


def _shock(L):
    """Shock absorber along its own line from the cross plate (z = 0). Slots: black body, bare steel."""
    length = (L.shock_point(L.shock_top) - L.shock_point(L.shock_z)).length
    crown = (L.shock_point(L.crown_z) - L.shock_point(L.shock_z)).length
    r = L.shock_r
    body = Solid.revolve([(0.0, 0.16), (0.55, 0.16), (0.70, 0.34), (r - 0.125, 0.55), (r - 0.125, 5.6), (r - 0.2, 5.7), (0.0, 5.7)], 22)
    body.join(Solid.revolve([(r - 0.06, 4.7), (r, 4.72), (r, crown - 1.50), (r - 0.10, crown - 1.32), (0.4, crown - 1.28), (0.4, crown - 1.36), (r - 0.14, crown - 1.42), (r - 0.06, crown - 1.52)], 22, closed=True))
    steel = Solid.cyl(0.32, 5.6, crown - 1.0, 14).join(Solid.revolve([(0.0, crown - 1.02), (0.30, crown - 1.02), (0.30, crown - 0.55), (0.18, crown - 0.55), (0.18, length - 0.04), (0.14, length), (0.0, length)], 14))
    plate = Solid.prism(lugs([(-L.shock_stud_half, 0.0, 0.38), (0.0, 0.0, 0.62), (L.shock_stud_half, 0.0, 0.38)], 0.4, 8), 0.0, 0.18)
    body.join(plate)
    return body.join(steel, material=1)


def _cover_outline():
    return [(-3.0, 9.45), (3.0, 9.45), (3.55, 9.9), (4.35, 13.0), (4.5, 16.7), (4.1, 17.2), (-4.1, 17.2), (-4.5, 16.7), (-4.35, 13.0), (-3.55, 9.9)]


COVER_SCREWS = [(-2.7, 10.2), (-4.0, 13.4), (-4.0, 16.5), (4.0, 16.5), (4.0, 13.4), (2.7, 10.2)]


def _cover(L):
    """Pressed plate over the tower's wheel side, with the shelf the bumper hangs from at its foot."""
    bx, bz = L.bumper
    shelf = bz + L.bumper_h
    x0, x1 = COVER_X, COVER_X + 0.09
    outline = _cover_outline()
    cover = xprism(outline, x0, x1)
    raised = forms.inset(outline, 0.95)
    middle = [(13.2 + (z - 13.2) * 0.96, y * 0.96) for y, z in raised]
    cover.join(Solid.loft([[(x1 - 0.01, y, z) for y, z in raised], [(x1 + 0.22, y, z) for z, y in middle]]))
    cover.join(Solid.block(x0 - 0.2, bx + 0.75, -1.45, 1.45, shelf, shelf + 0.12, chamfer=0.02))
    for y in (-1.45, 1.36):
        cover.join(yprism([(x0, shelf), (bx + 0.70, shelf), (x0 + 0.05, shelf + 1.5), (x0, shelf + 1.5)], y, y + 0.09))
    return cover


def _bumper(L):
    """Rubber bumper (slot 0) bonded to a plate and stud (slot 1), hung from the cover's shelf."""
    z0, z1 = L.bumper[1], L.bumper[1] + L.bumper_h
    rubber = Solid.revolve([(0.0, z0), (0.30, z0), (0.46, z0 + 0.16), (0.56, z0 + 0.75), (0.66, z0 + 0.95), (0.66, z1 - 0.10), (0.0, z1 - 0.10)], 18)
    plate = Solid.cyl(0.62, z1 - 0.12, z1, 18).join(Solid.cyl(0.18, z1 - 0.05, z1 + 0.75, 12, chamfer=0.03))
    return rubber.join(plate, material=1)


def _feet(L):
    return [(L.bracket_r * math.cos(a), L.bracket_r * math.sin(a)) for a in (0.0, math.radians(120.0), math.radians(240.0))]


def _bracket(L):
    """Three-legged dome on top of the tower, with its three carriage bolts up through the tower's top."""
    z0, zc, t = L.tower_z, L.crown_z, 0.12
    cx = L.spring_hi.x
    dome = Solid.revolve([(0.22, zc - t / 2.0), (0.95, zc - t / 2.0), (1.45, zc - 0.36), (1.72, z0 + 0.02), (1.86, z0 + 0.02), (1.58, zc - 0.26), (1.02, zc + t / 2.0), (0.22, zc + t / 2.0)], 28, closed=True)
    foot = zprism(lugs([(x, y, 0.48) for x, y in _feet(L)] + [(0.0, 0.0, 1.95)], 0.5, 10), z0, z0 + t)
    foot.cut(Solid.cyl(1.60, z0 - 0.5, z0 + 0.5, 28))
    dome.join(foot)
    for x, y in _feet(L):
        dome.join(Solid.cyl(0.155, z0 - 0.45, z0 + 0.62, 12, chamfer=0.03).move(x, y, 0.0), Solid.cyl(0.34, z0 - 0.50, z0 - 0.36, 14).move(x, y, 0.0))
    return dome.move(cx, 0.0, 0.0)


def build(b, L):
    sx, _ = L.seat
    top = L.shock_point(L.crown_z)
    axis = (L.shock_point(L.crown_z) - L.shock_point(L.shock_z)).normalized()
    spring = _spring(L)
    spring_axis = (L.spring_hi - L.spring_lo).normalized()
    crown = 0.06
    upper = Solid.revolve([(0.2, -0.50), (0.55, -0.50), (0.62, -0.40), (0.62, -0.16), (0.48, -crown), (0.2, -crown)], 16, closed=True)
    upper.join(Solid.revolve([(0.2, crown), (0.48, crown), (0.62, 0.16), (0.62, 0.36), (0.55, 0.46), (0.2, 0.46)], 16, closed=True))
    upper.join(Solid.tube(0.66, 0.2, 0.46, 0.54, 18), material=1)
    lower_z = L.shock_z  # underside of the shock's cross plate
    seat_top, seat_under = CENTER_Z + SEAT_T, CENTER_Z
    pads = Solid()
    for s in (-1.0, 1.0):
        x = s * L.shock_stud_half
        pads.join(Solid.tube(0.36, 0.17, seat_top, lower_z, 12).move(x, 0.0, 0.0), Solid.tube(0.36, 0.17, seat_under - 0.16, seat_under, 12).move(x, 0.0, 0.0), material=0)
        pads.join(Solid.tube(0.42, 0.17, seat_under - 0.22, seat_under - 0.16, 12).move(x, 0.0, 0.0), material=1)
    down = (0.0, 0.0, -1.0)
    for name, word in L.sides:
        sd, pre = L.side(name), f"faxle.{name}"
        b.part(f"{pre}.spring_seat", sd.solid(_seat(L)), origin=sd.p(sx, 0.0, L.seat[1]), material=["paint_chassis_black", "rubber_black"])
        b.fasteners(f"{pre}.spring_seat.nut", f"{word} spring seat nut", fasteners.nut_mesh(DRAWN["seat_nut"]), [(sd.p(sx, s * L.seat_bolt_half, L.up_top - L.up_t), down) for s in (-1.0, 1.0)])
        b.part(f"{pre}.coil_spring", spring.copy().aim(sd.d(*spring_axis), sd.p(*L.spring_lo)), origin=sd.p(*L.spring_lo))
        ins = Solid.tube(L.spring_r + 0.36, L.spring_r - 0.42, 0.0, L.insulator_t, 30)
        b.part(f"{pre}.spring_insulator", ins.move(sd.sign * L.spring_hi.x, 0.0, L.spring_hi.z))
        shock = _shock(L)
        for s in (-1.0, 1.0):
            shock.join(Solid.cyl(0.155, -0.95, 0.05, 12, chamfer=0.03).move(s * L.shock_stud_half, 0.0, 0.0), material=1)
        b.part(f"{pre}.shock", shock.aim(sd.d(*axis), sd.p(sx, 0.0, lower_z)), origin=sd.p(sx, 0.0, lower_z), material=["paint_satin_black", "steel_machined"])
        b.part(f"{pre}.shock_bracket", sd.solid(_bracket(L)), origin=sd.p(L.spring_hi.x, 0.0, L.tower_z))
        b.part(f"{pre}.shock_upper_bushing", upper.copy(), at=sd.p(*top), aim=sd.d(*axis), material=["rubber_black", "zinc_plated"])
        b.fasteners(f"{pre}.shock.upper_nut", f"{word} shock upper nut", fasteners.nut_mesh(DRAWN["shock_upper_nut"]), [(sd.p(*(top + axis * 0.54)), sd.d(*axis))])
        b.part(f"{pre}.shock_lower_bushing", pads.copy().move(sd.sign * sx, 0.0, 0.0), material=["rubber_black", "zinc_plated"])
        b.fasteners(f"{pre}.shock.lower_nut", f"{word} shock lower nut", fasteners.nut_mesh(DRAWN["shock_lower_nut"]), [(sd.p(sx + s * L.shock_stud_half, 0.0, seat_under - 0.22), down) for s in (-1.0, 1.0)])
        b.fasteners(f"{pre}.shock_bracket.nut", f"{word} shock bracket nut", fasteners.nut_mesh(DRAWN["bracket_nut"]), [(sd.p(L.spring_hi.x + x, y, L.tower_z + 0.12), (0.0, 0.0, 1.0)) for x, y in _feet(L)])
        b.part(f"{pre}.spring_cover", sd.solid(_cover(L)))
        b.fasteners(f"{pre}.spring_cover.screw", f"{word} spring cover screw", fasteners.bolt_mesh(*DRAWN["cover_screw"], finish="zinc_plated"), [(sd.p(COVER_X + 0.09, y, z), sd.d(1.0)) for y, z in COVER_SCREWS])
        bx, bz = L.bumper
        b.part(f"{pre}.jounce_bumper", _bumper(L).move(sd.sign * bx, 0.0, 0.0), material=["rubber_black", "steel_stamped"])
        b.fasteners(f"{pre}.jounce_bumper.nut", f"{word} jounce bumper nut", fasteners.nut_mesh(DRAWN["bumper_nut"], "lock"), [(sd.p(bx, 0.0, bz + L.bumper_h + 0.12), (0.0, 0.0, 1.0))])
