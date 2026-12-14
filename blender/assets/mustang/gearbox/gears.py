"""Shafts, gears, bearings and loose rollers."""

import math

from f150.shapes import ycyl, yrevolve, ytube
from f150.solid import Solid

from ...common import bearings
from .case import speedo_drive
from .shapes import TAU, bored, c_ring, local_angle, toothed, ygear

ALONG = (0.0, 1.0, 0.0)


def toward(a, b):
    return (b[0] - a[0], b[1] - a[1])


MAIN = (0.0, 0.0)


def on_main(L, g, y0, y1):
    """A gear on the mainshaft, a tooth pointing at the countershaft at its front edge."""
    return ygear(g, y0, y1, toward=toward(MAIN, L.counter), tooth=True, y_ref=y0)


def on_cluster(L, g, y0, y1, y_ref):
    """The cluster's side of the same mesh: a space pointing at the mainshaft at the same station."""
    return ygear(g, y0, y1, *L.counter, toward=toward(L.counter, MAIN), tooth=False, y_ref=y_ref)


def input_shaft(L):
    y0, y1 = L.y_input
    b0, b1 = L.in_brg["y"]
    seat = L.in_brg["bore"] / 2.0
    end = 8.18  # back of the cone
    bore = L.nose_r + 2.0 * L.pilot_roller_r + 0.003
    root = L.g_input.root_r
    r = L.spline_r
    spline_end = 2.75
    body = yrevolve(
        [
            (L.pilot_r - 0.04, L.input_tip),
            (L.pilot_r, L.input_tip + 0.04),
            (L.pilot_r, 0.45),
            (r - 0.10, 0.54),
            (r - 0.10, spline_end),
            (0.50, spline_end + 0.1),
            (0.50, L.retainer_front - 0.75),
            (0.60, L.retainer_front - 0.65),
            (0.60, b0 - 0.16),
            (seat - 0.005, b0 - 0.14),
            (seat - 0.005, y0),
            (root, y0),
            (root, y1),
            (1.40, y1),
            (1.40, 7.80),
            (L.cone["34"] + 0.10, 7.93),
            (L.cone["34"], end),
            (bore, end),
            (bore, 7.20),
            (0.0, 7.10),
        ],
        segments=40,
    )
    spline = toothed(L.input_splines, r, r - 0.10, L.spline_start, spline_end)
    teeth = bored(on_main(L, L.g_input, y0, y1), root - 0.03, y0, y1)
    n, tip, rt = L.dog["34"]
    dogs = bored(toothed(n, tip, rt, 7.78, 7.94), 1.30, 7.78, 7.94)
    return body.join(spline, teeth, dogs)


def free_gear(L, g, kind, y_teeth, y_dog, y_cone, bore):
    """A gear that turns on the mainshaft: helical teeth, synchronizer teeth and cone on one side."""
    y0, y1 = y_teeth
    root = g.root_r
    n, tip, rt = L.dog[kind]
    r = L.cone[kind]
    front = y_dog[0] < y0  # the synchronizer is ahead of it
    inner = y_dog[1] if front else y_dog[0]  # the dog teeth's edge nearest the gear
    outer = y_dog[0] if front else y_dog[1]
    face = y0 if front else y1
    far = y1 if front else y0
    step = 0.06 if front else -0.06
    # a section through the rim: hub, dished web, teeth, dog teeth, cone
    profile = [(bore, far), (bore + 0.28, far), (bore + 0.34, far - step), (root - 0.30, far - step), (root - 0.24, far), (root, far), (root, face), (rt - 0.04, face), (rt - 0.04, outer), (r + 0.10, outer), (r, y_cone), (bore, y_cone)]
    body = yrevolve(profile, segments=44, closed=True)
    teeth = bored(on_main(L, g, y0, y1), root - 0.03, y0, y1)
    a, c = min(inner, outer), max(inner, outer)
    dogs = bored(toothed(n, tip, rt, a, c), rt - 0.10, a, c)
    return body.join(teeth, dogs)


def output_shaft(L):
    b0, b1 = L.out_brg["y"]
    seat = L.out_brg["bore"] / 2.0
    s0, sr = L.out_spline
    end = L.out_end
    body = yrevolve(
        [
            (L.nose_r - 0.04, 7.27),
            (L.nose_r, 7.31),
            (L.nose_r, 8.19),
            (0.70, 8.21),
            (0.70, 9.31),
            (0.82, 9.31),
            (0.82, 10.84),
            (0.88, 10.84),
            (0.88, 12.56),
            (0.94, 12.56),
            (0.94, 13.62),
            (1.00, 13.62),
            (1.00, 15.40),
            (seat - 0.005, 15.40),
            (seat - 0.005, b1 + 0.16),
            (0.715, b1 + 0.18),
            (0.715, 18.05),
            (0.68, 18.07),
            (0.68, 24.9),
            (sr - 0.06, 25.2),
            (sr - 0.06, end - 0.04),
            (sr - 0.10, end),
            (0.36, end),
            (0.36, end - 0.4),
            (0.0, end - 0.4),
        ],
        segments=36,
    )
    hub34 = toothed(28, 0.79, 0.71, 8.22, 9.30)
    out = toothed(L.output_splines, sr, sr - 0.065, s0, end - 0.06)
    return body.join(hub34, out)


def cluster(L):
    cx, cz = L.counter
    y0, y1 = L.y_cluster
    bore = L.shaft_r + 2.0 * ROLLER["cluster"][1] + 0.004
    d, t3, t2, t1 = L.y_drive, L.y_third, L.y_second, L.y_first
    body = yrevolve(
        [
            (bore, y0), (0.78, y0), (0.80, y0 + 0.02), (0.80, d[0]), (L.g_drive.root_r, d[0]), (L.g_drive.root_r, d[1]), (1.12, d[1]), (0.95, d[1] + 0.3),
            (0.88, 8.8), (0.95, t3[0] - 0.3), (1.10, t3[0]), (L.g_c3.root_r, t3[0]), (L.g_c3.root_r, t3[1]), (L.g_c2.root_r, t3[1]), (L.g_c2.root_r, t2[1]),
            (0.86, t2[1] + 0.02), (0.68, t2[1] + 0.10), (0.68, t1[0] - 0.03), (L.g_c1.root_r, t1[0]), (L.g_c1.root_r, t1[1]), (0.78, t1[1]), (0.78, y1), (bore, y1),
        ],
        cx, cz, 40, closed=True,
    )
    def ring(g, span, y_ref):
        return bored(on_cluster(L, g, *span, y_ref), g.root_r - 0.03, *span, cx, cz)

    return body.join(ring(L.g_drive, d, L.y_input[0]), ring(L.g_c3, t3, t3[0]), ring(L.g_c2, (t3[1] + 0.02, t2[1]), t2[0]), ring(L.g_c1, t1, t1[0]))


def idler_offset(L):
    """How far the idler's tooth has to stand off the line to the cluster so that it fills a space of the cluster's first gear."""
    a_main = local_angle(*toward(L.counter, MAIN))  # a space of the cluster's points here
    a_idler = local_angle(*toward(L.counter, L.idler))
    step = TAU / L.g_c1.teeth
    e = (a_main - a_idler) % step
    if e > step / 2.0:
        e -= step
    return -e * L.g_c1.pitch_r / L.g_idler.pitch_r


IDLER_SPLINES = (18, 0.86, 0.78)


def idler_gear(L):
    ix, iz = L.idler
    y0, y1 = L.y_idler
    n0, n1 = L.y_nose
    bore = L.shaft_r + 2.0 * ROLLER["idler"][1] + 0.004
    n, tip, root = IDLER_SPLINES
    g = L.g_idler
    body = yrevolve([(bore, n0), (root - 0.02, n0), (root - 0.02, n1), (g.root_r, y0), (g.root_r, y1), (bore, y1)], ix, iz, 36, closed=True)
    teeth = ygear(g, y0, y1, ix, iz, toward=toward(L.idler, L.counter), tooth=True, y_ref=L.y_first[0], offset=idler_offset(L))
    bored(teeth, g.root_r - 0.03, y0, y1, ix, iz)
    splines = bored(toothed(n, tip, root, n0, n1 + 0.01, ix, iz), root - 0.06, n0, n1, ix, iz)
    return body.join(teeth, splines)


def reverse_slider(L):
    """Straight teeth and, ahead of them, the groove its fork runs in."""
    ix, iz = L.idler
    y0, y1 = L.y_slider
    g0, g1 = L.y_slider_groove
    g = L.g_slider
    n, tip, root = IDLER_SPLINES
    bore = tip + 0.10
    body = yrevolve([(bore, g0 - 0.13), (1.20, g0 - 0.13), (1.20, g0), (1.0, g0), (1.0, g1), (g.root_r - 0.04, g1), (g.root_r - 0.02, y0 + 0.02), (g.root_r - 0.02, y1), (bore, y1)], ix, iz, 40, closed=True)
    teeth = bored(ygear(g, y0, y1, ix, iz, toward=toward(L.idler, MAIN), tooth=False), g.root_r - 0.03, y0, y1, ix, iz)
    inside = bored_out(n, tip, root, bore, g0 - 0.13, y1, ix, iz)
    return body.join(teeth, inside)


def bored_out(n, tip, root, outer, y0, y1, x, z):
    """Internal splines: a sleeve whose bore is the spline's outline."""
    sleeve = ycyl(outer + 0.01, y0 + 0.01, y1 - 0.01, x, z, 36)
    return sleeve.cut(toothed(n, tip + 0.012, root + 0.012, y0 - 0.2, y1 + 0.2, x, z))


# loose rollers: how many, radius, length
ROLLER = {"pilot": (15, 0.093, 0.80), "cluster": (21, 0.068, 1.0), "idler": (22, 0.064, 1.0)}


def roller_mesh(kind):
    _, r, length = ROLLER[kind]
    return Solid.cyl(r, -length / 2.0, length / 2.0, 7).mesh(f"roller_{kind}")


def place_rollers(b, part, kind, circle_r, x, z, stations):
    count, _, _ = ROLLER[kind]
    mesh = roller_mesh(kind)
    index = 1
    for y in stations:
        for i in range(count):
            a = TAU * i / count
            b.part(part, mesh, at=(x + circle_r * math.cos(a), y, z + circle_r * math.sin(a)), aim=ALONG, index=index)
            index += 1


def build(b, L):
    cx, cz = L.counter
    ix, iz = L.idler

    def main(y):
        return (0.0, y, 0.0)

    # ---- input shaft
    b0, b1 = L.in_brg["y"]
    b.part("trans.case.input_shaft", input_shaft(L), origin=main(L.y_input[0]))
    mid = (b0 + b1) / 2.0
    b.part("trans.case.input_bearing", bearings.ball(L.in_brg["bore"], L.in_brg["od"], b1 - b0, balls=9), at=main(mid), aim=ALONG)
    b.part("trans.case.input_rim_ring", c_ring(1.565, 1.69, 6.175, 6.235, 12.0), origin=main(6.2))
    b.part("trans.case.input_snap_ring", c_ring(0.748, 0.92, b0 - 0.075, b0 - 0.01), origin=main(b0 - 0.04))
    n, r, length = ROLLER["pilot"]
    place_rollers(b, "trans.case.pilot_rollers", "pilot", L.nose_r + r, 0.0, 0.0, [7.75])

    # ---- gears on the mainshaft
    b.part("trans.case.gear_3rd", free_gear(L, L.g_third, "34", L.y_third, (9.64, 9.79), 9.38, 0.825), origin=main(L.y_third[0]))
    b.part("trans.case.gear_2nd_snap_ring", c_ring(0.80, 1.02, 10.84, 10.87), origin=main(10.855))
    b.part("trans.case.gear_2nd_washer", ytube(1.15, 0.89, 10.873, 10.908, segments=36), origin=main(10.89))
    b.part("trans.case.gear_2nd", free_gear(L, L.g_second, "12", L.y_second, (12.05, 12.19), 12.47, 0.885), origin=main(L.y_second[0]))
    b.part("trans.case.gear_1st", free_gear(L, L.g_first, "12", L.y_first, (13.98, 14.13), 13.70, 1.005), origin=main(L.y_first[0]))
    washer = ytube(1.22, 0.752, 15.41, 15.49, segments=36)
    b.part("trans.case.gear_1st_washer", washer, origin=main(15.45))
    b.part("trans.case.output_shaft", output_shaft(L), origin=main(16.0))
    b.part("trans.case.output_seal", ycyl(0.355, L.out_end - 0.38, L.out_end - 0.04, segments=24, chamfer=0.04), origin=main(L.out_end))
    b0, b1 = L.out_brg["y"]
    mid = (b0 + b1) / 2.0
    b.part("trans.case.rear_bearing", bearings.ball(L.out_brg["bore"], L.out_brg["od"], b1 - b0, balls=9), at=main(mid), aim=ALONG)
    b.part("trans.case.rear_bearing_rim_ring", c_ring(1.565, 1.69, 16.265, 16.325, 12.0), origin=main(16.3))
    b.part("trans.case.rear_bearing_snap_ring", c_ring(0.748, 0.92, b1 + 0.01, b1 + 0.075), origin=main(b1 + 0.04))
    b.part("trans.case.speedo_drive", speedo_drive(L), origin=main(17.45))
    b.part("trans.case.speedo_snap_ring", c_ring(0.69, 0.88, L.speedo_drive_y[1] + 0.02, L.speedo_drive_y[1] + 0.085), origin=main(17.95))
    b.part("trans.case.speedo_ball", Solid.sphere(0.10, 12, 8), at=(0.0, 17.45, 0.725))

    # ---- countershaft and cluster
    b.part("trans.case.countershaft", ycyl(L.shaft_r - 0.002, L.c0 + 0.02, L.c1 + 0.10, cx, cz, 28, chamfer=0.04), origin=(cx, L.c1, cz))
    b.part("trans.case.cluster_gear", cluster(L), origin=(cx, L.y_cluster[0], cz))
    n, r, length = ROLLER["cluster"]
    y0, y1 = L.y_cluster
    place_rollers(b, "trans.case.cluster_rollers", "cluster", L.shaft_r + r, cx, cz, [y0 + 0.08 + length / 2.0, y1 - 0.08 - length / 2.0])
    for i, y in enumerate((y0 + 0.10 + length, y1 - 0.16 - length), 1):
        b.part("trans.case.cluster_roller_washer", bearings.ring(1.06, 0.81, 0.06), at=(cx, y, cz), aim=ALONG, index=i)
    for name, y in (("front", y0 - 0.068), ("rear", y1 + 0.004)):
        w = ytube(0.80, L.shaft_r + 0.01, y, y + 0.064, cx, cz, 32).join(Solid.block(cx - 0.18, cx + 0.18, y, y + 0.064, cz - 0.95, cz - 0.7))
        b.part(f"trans.case.counter_thrust_washer_{name}", w, origin=(cx, y, cz))

    # ---- reverse idler
    b.part("trans.case.idler_shaft", ycyl(L.shaft_r - 0.002, 11.22, L.c1 - 0.01, ix, iz, 28, chamfer=0.04), origin=(ix, L.c1, iz))
    b.part("trans.case.idler_gear", idler_gear(L), origin=(ix, L.y_idler[0], iz))
    b.part("trans.case.reverse_slider", reverse_slider(L), origin=(ix, L.y_slider[0], iz))
    n, r, length = ROLLER["idler"]
    y0, y1 = L.y_nose[0], L.y_idler[1]
    place_rollers(b, "trans.case.idler_rollers", "idler", L.shaft_r + r, ix, iz, [y0 + 0.08 + length / 2.0, y1 - 0.08 - length / 2.0])
    for i, y in enumerate((y0 + 0.10 + length, y1 - 0.16 - length), 1):
        b.part("trans.case.idler_roller_washer", bearings.ring(1.05, 0.81, 0.06), at=(ix, y, iz), aim=ALONG, index=i)
    for name, y in (("front", y0 - 0.066), ("rear", y1 + 0.004)):
        w = ytube(0.74, L.shaft_r + 0.01, y, y + 0.062, ix, iz, 32).join(Solid.block(ix - 0.16, ix + 0.16, y, y + 0.062, iz - 0.88, iz - 0.6))
        b.part(f"trans.case.idler_thrust_washer_{name}", w, origin=(ix, y, iz))
