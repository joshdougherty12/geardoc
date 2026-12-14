"""The air side: choke, air valve and its damper, idle compensator, the air cleaner's stud."""

import math

from mathutils import Matrix, Vector

from f150 import fasteners
from f150.shapes import cyl_between, hex_bar, xcyl, xprism, xtube, ycyl
from f150.solid import Solid, circle, fillet_path, lugs, rrect

from .castings import HOUSING_X, cap_ears
from .layout import build_part, build_screws
from .shapes4 import clip_mesh, coil, octagon, screw_mesh, strap


def _turned(solid, deg, axis):
    """Turn about +X round a shaft at (y, z)."""
    return solid.rot("x", deg, (0.0, *axis))


# --------------------------------------------------------------------------- choke


def choke_plate(L):
    w, length = L.choke_plate
    y, z = L.choke_shaft
    plate = Solid.prism(rrect(w, length, 0.52, 7, centre=(0.0, y)), z - 0.025, z + 0.025)
    notch = Solid.prism(circle(0.28, 20, centre=(0.0, y + length / 2.0 + 0.04)), z - 1.0, z + 1.0)
    return _turned(plate.cut(notch), L.choke_open, (y, z))


CHOKE_LEVER_X = (-1.76, -1.7)


def choke_shaft(L):
    y, z = L.choke_shaft
    shaft = xcyl(0.075, CHOKE_LEVER_X[0] - 0.04, 1.62, y, z, 12)
    lever = strap([(y, z), (L.choke_top.y, L.choke_top.z)], [0.17, 0.12], *CHOKE_LEVER_X)
    return shaft.join(lever)


def choke_rod(L):
    t, w = L.choke_top, L.choke_low
    x = -2.44
    path = [(CHOKE_LEVER_X[1] + 0.1, t.y, t.z), (CHOKE_LEVER_X[0] - 0.14, t.y, t.z), (x, t.y, 3.55), (x, t.y, 2.55), (CHOKE_X[1] + 0.12, w.y, w.z), (CHOKE_X[0] - 0.1, w.y, w.z)]
    return Solid.pipe(fillet_path(path, 0.16, 4), 0.055, 10)


CHOKE_X = (-2.98, -2.92)  # the choke lever's plate, on the housing's stub shaft
CAM_X = (-2.8, -2.72)


def choke_lever(L):
    c = (L.cap_y, L.cap_z)
    lever = strap([c, (L.choke_low.y, L.choke_low.z)], [0.2, 0.13], *CHOKE_X)
    return lever.join(xcyl(0.095, HOUSING_X[1] - 0.3, CAM_X[1] + 0.08, *c, 12))


def cam(L):
    """Stepped cam behind the choke lever, hanging low side out: the engine is warm."""
    y, z = L.cap_y, L.cap_z
    steps = [(0.42, 30.0), (0.42, -5.0), (0.5, -5.0), (0.5, -30.0), (0.58, -30.0), (0.58, -55.0), (0.66, -55.0), (0.66, -80.0), (0.3, -95.0), (0.22, -180.0), (0.22, 120.0)]
    outline = [(y + r * math.cos(math.radians(a)), z + r * math.sin(math.radians(a))) for r, a in steps]
    plate = xprism(outline[::-1], *CAM_X)
    return plate.join(xtube(0.16, 0.1, CAM_X[0] - 0.1, CAM_X[1], y, z, 14))


def choke_cap(L):
    """Bakelite cap under its stamped retainer, with the heat tube's fitting in the middle."""
    y, z, r = L.cap_y, L.cap_z, L.cap_r
    x0 = HOUSING_X[0] - 0.03
    cap = Solid.revolve([(r - 0.06, 0.0), (r - 0.06, 0.12), (r - 0.2, 0.14), (r - 0.28, 0.3), (r - 0.42, 0.36), (0.42, 0.4), (0.36, 0.46), (0.0, 0.46)], 40)
    for k in range(9):
        a = math.radians(140.0 + 10.0 * k)
        cap.join(Solid.block(-0.012, 0.012, r - 0.4, r - 0.3, 0.3, 0.4).rot("z", math.degrees(a) - 90.0))
    retainer = Solid.tube(r + 0.02, r - 0.22, 0.1, 0.17, 40)
    ears = [Solid.prism(circle(0.19, 14, centre=((r + 0.04) * math.cos(math.radians(a)), (r + 0.04) * math.sin(math.radians(a)))), 0.0, 0.17) for a in (80.0, 200.0, 320.0)]
    nut = hex_bar(0.5, 0.44, 0.74).join(Solid.tube(0.2, 0.15, 0.7, 0.82, 16))
    cap.join(retainer, *ears, material=1)
    cap.join(nut, material=2)
    # local +Z to -X, local x to y, local y to z
    turn = Matrix(((0, 0, -1, x0), (1, 0, 0, y), (0, 1, 0, z), (0, 0, 0, 1)))
    return cap.transform(turn)


def cap_gasket(L):
    ring = xtube(L.cap_r - 0.05, L.cap_r - 0.2, HOUSING_X[0] - 0.03, HOUSING_X[0], L.cap_y, L.cap_z, 36)
    return ring


def pulldown(L):
    """Vacuum piston in its little cylinder, and the lever inside the housing that the spring turns."""
    c = (L.cap_y, L.cap_z)
    x = HOUSING_X[0] + 0.28
    lever = strap([c, (-1.22, 2.08)], [0.16, 0.09], x, x + 0.05)
    lever.join(strap([c, (-0.1, 2.1)], [0.14, 0.07], x, x + 0.05), Solid.block(x - 0.2, x + 0.05, -0.14, -0.06, 2.04, 2.2))
    xp = HOUSING_X[1] - 0.28
    piston = Solid.cyl(0.14, 1.75, 2.1, 14).move(xp, -1.22, 0.0)
    return lever.join(piston, cyl_between((x + 0.02, -1.22, 2.05), (xp, -1.22, 2.05), 0.035, 8), xcyl(0.09, x, HOUSING_X[1] - 0.16, *c, 12))


# --------------------------------------------------------------------------- air valve


def air_plate(L, s):
    """Flat plate across a well, cut away at the front round the booster."""
    y, z = L.air_shaft
    x = s * L.well_x
    h = L.well_w / 2.0 - 0.09
    plate = Solid.prism(octagon(x, (y - L.air_front + y + L.air_rear) / 2.0, h, (L.air_front + L.air_rear) / 2.0, 0.44), z - 0.02, z + 0.02)
    slot = Solid.block(x - 0.36, x + 0.36, y - 2.0, y - 0.1, z - 1.0, z + 1.0)
    return plate.cut(slot)


def air_shaft(L):
    y, z = L.air_shaft
    shaft = xcyl(0.07, -2.62, 2.24, y, z, 12)
    return shaft.join(strap([(y, z), L.air_pin], [0.13, 0.09], *L.air_x))


def air_spring(L):
    """Numbered drum on the shaft's right end, with its retainer."""
    y, z = L.air_shaft
    drum = xcyl(0.3, -2.68, -2.42, y, z, 28, chamfer=0.03)
    marks = [Solid.block(-0.012, 0.012, 0.2, 0.29, -0.01, 0.015).rot("z", 24.0 * k) for k in range(15)]
    ring = marks[0].join(*marks[1:])
    ring.transform(Matrix(((0, 0, -1, -2.68), (1, 0, 0, y), (0, 1, 0, z), (0, 0, 0, 1))))
    tab = Solid.block(-2.75, -2.69, y - 0.95, y + 0.12, z - 0.1, z + 0.12)
    foot = Solid.block(-2.75, -2.3, y - 0.95, y - 0.6, z - 0.1, z - 0.04)
    return drum.join(ring, tab, foot, xcyl(0.12, -2.8, -2.66, y, z, 14))


def damper_lever(L):
    x = L.damper_x
    lever = strap([L.damper_front, L.damper_pivot, L.damper_rear], [0.1, 0.13, 0.1], x - 0.03, x + 0.03)
    return lever.join(xcyl(0.075, x - 0.26, x + 0.06, *L.damper_pivot, 10))


def damper_link(L):
    a, e = L.damper_rear, L.air_pin
    x = L.damper_x
    path = [(x - 0.07, *a), (x + 0.1, *a), (x + 0.1, *e), (L.air_x[0] - 0.06, *e)]
    return Solid.pipe(fillet_path(path, 0.08, 3), 0.045, 8)


def damper_piston(L):
    y, z = L.damper_front
    wy = L.damper_well[0]
    x = L.damper_x - 0.02
    rod = Solid.pipe(fillet_path([(x + 0.1, y, z), (x - 0.12, y, z), (x - 0.12, y, z - 0.2), (x, wy, z - 0.4), (x, wy, 2.92)], 0.08, 3), 0.04, 8)
    return rod.join(Solid.cyl(0.21, 2.76, 2.92, 16, chamfer=0.02).move(x, wy, 0.0))


# --------------------------------------------------------------------------- build


def build(b, L):
    up = (0.0, 0.0, 1.0)
    sy, sz0, sz1 = L.stud_at
    b.part("eng.carb.air_cleaner_stud", fasteners.stud("1/4", sz1 - sz0 + 0.6).move(0.0, 0.0, -0.6), at=tuple(L.p(0.0, sy, sz0)), aim=tuple(L.d(up)))

    # ---- choke
    y, z = L.choke_shaft
    build_part(b, L, "eng.carb.choke_plate", choke_plate(L), origin=(0.0, y, z))
    a = math.radians(L.choke_open)
    face = (0.0, -math.sin(a), math.cos(a))
    tiny = screw_mesh(0.112, 0.16)
    build_screws(b, L, "eng.carb.choke_plate.screw", "Choke plate screw", tiny, [((x, y + face[1] * 0.075, z + face[2] * 0.075), face) for x in (0.62, -0.62)])
    build_part(b, L, "eng.carb.choke_shaft", choke_shaft(L), origin=(0.0, y, z))
    build_part(b, L, "eng.carb.choke_link", choke_rod(L))
    out = (-1.0, 0.0, 0.0)
    clip = clip_mesh()
    build_screws(b, L, "eng.carb.choke_link.clip", "Choke rod clip", clip, [((CHOKE_LEVER_X[0] - 0.03, L.choke_top.y, L.choke_top.z), out), ((CHOKE_X[0] - 0.03, L.choke_low.y, L.choke_low.z), out)])
    c = (0.0, L.cap_y, L.cap_z)
    build_part(b, L, "eng.carb.choke_lever", choke_lever(L), origin=(CHOKE_X[0], *c[1:]))
    build_part(b, L, "eng.carb.pulldown", pulldown(L))
    build_screws(b, L, "eng.carb.choke_lever.screw", "Choke lever screw", screw_mesh(0.138, 0.3, washer=True), [((HOUSING_X[0] + 0.28, *c[1:]), out)])
    build_part(b, L, "eng.carb.fast_idle_cam", cam(L), origin=(CAM_X[0], *c[1:]))
    build_part(b, L, "eng.carb.choke_cap_gasket", cap_gasket(L))
    build_part(b, L, "eng.carb.choke_cap", choke_cap(L), material=["plastic_black", "zinc_plated", "zinc_plated"])
    build_screws(b, L, "eng.carb.choke_cap.screw", "Choke cap screw", screw_mesh(0.138, 0.4), [((HOUSING_X[0] - 0.2, ey, ez), out) for ey, ez in cap_ears(L)])

    # ---- air valve and damper
    y, z = L.air_shaft
    build_part(b, L, "eng.carb.air_valve_shaft", air_shaft(L), origin=(0.0, y, z))
    for side, s in (("rh", -1.0), ("lh", 1.0)):
        x = s * L.well_x
        build_part(b, L, f"eng.carb.air_valve_{side}", air_plate(L, s), origin=(x, y, z))
        build_screws(b, L, f"eng.carb.air_valve_{side}.screw", "Air valve screw", tiny, [((x + dx, y, z + 0.07), up) for dx in (0.4, -0.4)])
    build_part(b, L, "eng.carb.air_valve_spring", air_spring(L))
    build_screws(b, L, "eng.carb.air_valve_spring.screw", "Air valve spring retainer screw", screw_mesh(0.138, 0.3), [((-2.75, y - 0.78, z + 0.02), out)])
    build_part(b, L, "eng.carb.dampener_lever", damper_lever(L), origin=(L.damper_x, *L.damper_pivot))
    build_part(b, L, "eng.carb.dampener_link", damper_link(L), origin=(L.damper_x, *L.damper_rear))
    wy = L.damper_well[0]
    build_part(b, L, "eng.carb.dampener_piston", damper_piston(L), origin=(L.damper_x - 0.02, wy, 2.84))

    # ---- idle compensator: the strip's near end is pinned, the far end holds the valve shut
    cy, cz = L.comp_y, L.seat_z
    pad = Solid.prism(lugs([(-0.33, cy + 0.12), (0.33, cy + 0.12), (0.0, cy - 0.2)], 0.16, 4), cz, cz + 0.02)
    build_part(b, L, "eng.carb.idle_compensator_gasket", pad)
    plate = Solid.prism(lugs([(-0.33, cy + 0.12), (0.33, cy + 0.12), (0.0, cy - 0.2)], 0.15, 4), cz + 0.02, cz + 0.06)
    plate.join(Solid.block(-0.12, 0.12, cy - 1.35, cy - 0.1, cz + 0.08, cz + 0.11), Solid.cyl(0.1, cz + 0.06, cz + 0.16, 12).move(0.0, cy - 0.2, 0.0))
    plate.join(Solid.cyl(0.09, cz, cz + 0.09, 12).move(0.0, cy - 1.25, 0.0), Solid.block(-0.15, 0.15, cy - 1.42, cy - 1.3, cz + 0.05, cz + 0.2))
    build_part(b, L, "eng.carb.idle_compensator", plate)
    build_screws(b, L, "eng.carb.idle_compensator.screw", "Idle compensator screw", screw_mesh(0.138, 0.3), [((x, cy + 0.12, cz + 0.06), up) for x in (0.33, -0.33)])
