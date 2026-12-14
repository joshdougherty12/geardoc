"""Pulleys and belts: the crankshaft pulley, the three belts and the idler."""

import math

from f150 import fasteners
from f150.shapes import xprism, ycyl, yprism, yrevolve
from f150.solid import Solid, lugs, obround

GROOVE_TOP = 0.272  # half the groove's width at the pulley's rim
GROOVE_DEPTH = 0.42
BELT_DEPTH = 0.33


def groove(L, r, y):
    """One V groove in a rim of radius ``r``, rear edge to front edge, as lathe points."""
    bottom = GROOVE_TOP - GROOVE_DEPTH * math.tan(L.groove_half_angle)
    return [(r, y + GROOVE_TOP), (r - GROOVE_DEPTH, y + bottom), (r - GROOVE_DEPTH, y - bottom), (r, y - GROOVE_TOP)]


def loop(pulleys):
    """The belt's line round ``[(x, z, r), ...]`` (counter-clockwise, all inside it): (x, z, outward x, outward z)."""
    count = len(pulleys)
    angles = []
    for i in range(count):
        x1, z1, r1 = pulleys[i]
        x2, z2, r2 = pulleys[(i + 1) % count]
        dx, dz = x2 - x1, z2 - z1
        angles.append(math.atan2(dz, dx) + math.asin((r1 - r2) / math.hypot(dx, dz)) - math.pi / 2.0)
    out = []
    for i, (x, z, r) in enumerate(pulleys):
        start, wrap = angles[i - 1], (angles[i] - angles[i - 1]) % math.tau
        steps = max(4, round(math.degrees(wrap) / 9.0))
        for k in range(steps + 1):
            a = start + wrap * k / steps
            c, s = math.cos(a), math.sin(a)
            out.append((x + r * c, z + r * s, c, s))
    return out


def belt(L, pulleys, y, width):
    """A V-belt lying in its grooves: its back just under the rims."""
    half = width / 2.0
    inner = half - BELT_DEPTH * math.tan(L.groove_half_angle)
    rings = []
    for x, z, nx, nz in loop([(x, z, r - 0.01) for x, z, r in pulleys]):
        xi, zi = x - nx * BELT_DEPTH, z - nz * BELT_DEPTH
        rings.append([(x, y - half, z), (x, y + half, z), (xi, y + inner, zi), (xi, y - inner, zi)])
    return Solid.loft(rings, closed=True)


def crank_pulley(L):
    r = L.crank_r
    seat = L.damper_seat
    front = L.line_ac - 0.38
    profile = [(0.8, seat), (2.25, seat), (2.42, seat - 0.14), (r, seat - 0.16)]
    for y in (L.line_alt, L.line_ps, L.line_ac):
        profile += groove(L, r, y)
    profile += [(r, front), (2.5, front), (2.42, front + 0.06), (2.42, seat - 0.3), (2.2, seat - 0.12), (0.8, seat - 0.12)]
    disc = yrevolve(profile, segments=56, closed=True)
    holes = [ycyl(0.2, seat - 0.3, seat + 0.2, x, z, 12) for x, z in crank_bolts(L)]
    return disc.cut(*holes)


def crank_bolts(L):
    return [(L.crank_pulley_bc * math.sin(math.radians(a)), L.crank_pulley_bc * math.cos(math.radians(a))) for a in (0.0, 120.0, 240.0)]


# --------------------------------------------------------------------------- idler


def idler_pulley(L):
    x, z = L.idler
    r, y = L.idler_r, L.line_ac
    rear, front = y + 0.36, y - 0.36
    profile = [(0.27, y + 0.3), (0.62, y + 0.3), (0.72, y + 0.06), (r - 0.62, y + 0.06), (r - 0.52, rear), (r, rear)]
    profile += groove(L, r, y)
    profile += [(r, front), (r - 0.52, front), (r - 0.58, y - 0.06), (0.72, y - 0.06), (0.62, y - 0.22), (0.27, y - 0.22)]
    return yrevolve(profile, x, z, 40, closed=True)


def idler_slot_bolts(L):
    """The two bolts that hold the sliding arm, clear of the pulley so they can be reached."""
    x, z = L.idler
    return [(x + 2.6, z), (x + 3.75, z)]


def idler_bracket(L):
    """A pressed bracket off the top of the water pump, with the slotted plate, the sliding arm and the pulley's stud."""
    t = 0.16
    x, z = L.idler
    foot_y = L.idler_boss_y
    plate_y = L.idler_plate
    (x0, z0), (x1, z1) = L.idler_bosses
    shelf_z = z - 0.95
    xa, xb = x0 - 0.55, x1 + 0.75
    foot = yprism(lugs([(x0, z0, 0.42), (x1, z1, 0.42), (xa + 0.25, shelf_z + t - 0.25, 0.25), (xb - 0.25, shelf_z + t - 0.25, 0.25)], 0.4, 6), foot_y - t, foot_y)
    foot.cut(*[ycyl(0.19, foot_y - 0.4, foot_y + 0.2, bx, bz, 12) for bx, bz in L.idler_bosses])
    shelf = Solid.block(xa, xb, plate_y, foot_y, shelf_z, shelf_z + t)
    web = xprism([(plate_y + t, shelf_z + t), (foot_y - t, shelf_z + t), (foot_y - t, shelf_z + 0.32), (plate_y + t, shelf_z + 1.1)], xb - t, xb)
    bolts = idler_slot_bolts(L)
    mid = (bolts[0][0] + bolts[1][0]) / 2.0
    plate = yprism(lugs([(mid - 1.35, z, 0.62), (mid + 1.35, z, 0.62), (xa + 0.1, shelf_z + 0.1, 0.1), (xb - 0.1, shelf_z + 0.1, 0.1)], 0.6, 6), plate_y, plate_y + t)
    slot = obround(bolts[1][0] - bolts[0][0] + L.idler_travel, 0.2, 5, (mid, z))
    plate.cut(yprism(slot, plate_y - 0.2, plate_y + 0.4))
    arm = yprism(lugs([(x, z, 0.72), (bolts[0][0], z, 0.5), (bolts[1][0], z, 0.42)], 0.5, 6), plate_y - L.idler_arm_t, plate_y)
    stud = ycyl(0.25, L.line_ac - 0.3, plate_y - L.idler_arm_t + 0.02, x, z, 16)
    cap = ycyl(0.42, L.line_ac - 0.44, L.line_ac - 0.3, x, z, 16, chamfer=0.04)
    spacer = ycyl(0.42, L.line_ac + 0.32, plate_y - L.idler_arm_t + 0.02, x, z, 16)
    return foot.join(shelf, plate, web, arm).join(stud, cap, spacer, material=1)


# --------------------------------------------------------------------------- build


def build(b, L):
    cx, cz = L.crank
    b.part("eng.acc.crank_pulley", crank_pulley(L).move(cx, 0.0, cz), origin=(cx, L.line_ps, cz))
    b.fasteners(
        "eng.acc.crank_pulley.bolt",
        "Crankshaft pulley bolt",
        fasteners.bolt_mesh("3/8", 1.0, head="lock"),
        [((cx + x, L.damper_seat - 0.12, cz + z), (0.0, -1.0, 0.0)) for x, z in crank_bolts(L)],
    )
    crank = (cx, cz, L.crank_r)
    pump = (L.pump_x, L.pump_z, L.pump_r)
    b.part("eng.acc.belt_alternator", belt(L, [crank, pump, (*L.alt, L.alt_pulley_r)], L.line_alt, 15 / 32))
    b.part("eng.acc.belt_ps", belt(L, [crank, (*L.ps, L.ps_pulley_r), pump], L.line_ps, 15 / 32))
    b.part("eng.acc.belt_ac", belt(L, [crank, (*L.comp, L.clutch_pulley_r), (*L.idler, L.idler_r)], L.line_ac, 1 / 2))

    b.part("eng.acc.idler_bracket", idler_bracket(L), material=["paint_satin_black", "zinc_plated"])
    x, z = L.idler
    b.part("eng.acc.idler_pulley", idler_pulley(L), origin=(x, L.line_ac, z))
    bolt = fasteners.bolt_mesh("3/8", 0.75, head="flange")
    heads = [((bx, L.idler_boss_y - 0.16, bz), (0.0, -1.0, 0.0)) for bx, bz in L.idler_bosses]
    heads += [((bx, L.idler_plate - L.idler_arm_t, bz), (0.0, -1.0, 0.0)) for bx, bz in idler_slot_bolts(L)]
    b.fasteners("eng.acc.idler_bracket.bolt", "Idler bracket bolt", bolt, heads)
