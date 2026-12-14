"""The York two-cylinder compressor on the left: outside, moving insides, service valves, magnetic clutch,
the casting it stands on and its side brace."""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import bolt_circle, cyl_between, hex_bar, xcyl, xprism, ycyl, yprism, yrevolve, ytube, zprism
from f150.solid import Solid, arc, fillet_polygon, lugs

from . import drive

PLUG_Z = 4.04  # oil plugs, above the base


def octagon(half_x, half_y, corner, inset=0.0):
    x, y = half_x - inset, half_y - inset
    c = corner - inset * 0.6
    return [(x, -(y - c)), (x, y - c), (x - c, y), (-(x - c), y), (-x, y - c), (-x, -(y - c)), (-(x - c), -y), (x - c, -y)]


def body(L):
    """In its own frame: x from the shaft, y from the middle of the mounting holes, z from the base."""
    w = L.comp_w / 2.0
    sh, top = L.comp_shaft_h, L.comp_h
    hy, hx = L.comp_hole_y, L.comp_hole_x
    half = 2.36
    base = Solid.rbox(5.3, 4.75, 0.3, 0.4, steps=4)
    case = Solid.rbox(4.75, 4.3, 5.6, 0.45, steps=4).move(0.0, 0.0, 0.2)
    pads, cuts = [], []
    for sx in (-1.0, 1.0):
        x0, x1 = sorted((sx * 2.0, sx * w))
        for sy in (-1.0, 1.0):
            pads.append(Solid.block(x0, x1, sy * hy - 0.38, sy * hy + 0.38, 0.28, L.comp_side_low + L.comp_side_up + 0.42, chamfer=0.07))
        pads.append(Solid.block(x0, x1, -hy, hy, 0.28, 0.72))
        pads.append(xcyl(0.46, x0, sx * 2.76 if sx > 0 else x1, 0.0, PLUG_Z, 18) if sx > 0 else xcyl(0.46, -2.76, x1, 0.0, PLUG_Z, 18))
        # the Y of ribs between the upper holes and the plug's boss
        for sy in (-1.0, 1.0):
            pads.append(xprism([(sy * 0.1, PLUG_Z), (sy * 0.5, PLUG_Z), (sy * (hy + 0.1), L.comp_side_low + L.comp_side_up), (sy * (hy - 0.3), L.comp_side_low + L.comp_side_up)], x0, x1 - 0.08 if sx > 0 else x1) if sx > 0 else xprism([(sy * 0.1, PLUG_Z), (sy * 0.5, PLUG_Z), (sy * (hy + 0.1), L.comp_side_low + L.comp_side_up), (sy * (hy - 0.3), L.comp_side_low + L.comp_side_up)], x0 + 0.08, x1))
        for sy in (-1.0, 1.0):
            for z in (L.comp_side_low, L.comp_side_low + L.comp_side_up):
                cuts.append(xcyl(0.16, *sorted((sx * (w - 0.56), sx * (w + 0.2))), sy * hy, z, 10))
    cuts += [Solid.cyl(0.2, -0.2, 0.62, 12).move(sx * hx, sy * hy, 0.0) for sx in (-1.0, 1.0) for sy in (-1.0, 1.0)]
    # cylinder block, finned
    barrel = Solid.rbox(5.0, 4.45, 1.75, 0.5, steps=4).move(0.0, 0.0, 5.7)
    fins = [Solid.rbox(5.5, 4.8, 0.17, 0.55, steps=4).move(0.0, 0.0, z) for z in (5.72, 6.1, 6.48, 6.86)]
    deck = Solid.prism(octagon(2.78, half, 1.2), 7.22, 7.48)
    # front: bearing and seal housing, the four feet the clutch coil stands on, two legs down from the cylinders
    front = [ycyl(1.55, -2.5, -1.9, 0.0, sh, 32)]
    for sx in (-1.0, 1.0):
        for sz in (-1.0, 1.0):
            front.append(ycyl(0.36, L.coil_face, -1.9, sx * L.coil_x, sh + sz * L.coil_z, 14))
        leg = Solid.block(-0.2, 0.2, -2.42, -2.0, 1.2, 3.4).rot("y", sx * 24.0)
        front.append(leg.move(0.0, 0.0, sh))
    rear = ycyl(1.98, 2.0, L.comp_rear - 0.14, 0.0, sh, 36)
    solid = base.fuse(case, barrel, deck, rear, *pads, *fins, *front)
    solid.cut(*cuts)
    solid.join(ycyl(1.9, L.comp_rear - 0.14, L.comp_rear, 0.0, sh, 36))  # rear bearing cover
    for x, z in bolt_circle(4, 1.62, 45.0):
        solid.join(ycyl(0.17, L.comp_rear, L.comp_rear + 0.02, x, sh + z, 10))
    # valve plate and head
    plate = Solid.prism(octagon(2.75, half, 1.2, 0.03), 7.48, 7.56)
    head = Solid.prism(octagon(2.78, half, 1.2), 7.56, 8.02)
    lumps = []
    for sx in (-1.0, 1.0):
        outline = fillet_polygon([(sx * 0.72, -0.5), (sx * 2.55, -1.2), (sx * 2.62, 1.2), (sx * 0.72, 0.5)], 0.25, 3)
        lumps.append(Solid.prism(outline if sx > 0 else outline[::-1], 8.0, top))
    head.fuse(*lumps)
    head.join(Solid.block(-0.3, 0.3, -1.9, 1.9, 8.0, 8.12, chamfer=0.04))
    solid.join(head)
    steel = plate
    bolts = [(sx * 1.05, sy * 2.02, 8.02) for sx in (-1, 1) for sy in (-1, 1)] + [(sx * 2.2, sy * 1.5, 8.02) for sx in (-1, 1) for sy in (-1, 1)]
    bolts += [(sx * x, 0.0, top) for sx in (-1, 1) for x in (0.95, 2.4)]
    for x, y, z in bolts:
        steel.join(Solid.cyl(0.36 if z < top else 0.26, z, z + 0.03, 12).move(x, y, 0.0), hex_bar(0.5, z + 0.03, z + 0.26).move(x, y, 0.0))
    # seal plate and its six screws, nameplate on the cylinders' front
    steel.join(ytube(1.42, 0.5, -2.66, -2.5, 0.0, sh, 28))
    for x, z in bolt_circle(6, 1.16, 0.0):
        steel.join(hex_bar(0.3, 0.0, 0.12).rot("x", 90).move(x, -2.66, sh + z))
    steel.join(Solid.block(-0.95, 0.95, -2.5, -2.36, 6.15, 7.0))
    solid.join(steel, material=1)
    return solid


# --------------------------------------------------------------------------- insides


def crankshaft(L):
    """Round its own axis: two throws half a turn apart, No. 1 (front) up; the tapered nose carries the clutch."""
    c, t = L.comp_cyl, L.comp_throw
    nose = -L.comp_tip  # positive, ahead of the middle of the holes
    solid = yrevolve([(0.0, -nose), (0.333, -nose), (0.42, -nose + 0.7), (0.47, -nose + 0.75), (0.5, -2.3), (0.55, -c - 0.5), (0.0, -c - 0.5)], segments=28)
    solid.join(ycyl(0.52, c + 0.5, 2.5, segments=24))
    for sign, y in ((1.0, -c), (-1.0, c)):
        solid.join(ycyl(0.42, y - 0.42, y + 0.42, 0.0, sign * t, 20))
        outer = (-c - 0.72, -c - 0.42) if sign > 0 else (c + 0.42, c + 0.72)
        solid.join(yprism(lugs([(0.0, 0.0, 0.66), (0.0, sign * t, 0.56), (0.0, -sign * 0.35, 0.7)], 0.5, 7), *outer))
    solid.join(yprism(lugs([(0.0, t, 0.56), (0.0, -t, 0.56), (0.0, 0.0, 0.66)], 0.5, 7), -c + 0.42, c - 0.42))
    return solid.join(Solid.block(-0.08, 0.08, -nose + 0.1, -nose + 0.7, 0.2, 0.46))


def rod(L):
    """From its big end (the origin) straight up."""
    n = L.comp_rod
    solid = yprism(lugs([(0.0, 0.0, 0.34), (0.0, n, 0.22)], 0.3, 6), -0.16, 0.16)
    solid.fuse(ycyl(0.66, -0.4, 0.4, segments=24), ycyl(0.42, -0.36, 0.36, 0.0, n, 20), Solid.block(-0.8, 0.8, -0.3, 0.3, -0.22, 0.12))
    solid.cut(ycyl(0.43, -0.6, 0.6, segments=24))
    for s in (-1.0, 1.0):
        solid.join(hex_bar(0.28, 0.0, 0.16).rot("x", 180).move(s * 0.62, 0.0, -0.22))
    return solid


def piston(L):
    """Round its own axis, z = 0 at the pin: flat crown, two ring grooves, short hollow skirt."""
    r = L.comp_bore / 2.0 - 0.005
    foot = -0.3
    profile = [(0.0, 0.68), (r - 0.16, 0.58), (r - 0.16, foot), (r, foot)]
    for z in (0.5, 0.68):
        profile += [(r, z), (r - 0.06, z), (r - 0.06, z + 0.07), (r, z + 0.07)]
    profile += [(r, 0.92), (0.0, 0.92)]
    return Solid.revolve(profile, 32).join(ycyl(0.25, -r + 0.1, r - 0.1, segments=14))


def service_valve(L, aim):
    """Round its own upright axis, z = 0 on the head; ``aim`` is the way its hose neck points."""
    d = Vector(aim).normalized()
    h = L.valve_h - L.comp_h
    solid = Solid.cyl(0.42, 0.0, 0.12, 20)
    solid.join(hex_bar(1.06, 0.1, 0.5), Solid.cyl(0.34, 0.5, 0.85, 18))
    block = Solid.block(-0.42, 0.42, -0.42, 0.42, h - 0.36, h + 0.36, chamfer=0.08)
    block.rot("z", math.degrees(math.atan2(d.y, d.x)))
    up = Vector((0.0, 0.0, h))
    solid.join(block, Solid.cyl(0.24, h + 0.3, h + 0.44, 14))
    solid.join(cyl_between(up, up + d * (L.valve_reach - 0.02), 0.26, 16), cyl_between(up + d * (L.valve_reach - 0.55), up + d * (L.valve_reach - 0.2), 0.4, 16))
    solid.join(cyl_between(up, up - d * 0.8, 0.17, 12), cyl_between(up - d * 0.62, up - d * 0.98, 0.24, 8))
    return solid


def oil_plug(L):
    """z = 0 on the boss; the hex stands out along +Z."""
    return hex_bar(0.56, 0.05, 0.26).join(Solid.cyl(0.36, 0.0, 0.06, 16), Solid.cyl(0.18, -0.4, 0.0, 10))


# --------------------------------------------------------------------------- clutch


def coil_y(L):
    return L.comp_mid + L.coil_face


def coil(L):
    """Round the shaft's axis: a pressed plate on four feet (material 0) and the winding in its ring (material 1)."""
    y = coil_y(L)
    plate = yprism(lugs([(sx * L.coil_x, sz * L.coil_z, 0.36) for sx in (-1, 1) for sz in (-1, 1)] + [(0.0, 0.0, 2.35)], 0.36, 8), y - 0.11, y)
    plate.cut(ycyl(1.46, y - 0.4, y + 0.3, segments=28), *[ycyl(0.15, y - 0.4, y + 0.3, sx * L.coil_x, sz * L.coil_z, 10) for sx in (-1, 1) for sz in (-1, 1)])
    ring = ytube(2.3, 1.5, y - 1.05, y - 0.1, segments=40)
    winding = ytube(2.18, 1.62, y - 1.1, y - 1.0, segments=40)
    # the lead's outlet, at the top
    boss = Solid.block(-0.25, 0.25, y - 0.38, y + 0.12, 2.25, 2.6, chamfer=0.04)
    lead = Solid.pipe([(0.0, y, 2.45), (0.0, y + 0.5, 2.6), (-0.3, y + 1.0, 2.75)], 0.07, 6)
    plate.join(ring, boss)
    return plate.join(winding, lead, material=1)


def clutch_pulley(L):
    r, y, face = L.clutch_pulley_r, L.line_ac, L.clutch_front_y + 0.2 + L.clutch_gap
    rim_f, rim_r = y - 0.36, y + 0.39
    inner, bore, back = 2.4, 0.92, coil_y(L) - 0.45
    profile = [(bore, face), (2.72, face), (2.95, rim_f - 0.02), (r, rim_f)] + drive.groove(L, r, y)[::-1] + [(r, rim_r), (2.7, rim_r + 0.06), (2.66, back), (inner, back), (inner, face + 0.24), (1.42, face + 0.24), (1.42, back - 0.3), (bore, back - 0.3)]
    disc = yrevolve(profile, segments=52, closed=True)
    slots = []
    for k in range(3):
        a = 120.0 * k
        slots.append(yprism(arc(1.86, a, a + 74.0, 8) + arc(1.7, a + 74.0, a, 8), face - 0.1, face + 0.1))
    disc.cut(*slots)
    return disc.join(ytube(bore + 0.02, 0.78, face + 0.06, back - 0.36, segments=28), material=1)


def clutch_plate(L):
    f = L.clutch_front_y
    plate = ytube(2.62, 1.0, f, f + 0.2, segments=44)
    for k in range(3):
        a = 120.0 * k + 30.0
        plate.cut(yprism(arc(2.1, a - 30.0, a + 30.0, 6) + arc(1.96, a + 30.0, a - 30.0, 6), f - 0.2, f + 0.4))
    plate.join(yrevolve([(0.34, f - 0.1), (0.74, f - 0.1), (0.74, f + 1.3), (0.34, f + 1.3)], segments=24, closed=True))
    star = [(1.45 * math.sin(math.radians(120.0 * k)), 1.45 * math.cos(math.radians(120.0 * k))) for k in range(3)]
    spider = ycyl(0.8, f - 0.1, f, segments=28)
    spider.fuse(*[yprism(lugs([(0.0, 0.0, 0.4), (x, z, 0.3)], 0.3, 5), f - 0.1, f) for x, z in star])
    spider.join(*[ycyl(0.17, f - 0.16, f - 0.05, x, z, 10) for x, z in star])
    return plate.join(spider)


# --------------------------------------------------------------------------- bracket and brace


def bracket(L):
    """Engine frame: a shelf under the compressor, a flange on the head's front face and the ribs between."""
    yh = L.head_front_lh
    z1 = L.bracket_top
    z0 = z1 - L.bracket_t
    cx, cy = L.comp[0], L.comp_mid
    hx, hy = L.comp_hole_x, L.comp_hole_y
    front = L.ps_front
    shelf = zprism(fillet_polygon([(cx - 2.75, front), (cx + 2.75, front), (cx + 2.75, cy + 2.15), (9.75, yh - 0.3), (9.75, yh), (7.5, yh), (7.1, L.block_front - 0.05), (5.0, L.block_front - 0.05), (5.0, L.block_front - 0.5), (cx - 2.75, cy + 1.6)], [0.3, 0.3, 0.5, 0.2, 0.0, 0.0, 0.1, 0.1, 0.2, 0.6], 4), z0, z1)
    flange = yprism(lugs([(x, z, 0.56) for x, z in L.bracket_studs], 0.5, 8), yh - L.bracket_flange, yh)
    lip = Solid.block(7.6, 11.7, front, front + 0.26, z1 - 0.95, z0 + 0.1)
    ribs = []
    for x, low in ((8.2, 5.3), (9.4, 5.2)):  # both outboard of the fuel pump
        ribs.append(xprism([(yh - 0.1, low), (yh - 0.1, z0 + 0.1), (front + 0.4, z0 + 0.1), (front + 0.4, z1 - 0.85)], x, x + 0.28))
    solid = shelf.fuse(flange, lip, *ribs)
    cuts = [Solid.cyl(0.2, z0 - 0.3, z1 + 0.3, 12).move(cx + sx * hx, cy + sy * hy, 0.0) for sx in (-1, 1) for sy in (-1, 1)]
    cuts.append(zprism(fillet_polygon([(cx + 0.5, cy - 1.1), (cx + 1.6, cy - 1.1), (cx + 1.6, cy + 1.1), (cx + 0.5, cy + 1.1)], 0.3, 4), z0 - 0.3, z1 + 0.3))
    cuts += [ycyl(0.2, yh - 1.0, yh + 0.3, x, z, 12) for x, z in L.bracket_studs]
    hanger = [(x, z1 - 0.42) for x in L.ps_hanger_x]
    cuts += [ycyl(0.18, front - 0.2, front + 0.2, x, z, 10) for x, z in hanger]
    cuts.append(Solid.cyl(0.4, z0 - 0.3, z1 + 0.3, 20).move(*L.dipstick, 0.0))
    solid.cut(*cuts)
    studs = None
    for x, z in L.bracket_studs:
        stud = ycyl(0.185, yh - L.bracket_flange - 0.6, yh, x, z, 12)
        studs = stud if studs is None else studs.join(stud)
    return solid.join(studs, material=1)


def brace_bolts(L):
    """(y, z) of the three bolts into the compressor's outboard side."""
    low, up = L.comp_base + L.comp_side_low, L.comp_base + L.comp_side_low + L.comp_side_up
    return [(L.comp_mid - L.comp_hole_y, low), (L.comp_mid + L.comp_hole_y, low), (L.comp_mid + L.comp_hole_y, up)]


def brace(L):
    x0, x1 = L.brace_x, L.brace_x + L.brace_t
    yh = L.head_front_lh
    (ya, za), (yb, zb), (yc, zc) = brace_bolts(L)
    solid = xprism(lugs([(ya, za, 0.4), (yb, zb, 0.4)], 0.4, 6), x0, x1)
    solid.fuse(xprism(lugs([(yb, zb, 0.4), (yc, zc, 0.4)], 0.4, 6), x0, x1), xprism([(yb, zb - 0.4), (yh, 6.9), (yh, 8.1), (yb + 0.4, zb + 1.2)], x0, x1), yprism(fillet_polygon([(9.95, 6.9), (x1, 6.9), (x1, 8.1), (9.95, 8.1)], [0.3, 0.0, 0.0, 0.3], 4), yh - L.brace_t, yh))
    cuts = [xcyl(0.2, x0 - 0.2, x1 + 0.2, y, z, 12) for y, z in brace_bolts(L)]
    cuts.append(ycyl(0.2, yh - 0.5, yh + 0.3, 10.4, 7.4, 12))
    return solid.cut(*cuts)


# --------------------------------------------------------------------------- build


def build(b, L):
    at = L.on_comp()
    shaft = L.on_comp(0.0, 0.0, L.comp_shaft_h)
    ahead = (0.0, -1.0, 0.0)
    b.part("eng.acc.compressor_bracket", bracket(L), material=["paint_ford_blue", "steel_machined"])
    b.fasteners("eng.acc.compressor_bracket.nut", "Compressor bracket nut", fasteners.nut_mesh("3/8", style="lock"), [((x, L.head_front_lh - L.bracket_flange, z), ahead) for x, z in L.bracket_studs])

    b.part("eng.acc.compressor", body(L), at=tuple(at), rot=(0.0, 0.0, 0.0), material=["aluminum_cast", "steel_machined"])
    b.fasteners(
        "eng.acc.compressor.bolt",
        "Compressor bolt",
        fasteners.bolt_mesh("3/8", 1.0, head="washer"),
        [(tuple(L.on_comp(sx * L.comp_hole_x, sy * L.comp_hole_y, -L.bracket_t)), (0.0, 0.0, -1.0)) for sx in (-1, 1) for sy in (-1, 1)],
    )
    b.part("eng.acc.compressor_brace", brace(L))
    b.fasteners("eng.acc.compressor_brace.bolt", "Side brace bolt", fasteners.bolt_mesh("3/8", 0.75, head="washer"), [((L.brace_x + L.brace_t, y, z), (1.0, 0.0, 0.0)) for y, z in brace_bolts(L)])

    b.part("eng.acc.compressor_crankshaft", crankshaft(L).move(*shaft), origin=tuple(shaft))
    for n, y, sign in ((1, -L.comp_cyl, 1.0), (2, L.comp_cyl, -1.0)):
        pin = shaft + Vector((0.0, y, sign * L.comp_throw))
        b.part(f"eng.acc.compressor_rod_{n}", rod(L).move(*pin), origin=tuple(pin))
        wrist = pin + Vector((0.0, 0.0, L.comp_rod))
        b.part(f"eng.acc.compressor_piston_{n}", piston(L).move(*wrist), origin=tuple(wrist))

    for name, side, aim in (("suction", -1.0, L.valve_suction_dir), ("discharge", 1.0, L.valve_discharge_dir)):
        root = L.on_comp(side * L.comp_port_x, 0.0, L.comp_h)
        b.part(f"eng.acc.compressor_valve_{name}", service_valve(L, aim).move(*root), origin=tuple(root))
    for side, name in ((1.0, "lh"), (-1.0, "rh")):
        b.part(f"eng.acc.compressor_oil_plug_{name}", oil_plug(L), at=tuple(L.on_comp(side * 2.76, 0.0, PLUG_Z)), aim=(side, 0.0, 0.0))

    x, z = shaft.x, shaft.z
    b.part("eng.acc.clutch_coil", coil(L).move(x, 0.0, z), origin=(x, coil_y(L), z), material=["steel_stamped", "copper"])
    b.fasteners(
        "eng.acc.clutch_coil.screw",
        "Clutch coil screw",
        fasteners.bolt_mesh("1/4", 0.5, head="flange"),
        [((x + sx * L.coil_x, coil_y(L) - 0.11, z + sz * L.coil_z), ahead) for sx in (-1, 1) for sz in (-1, 1)],
    )
    b.part("eng.acc.clutch_pulley", clutch_pulley(L).move(x, 0.0, z), origin=(x, L.line_ac, z), material=["paint_satin_black", "steel_machined"])
    b.part("eng.acc.clutch_plate", clutch_plate(L).move(x, 0.0, z), origin=(x, L.clutch_front_y, z))
    b.fasteners("eng.acc.clutch_plate.bolt", "Clutch bolt", fasteners.bolt_mesh("5/16", 1.25, head="washer"), [((x, L.clutch_front_y - 0.1, z), ahead)])
