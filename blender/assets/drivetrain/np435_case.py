"""NP435 case and what bolts to it: front bearing retainer, power take-off cover, countershaft
bearing cap, idler shaft lock plate, plugs, magnet, and the adapter housing for the transfer case."""

import math

from f150 import fasteners
from f150.shapes import bolt_circle, xcyl, xprism, ycyl, yprism, yrevolve, ytube
from f150.solid import Solid, fillet_polygon, lugs, rrect

from ..common import bearings, kit

# Sizes the sources do not print, drawn like this (see docs/VEHICLE_SPEC.md).
DRAWN = {
    "pto_screw": ("3/8", 0.625),  # Ford prints 13/32 in holes in the cover
    "counter_cap_bolt": ("3/8", 0.75),  # printed: 3/8-16 x 3/4 with lock washers
    "lock_plate_bolt": ("3/8", 0.75),  # the thread is printed; the length is not
    "plug_thread_d": 1.05,  # 3/4-14 pipe thread
    "plug_drive": "square",
}

PTO_COVER_T = 0.19
CAP_PLATE = 3.1  # the countershaft cap's square flange
CAP_PLATE_T = 0.30
CAP_BOLT = 1.13  # bolt offset from the countershaft axis, each way
LOCK_PLATE = (1.125, 0.875, 0.125)
ADAPTER_LUGS = [(-2.3, 2.55), (2.3, 2.55), (-3.0, -2.0), (3.0, -2.0)]  # four ears, the lower two farther apart


def section(L, inset=0.0, top=None):
    """Case section in (X, Z): full width at the top, narrower past the power take-off pad, round at the bottom."""
    ht = L.case_w / 2.0 - inset
    hl = -L.pto_x - inset
    top = L.case_top if top is None else top
    bottom = L.case_bottom + inset
    points = [(-ht, top), (-ht, -1.0), (-hl, -1.85), (-hl, bottom), (hl, bottom), (hl, -1.85), (ht, -1.0), (ht, top)]
    low = max(1.3 - inset, 0.3)
    edge = 0.0 if inset else 0.2
    return fillet_polygon(points, [edge, 0.5, 0.4, low, low, 0.4, 0.5, edge], 5)


def pto_screw_points(L):
    """(y, z) of the six cover screws: front to rear along the top edge, then rear to front along the bottom."""
    dy, dz = L.pto_cover[0] / 2.0 - 0.45, L.pto_cover[1] / 2.0 - 0.42
    cz = L.counter[1]
    top = [(L.pto_y + k * dy, cz + dz) for k in (-1, 0, 1)]
    return top + [(L.pto_y - k * dy, cz - dz) for k in (-1, 0, 1)]


DRAIN_DIR = (-math.sqrt(0.5), 0.0, -math.sqrt(0.5))  # out through the rounded lower corner of the case


def fill_seat(L):
    """Ford's figure puts both plugs on the power take-off side: the filler above, the drain below and further forward."""
    return (L.pto_x - 0.12, L.c0 + 9.45, -3.3), (-1.0, 0.0, 0.0)


def drain_seat(L):
    r = 1.3 + 0.10  # the corner's radius plus the boss
    cx, cz = L.pto_x + 1.3, L.case_bottom + 1.3
    return (cx + DRAIN_DIR[0] * r, L.c0 + 6.0, cz + DRAIN_DIR[2] * r), DRAIN_DIR


def _along(point, direction, radius, z0, z1, segments):
    """Cylinder along ``direction`` through ``point``, from z0 to z1 measured from the point."""
    return Solid.cyl(radius, z0, z1, segments).aim(direction, point)


def cap_bolt_points(L):
    cx, cz = L.counter
    return [(cx + sx * CAP_BOLT, cz + sz * CAP_BOLT) for sx, sz in ((1, 1), (-1, 1), (-1, -1), (1, -1))]


def lock_bolt_point(L):
    return (L.idler[0] + 0.98, L.idler[1])


def case(L):
    c0, c1 = L.c0, L.c1
    ix, iz = L.idler
    cx, cz = L.counter
    w, fw, rw = L.wall, L.front_wall, L.rear_wall
    hl = -L.pto_x
    r_in = L.input_bearing["od"] / 2.0
    r_rear = L.rear_bearing["od"] / 2.0
    br, b0 = L.bulge_r, L.bulge_y0
    fill, _ = fill_seat(L)
    drain, _ = drain_seat(L)

    body = yprism(section(L), c0, c1)
    px, pz = L.pattern
    body.fuse(
        yrevolve([(br - 0.9, b0), (br, b0 + 0.9), (br, c1)], ix, iz, 40),
        # the flange that meets the clutch housing: an ear at each corner of the bolt pattern
        yprism(lugs([(sx * px, sz * pz) for sx in (-1, 1) for sz in (-1, 1)], 0.62), c0, c0 + 0.62),
        xcyl(0.85, fill[0], -hl + 0.2, fill[1], fill[2], 24),
        _along(drain, DRAIN_DIR, 0.85, -0.5, 0.0, 24),
    )
    cavity = yprism(section(L, inset=w, top=L.case_top + 1.0), c0 + fw, c1 - rw)
    cavity.fuse(yrevolve([(br - 0.9 - w * 0.6, b0 + w), (br - w, b0 + 0.9 + w * 0.4), (br - w, c1 - rw)], ix, iz, 40))
    body.cut(cavity)

    # bosses inside: bearing seats, and the web that carries the front of the idler shaft
    y0, y1 = L.idler_boss_y
    web = Solid.block(ix, ix + br - 0.1, y0, y1, iz - 0.42, iz + 0.42)
    body.fuse(
        ytube(r_in + 0.5, r_in - 0.2, c0 + fw - 0.05, c0 + 1.14, segments=40),
        ycyl(1.32, c0 + fw - 0.05, c0 + 1.14, cx, cz, 32),
        ycyl(1.62, c1 - rw - 0.12, c1 - rw + 0.05, cx, cz, 32),
        ycyl(0.82, y0, y1, ix, iz, 24),
        web,
    )

    cuts = [
        ycyl(r_in, c0 - 0.1, c0 + 1.3, segments=40),
        ycyl(r_rear, c1 - rw - 0.1, c1 + 0.1, segments=40),
        ycyl(L.cf_bearing["od"] / 2.0, c0 + 0.12, c0 + 1.3, cx, cz, 32),
        ycyl(L.cr_bearing["od"] / 2.0, c1 - rw - 0.4, c1 + 0.1, cx, cz, 32),
        ycyl(L.idler_shaft_r, c0 + 5.5, c1 + 0.1, ix, iz, 24),
        # power take-off opening in the right side
        xprism(rrect(4.3, 3.0, 0.5, 4, (L.pto_y, cz)), -hl - 0.3, -hl + w + 0.3),
        xcyl(DRAWN["plug_thread_d"] / 2.0 + 0.004, fill[0] - 0.1, -hl + w + 0.1, fill[1], fill[2], 16),
        _along(drain, DRAIN_DIR, DRAWN["plug_thread_d"] / 2.0 + 0.004, -1.0, 0.1, 16),
    ]
    for y, z in pto_screw_points(L):
        cuts.append(xcyl(0.16, -hl - 0.1, -hl + w + 0.1, y, z, 10))
    for x, z in cap_bolt_points(L):
        cuts.append(ycyl(0.16, c1 - 0.6, c1 + 0.1, x, z, 10))
    lx, lz = lock_bolt_point(L)
    cuts.append(ycyl(0.16, c1 - 0.6, c1 + 0.1, lx, lz, 10))
    return body.cut(*cuts)


def front_retainer(L):
    """Input bearing retainer: the flange that centres the transmission in the clutch housing, and the tube the release bearing slides on."""
    c0 = L.c0
    face = c0 - L.retainer_gasket_t
    f0 = face - L.retainer_flange_t
    tip = L.retainer_tip
    r_in = L.input_bearing["od"] / 2.0 - 0.01
    spigot = c0 + L.retainer_spigot
    profile = [
        (0.60, tip),
        (L.tube_r - 0.04, tip),
        (L.tube_r, tip + 0.04),
        (L.tube_r, f0 - 0.55),
        (1.30, f0 - 0.12),
        (1.30, f0),
        (L.index_r, f0),
        (L.index_r, face),
        (r_in, face),
        (r_in, spigot),
        (1.15, spigot),
        (1.15, c0 - 0.30),
        (0.66, c0 - 0.30),
        (0.66, c0 - 0.80),
        (0.60, c0 - 0.85),
    ]
    return yrevolve(profile, segments=48, closed=True)


def counter_cap(L):
    c1 = L.c1
    cx, cz = L.counter
    y0 = c1 + L.gasket_t
    plate = yprism(rrect(CAP_PLATE, CAP_PLATE, 0.45, 4, (cx, cz)), y0, y0 + CAP_PLATE_T)
    plate.fuse(ycyl(1.52, y0, L.cap_rear, cx, cz, 32, chamfer=0.08))
    cuts = [ycyl(L.cr_bearing["od"] / 2.0 + 0.005, y0 - 0.1, L.cap_floor, cx, cz, 32)]
    for x, z in cap_bolt_points(L):
        cuts.append(ycyl(0.20, y0 - 0.1, y0 + CAP_PLATE_T + 0.1, x, z, 10))
    return plate.cut(*cuts)


def counter_cap_gasket(L):
    c1 = L.c1
    cx, cz = L.counter
    plate = yprism(rrect(CAP_PLATE, CAP_PLATE, 0.45, 4, (cx, cz)), c1, c1 + L.gasket_t)
    cuts = [ycyl(L.cr_bearing["od"] / 2.0 + 0.03, c1 - 0.1, c1 + 0.2, cx, cz, 32)]
    for x, z in cap_bolt_points(L):
        cuts.append(ycyl(0.20, c1 - 0.1, c1 + 0.2, x, z, 10))
    return plate.cut(*cuts)


def pto_plate(L, x0, x1, opening):
    """Cover or gasket on the power take-off pad, between x0 and x1."""
    cz = L.counter[1]
    plate = xprism(rrect(L.pto_cover[0], L.pto_cover[1], 0.4, 4, (L.pto_y, cz)), x0, x1)
    cuts = [xcyl(0.203, x0 - 0.1, x1 + 0.1, y, z, 10) for y, z in pto_screw_points(L)]
    if opening:
        cuts.append(xprism(rrect(4.3, 3.0, 0.5, 4, (L.pto_y, cz)), x0 - 0.1, x1 + 0.1))
    return plate.cut(*cuts)


def adapter(L):
    """Adapter housing between the transmission and the transfer case: four-eared front flange, round six-bolt rear flange."""
    c1 = L.c1
    rear = L.t0 - L.gasket_t
    ft = L.adapter_flange_t
    fr = L.adapter_flange_r
    body = yprism(lugs(ADAPTER_LUGS, 0.6), c1, c1 + ft)
    body.fuse(yrevolve([(2.62, c1 + ft - 0.1), (2.45, c1 + 1.5), (2.25, rear - 2.0), (2.55, rear - ft - 0.3), (2.55, rear - ft), (fr, rear - ft), (fr, rear)], segments=48))
    body.fuse(Solid.block(-2.25, 2.25, L.support_y - 1.5, L.support_y + 1.6, L.pad_z, -1.6, chamfer=0.08))
    bore = yrevolve([(2.07, c1 - 0.1), (2.07, c1 + 0.12), (1.83, c1 + 0.12), (1.83, c1 + 0.36), (1.98, c1 + 0.8), (1.80, rear - 1.6), (1.80, rear + 0.1)], segments=40)
    holes = [ycyl(0.203, rear - ft - 0.1, rear + 0.1, x, z, 12) for x, z in adapter_bolt_points(L)]
    holes += [Solid.cyl(0.225, L.pad_z - 0.1, L.pad_z + 0.9, 10).move(x, y, 0.0) for x, y in mount_bolt_points(L)]
    return body.cut(bore, *holes)


def mount_bolt_points(L):
    """(x, y) of the three bolts that hold the rear mount bracket under the adapter."""
    y = L.support_y
    return [(-1.75, y - 0.9), (1.75, y - 0.9), (0.0, y + 1.2)]


def adapter_bolt_points(L):
    """(x, z) of the six transfer case bolts, clockwise from the top right seen from the front."""
    return [(L.adapter_bolt_r * math.sin(math.radians(30.0 + 60.0 * i)), L.adapter_bolt_r * math.cos(math.radians(30.0 + 60.0 * i))) for i in range(6)]


def build(b, L):
    c0, c1 = L.c0, L.c1
    cx, cz = L.counter
    ix, iz = L.idler
    hl = -L.pto_x

    b.part("trans.case.housing", case(L), origin=(0.0, c0 + L.case_len / 2.0, -2.0))
    b.part("trans.case.front_retainer", front_retainer(L), origin=(0.0, c0 - L.retainer_gasket_t, 0.0))
    gasket = ytube(L.index_r, L.input_bearing["od"] / 2.0 + 0.01, c0 - L.retainer_gasket_t, c0, segments=48)
    b.part("trans.case.front_retainer_gasket", gasket, origin=(0.0, c0, 0.0))

    b.part("trans.case.adapter", adapter(L), origin=(0.0, c1, 0.0))

    x_gasket = -hl - L.gasket_t
    x_cover = x_gasket - PTO_COVER_T
    b.part("trans.case.pto_gasket", pto_plate(L, x_gasket, -hl, True), origin=(-hl, L.pto_y, cz))
    b.part("trans.case.pto_cover", pto_plate(L, x_cover, x_gasket, False), origin=(x_gasket, L.pto_y, cz))
    screw = fasteners.bolt_mesh(*DRAWN["pto_screw"], head="hex")
    b.fasteners("trans.case.pto_cover.screw", "Power take-off cover screw", screw, [((x_cover, y, z), (-1.0, 0.0, 0.0)) for y, z in pto_screw_points(L)])

    b.part("trans.case.counter_cap_gasket", counter_cap_gasket(L), origin=(cx, c1, cz))
    b.part("trans.case.counter_cap", counter_cap(L), origin=(cx, c1 + L.gasket_t, cz))
    bolt = fasteners.bolt_mesh(*DRAWN["counter_cap_bolt"], head="lock")
    seat = c1 + L.gasket_t + CAP_PLATE_T
    b.fasteners("trans.case.counter_cap.bolt", "Countershaft bearing cap bolt", bolt, [((x, seat, z), (0.0, 1.0, 0.0)) for x, z in cap_bolt_points(L)])

    lw, lh, lt = LOCK_PLATE
    lx, lz = lock_bolt_point(L)
    x0 = ix + 0.22
    plate = Solid.block(x0, x0 + lw, c1, c1 + lt, iz - lh / 2.0, iz + lh / 2.0, chamfer=0.02)
    plate.cut(ycyl(0.20, c1 - 0.1, c1 + lt + 0.1, lx, lz, 10))
    b.part("trans.case.lock_plate", plate, origin=(lx, c1, lz))
    bolt = fasteners.bolt_mesh(*DRAWN["lock_plate_bolt"], head="lock")
    b.fasteners("trans.case.lock_plate.bolt", "Idler shaft lock plate bolt", bolt, [((lx, c1 + lt, lz), (0.0, 1.0, 0.0))])

    plug = kit.plug_mesh_solid(DRAWN["plug_thread_d"], 0.45, drive=DRAWN["plug_drive"]).mesh("trans_pipe_plug")
    seat, out = fill_seat(L)
    b.part("trans.case.fill_plug", plug, at=seat, aim=out)
    seat, out = drain_seat(L)
    b.part("trans.case.drain_plug", plug, at=seat, aim=out)

    b.part("trans.case.magnet", bearings.ring(1.75, 0.75, 0.25), at=(0.0, c0 + 7.55, L.case_bottom + L.wall), aim=(0.0, 0.0, 1.0))
