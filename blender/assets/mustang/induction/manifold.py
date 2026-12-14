"""Intake manifold, its gaskets, the carburetor's spacer and studs."""

import math

from mathutils import Matrix, Vector

from f150 import fasteners
from f150.shapes import cyl_between, hex_bar, yprism
from f150.solid import Solid, circle, fillet_path, lugs, rrect

from . import hardware
from .layout import SIDES, build_carb, sign

BLUE = ["paint_ford_blue", "cast_iron_machined"]


def ring(centre, wide, tall, w, h, r, steps=3):
    return [tuple(centre + wide * a + tall * c) for a, c in rrect(w, h, r, steps)]


def bezier(p0, p1, p2, p3, t):
    s = 1.0 - t
    return p0 * (s ** 3) + p1 * (3 * s * s * t) + p2 * (3 * s * t * t) + p3 * (t ** 3)


def tunnel(points, tall0, tall1, sizes, r=0.3):
    """Rounded square tube through a Bezier curve's four points, its 'up' turning from one way to another."""
    rings, count = [], len(sizes)
    for k, (w, h) in enumerate(sizes):
        t = k / (count - 1)
        here = bezier(*points, t)
        e = 0.01
        tangent = (bezier(*points, min(t + e, 1.0)) - bezier(*points, max(t - e, 0.0))).normalized()
        tall = tall0.lerp(tall1, min(1.0, t * 1.6))
        wide = tangent.cross(tall).normalized()
        tall = wide.cross(tangent).normalized()
        rings.append(ring(here, wide, tall, w, h, r, 2))
    return Solid.loft(rings)


RUNNER_END = {1: -12.7, 2: -11.2, 3: -9.5, 4: -8.0, 5: -12.4, 6: -10.9, 7: -9.2, 8: -7.9}
UPPER = (1, 4, 6, 7)


def runner(L, cylinder):
    side = L.side_of(cylinder)
    s, y0, y1 = sign(side), L.in_y[cylinder], RUNNER_END[cylinder]
    z = 11.55 if cylinder in UPPER else 11.15
    p0 = L.p(side, L.in_u, L.face_v + 0.05, y0)
    p1 = L.p(side, L.in_u, L.face_v + 0.95, y0)
    p2 = Vector((s * 3.1, y0 * 0.45 + y1 * 0.55, z + 0.35))
    p3 = Vector((s * 1.0, y1, z))
    sizes = [(1.98, 2.12), (1.95, 1.95), (1.85, 1.75), (1.7, 1.6), (1.6, 1.5), (1.5, 1.4)]
    return tunnel((p0, p1, p2, p3), L.d(side, 1.0), Vector((0.0, 0.0, 1.0)), sizes)


def flange_outline(L, side, low, high, pad, boss):
    """Flat outlines of the side flange, in the face's sheet: (x along the engine, u)."""
    e = lambda y: L.along(side, 1.0, y)
    mid = e(L.head_y[side])
    outlines = [rrect(19.6, high - low, 0.12, 2, centre=(mid, (low + high) / 2.0))]
    cylinders = (1, 2, 3, 4) if side == "rh" else (5, 6, 7, 8)
    for c in cylinders:
        outlines.append(rrect(L.in_w + 2.0 * pad, L.in_h + 2.0 * pad, 0.3, 2, centre=(e(L.in_y[c]), L.in_u)))
    for y, u in zip(L.bolts[side], L.bolt_u):
        outlines.append(circle(boss, 14, centre=(e(y), u)))
    return outlines


def port_outlines(L, side, grow=0.0):
    e = lambda y: L.along(side, 1.0, y)
    cylinders = (1, 2, 3, 4) if side == "rh" else (5, 6, 7, 8)
    return [rrect(L.in_w + 2 * grow, L.in_h + 2 * grow, 0.2 + grow, 2, centre=(e(L.in_y[c]), L.in_u)) for c in cylinders]


def water_outlines(L, side, grow=0.0):
    e = lambda y: L.along(side, 1.0, y)
    ends = [L.head_y[side] + k * (L.head_half - 0.45) for k in (-1.0, 1.0)]
    return [rrect(0.46 + 2 * grow, 1.3 + 2 * grow, 0.1, 2, centre=(e(y), 11.2)) for y in ends]


def side_gasket(L, side):
    frame = L.face_frame(side, 1.0)
    z0, z1 = L.head_in, L.face_v
    outlines = flange_outline(L, side, 9.78, 11.95, 0.2, 0.36)
    sheet = Solid.prism(outlines[0], z0, z1).fuse(*[Solid.prism(o, z0, z1) for o in outlines[1:]])
    cuts = [Solid.prism(o, z0 - 1.0, z1 + 1.0) for o in port_outlines(L, side, 0.03) + water_outlines(L, side)]
    cuts += [Solid.cyl(0.18, z0 - 1.0, z1 + 1.0, 10).move(L.along(side, 1.0, y), u, 0.0) for y, u in zip(L.bolts[side], L.bolt_u)]
    return sheet.cut(*cuts).transform(frame)


def lean(L, solid):
    """Drawn facing straight ahead at the water outlet, tipped back onto its pad."""
    return solid.rot("x", -L.water_tilt, about=tuple(L.water))


def water_ears(L):
    a, h = math.radians(L.water_ears), L.water_bolts / 2.0
    return [(L.water.x + s * h * math.cos(a), L.water.z + s * h * math.sin(a)) for s in (-1.0, 1.0)]


def crossover(L):
    """Water passage from one head's front to the other's, round behind the distributor."""
    e = {side: L.head_y[side] - L.head_half + 0.45 for side in SIDES}
    start, end = L.p("rh", 11.2, L.face_v + 0.1, e["rh"]), L.p("lh", 11.2, L.face_v + 0.1, e["lh"])
    path = [
        tuple(start), tuple(start + L.d("rh", 0.0, 0.5)), (-2.7, -20.0, 11.25), (-2.25, -18.6, 11.1), (-1.9, -16.9, 11.0), (-0.6, -16.15, 10.95), (2.0, -16.15, 10.95),
        (3.0, -17.2, 11.1), (3.45, -18.4, 11.25), tuple(end + L.d("lh", 0.0, 0.5)), tuple(end),
    ]
    return Solid.pipe(fillet_path(path, 0.6, 3), 0.62, 12)


def manifold(L):
    c = L.carb
    top = -(L.spacer_t + 2.0 * L.carb_gasket)  # the pad, in the carburetor's frame
    parts = []

    # ---- the floor that closes the valley, and the rail at its back
    front, rear = -20.55, -0.12
    floor = yprism([(-3.3, 10.28), (3.3, 10.28), (4.1, 11.08), (3.4, 11.2), (-3.4, 11.2), (-4.1, 11.08)], front, rear)
    keep = L.dist_put(Solid.cyl(1.98, 1.4, 8.0, 32))
    open_front = L.dist_put(Solid.block(-1.98, 1.98, -4.0, 0.0, 1.4, 8.0))
    floor.cut(keep, open_front)
    rail = [(-3.55, 9.8), (3.55, 9.8), (3.2, 10.35), (-3.2, 10.35)]
    apron = yprism([(-3.55, 9.8), (3.55, 9.8), (3.35, 10.02), (-3.35, 10.02)], front, -16.2)
    parts += [floor, apron, yprism(rail, -0.95, rear), yprism(rail, front, -19.8).cut(keep.copy(), open_front.copy())]

    # ---- side flanges
    for side in SIDES:
        frame = L.face_frame(side, 1.0)
        outlines = flange_outline(L, side, 9.72, 12.0, 0.22, 0.42)
        slab = Solid.prism(outlines[0], L.face_v, L.top_v)
        slab.fuse(*[Solid.prism(o, L.face_v, L.top_v) for o in outlines[1:]])
        parts.append(slab.transform(frame))

    # ---- plenum and pad
    sy, sx = L.pad_size
    pad = Solid.prism(rrect(sx, sy, 0.46, 5), top - 0.45, top)
    waist = [Solid.cyl(1.6, top - 1.0, top + 1.0, 28).move(s * (sx / 2.0 + 1.15), 0.0, 0.0) for s in (-1.0, 1.0)]
    pad.cut(*waist)
    box = Solid.stack([(top - 2.9, rrect(4.7, 6.2, 0.6, 4)), (top - 0.3, rrect(4.9, 6.1, 0.6, 4))])
    parts += [c.put(pad), c.put(box)]
    parts += [runner(L, k) for k in range(1, 9)]
    # exhaust crossover, low across the middle
    parts.append(Solid.pipe(fillet_path([(-4.0, -12.28, 11.2), (-2.5, -11.6, 11.0), (2.5, -9.1, 11.0), (4.0, -8.44, 11.2)], 0.8, 3), 0.62, 10))

    # ---- water: the passage across the front, the thermostat's pad, the hose nipple and the bosses
    f = L.water
    ears = water_ears(L)
    parts.append(crossover(L))
    parts.append(lean(L, yprism(lugs([(x, z, 0.46) for x, z in ears] + [(f.x, f.z, 1.08)], 0.4, 8), f.y, f.y + 0.55)))
    parts.append(lean(L, Solid.cyl(1.04, 0.0, 1.9, 24).rot("x", -90).move(f.x, f.y + 0.1, f.z)))
    b = L.bypass
    parts.append(cyl_between((b.x, b.y + 0.55, b.z), (b.x, b.y + 1.7, b.z + 0.35), 0.5, 18))
    nipple = cyl_between(tuple(b), (b.x, b.y + 0.9, b.z), L.bypass_r, 14)
    bead = cyl_between((b.x, b.y + 0.06, b.z), (b.x, b.y + 0.18, b.z), L.bypass_r + 0.035, 14)
    h = L.heater_root
    parts.append(Solid.cyl(0.6, 10.6, h.z, 18).move(h.x, h.y, 0.0))
    t = L.sender
    parts.append(Solid.cyl(0.4, 10.8, t.z, 16, chamfer=0.04).move(t.x, t.y, 0.0))
    # a gallery back from the plenum to the vacuum fitting
    v = L.vacuum_fitting
    parts.append(Solid.loft([[(v.x + x, y, z + k) for x, k in rrect(w, hh, 0.25, 3)] for y, z, w, hh in ((-8.0, 11.5, 1.5, 1.5), (-5.6, 11.4, 1.3, 1.3), (v.y - 0.45, 11.35, 1.1, 1.1))]))
    parts.append(Solid.cyl(0.52, 10.7, v.z - 0.75, 18, chamfer=0.04).move(v.x, v.y, 0.0))

    body = parts[0]
    body.fuse(*parts[1:])

    # ---- holes
    body.cut(L.dist_put(Solid.cyl(L.notch_r, -2.0, 1.75, 32)), L.dist_put(Solid.block(-L.notch_r, L.notch_r, -3.0, 0.0, -2.0, 1.75)))
    cuts = []
    for side in SIDES:
        frame = L.face_frame(side, 1.0)
        z0, z1 = L.face_v - 0.3, L.face_v + 0.85
        for o, small in zip(port_outlines(L, side), port_outlines(L, side, -0.12)):
            cuts.append(Solid.stack([(z0, o), (L.face_v + 0.1, o), (z1, small)]).transform(frame))
        for o in water_outlines(L, side)[:1]:
            cuts.append(Solid.prism(o, z0, L.face_v + 0.5).transform(frame))
        holes = [Solid.cyl(0.18, L.face_v - 0.3, L.top_v + 0.3, 12).move(L.along(side, 1.0, y), u, 0.0) for y, u in zip(L.bolts[side], L.bolt_u)]
        cuts += [hole.transform(frame) for hole in holes]
    for s in (-1.0, 1.0):
        x0, x1 = sorted((s * 0.1, s * 1.72))
        cuts.append(c.put(Solid.stack([(z, rrect(x1 - x0 - k, 3.95 - k, 0.7 - k / 2.0, 5, centre=((x0 + x1) / 2.0, 0.42))) for z, k in ((top - 0.95, 0.5), (top - 0.6, 0.0), (top + 0.3, 0.0))])))
    for sx_ in (-1.0, 1.0):
        for sy_ in (-1.0, 1.0):
            cuts.append(c.put(Solid.cyl(0.15, top - 0.7, top + 0.2, 10).move(sx_ * c.stud_x, sy_ * c.stud_y, 0.0)))
    cuts.append(lean(L, Solid.revolve([(0.0, -0.3), (L.thermostat_r + 0.02, -0.3), (L.thermostat_r + 0.02, 0.07), (0.8, 0.07), (0.72, 1.5), (0.0, 1.6)], 28).rot("x", -90).move(f.x, f.y, f.z)))
    cuts += [lean(L, Solid.cyl(0.19, -0.2, 0.9, 12).rot("x", -90).move(x, f.y, z)) for x, z in ears]
    body.cut(*cuts)
    body.join(nipple, bead)
    for face in body.bm.faces:
        n, m = face.normal, face.calc_center_median()
        for side in SIDES:
            out = L.d(side, 0.0, -1.0)
            if n.dot(out) > 0.999 and abs(m.dot(L.d(side, 0.0, 1.0)) - L.face_v) < 0.004:
                face.material_index = 1
        local = c.matrix.inverted() @ m
        if n.dot(c.d(0.0, 0.0, 1.0)) > 0.999 and abs(local.z - top) < 0.004:
            face.material_index = 1
        if n.dot(L.water_normal) > 0.999 and abs((m - f).dot(L.water_normal)) < 0.004:
            face.material_index = 1
    return body


def end_seal(L, y0, y1, notch):
    seal = yprism([(-3.8, L.rail_z), (3.8, L.rail_z), (3.6, 9.8), (-3.6, 9.8)], y0, y1)
    if notch:
        seal.cut(L.dist_put(Solid.cyl(L.notch_r + 0.15, -2.0, 3.0, 32)), L.dist_put(Solid.block(-L.notch_r - 0.15, L.notch_r + 0.15, -3.0, 0.0, -2.0, 3.0)))
    return seal


# --------------------------------------------------------------------------- spacer


def four_bores(L, z0, z1):
    c = L.carb
    cuts = [Solid.cyl(c.bore_r[k] + 0.02, z0, z1, 32).move(s * c.bore_x[k], (c.primary, c.secondary)[k][0], 0.0) for k in (0, 1) for s in (-1.0, 1.0)]
    cuts += [Solid.cyl(0.17, z0, z1, 12).move(sx * c.stud_x, sy * c.stud_y, 0.0) for sx in (-1.0, 1.0) for sy in (-1.0, 1.0)]
    return cuts


def plate(L, z0, z1, inset=0.0):
    """The carburetor's foot: ears at the studs and waisted sides, clear of the throttle lever."""
    c = L.carb
    sy, sx = L.pad_size
    body = Solid.prism(rrect(sx - 2.0 * inset, sy - 2.0 * inset, 0.46 - inset, 5), z0, z1)
    waist = [Solid.cyl(1.6, z0 - 1.0, z1 + 1.0, 28).move(s * (sx / 2.0 + 1.15 - inset), 0.0, 0.0) for s in (-1.0, 1.0)]
    # and a notch on the left where the secondary lever and its rod swing down at wide open throttle
    notch = Solid.prism(rrect(2.0, 1.25, 0.25, 4), z0 - 1.0, z1 + 1.0).move(3.08 - inset, 0.92, 0.0)
    return body.cut(*waist, notch)


def spacer(L):
    g = L.carb_gasket
    z0, z1 = -(g + L.spacer_t), -g
    body = plate(L, z0, z1)
    # nipple at the back for the PCV hose
    tip = L.carb.matrix.inverted() @ L.pcv_nipple
    zm = (z0 + z1) / 2.0
    boss = cyl_between((0.0, 2.4, zm), (0.0, 3.5, zm), 0.46, 18)
    body.fuse(boss)
    body.cut(*four_bores(L, z0 - 0.5, z1 + 0.5))
    tube = Solid.pipe(fillet_path([(0.0, 3.0, zm), (0.0, 3.42, zm), tuple(tip)], 0.1, 3) if abs(tip.z - zm) > 0.05 else [(0.0, 3.0, zm), tuple(tip)], 0.27, 14)
    back = (tip - Vector((0.0, 3.42, zm))).normalized()
    lip = cyl_between(tuple(tip - back * 0.18), tuple(tip - back * 0.06), 0.3, 14)
    return body.join(tube, lip)


def vacuum_fitting(L):
    """Brass tree with four nipples; z = 0 is the top of its boss."""
    body = hex_bar(0.75, 0.0, 0.34).join(Solid.cyl(0.26, -0.5, 0.0, 14), Solid.cyl(0.24, 0.3, 1.0, 16, chamfer=0.04))
    for k, (deg, z) in enumerate(((150.0, 0.5), (30.0, 0.5), (210.0, 0.78), (330.0, 0.78))):
        a = math.radians(deg)
        out = Vector((math.cos(a), math.sin(a), 0.12))
        r = 0.16 if k == 1 else 0.11  # the brake booster's is the big one
        body.join(cyl_between((0.0, 0.0, z), tuple(Vector((0.0, 0.0, z)) + out * 0.85), r, 10))
        body.join(cyl_between(tuple(Vector((0.0, 0.0, z)) + out * 0.72), tuple(Vector((0.0, 0.0, z)) + out * 0.8), r + 0.03, 10))
    return body


def temp_sender():
    """z = 0 is the top of its boss; the wire's post stands 0.95 above."""
    body = hex_bar(0.625, 0.0, 0.3).join(Solid.cyl(0.24, -0.45, 0.0, 14), Solid.cyl(0.25, 0.3, 0.62, 16, chamfer=0.03))
    return body.join(Solid.cyl(0.13, 0.6, 0.72, 12), Solid.cyl(0.07, 0.7, 0.95, 8))


# --------------------------------------------------------------------------- build


def build(b, L):
    c = L.carb
    b.part("eng.intake.manifold", manifold(L), origin=(0.0, -10.4, 11.0), material=BLUE)
    for side in SIDES:
        b.part(f"eng.intake.gasket_{side}", side_gasket(L, side))
    b.part("eng.intake.seal_front", end_seal(L, -20.5, -19.85, True))
    b.part("eng.intake.seal_rear", end_seal(L, -0.8, -0.25, False))
    bolt = hardware.bolt(0.5, 0.21, 0.3125, 1.5, "steel_black_oxide", washer=0.66)
    spots = [(L.p(side, u, L.top_v, y), L.d(side, 0.0, 1.0)) for side in SIDES for y, u in zip(L.bolts[side], L.bolt_u)]
    b.fasteners("eng.intake.manifold.bolt", "Intake manifold bolt", bolt, spots)

    g = L.carb_gasket
    low = -(L.spacer_t + 2.0 * g)
    build_carb(b, L, "eng.intake.spacer", spacer(L))
    build_carb(b, L, "eng.intake.carb_gasket", plate(L, -g, 0.0, 0.04).cut(*four_bores(L, -1.0, 1.0)))
    build_carb(b, L, "eng.intake.spacer_gasket", plate(L, low, low + g, 0.04).cut(*four_bores(L, low - 1.0, low + 1.0)))
    tall = L.spacer_t + 2.0 * g + c.ear_t + 0.42
    stud = fasteners.stud("5/16", tall + 0.6).move(0.0, 0.0, -0.6).mesh("carb_stud")
    for k, (sx, sy) in enumerate(((1.0, -1.0), (-1.0, -1.0), (1.0, 1.0), (-1.0, 1.0)), 1):
        b.part(f"eng.intake.carb_stud_{k}", stud, at=tuple(c.p(sx * c.stud_x, sy * c.stud_y, low)), aim=tuple(c.d(0.0, 0.0, 1.0)))
    v = L.vacuum_fitting
    b.part("eng.intake.vacuum_fitting", vacuum_fitting(L), at=(v.x, v.y, v.z - 0.75))
    b.part("eng.intake.temp_sender", temp_sender(), at=tuple(L.sender))
