"""NP435 gear train: input shaft, output shaft and its gears and synchronizers, countershaft cluster, reverse idler."""

import math

from f150.shapes import ycyl, yrevolve, ytube
from f150.solid import Solid

from ..common import bearings, gears
from .parts import bore_y, ring_gear_y, thrust_bearing, ygear

TAU = math.tau
CLUTCH_TIP, CLUTCH_ROOT = 1.70, 1.58  # second-speed clutch teeth
DOWN = (0.0, -1.0)
UP = (0.0, 1.0)


def _toward(a, b):
    return (b[0] - a[0], b[1] - a[1])


def input_shaft(L):
    """Input shaft with its gear and clutch teeth, and the tapered bearing on it."""
    c0 = L.c0
    g = L.g_input
    y_g0, y_g1 = L.y_input_gear
    by = L.input_bearing_y
    bw = L.input_bearing["w"]
    seat_r = L.input_bearing["bore"] / 2.0
    pilot_end = L.input_tip + L.pilot_len
    body = yrevolve(
        [
            (L.pilot_r - 0.04, L.input_tip),
            (L.pilot_r, L.input_tip + 0.04),
            (L.pilot_r, pilot_end),
            (L.spline_r - 0.09, pilot_end + 0.08),
            (L.spline_r - 0.09, L.hub_y[1] + 1.25),
            (0.52, L.hub_y[1] + 1.35),
            (0.52, c0 - 0.75),
            (0.62, c0 - 0.70),
            (0.62, by - bw / 2.0 - 0.02),
            (seat_r, by - bw / 2.0),
            (seat_r, y_g0),
            (g.root_r, y_g0),
            (g.root_r, y_g1),
            (1.20, y_g1),
            (1.26, L.y_input_clutch[1]),
            (1.05, L.input_end),
        ],
        segments=40,
    )
    bore_r = L.roller_circle + L.roller_r
    body.cut(ycyl(bore_r, L.out_tip - 0.03, L.input_end + 0.1, segments=28))
    spline = gears.spline(2.0 * L.spline_r, L.hub_y[1] + 1.2 - (pilot_end + 0.1), L.input_splines, depth=0.10).rot("x", -90).move(0.0, pilot_end + 0.1, 0.0)
    teeth = ygear(g, y_g0, y_g1, toward=DOWN, tooth=True, y_ref=y_g0)
    bore_y(teeth, g.root_r - 0.02, y_g0, y_g1)
    clutch = ring_gear_y(L.clutch_teeth_in, 1.30, 1.16, L.y_input_clutch[0], L.y_input_clutch[0] + 0.24)
    bore_y(clutch, 1.14, *L.y_input_clutch)
    bearing = bearings.tapered(L.input_bearing["bore"], L.input_bearing["od"], bw, rollers=17).rot("x", 90).move(0.0, by, 0.0)
    return body.join(spline, teeth, clutch, bearing)


def pilot_rollers(L):
    solid = None
    y0 = L.input_end - 0.02 - L.roller_len
    for i in range(14):
        a = TAU * i / 14
        roller = ycyl(L.roller_r, y0, y0 + L.roller_len, L.roller_circle * math.cos(a), L.roller_circle * math.sin(a), 8)
        solid = roller if solid is None else solid.join(roller)
    return solid


def output_shaft(L):
    """Stepped and splined output shaft, front pilot to the transfer case splines."""
    c0 = L.c0
    journal_r = L.roller_circle - L.roller_r
    hub0, hub1 = L.y_thrust[1], L.y_sync34[1] + 0.05
    y2 = L.y_second[0] - 0.04
    slide0, slide1 = L.y_second[1] + 0.02, L.y_spacer[0] - 0.02
    brg = L.rear_bearing
    brg1 = L.rear_bearing_y + brg["w"] / 2.0 + 0.12
    spl0 = L.t0 - 0.60
    body = yrevolve(
        [
            (journal_r - 0.03, L.out_tip),
            (journal_r, L.out_tip + 0.03),
            (journal_r, hub0 - 0.02),
            (0.70, hub0),
            (0.70, hub1),
            (0.9375, hub1),
            (0.9375, y2),
            (L.second_bore_r, y2),
            (L.second_bore_r, slide0),
            (0.86, slide0),
            (0.86, slide1),
            (L.spacer_r[0] - 0.005, slide1),
            (L.spacer_r[0] - 0.005, L.y_spacer[1]),
            (brg["bore"] / 2.0, L.y_spacer[1]),
            (brg["bore"] / 2.0, brg1),
            (0.74, brg1 + 0.05),
            (0.74, spl0 - 0.2),
            (L.out_spline_r - 0.07, spl0 - 0.05),
            (L.out_spline_r - 0.07, L.out_end - 0.05),
            (L.out_spline_r - 0.12, L.out_end),
        ],
        segments=40,
    )
    hub_spline = gears.spline(1.60, hub1 - hub0 - 0.04, 35, depth=0.06).rot("x", -90).move(0.0, hub0 + 0.02, 0.0)
    slide_spline = gears.spline(2.0, slide1 - slide0 - 0.02, 10, depth=0.14).rot("x", -90).move(0.0, slide0 + 0.01, 0.0)
    out_spline = gears.spline(2.0 * L.out_spline_r, L.out_end - spl0 - 0.08, L.out_splines, depth=0.07).rot("x", -90).move(0.0, spl0, 0.0)
    return body.join(hub_spline, slide_spline, out_spline)


def sync_34(L):
    """Pin-type third and fourth synchronizer: hub, sleeve with its fork groove, stop rings and pins."""
    yc = L.fork34_y
    hub = ring_gear_y(L.sync_teeth, 1.55, 1.36, yc - 0.42, yc + 0.42)
    hub.cut(gears.spline(1.61, 1.2, 35, depth=0.06).rot("x", -90).move(0.0, yc - 0.6, 0.0))
    r = L.sync_sleeve_r
    sleeve = yrevolve(
        [
            (1.57, yc - 0.36),
            (1.95, yc - 0.36),
            (1.95, yc - 0.31),
            (r, yc - 0.31),
            (r, yc - 0.14),
            (r - 0.34, yc - 0.14),
            (r - 0.34, yc + 0.14),
            (r, yc + 0.14),
            (r, yc + 0.31),
            (1.95, yc + 0.31),
            (1.95, yc + 0.36),
            (1.57, yc + 0.36),
        ],
        segments=48,
        closed=True,
    )
    steel = hub.join(sleeve)
    for i in range(3):
        a = TAU * i / 3 + 0.5
        steel.join(ycyl(0.11, yc - 0.52, yc + 0.52, 2.12 * math.cos(a), 2.12 * math.sin(a), 10))
    for sy in (-1.0, 1.0):
        y0 = yc + sy * 0.46
        steel.join(ytube(L.sync_ring_r, 1.97, min(y0, y0 + sy * 0.08), max(y0, y0 + sy * 0.08), segments=40))
    brass = None
    w = L.sync_stop_w
    for y0, y1, wide_front in ((L.y_input_clutch[0] + 0.04, L.y_input_clutch[0] + 0.04 + w, False), (L.y_third[0] + 0.46 - w, L.y_third[0] + 0.46, True)):
        # an internal cone that grips the gear's cone; the wide end faces the sleeve
        a, c = (1.36, 1.44) if not wide_front else (1.62, 1.56)
        ring = yrevolve([(a, y0), (2.22, y0), (2.22, y1), (c, y1)], segments=40, closed=True)
        t0 = (y1 - 0.2) if not wide_front else y0
        ring.join(bore_y(ring_gear_y(L.sync_teeth, 2.32, 2.2, t0, t0 + 0.2), 2.18, t0, t0 + 0.2))
        brass = ring if brass is None else brass.join(ring)
    return steel.join(brass, material=1)


def gear_3rd(L):
    g = L.g_third
    y0, y1 = L.y_third
    t0, t1 = L.y_third_teeth
    body = yrevolve([(0.9375, y0), (1.50, y0), (1.56, y0 + 0.50), (g.root_r, t0), (g.root_r, t1), (1.45, t1), (1.45, y1), (0.9375, y1)], segments=40, closed=True)
    teeth = ygear(g, t0, t1, toward=DOWN, tooth=True, y_ref=t0)
    bore_y(teeth, g.root_r - 0.02, t0, t1)
    clutch = ring_gear_y(L.sync_teeth, 1.60, 1.48, y0 + 0.46, t0 - 0.02)
    bore_y(clutch, 1.46, y0, t0)
    return body.join(teeth, clutch)


def gear_2nd(L):
    g = L.g_second
    y0, y1 = L.y_second
    t0, t1 = L.y_second_teeth
    r = L.second_bore_r
    body = yrevolve([(r, y0), (g.root_r, y0), (g.root_r, t1), (1.58, t1), (1.58, t1 + 0.09), (1.22, t1 + 0.09), (1.28, y1 - 0.02), (1.20, y1), (r, y1)], segments=40, closed=True)
    teeth = ygear(g, t0, t1, toward=DOWN, tooth=True, y_ref=t0)
    bore_y(teeth, g.root_r - 0.02, t0, t1)
    clutch = ring_gear_y(L.clutch_teeth_2, CLUTCH_TIP, CLUTCH_ROOT, t1, t1 + 0.09)
    bore_y(clutch, CLUTCH_ROOT - 0.02, t1, t1 + 0.09)
    return body.join(teeth, clutch)


def sync_2nd(L):
    """Brass blocking ring that rides on the second-speed gear's cone."""
    y0, y1 = L.y_sync2
    ring = yrevolve([(1.24, y0), (CLUTCH_ROOT, y0), (CLUTCH_ROOT, y1), (1.30, y1)], segments=40, closed=True)
    teeth = ring_gear_y(L.clutch_teeth_2, CLUTCH_TIP, CLUTCH_ROOT, y1 - 0.14, y1)
    bore_y(teeth, CLUTCH_ROOT - 0.02, y0, y1)
    return ring.join(teeth)


def gear_1st(L):
    """First and reverse sliding gear: spur teeth, a hub with the fork groove and the clutch teeth for second."""
    g = L.g_first
    h0, h1 = L.y_slide_hub
    t0, t1 = L.y_slide
    hub = yrevolve(
        [(CLUTCH_TIP + 0.04, h0), (2.25, h0), (2.25, h0 + 0.08), (1.95, h0 + 0.08), (1.95, h1 - 0.07), (2.25, h1 - 0.07), (2.25, h1), (g.root_r, h1), (g.root_r, t1), (1.45, t1), (1.45, t1 + 0.18), (1.02, t1 + 0.18), (1.02, t0 + 0.02), (CLUTCH_TIP + 0.04, t0 + 0.02)],
        segments=48,
        closed=True,
    )
    hub.cut(gears.spline(2.02, 1.4, 10, depth=0.14).rot("x", -90).move(0.0, t0 - 0.1, 0.0))
    teeth = ygear(g, t0, t1, toward=DOWN, tooth=True)
    bore_y(teeth, g.root_r - 0.02, t0, t1)
    # internal clutch teeth that slide over the second-speed gear's teeth
    inner = ytube(CLUTCH_TIP + 0.05, CLUTCH_ROOT - 0.08, h0, h0 + 0.33, segments=40)
    inner.cut(ring_gear_y(L.clutch_teeth_2, CLUTCH_TIP + 0.02, CLUTCH_ROOT + 0.02, h0 - 0.1, h0 + 0.5))
    return hub.join(teeth, inner)


def cluster(L):
    """Countershaft cluster gear with its two roller bearings."""
    c0 = L.c0
    y0, y1 = L.cluster_y
    cx, cz = L.counter
    fb, rb = L.cf_bearing, L.cr_bearing
    d0, d1 = L.y_drive
    t30, t31 = L.y_third_teeth
    t20, t21 = L.y_second_teeth
    f0, f1 = L.y_c_first
    journal1 = L.cr_bearing_y + rb["w"] / 2.0
    body = yrevolve(
        [
            (fb["bore"] / 2.0 - 0.03, y0),
            (fb["bore"] / 2.0, y0 + 0.03),
            (fb["bore"] / 2.0, d0 - 0.02),
            (1.35, d0 - 0.02),
            (1.35, d0),
            (L.g_drive.root_r, d0),
            (L.g_drive.root_r, d1),
            (1.30, d1),
            (0.98, d1 + 0.35),
            (0.98, t30 - 0.2),
            (L.g_c_third.root_r, t30),
            (L.g_c_third.root_r, t31),
            (L.g_c_second.root_r, t20),
            (L.g_c_second.root_r, t21),
            (0.95, t21 + 0.2),
            (0.95, f0),
            (rb["bore"] / 2.0, f1),
            (rb["bore"] / 2.0, journal1),
            (0.62, journal1),
            (0.62, y1),
        ],
        cx,
        cz,
        segments=40,
    )
    # the drive gear's web is dished between the hub and the rim
    parts = [
        ygear(L.g_drive, d0, d1, cx, cz, toward=UP, tooth=False, y_ref=L.y_input_gear[0]),
        ygear(L.g_c_third, t30, t31, cx, cz, toward=UP, tooth=False, y_ref=t30),
        ygear(L.g_c_second, t20, t21, cx, cz, toward=UP, tooth=False, y_ref=t20),
        ygear(L.g_c_first, f0, f1, cx, cz, toward=UP, tooth=False),
        bearings.needle(fb["od"], fb["bore"], fb["w"]).rot("x", -90).move(cx, L.cf_bearing_y, cz),
        bearings.needle(rb["od"], rb["bore"], rb["w"]).rot("x", -90).move(cx, L.cr_bearing_y, cz),
    ]
    return body.join(*parts)


def idler_gear(L):
    """Reverse idler: two spur gears on one hub with the groove for the reverse fork arm."""
    ix, iz = L.idler
    h0, h1 = L.y_idler_hub
    s0, s1 = L.y_idler_small
    b0, b1 = L.y_idler_big
    bore = L.idler_bore_r
    gs, gb = L.g_idler_small, L.g_idler_big
    body = yrevolve(
        [(bore, h0), (1.02, h0), (1.02, h0 + 0.12), (0.80, h0 + 0.12), (0.80, h1 - 0.12), (1.02, h1 - 0.12), (1.02, h1), (gs.root_r, s0), (gs.root_r, s1), (1.12, s1), (1.12, b0), (gb.root_r, b0), (gb.root_r, b1), (bore, b1)],
        ix,
        iz,
        segments=36,
        closed=True,
    )
    small = ygear(gs, s0, s1, ix, iz, toward=_toward(L.idler, (0.0, 0.0)), tooth=False)
    bore_y(small, gs.root_r - 0.02, s0, s1, ix, iz)
    big = ygear(gb, b0, b1, ix, iz, toward=_toward(L.idler, L.counter), tooth=True)
    bore_y(big, gb.root_r - 0.02, b0, b1, ix, iz)
    return body.join(small, big)


def build(b, L):
    c0 = L.c0
    cx, cz = L.counter
    ix, iz = L.idler

    b.part("trans.case.input_shaft", input_shaft(L), origin=(0.0, L.input_bearing_y, 0.0))
    b.part("trans.case.pilot_rollers", pilot_rollers(L), origin=(0.0, L.input_end - 0.36, 0.0))
    b.part("trans.case.output_thrust_bearing", thrust_bearing(2.172, 1.45, 0.156, 27), at=(0.0, L.y_thrust[0], 0.0), aim=(0.0, 1.0, 0.0))
    b.part("trans.case.sync_34", sync_34(L), origin=(0.0, L.fork34_y, 0.0), material=["steel_machined", "brass"])
    b.part("trans.case.gear_3rd", gear_3rd(L), origin=(0.0, L.y_third_teeth[0], 0.0))
    b.part("trans.case.gear_2nd", gear_2nd(L), origin=(0.0, L.y_second_teeth[0], 0.0))
    b.part("trans.case.sync_2nd", sync_2nd(L), origin=(0.0, L.y_sync2[0], 0.0))
    b.part("trans.case.gear_1st", gear_1st(L), origin=(0.0, L.y_slide[0], 0.0))
    b.part("trans.case.output_shaft", output_shaft(L), origin=(0.0, L.rear_bearing_y, 0.0))
    sp = L.spacer_r
    b.part("trans.case.output_spacer", ytube(sp[1], sp[0], L.y_spacer[0], L.y_spacer[1], segments=32), origin=(0.0, L.y_spacer[0], 0.0))
    brg = L.rear_bearing
    b.part("trans.case.rear_bearing", bearings.ball(brg["bore"], brg["od"], brg["w"], balls=8, snap_ring=True), at=(0.0, L.rear_bearing_y, 0.0), aim=(0.0, 1.0, 0.0))

    b.part("trans.case.countershaft", cluster(L), origin=(cx, L.cf_bearing_y, cz))
    b.part("trans.case.counter_thrust_washer_front", bearings.ring(2.75, 1.906, 0.06), at=(cx, c0 + 1.14, cz), aim=(0.0, 1.0, 0.0))
    b.part("trans.case.counter_thrust_bearing", thrust_bearing(1.922, 1.28, 0.078, 38), at=(cx, L.cluster_y[1], cz), aim=(0.0, 1.0, 0.0))
    b.part("trans.case.counter_thrust_washer_rear", bearings.ring(1.875, 1.25, 0.031), at=(cx, L.cluster_y[1] + 0.082, cz), aim=(0.0, 1.0, 0.0))

    y0, y1 = L.idler_shaft_y
    shaft = ycyl(L.idler_shaft_r, y0, y1, ix, iz, 24, chamfer=0.03)
    # the slot the lock plate sits in, at the rear end
    shaft.cut(Solid.block(ix + 0.2, ix + 1.0, y1 - 0.14, y1 + 0.1, iz - 0.46, iz + 0.46))
    b.part("trans.case.idler_shaft", shaft, origin=(ix, y1, iz))
    b.part("trans.case.idler_gear", idler_gear(L), origin=(ix, L.y_idler_small[0], iz))
