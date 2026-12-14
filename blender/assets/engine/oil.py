"""Oil pan with its gaskets and seals, oil pump, drive shaft and inlet tube, filter and dipstick."""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import cyl_between, hex_bar, xcyl, xprism, ycyl, yprism, ytube, zprism
from f150.solid import Solid, arc, fillet_path, fillet_polygon, lugs

from .block import front_lower_outline
from .layout import DRAWN

FLANGE_T = 0.06  # sheet thickness of the pan
GASKET_T = 0.07
RAIL_X = 4.20  # pan screws along each rail


def rail_screw_y(L):
    """Eleven screws along each rail, rear to front."""
    y_rear, y_front = L.rear - 1.0, L.front + 0.55
    return [y_rear + (y_front - y_rear) * i / 10.0 for i in range(11)]


def _shell(L, inset):
    """The pan as a solid block of metal (inset 0) or the space inside it."""
    y0, y1 = L.pan_y0 + inset, L.pan_y1 - inset
    zf, zs = -L.pan_front_depth + inset, -L.sump_depth + inset
    slope = 0.03 if inset else 0.0
    points = [
        (y0, 0.8),
        (y0, zf),
        (L.sump_y0 - L.sump_run + slope, zf),
        (L.sump_y0 + slope, zs),
        (L.rear - 1.9 - inset * 0.4, zs),
        (y1, zs + 1.6),
        (y1, 0.8),
    ]
    outline = fillet_polygon(points, [0.0, 0.6, 0.9, 0.9, 0.8, 0.5, 0.0], steps=4)
    half = L.pan_wall - inset
    return xprism(outline, -half, half).bevel(0.5 - inset, 60.0, 3)


def oil_pan(L):
    top = L.rail_z - GASKET_T
    pan = _shell(L, 0.0)
    extras = [Solid.block(-4.62, 4.62, L.front, L.rear - 0.12, top - FLANGE_T, top)]
    # Lips that carry the end seals: round the front cover's lower arc and round the rear main cap.
    seal = L.pan_seal_t
    front_lip = yprism(front_lower_outline(L, seal + FLANGE_T), L.front - 0.80, L.pan_y0 + 0.03)
    rear_lip = ycyl(L.rear_cap_r + seal + FLANGE_T, L.rear - 1.05, L.pan_y1 - 0.03, segments=48)
    extras += [front_lip, rear_lip]
    # Drain plug boss on the left of the sump.
    dx, dy, dz = L.drain_plug
    extras.append(xcyl(0.55, dx - 0.2, dx, dy, dz, 20))
    pan.fuse(*extras)

    cuts = [_shell(L, FLANGE_T)]
    cuts.append(Solid.block(-6.0, 6.0, L.front - 3.0, L.rear + 3.0, top, 3.0))
    cuts.append(yprism(front_lower_outline(L, seal), L.front - 1.5, L.front - 0.20))
    cuts.append(ycyl(L.rear_cap_r + seal, L.rear - 1.4, L.rear + 0.2, segments=48))
    for y in rail_screw_y(L):
        for x in (RAIL_X, -RAIL_X):
            cuts.append(Solid.cyl(0.18, top - 0.3, top + 0.1, 10).move(x, y, 0.0))
    for a in L.pan_arch_deg:
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        r0 = L.crank_gear_r + 1.05
        cuts.append(Solid.cyl(0.18, 0.0, 0.5, 10).aim((c, 0.0, s), (c * r0, L.pan_arch_y, s * r0)))
    cuts.append(xcyl(0.25, dx - 0.4, dx + 0.1, dy, dz, 14))
    return pan.cut(*cuts)


def side_gasket(L, side):
    strip = Solid.block(side * 3.86, side * 4.55, L.front, L.rear - 0.12, L.rail_z - GASKET_T, L.rail_z)
    holes = [Solid.cyl(0.18, -0.3, 0.2, 10).move(side * RAIL_X, y, 0.0) for y in rail_screw_y(L)]
    return strip.cut(*holes)


def front_seal(L):
    seal = yprism(front_lower_outline(L, L.pan_seal_t), L.front - 0.80, L.front - 0.22)
    cuts = [yprism(front_lower_outline(L), L.front - 1.0, L.front), Solid.block(-6.0, 6.0, L.front - 1.0, L.front, L.rail_z, 3.0)]
    for a in L.pan_arch_deg:
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        r0 = L.crank_gear_r + 1.0
        cuts.append(Solid.cyl(0.18, 0.0, 0.3, 10).aim((c, 0.0, s), (c * r0, L.pan_arch_y, s * r0)))
    return seal.cut(*cuts)


def rear_seal(L):
    r = L.rear_cap_r
    return yprism(arc(r + L.pan_seal_t, 180.0, 360.0, 32) + arc(r, 360.0, 180.0, 32), L.rear - 1.10, L.rear - 0.45)


def drain_plug():
    """Plug with its gasket, bearing face at z = 0 and +Z out of the pan."""
    plug = fasteners._crowned_hex(0.75, 0.10, 0.40)
    plug.join(Solid.cyl(0.52, 0.05, 0.10, 24), Solid.revolve([(0.20, -0.55), (0.24, -0.5), (0.24, 0.05)], 16))
    plug.join(Solid.tube(0.50, 0.25, 0.0, 0.05, 24), material=1)
    return plug


# --------------------------------------------------------------------------- pump


def _pump_foot(L, z0, z1):
    stem = Solid.block(2.62, 3.84, L.dist_y - 0.54, L.dist_y + 0.54, z0, z1)
    ears = Solid.block(3.40, 3.84, L.dist_y - 1.10, L.dist_y + 1.10, z0, z1)
    return stem.fuse(ears)


def pump_inlet(L):
    """Centre of the pump's inlet face (it looks rearward) and the two screw positions on it."""
    c = L.pump_axis(4.40)
    face = Vector((c.x, L.dist_y + 1.22, c.z))
    return face, [face + Vector((0.62, 0.0, 0.0)), face + Vector((-0.62, 0.0, 0.0))]


def oil_pump(L):
    a = L.dist_axis
    pump = _pump_foot(L, -0.45, -0.02)
    neck = cyl_between(L.pump_axis(-0.05), L.pump_axis(L.pump_body_t0 + 0.1), L.pump_neck_r, 20)
    body = cyl_between(L.pump_axis(L.pump_body_t0), L.pump_axis(L.pump_body_t1), L.pump_body_r, 32, chamfer=0.06)
    face, _screws = pump_inlet(L)
    inlet = Solid.block(face.x - 0.92, face.x + 0.92, L.dist_y + 0.5, face.y, face.z - 0.42, face.z + 0.42, chamfer=0.05)
    relief = cyl_between(L.pump_axis(4.4), L.pump_axis(4.4) + Vector((a.z, 0.0, -a.x)) * 1.55, 0.36, 16, chamfer=0.04)
    pump.fuse(neck, body, inlet, relief)
    cuts = [cyl_between(L.pump_axis(-0.6), L.pump_axis(L.pump_body_t0 + 0.4), 0.17, 12)]
    cuts.append(ycyl(0.30, L.dist_y, face.y + 0.1, face.x, face.z, 14))
    for s in (-1.0, 1.0):
        cuts.append(Solid.cyl(0.17, -0.6, 0.1, 10).move(L.pump_bolt_x, L.dist_y + s * L.pump_bolt_dy, 0.0))
    pump.cut(*cuts)
    # Bottom cover and its four screws, drawn with the pump (its internals are not part of the reference tree).
    cover = cyl_between(L.pump_axis(L.pump_body_t1), L.pump_axis(L.pump_body_t1 + 0.14), L.pump_body_r + 0.04, 32)
    pump.join(cover)
    side = Vector((a.z, 0.0, -a.x))
    for k in range(4):
        ang = math.radians(45.0 + 90.0 * k)
        p = L.pump_axis(L.pump_body_t1 + 0.14) + (side * math.cos(ang) + Vector((0.0, 1.0, 0.0)) * math.sin(ang)) * 0.82
        pump.join(cyl_between(p, p - a * 0.12, 0.14, 6))
    return pump


def pump_gasket(L):
    sheet = _pump_foot(L, -0.02, 0.0)
    top = L.pump_axis(-0.35)
    cuts = [Solid.cyl(0.34, -0.2, 0.2, 14).move(top.x, top.y, 0.0)]
    for s in (-1.0, 1.0):
        cuts.append(Solid.cyl(0.17, -0.2, 0.2, 10).move(L.pump_bolt_x, L.dist_y + s * L.pump_bolt_dy, 0.0))
    return sheet.cut(*cuts)


def pickup(L):
    """Inlet tube: flange at the pump, tube down and back, screen near the sump floor, brace up to a main cap stud."""
    face, screws = pump_inlet(L)
    y_flange = face.y + 0.02
    outline = lugs([(face.x + 0.62, face.z, 0.30), (face.x - 0.62, face.z, 0.30), (face.x, face.z, 0.46)], 0.3, 8)
    flange = yprism(outline, y_flange, y_flange + 0.12)
    flange.cut(*[ycyl(0.17, y_flange - 0.1, y_flange + 0.3, p.x, p.z, 10) for p in screws], ycyl(0.28, y_flange - 0.1, y_flange + 0.3, face.x, face.z, 12))
    sx, sy, sz = L.pickup_screen
    path = fillet_path([(face.x, y_flange, face.z), (face.x, y_flange + 0.9, face.z), (sx + 0.25, sy - 0.2, sz + 1.0), (sx, sy, sz + 0.25)], 0.55, 6)
    tube = Solid.pipe(path, 0.36, 14)
    screen = Solid.revolve([(0.0, -0.30), (1.55, -0.30), (1.70, -0.22), (1.70, 0.0), (1.45, 0.22), (0.45, 0.32), (0.0, 0.32)], 28).move(sx, sy, sz)
    # Brace: an eye on the main cap bolt's stud, a strap down the web and back to the tube.
    by = L.main_y[L.pickup_brace_main]
    ez = L.pickup_brace_z
    eye = Solid.block(1.55, 2.35, by - 0.35, by + 0.35, ez - 0.10, ez)
    eye.cut(Solid.cyl(0.21, ez - 0.3, ez + 0.2, 12).move(1.90, by, 0.0))
    drop = Solid.block(2.25, 2.35, by - 0.35, by + 0.35, sz + 0.95, ez)
    run = Solid.block(1.30, 2.35, sy - 0.1, by + 0.35, sz + 0.85, sz + 0.95)
    tie = Solid.block(sx + 0.1, 1.40, sy - 0.1, sy + 0.5, sz + 0.25, sz + 0.95)
    return flange.join(tube, screen, eye, drop, run, tie)


def pickup_gasket(L):
    face, screws = pump_inlet(L)
    outline = lugs([(face.x + 0.62, face.z, 0.30), (face.x - 0.62, face.z, 0.30), (face.x, face.z, 0.46)], 0.3, 8)
    sheet = yprism(outline, face.y, face.y + 0.02)
    sheet.cut(*[ycyl(0.17, face.y - 0.1, face.y + 0.2, p.x, p.z, 10) for p in screws], ycyl(0.28, face.y - 0.1, face.y + 0.2, face.x, face.z, 12))
    return sheet


# --------------------------------------------------------------------------- filter and dipstick


def oil_filter():
    """Spin-on filter: gasket face at z = 0, can along +Z."""
    r = 1.91
    can = Solid.revolve([(1.2, 0.0), (r - 0.12, 0.0), (r, 0.12), (r, 4.55), (r - 0.25, 5.05), (r - 0.75, 5.2), (0.0, 5.2)], 40)
    # Wrench flats round the closed end.
    cuts = [Solid.block(r - 0.07, r + 0.2, -0.2, 0.2, 4.1, 5.3).rot("z", 22.5 * k) for k in range(16)]
    return can.cut(*cuts)


def filter_insert():
    """Threaded mounting insert, standing out of the block along +Z."""
    return Solid.tube(0.375, 0.24, -0.55, 0.55, 16, chamfer=0.03)


def dipstick(L):
    y = L.dipstick_y
    path = fillet_path([(4.45, y, 1.12), (5.55, y, 2.07), (6.25, y, 3.6), (6.30, y, 9.4)], 1.2, 8)
    tube = Solid.pipe(path, 0.17, 12)
    top = Vector(path[-1])
    cap = Solid.cyl(0.26, 0.0, 0.28, 16).move(top.x, top.y, top.z)
    stem = Solid.cyl(0.07, 0.28, 0.75, 8).move(top.x, top.y, top.z)
    ring = Solid.torus(0.36, 0.06, 24, 8).rot("y", 90).move(top.x, top.y, top.z + 1.08)
    return tube.join(cap, stem, ring)


# --------------------------------------------------------------------------- build


def build(b, L):
    top = L.rail_z - GASKET_T
    b.part("eng.oil.pan", oil_pan(L), origin=(0.0, L.mid_y, -3.0))
    screw = fasteners.bolt_mesh("5/16", 0.625, head="washer")
    ys = rail_screw_y(L)
    under = top - FLANGE_T
    down = (0.0, 0.0, -1.0)
    left = [((RAIL_X, y, under), down) for y in ys]
    right = [((-RAIL_X, y, under), down) for y in ys]
    # Numbering follows Ford's drawing: A, B (rear corners), C, D (front of each rail), then the rest, then X, Y, Z.
    placements = [left[0], right[0], left[10], right[10]] + left[1:10] + right[1:10]
    r_lip = L.crank_gear_r + 1.05 + L.pan_seal_t + FLANGE_T
    for a in L.pan_arch_deg:
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        placements.append(((c * r_lip, L.pan_arch_y, s * r_lip), (c, 0.0, s)))
    b.fasteners("eng.oil.pan.screw", "Oil pan screw", screw, placements)

    plug = drain_plug()
    b.part("eng.oil.drain_plug", plug, at=L.drain_plug, aim=(1.0, 0.0, 0.0), material=["zinc_plated", "copper"])
    b.part("eng.oil.pan_gasket_lh", side_gasket(L, 1.0))
    b.part("eng.oil.pan_gasket_rh", side_gasket(L, -1.0))
    b.part("eng.oil.pan_seal_front", front_seal(L))
    b.part("eng.oil.pan_seal_rear", rear_seal(L))

    # ---- pump ------------------------------------------------------------------
    b.part("eng.oil.pickup", pickup(L))
    face, screws = pump_inlet(L)
    b.fasteners(
        "eng.oil.pickup.screw",
        "Oil inlet tube screw",
        fasteners.bolt_mesh("5/16", 0.75, head="lock"),
        [((p.x, face.y + 0.14, p.z), (0.0, 1.0, 0.0)) for p in screws],
    )
    by = L.main_y[L.pickup_brace_main]
    b.fasteners(
        "eng.oil.pickup.nut",
        "Oil inlet tube brace nut",
        fasteners.nut_mesh(DRAWN["pickup_nut"]),
        [((1.90, by, L.pickup_brace_z - 0.10), (0.0, 0.0, -1.0))],
    )
    b.part("eng.oil.pickup_gasket", pickup_gasket(L))
    b.part("eng.oil.pump", oil_pump(L), origin=tuple(L.pump_axis(2.0)))
    size, length = DRAWN["pump_bolt"]
    b.fasteners(
        "eng.oil.pump.bolt",
        "Oil pump bolt",
        fasteners.bolt_mesh(size, length),
        [((L.pump_bolt_x, L.dist_y + s * L.pump_bolt_dy, -0.45), down) for s in (1.0, -1.0)],
    )
    b.part("eng.oil.pump_gasket", pump_gasket(L))
    top_t = -(L.dist_on_cam - L.pump_drive).length + 0.42  # just under the distributor gear
    shaft_top = L.pump_axis(top_t)
    length = L.pump_body_t0 + 0.7 - top_t
    shaft = hex_bar(0.25, 0.0, length)
    shaft.join(Solid.tube(0.21, 0.12, 0.9, 0.96, 12))
    b.part("eng.oil.pump_shaft", shaft, at=tuple(shaft_top), aim=tuple(-L.dist_axis))

    # ---- filter, dipstick -----------------------------------------------------------
    face_f, out = L.filter_face, L.filter_out
    b.part("eng.oil.filter", oil_filter(), at=tuple(face_f), aim=tuple(out))
    b.part("eng.oil.filter_insert", filter_insert(), at=tuple(face_f), aim=tuple(out))
    b.part("eng.oil.dipstick", dipstick(L))
