"""The three castings, the gaskets between them and the screws that hold them together."""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import cyl_between, xcyl, xtube, ycyl, zprism
from f150.solid import Solid, lugs, rrect

from .layout import build_part, build_screws
from .shapes4 import octagon, screw_mesh, slab, tub

SIDES = (1.0, -1.0)


def _bores(L):
    for side in SIDES:
        yield side * L.bore_x[0], L.primary[0], 0
        yield side * L.bore_x[1], L.secondary[0], 1


# --------------------------------------------------------------------------- throttle body


def cap_ears(L):
    """(y, z) of the three screws round the choke housing's rim."""
    r = L.cap_r + 0.04
    return [(L.cap_y + r * math.cos(math.radians(a)), L.cap_z + r * math.sin(math.radians(a))) for a in (80.0, 200.0, 320.0)]


HOUSING_X = (-4.22, -3.45)  # choke housing: its open face, its back


def throttle_body(L):
    z1 = L.joint_low
    body = Solid.rbox(2.0 * L.body_x, 4.95, z1, 0.6, steps=4).move(0.0, -0.12, 0.0)
    parts = []
    for s in SIDES:
        parts.append(zprism(lugs([(s * L.stud_x, L.stud_y, 0.42), (s * 1.2, 1.35, 0.8)], 0.4, 7), 0.0, 0.5))
        parts.append(zprism(lugs([(s * L.stud_x, -L.stud_y, 0.42), (s * 1.25, -1.85, 0.75)], 0.4, 7), 0.0, L.ear_t))
        parts.append(ycyl(0.2, -2.75, -2.3, s * L.mixture[0], L.mixture[2], 16))
    parts.append(xcyl(0.27, -2.22, 2.22, *L.primary, 20))
    parts.append(xcyl(0.25, -2.18, 2.18, *L.secondary, 20))
    parts.append(ycyl(0.19, -2.95, -2.4, L.spark[0], L.spark[2], 16))
    # the arm out to the choke housing
    rings = []
    for x, y0, y1, za, zb in ((-1.7, -2.25, -1.25, 0.06, 0.74), (-2.9, -2.2, -1.22, 0.14, 0.95), (HOUSING_X[1] - 0.2, -1.85, -0.75, 0.55, 1.55)):
        rings.append([(x, (y0 + y1) / 2.0 + a, (za + zb) / 2.0 + c) for a, c in rrect(y1 - y0, zb - za, 0.2, 3)])
    parts.append(Solid.loft(rings))
    parts.append(xcyl(L.cap_r - 0.04, *HOUSING_X, L.cap_y, L.cap_z, 40, chamfer=0.07))
    parts.append(xcyl(0.27, HOUSING_X[1] - 0.1, -3.12, L.cap_y, L.cap_z, 16))
    for y, z in cap_ears(L):
        parts.append(xcyl(0.2, HOUSING_X[0], HOUSING_X[0] + 0.4, y, z, 14))
    # heat riser's hump behind the housing
    parts.append(cyl_between((HOUSING_X[1] - 0.25, -1.55, 1.2), (HOUSING_X[1] - 0.25, -1.75, 0.5), 0.3, 14))
    body.fuse(*parts)

    cuts = [Solid.cyl(L.bore_r[k], -0.2, z1 + 0.2, 36).move(x, y, 0.0) for x, y, k in _bores(L)]
    for s in SIDES:
        for y in (-L.stud_y, L.stud_y):
            cuts.append(Solid.cyl(0.175, -0.2, 1.2, 14).move(s * L.stud_x, y, 0.0))
        cuts.append(ycyl(0.09, -2.9, -2.1, s * L.mixture[0], L.mixture[2], 10))
    for x, y in L.base_screws:
        cuts += [Solid.cyl(0.1, -0.2, 1.2, 10).move(x, y, 0.0), Solid.cyl(0.18, -0.2, 0.22, 14).move(x, y, 0.0)]
    cuts.append(xcyl(0.152, -2.5, 2.5, *L.primary, 16))
    cuts.append(xcyl(0.142, -2.5, 2.5, *L.secondary, 16))
    cuts.append(xcyl(L.cap_r - 0.18, HOUSING_X[0] - 0.2, HOUSING_X[1] - 0.16, L.cap_y, L.cap_z, 36))
    cuts.append(xcyl(0.1, HOUSING_X[0], -3.0, L.cap_y, L.cap_z, 10))
    for y, z in cap_ears(L):
        cuts.append(xcyl(0.07, HOUSING_X[0] - 0.2, HOUSING_X[0] + 0.28, y, z, 8))
    body.cut(*cuts)
    # the pulldown piston's little cylinder, inside the housing
    x = HOUSING_X[1] - 0.14
    body.join(cyl_between((x - 0.14, -1.22, 1.85), (x - 0.14, -1.22, 1.0), 0.19, 14))
    tube = ycyl(0.09, L.spark[1], -2.7, L.spark[0], L.spark[2], 12)
    bead = ycyl(0.11, L.spark[1] + 0.06, L.spark[1] + 0.16, L.spark[0], L.spark[2], 12)
    return body.join(tube, bead)


# --------------------------------------------------------------------------- main body


def _bowl_cavity(L):
    return tub(L.bowl_x - 0.16, L.bowl_front + 0.16, L.bowl_front + 2.21, 0.7, 1.12, 3.0, 0.35, 4)


PUMP_R = 0.62


def main_body(L):
    z0, z1 = L.body_z
    px, py = L.pump[0], L.pump[1]
    body = tub(L.bowl_x, L.bowl_front, -1.3, 0.85, 0.96, z1, 0.42)
    parts = [slab(L.bowl_x, -1.75, L.rear, 0.85, z1 - 0.3, z1), slab(2.05, -2.6, 2.12, 0.6, z0, z0 + 0.24)]
    parts.append(Solid.cyl(PUMP_R, 0.95, z1, 28, chamfer=0.12).move(px, py - 0.1, 0.0))
    for x, y, k in _bores(L):
        if k == 0:
            parts.append(Solid.cyl(0.95, z0, z1, 32).move(x, y, 0.0))
        else:
            r = 1.08
            parts.append(Solid.revolve([(0.82, z0), (0.95, z0 + 0.12), (1.04, z0 + 0.3), (r, z0 + 0.52), (r, z1)], 36).move(x, y, 0.0))
    parts.append(Solid.block(-1.35, 1.35, 1.5, L.rear, z0, z1, chamfer=0.06))
    for s in SIDES:
        # the posts the six screws from below go up into
        parts.append(Solid.cyl(0.24, z0, z1 - 0.1, 14).move(s * 1.96, 0.1, 0.0))
        parts.append(Solid.cyl(0.24, z0, z1 - 0.1, 14).move(s * 1.78, 1.84, 0.0))
        parts.append(Solid.cyl(0.24, z0, 1.6, 12).move(s * 1.6, -2.3, 0.0))
    parts.append(ycyl(0.22, 2.1, L.idle_air[1] - 0.36, L.idle_air[0], L.idle_air[2], 16, chamfer=0.03))
    # stop for the idle speed screw
    parts.append(Solid.block(1.6, 2.72, -1.16, -0.98, 1.96, 2.2, chamfer=0.03))
    body.fuse(*parts)

    cuts = [_bowl_cavity(L)]
    for x, y, k in _bores(L):
        r, t = L.bore_r[k], L.throat_r[k]
        if k == 0:
            profile = [(r, z0 - 0.2), (r, z0 + 0.1), (t, 1.55), (t + 0.03, 1.75), (r, 2.25), (r, z1 + 0.2)]
        else:
            profile = [(r, z0 - 0.2), (r, z0 + 0.05), (t, 1.28), (t + 0.02, 1.42), (0.88, 1.8), (0.88, z1 + 0.2)]
            # the air valve swings down into the bore's top: open it out to the air horn's well
            cuts.append(_well(L, math.copysign(1.0, x), 0.0, 1.62, z1 + 0.2))
        cuts.append(Solid.revolve(profile, 36).move(x, y, 0.0))
    for x, y in L.base_screws:
        cuts.append(Solid.cyl(0.07, z0 - 0.2, 1.3, 8).move(x, y, 0.0))
    for x, y, _z in L.horn_screws:
        cuts.append(Solid.cyl(0.08, 1.9, z1 + 0.2, 8).move(x, y, 0.0))
    cuts.append(Solid.cyl(0.1, 1.8, z1 + 0.2, 10).move(0.0, -1.5, 0.0))  # pump discharge
    cuts.append(ycyl(0.09, 1.9, 3.2, L.idle_air[0], L.idle_air[2], 10))
    body.cut(*cuts)
    # the pump's well, standing in the bowl
    well = Solid.tube(L.pump[2] / 2.0 + 0.09, L.pump[2] / 2.0, 1.16, 2.28, 28).move(px, py, 0.0)
    return body.join(well)


# --------------------------------------------------------------------------- air horn


def _well(L, s, grow, z0, z1):
    h = L.well_w / 2.0 + grow
    return Solid.prism(octagon(s * L.well_x, L.secondary[0], h, h, 0.5), z0, z1)


def air_horn(L):
    z0, top = L.horn_z, L.seat_z
    deck = 2.90
    yc = (L.bowl_front - 1.3) / 2.0
    px, py = L.pump[0], L.pump[1]
    body = slab(L.bowl_x, -1.75, L.rear, 0.85, z0, deck)
    parts = [Solid.prism(rrect(2.0 * L.bowl_x, -1.3 - L.bowl_front, 0.85, 5, centre=(0.0, yc)), z0, 2.64)]
    parts.append(Solid.cyl(PUMP_R, z0, 2.72, 28, chamfer=0.04).move(px, py - 0.1, 0.0))
    # the slope from the bowl's lid up to the seat
    rings = []
    for z, x, y0, y1, r in ((2.6, 2.2, -2.75, -1.2, 0.5), (2.9, 1.95, -2.62, -1.2, 0.45), (top, 1.65, -2.35, -1.2, 0.4)):
        rings.append([(a, c, z) for a, c in rrect(2.0 * x, y1 - y0, r, 4, centre=(0.0, (y0 + y1) / 2.0))])
    parts.append(Solid.loft(rings))
    seat = Solid.revolve([(0.0, 2.7), (2.24, 2.7), (2.3, 2.88), (L.seat_r, 3.02), (L.seat_r, top - 0.05), (L.seat_r - 0.05, top), (0.0, top)], 48)
    parts.append(seat.move(0.0, L.seat_y, 0.0))
    # choke horn, with the bosses its shaft runs in
    horn = rrect(L.horn_wid, L.horn_len, 0.6, 6, centre=(0.0, L.horn_y))
    parts.append(Solid.prism(horn, 2.9, L.horn_top))
    parts.append(xcyl(0.17, -1.58, 1.58, *L.choke_shaft, 16))
    for s in SIDES:
        post = Solid.cyl(L.vent_r, 2.9, L.vent_top, 16, top_radius=L.vent_r - 0.05)
        web = Solid.block(-0.12, 0.12, 0.0, 0.5, 2.9, 4.3)
        parts += [post.move(s * L.vent_x, L.vent_y, 0.0), web.move(s * (L.vent_x - 0.08), L.vent_y, 0.0)]
    tx, ty, tz = L.tower
    parts.append(Solid.cyl(0.3, 2.8, 3.5, 18).move(tx, ty, 0.0))
    parts.append(Solid.cyl(0.24, 3.4, tz, 18, chamfer=0.04, top_radius=0.17).move(tx, ty, 0.0))
    sy, sz = L.stud_at[0], L.stud_at[1]
    parts.append(Solid.cyl(0.2, 3.1, sz, 16).move(0.0, sy, 0.0))
    # damper: its lever's post, its piston's well
    dx = L.damper_x - 0.2
    parts.append(Solid.cyl(0.2, 3.1, L.damper_pivot[1] + 0.14, 14, top_radius=0.13).move(dx, L.damper_pivot[0], 0.0))
    wy, wz, wd = L.damper_well
    parts.append(Solid.cyl(wd / 2.0 + 0.08, 3.0, wz, 18).move(L.damper_x - 0.02, wy, 0.0))
    # fuel inlet: along the top of the bowl, then down and to the left
    start = Vector((L.elbow.x, -2.2, L.elbow.z))
    parts.append(cyl_between(start, L.elbow + Vector((0.0, -0.1, 0.0)), 0.28, 20))
    parts.append(Solid.sphere(0.34, 18, 10).move(*L.elbow))
    parts.append(cyl_between(L.elbow - L.inlet_dir * 0.1, L.inlet, 0.37, 20, chamfer=0.03))
    # bosses: air valve shaft (right, for its spring's drum; left), idle compensator's seat, pump lever's ears, clean air tube
    parts.append(xcyl(0.29, -2.42, -1.9, *L.air_shaft, 18))
    parts.append(xcyl(0.2, 1.9, 2.34, *L.air_shaft, 14))
    vx, vy, vz = L.pump_pivot
    for dy in (-0.19, 0.11):
        parts.append(Solid.block(vx - 0.16, vx + 0.16, vy + dy, vy + dy + 0.08, 2.5, vz + 0.14, chamfer=0.03))
    parts.append(ycyl(0.18, 2.0, L.rear + 0.04, L.clean_air[0], 2.74, 14))
    body.fuse(*parts)

    cuts = []
    inner = rrect(L.horn_wid - 0.22, L.horn_len - 0.22, 0.5, 6, centre=(0.0, L.horn_y))
    cuts.append(Solid.prism(inner, 2.75, L.horn_top + 0.2))
    for s in SIDES:
        x = s * L.bore_x[0]
        throat = [[(x + r * math.cos(a), yy + r * math.sin(a), z) for a in (math.tau * k / 32 for k in range(32))] for z, yy, r in ((z0 - 0.1, L.primary[0], L.bore_r[0]), (2.5, L.primary[0], L.bore_r[0]), (2.85, L.horn_y - 0.02, 0.58))]
        cuts.append(Solid.loft(throat))
        cuts.append(_well(L, s, 0.0, L.well_z, top + 0.2))
        cuts.append(_well(L, s, -0.06, z0 - 0.2, top))
        cuts.append(Solid.cyl(0.1, 3.4, L.vent_top + 0.2, 10).move(s * L.vent_x, L.vent_y, 0.0))
    for x, y, z in L.horn_screws:
        cuts.append(Solid.cyl(0.1, z0 - 0.2, 4.0, 8).move(x, y, 0.0))
        cuts.append(Solid.cyl(0.22, z, 4.0, 16).move(x, y, 0.0))
    cuts.append(Solid.block(1.6, 1.96, 0.4, 1.5, 2.56, top + 0.2))  # room for the air valve's lever
    cuts.append(xcyl(0.075, -2.6, 2.2, *L.air_shaft, 10))
    cuts.append(xcyl(0.08, -1.8, 1.8, *L.choke_shaft, 10))
    cuts.append(Solid.cyl(wd / 2.0, 2.6, wz + 0.2, 16).move(L.damper_x - 0.02, wy, 0.0))
    cuts.append(Solid.cyl(0.12, z0 - 0.2, 3.0, 12).move(px, py, 0.0))  # pump stem
    cuts.append(Solid.cyl(0.09, z0 - 0.2, 4.3, 10).move(tx, ty, 0.0))  # power valve's piston
    cuts.append(Solid.cyl(0.2, z0 - 0.2, 3.1, 14).move(tx, ty, 0.0))
    cuts.append(Solid.cyl(0.15, z0 - 0.2, 2.8, 12).move(0.86, -2.95, 0.0))  # bowl vent
    cuts.append(Solid.cyl(0.11, 2.8, top + 0.2, 10).move(-2.44, L.choke_top.y, 0.0))  # choke rod
    cuts.append(cyl_between(L.inlet + L.inlet_dir * 0.1, L.inlet - L.inlet_dir * 0.6, 0.2, 14))
    cuts.append(xcyl(0.06, -1.9, -1.5, L.seat_y, 3.0, 8))
    body.cut(*cuts)

    # ---- boosters, the clean air tube, the float's hangers
    extras = []
    for x, y, k in _bores(L):
        x = math.copysign(L.well_x, x) if k else x
        z = L.boost_z
        ring = Solid.tube(L.boost_r, L.boost_r - 0.07, z[0], z[1], 24)
        bar = Solid.block(-0.1, 0.1, 0.2, 0.9, 2.2, 2.42) if k == 0 else Solid.block(-0.1, 0.1, -0.95, -0.2, 2.22, 2.46)
        extras += [ring.move(x, y, 0.0), bar.move(x, y, 0.0)]
    cx, cy, cz = L.clean_air
    extras += [ycyl(0.1, 2.2, cy, cx, 2.74, 12), ycyl(0.125, cy - 0.16, cy - 0.06, cx, 2.74, 12)]
    for s in SIDES:
        hanger = Solid.block(s * 0.86 - 0.06, s * 0.86 + 0.06, L.float_y - 0.1, L.float_y + 0.1, L.float_z - 0.1, z0 + 0.02)
        extras.append(hanger.cut(xcyl(0.045, -2.0, 2.0, L.float_y, L.float_z, 8)))
    return body.join(*extras)


# --------------------------------------------------------------------------- gaskets


def horn_gasket(L):
    z0, z1 = L.joint_high, L.horn_z
    yc = (L.bowl_front - 1.3) / 2.0
    sheet = slab(L.bowl_x - 0.02, -1.75, L.rear - 0.02, 0.85, z0, z1)
    sheet.fuse(Solid.prism(rrect(2.0 * L.bowl_x - 0.04, -1.32 - L.bowl_front, 0.85, 5, centre=(0.0, yc)), z0, z1))
    cuts = [Solid.prism(rrect(2.0 * L.bowl_x - 0.4, 1.95, 0.55, 5, centre=(0.0, L.bowl_front + 1.17)), z0 - 0.1, z1 + 0.1)]
    for x, y, k in _bores(L):
        cuts.append(Solid.cyl(L.bore_r[0], z0 - 0.1, z1 + 0.1, 28).move(x, y, 0.0) if k == 0 else _well(L, math.copysign(1.0, x), 0.0, z0 - 0.1, z1 + 0.1))
    for x, y, _z in L.horn_screws:
        cuts.append(Solid.cyl(0.11, z0 - 0.1, z1 + 0.1, 8).move(x, y, 0.0))
    return sheet.cut(*cuts)


def flange_gasket(L):
    z0, z1 = L.joint_low, L.body_z[0]
    sheet = slab(2.03, -2.56, 2.1, 0.6, z0, z1)
    cuts = [Solid.cyl(L.bore_r[k], z0 - 0.1, z1 + 0.1, 28).move(x, y, 0.0) for x, y, k in _bores(L)]
    cuts += [Solid.cyl(0.11, z0 - 0.1, z1 + 0.1, 8).move(x, y, 0.0) for x, y in L.base_screws]
    return sheet.cut(*cuts)


# --------------------------------------------------------------------------- build


def build(b, L):
    up, down = (0.0, 0.0, 1.0), (0.0, 0.0, -1.0)
    build_part(b, L, "eng.carb.throttle_body", throttle_body(L))
    build_part(b, L, "eng.carb.flange_gasket", flange_gasket(L))
    build_part(b, L, "eng.carb.main_body", main_body(L))
    build_part(b, L, "eng.carb.air_horn_gasket", horn_gasket(L))
    build_part(b, L, "eng.carb.air_horn", air_horn(L))
    short, long_one = screw_mesh(0.19, 0.6, washer=True), screw_mesh(0.19, 1.0, washer=True)
    places = [((x, y, z), up, short) for x, y, z in L.horn_screws]
    places[-1] = (places[-1][0], up, long_one)
    build_screws(b, L, "eng.carb.air_horn.screw", "Air horn screw", short, places)
    base = screw_mesh(0.19, 1.0, washer=True)
    build_screws(b, L, "eng.carb.throttle_body.screw", "Throttle body screw", base, [((x, y, 0.22), down) for x, y in L.base_screws])
    nut = fasteners.nut_mesh("5/16", style="lock", across_flats_in=0.5, finish="zinc_plated")
    heights = {-1: L.ear_t, 1: 0.5}
    spots = [(1, -1), (-1, -1), (1, 1), (-1, 1)]  # left front, right front, left rear, right rear
    b.fasteners("eng.carb.nut", "Carburetor nut", nut, [(tuple(L.p(sx * L.stud_x, sy * L.stud_y, heights[sy])), tuple(L.d(up))) for sx, sy in spots])
