"""BorgWarner 13-45 transfer case: front half, rear cover, output yokes, plugs, switch, breather, skid plate and shift linkage."""

import math

from f150 import fasteners
from f150.shapes import xcyl, xprism, ycyl, yprism, yrevolve, ytube
from f150.solid import Solid, fillet_path, lugs

from ..common import bearings, kit
from . import np435_case
from .parts import band2d, fixed_yoke, frame, perimeter_points

# Sizes the sources do not print, drawn like this (see docs/VEHICLE_SPEC.md).
DRAWN = {
    "cover_bolt": ("3/8", 1.25),
    "adapter_bolt": ("3/8", 1.25),  # the adapter's holes are printed as 3/8 in
    "yoke_nut": "3/4",
    "plug_thread_d": 0.675,  # drawn as 3/8 in pipe plugs
    "plug_drive": "square_socket",
    "switch_hex": 0.875,
    "breather_thread_d": 0.405,
}


def hull(L, r_up, r_low):
    """Outline in (X, Z) that wraps a circle round each shaft."""
    return lugs([(0.0, 0.0, r_up), (L.lower[0], L.lower[1], r_low)], 0.0, 14)


def cover_bolt_points(L):
    inset = L.tc_flange_w / 2.0
    return perimeter_points(hull(L, L.upper_r + inset, L.lower_r + inset), 12, 0.5)


def plug_seats(L):
    lx, lz = L.lower
    y = L.lower_rear + 0.08
    return {
        "drain": ((lx, y, lz - 2.45), (0.0, 1.0, 0.0)),
        "level": ((lx + 2.2, y, lz + 0.9), (0.0, 1.0, 0.0)),
        "switch": ((3.9, y, 0.6), (0.0, 1.0, 0.0)),
    }


def breather_seat(L):
    return (0.0, L.t0 + 2.6, L.upper_r + 0.10), (0.0, 0.0, 1.0)


def case(L):
    t0, ts = L.t0, L.ts
    lx, lz = L.lower
    rx, rz = L.tc_rail
    w = L.tc_wall
    fb = L.tc_front_bearing
    seat, _ = breather_seat(L)
    body = yrevolve([(3.75, t0), (3.75, t0 + 0.5), (L.upper_r, t0 + 1.6), (L.upper_r, ts)], segments=56)
    body.fuse(
        yprism(hull(L, L.upper_r, L.lower_r), L.lower_front, ts),
        yprism(hull(L, L.upper_r + L.tc_flange_w, L.lower_r + L.tc_flange_w), ts - L.tc_flange_t, ts),
        ycyl(1.75, L.lower_front - 0.55, L.lower_front + 0.1, lx, lz, 32, chamfer=0.08),
        xcyl(0.62, 4.5, 5.55, L.cam_y, L.cam_z, 20),
        Solid.cyl(0.45, L.upper_r - 0.2, seat[2], 16).move(seat[0], seat[1], 0.0),
    )
    cavity = yrevolve([(3.14, t0 + 0.9), (3.14, t0 + 2.5), (L.upper_r - w, t0 + 2.8), (L.upper_r - w, ts + 0.1)], segments=56)
    cavity.fuse(yprism(hull(L, L.upper_r - w, L.lower_r - w), L.lower_front + 0.35, ts + 0.1))
    body.cut(cavity)
    by = L.tc_front_bearing_y
    body.fuse(ycyl(fb["od"] / 2.0 + 0.4, L.lower_front + 0.3, by + fb["w"] / 2.0 + 0.05, lx, lz, 32))
    cuts = [
        ycyl(1.07, t0 - 0.1, t0 + 1.0, segments=32),
        ycyl(1.32, t0 - 0.1, t0 + 0.34, segments=32),
        ycyl(fb["od"] / 2.0, by - fb["w"] / 2.0, by + fb["w"] / 2.0 + 0.2, lx, lz, 32),
        ycyl(1.25, L.lower_front - 0.7, by, lx, lz, 32),
        ycyl(0.3125, L.tc_rail_y[0] - 0.05, L.lower_front + 0.5, rx, rz, 16),
        xcyl(0.275, 3.5, 6.0, L.cam_y, L.cam_z, 14),
        Solid.cyl(L_breather_r(), L.upper_r - 0.5, seat[2] + 0.1, 10).move(seat[0], seat[1], 0.0),
    ]
    for x, z in np435_case.adapter_bolt_points(L):
        cuts.append(ycyl(0.16, t0 - 0.1, t0 + 0.78, x, z, 10))
    for x, z in cover_bolt_points(L):
        cuts.append(ycyl(0.16, ts - L.tc_flange_t - 0.1, ts + 0.1, x, z, 10))
    body.cut(*cuts)
    steel = bearings.ball(fb["bore"], fb["od"], fb["w"], balls=9).rot("x", -90).move(lx, by, lz)
    steel.join(
        bearings.seal(2.50, 2.0 * L.yoke_hub_r, 0.4).rot("x", -90).move(lx, L.lower_front - 0.25, lz),
        bearings.seal(2.64, 2.10, 0.3).rot("x", -90).move(0.0, t0 + 0.17, 0.0),
        ytube(1.07, 1.05, t0 + 0.36, t0 + 0.9, segments=32),  # input shaft bushing
        ycyl(0.19, ts - 0.3, ts + 0.3, *cover_bolt_points(L)[0], 10).move(0.9, 0.0, 0.35),  # dowel
    )
    return body.join(steel, material=1)


def L_breather_r():
    return DRAWN["breather_thread_d"] / 2.0 + 0.004


def cover(L):
    t0, ts = L.t0, L.ts
    lx, lz = L.lower
    rx, rz = L.tc_rail
    w = L.tc_wall
    rb = L.tc_rear_bearing
    back = L.lower_rear
    body = yprism(hull(L, L.upper_r, L.lower_r), ts, back)
    bosses = [Solid.cyl(0.62, -0.25, 0.08, 20).rot("x", -90).move(p[0], back, p[2]) for p, _ in plug_seats(L).values()]
    body.fuse(
        yprism(hull(L, L.upper_r + L.tc_flange_w, L.lower_r + L.tc_flange_w), ts, ts + L.tc_flange_t),
        yrevolve([(2.9, back - 0.1), (2.7, t0 + 8.5), (2.1, t0 + 9.3), (2.0, t0 + 10.3), (1.75, t0 + 10.6), (1.75, L.cover_rear)], segments=48),
        xcyl(0.78, 0.8, 2.95, L.speedo_y, L.speedo_z, 20),
        *bosses,
    )
    cavity = yprism(hull(L, L.upper_r - w, L.lower_r - w), ts - 0.1, back - w)
    by = L.tc_rear_bearing_y
    cavity.fuse(
        yrevolve(
            [(2.3, ts + 0.5), (2.3, t0 + 8.4), (1.75, t0 + 8.5), (1.75, by - rb["w"] / 2.0), (rb["od"] / 2.0, by - rb["w"] / 2.0), (rb["od"] / 2.0, by + rb["w"] / 2.0 + 0.02), (1.35, by + rb["w"] / 2.0 + 0.02), (1.35, L.cover_rear + 0.1)],
            segments=40,
        )
    )
    body.cut(cavity)
    ny = L.tc_needle_y
    body.fuse(ycyl(1.25, ny - 0.38, back - w + 0.05, lx, lz, 28), ycyl(0.62, t0 + 7.66, back - w + 0.05, rx, rz, 20))
    cuts = [
        ycyl(0.80, ny - 0.5, ny + 0.32, lx, lz, 24),
        ycyl(0.3125, t0 + 7.0, L.tc_rail_y[1] + 0.03, rx, rz, 16),
        xcyl(L.speedo_bore_r, 0.2, 3.5, L.speedo_y, L.speedo_z, 16),
    ]
    for key, (p, _) in plug_seats(L).items():
        r = 0.27 if key == "switch" else DRAWN["plug_thread_d"] / 2.0 + 0.004
        cuts.append(ycyl(r, back - w - 0.1, p[1] + 0.1, p[0], p[2], 14))
    for x, z in cover_bolt_points(L):
        cuts.append(ycyl(0.20, ts - 0.1, ts + L.tc_flange_t + 0.1, x, z, 10))
    body.cut(*cuts)
    steel = bearings.ball(rb["bore"], rb["od"], rb["w"], balls=9).rot("x", -90).move(0.0, by, 0.0)
    steel.join(
        bearings.needle(1.60, 1.20, 0.6).rot("x", -90).move(lx, ny, lz),
        bearings.seal(2.70, 2.0 * L.yoke_hub_r, 0.4).rot("x", 90).move(0.0, L.cover_rear - 0.25, 0.0),
    )
    return body.join(steel, material=1)


def switch_solid():
    metal = fasteners._crowned_hex(DRAWN["switch_hex"], 0.0, 0.26)
    metal.join(Solid.cyl(0.265, -0.40, 0.0, 14, chamfer=0.03))
    body = Solid.cyl(0.36, 0.26, 0.95, 20, chamfer=0.04)
    return metal.join(body, material=1)


def breather_solid():
    r = DRAWN["breather_thread_d"] / 2.0
    solid = Solid.cyl(r, -0.35, 0.0, 12).join(fasteners._crowned_hex(0.5625, 0.0, 0.2))
    barb = Solid.revolve([(0.10, 0.2), (0.16, 0.2), (0.16, 0.35), (0.19, 0.38), (0.14, 0.62), (0.19, 0.65), (0.13, 0.9), (0.10, 0.9)], 12, closed=True)
    return solid.join(barb)


def skid_plate(L):
    """Stamped plate under the transfer case, with turned-up edges."""
    lx, lz = L.lower
    z = lz - L.lower_r - L.tc_flange_w - 0.35
    t = 0.14
    x0, x1 = -3.5, lx + 5.2
    y0, y1 = L.t0 - 0.5, L.lower_rear + 1.2
    plate = Solid.block(x0, x1, y0, y1, z - t, z, chamfer=0.03)
    for x in (x0, x1 - t):
        plate.join(Solid.block(x, x + t, y0, y1, z, z + 1.3))
    for y in (y0 + 2.2, (y0 + y1) / 2.0, y1 - 2.2):
        plate.join(Solid.block(x0 + 0.8, x1 - 0.8, y - 0.35, y + 0.35, z, z + 0.12, chamfer=0.05))
    return plate


def lever_pivot(L):
    return (5.75, L.c1 - 2.0, 2.6)


def shift_lever(L):
    """Floor lever for the transfer case, on a bracket at the left side of the transmission."""
    px, py, pz = lever_pivot(L)
    top = pz + 18.0
    path = fillet_path([(px, py, pz - 1.7), (px, py, pz + 5.0), (px + 0.9, py + 2.5, pz + 12.0), (px + 0.9, py + 2.5, top - 1.5)], 2.0, 6)
    lever = Solid.pipe(path, 0.26, 12)
    lever.join(
        xcyl(0.22, L.case_w / 2.0 + 0.01, px + 0.35, py, pz, 12),  # pivot pin
        Solid.block(L.case_w / 2.0 + 0.005, L.case_w / 2.0 + 0.16, py - 0.9, py + 0.9, pz - 1.0, pz + 0.9, chamfer=0.03),  # bracket on the case
        xcyl(0.13, px - 0.28, px + 0.3, py, pz - 1.6, 8),
    )
    knob = Solid.sphere(0.85, 18, 10).scale(1.0, 1.0, 1.1).move(px + 0.9, py + 2.5, top - 0.9)
    return lever.join(knob, material=1)


def shift_link(L):
    px, py, pz = lever_pivot(L)
    a = (px - 0.45, py, pz - 1.6)
    bx, by, bz = L.cam_pin
    path = fillet_path([a, (a[0], a[1] + 0.9, a[2]), (bx, by - 1.2, bz), (bx, by, bz)], 0.5, 4)
    return Solid.pipe(path, 0.16, 10)


def build(b, L):
    t0, ts = L.t0, L.ts
    lx, lz = L.lower
    two = ["aluminum_cast", "steel_machined"]

    b.part("tcase.case", case(L), origin=(0.0, t0, 0.0), material=two)
    gasket = ytube(L.adapter_flange_r, 1.4, t0 - L.gasket_t, t0, segments=48)
    gasket.cut(*[ycyl(0.20, t0 - 0.2, t0 + 0.2, x, z, 10) for x, z in np435_case.adapter_bolt_points(L)])
    b.part("tcase.adapter_gasket", gasket, origin=(0.0, t0, 0.0))
    bolt = fasteners.bolt_mesh(*DRAWN["adapter_bolt"], head="hex")
    seat = t0 - L.gasket_t - L.adapter_flange_t
    b.fasteners("tcase.case.adapter_bolt", "Adapter to transfer case bolt", bolt, [((x, seat, z), (0.0, -1.0, 0.0)) for x, z in np435_case.adapter_bolt_points(L)])

    b.part("tcase.cover", cover(L), origin=(0.0, ts, 0.0), material=two)
    bolt = fasteners.bolt_mesh(*DRAWN["cover_bolt"], head="flange")
    b.fasteners("tcase.cover.bolt", "Case cover bolt", bolt, [((x, ts + L.tc_flange_t, z), (0.0, 1.0, 0.0)) for x, z in cover_bolt_points(L)])

    seats = plug_seats(L)
    plug = kit.plug_mesh_solid(DRAWN["plug_thread_d"], 0.36, drive=DRAWN["plug_drive"]).mesh("tcase_pipe_plug")
    b.part("tcase.drain_plug", plug, at=seats["drain"][0], aim=seats["drain"][1])
    b.part("tcase.level_plug", plug, at=seats["level"][0], aim=seats["level"][1])
    b.part("tcase.switch_4wd", switch_solid(), at=seats["switch"][0], aim=seats["switch"][1], material=["zinc_plated", "plastic_black"])
    seat, out = breather_seat(L)
    b.part("tcase.breather", breather_solid(), at=seat, aim=out)

    nut = fasteners.nut_mesh(DRAWN["yoke_nut"], style="washer")
    seat_in = -L.yoke_depth + L.yoke_base
    # Each yoke's caps lie across the truck; the driveshaft's own yoke is a quarter turn from them.
    rear = fixed_yoke(L, L.cap_d, 0.76).transform(frame((1.0, 0.0, 0.0), (0.0, 0.0, -1.0), (0.0, 1.0, 0.0), L.rear_joint))
    b.part("tcase.rear_yoke", rear, origin=tuple(L.rear_joint))
    b.fasteners("tcase.rear_yoke.nut", "Rear output yoke nut", nut, [((0.0, L.rear_joint.y + seat_in, 0.0), (0.0, 1.0, 0.0))])
    front = fixed_yoke(L, L.cap_d_large, 0.76).transform(frame((1.0, 0.0, 0.0), (0.0, 0.0, 1.0), (0.0, -1.0, 0.0), L.front_joint))
    b.part("tcase.front_yoke", front, origin=tuple(L.front_joint))
    b.fasteners("tcase.front_yoke.nut", "Front output yoke nut", nut, [((lx, L.front_joint.y - seat_in, lz), (0.0, -1.0, 0.0))])

    b.part("tcase.skid_plate", skid_plate(L))
    px, py, pz = lever_pivot(L)
    b.part("tcase.shift_lever", shift_lever(L), origin=(px, py, pz), material=["steel_machined", "plastic_black"])
    b.part("tcase.shift_link", shift_link(L))
