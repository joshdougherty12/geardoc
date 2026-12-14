"""Spark plugs, their leads and the separators on the rocker covers; the coil's lead."""

import math

from mathutils import Vector

from f150.solid import Solid, fillet_path, rrect

from .distributor import polar
from .layout import SIDES, sign

BOOT = (1.25, 2.55)  # straight part of a plug's boot, out along the plug from its seat
BEND = 0.55  # the boot turns up through 90 degrees in this radius


def plug_mesh():
    """Seat at z = 0, terminal out along +Z."""
    thread = Solid.cyl(0.354, -0.75, 0.0, 16)
    shell = Solid.revolve([(0.0, -0.75), (0.354, -0.75), (0.354, 0.0), (0.5, 0.0), (0.47, 0.08), (0.47, 0.5), (0.4, 0.56), (0.38, 0.8), (0.0, 0.8)], 6, phase=math.pi / 6.0)
    shell.join(thread)
    ins = [(0.27, 0.8), (0.25, 1.15)] + [(0.25 if k % 2 else 0.23, 1.15 + 0.1 * k) for k in range(1, 8)] + [(0.2, 1.92), (0.0, 1.95)]
    porcelain = Solid.revolve([(0.0, 0.8)] + ins, 16)
    terminal = Solid.revolve([(0.0, 1.9), (0.08, 1.9), (0.08, 2.05), (0.13, 2.1), (0.13, 2.2), (0.0, 2.24)], 10)
    shell.join(porcelain, material=1)
    shell.join(terminal, material=0)
    return shell


def plug_axis(L, cylinder):
    side = L.side_of(cylinder)
    seat = L.p(side, L.plug_u, L.plug_v, L.plug_y[cylinder])
    a = math.radians(L.plug_lean)
    out = L.d(side, math.cos(a), -math.sin(a))
    return seat, out


def boot_end(L, cylinder):
    """Where a lead leaves its boot, going up."""
    seat, out = plug_axis(L, cylinder)
    up = Vector((0.0, 0.0, 1.0))
    return seat + out * (BOOT[1] + BEND) + up * BEND


def boot(L, cylinder):
    seat, out = plug_axis(L, cylinder)
    up = Vector((0.0, 0.0, 1.0))
    corner = seat + out * (BOOT[1] + BEND)
    path = [seat + out * BOOT[0], seat + out * BOOT[1], corner, corner + up * BEND, corner + up * (BEND + 0.35)]
    return Solid.pipe(fillet_path([tuple(p) for p in path], BEND, 5), 0.3, 12, radii=None)


def comb_slots(L, side):
    """Where the four leads cross the separator, front to rear."""
    c = L.comb
    s = sign(side)
    return [Vector((s * c.x, c.y + k * 0.42, c.z)) for k in (-1.5, -0.5, 0.5, 1.5)]


def tower_top(L, cylinder, lift=0.0):
    deg = L.rest + 45.0 * L.firing.index(cylinder)
    return L.dist(*polar(L.tower_r, deg, L.cap_top + lift))


GATHER = {1: (-3.3, -16.6), 3: (-3.55, -16.95), 2: (-3.8, -17.3), 4: (-4.05, -17.65), 8: (3.3, -16.6), 7: (3.55, -16.95), 5: (3.8, -17.3), 6: (4.05, -17.65)}
OVER = {4: 16.1, 7: 16.1, 6: 15.75, 2: 15.75}  # leads that climb over the cap to the far side


def lead_path(L, cylinder):
    side = L.side_of(cylinder)
    s = sign(side)
    bank = (1, 2, 3, 4) if side == "rh" else (5, 6, 7, 8)
    slot = comb_slots(L, side)[sorted(bank, key=lambda c: L.plug_y[c]).index(cylinder)]
    top = tower_top(L, cylinder, 0.95)
    pts = [tower_top(L, cylinder, 0.55), top]
    if cylinder in OVER:
        pts.append(Vector((L.seat.x - 0.5 * s * 0.0 + (top.x + (L.seat.x + s * 0.4)) / 2.0 - L.seat.x / 2.0, (top.y + L.seat.y) / 2.0, OVER[cylinder])))
    gx, gy = GATHER[cylinder]
    pts.append(Vector((gx, gy, 15.15)))
    pts.append(slot + Vector((-s * 1.1, -0.9, 0.12)))
    pts.append(slot)
    y = L.plug_y[cylinder]
    mix = lambda k: slot.y + (y - slot.y) * k
    pts.append(L.p(side, 16.12, 2.7, mix(0.2)))
    pts.append(L.p(side, 15.85, 0.6, mix(0.55)))
    pts.append(L.p(side, 14.6, -1.25, mix(0.9)))
    end = boot_end(L, cylinder)
    pts.append(end + Vector((0.0, 0.0, 1.1)))
    pts.append(end - Vector((0.0, 0.0, 0.3)))
    return fillet_path([tuple(p) for p in pts], 0.7, 4)


def separator(L, side):
    """Bracket from under the cover's middle inner bolt, up its side to a slotted plastic comb."""
    s = sign(side)
    bolt_u = 12.95 + 0.12 + 0.06  # the cover bolts' seat
    v0, v1 = 4.18, 4.88
    y = L.head_y[side]
    outline = [(bolt_u, v0), (bolt_u, v1 + 0.06), (16.0, v1 + 0.06), (16.0, v1), (bolt_u + 0.06, v1), (bolt_u + 0.06, v0)]
    xz = [(L.p(side, u, v).x, L.p(side, u, v).z) for u, v in outline]
    if s > 0:
        xz.reverse()
    from f150.shapes import yprism, cyl_between

    strap = yprism(xz, y - 0.3, y + 0.3)
    strap.cut(cyl_between(tuple(L.p(side, bolt_u - 0.5, 4.45, y)), tuple(L.p(side, bolt_u + 0.5, 4.45, y)), 0.3, 14))
    c = L.comb
    comb = Solid.block(-0.12, 0.12, -1.0, 1.0, -0.45, 0.25)
    slots = [Solid.block(-0.5, 0.5, k * 0.42 - 0.15, k * 0.42 + 0.15, -0.14, 0.6) for k in (-1.5, -0.5, 0.5, 1.5)]
    comb.cut(*slots)
    comb.rot("y", -45.0 * s).move(s * c.x, c.y, c.z)
    strap.join(comb, material=1)
    return strap


def coil_lead(L):
    c = L.coil
    tip = c + Vector((0.0, 0.0, L.coil_len / 2.0 + 1.1))
    start = L.dist(0.0, 0.0, L.cap_top + 0.15)
    pts = [start + L.axis * 0.5, start + L.axis * 1.0, Vector((1.6, -20.6, 15.6)), Vector((4.2, -22.3, 15.1)), tip + Vector((0.0, 0.0, 1.5)), tip + Vector((0.0, 0.0, 0.3))]
    wire = Solid.pipe(fillet_path([tuple(p) for p in pts], 0.8, 4), L.lead_r, 7)
    for p, d in ((start, L.axis), (tip, Vector((0.0, 0.0, 1.0)))):
        wire.join(Solid.cyl(0.3, -0.1, 0.9, 12, chamfer=0.05).aim(d, p))
    return wire


def build(b, L):
    L.firing = [1, 3, 7, 2, 6, 5, 4, 8]
    mesh = plug_mesh().mesh("spark_plug")
    for c in range(1, 9):
        seat, out = plug_axis(L, c)
        b.part(f"eng.ign.plug_{c}", mesh, at=tuple(seat), aim=tuple(out), material=["steel_machined", "plastic_natural"])
    for c in range(1, 9):
        wire = Solid.pipe(lead_path(L, c), L.lead_r, 7)
        wire.join(boot(L, c))
        wire.join(Solid.cyl(0.3, -0.1, 0.9, 12, chamfer=0.05).aim(L.axis, tower_top(L, c, -0.1)))
        b.part(f"eng.ign.plug_wire_{c}", wire)
    b.part("eng.ign.coil_wire", coil_lead(L))
    for side in SIDES:
        b.part(f"eng.ign.wire_bracket_{side}", separator(L, side), material=["steel_stamped", "plastic_black"])
