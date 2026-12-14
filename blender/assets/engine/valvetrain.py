"""Camshaft and its bearings, tappets and pushrods."""

import math

from f150.shapes import gear, ycyl, yprism, ytube
from f150.solid import Solid


def lobe_outline(L, nose_deg, cx, cz, points=48):
    """Cam lobe (X, Z) with its nose pointing ``nose_deg`` (counter-clockwise from +X, seen from the front)."""
    out = []
    for i in range(points):
        a = 360.0 * i / points
        off = (a - nose_deg + 180.0) % 360.0 - 180.0
        r = L.cam_base_r
        if abs(off) < L.cam_half_duration:
            r += L.cam_lift * math.cos(math.radians(90.0 * off / L.cam_half_duration)) ** 2
        out.append((cx + r * math.cos(math.radians(a)), cz + r * math.sin(math.radians(a))))
    return out


def camshaft(L):
    cx, cz = L.cam_x, L.cam_z
    nose_y = L.gear_y0 - L.gear_w
    shaft = ycyl(0.62, L.front + 0.2, L.rear - 0.40, cx, cz, 28)
    shaft.join(ycyl(0.56, nose_y, L.front + 0.25, cx, cz, 28, chamfer=0.04))
    for index, y in enumerate(L.cam_bearing_y):
        half = 0.5 if index == 0 else 0.45
        shaft.join(ycyl(L.cam_d / 2.0, y - half, y + half, cx, cz, 40, chamfer=0.03))
    # The tappet axis leans inward, and the camshaft turns counter-clockwise seen from the front.
    axis_deg = 90.0 + L.pushrod_lean
    for y, kind, cylinder in L.valves[1:]:
        nose = axis_deg - L.lobe_phase(kind, cylinder)
        shaft.join(yprism(lobe_outline(L, nose, cx, cz), y - 0.31, y + 0.31))
    # Helical gear that drives the distributor and oil pump.
    drive = gear(13, L.cam_drive_gear_r, 0.9, helix_deg=38.0, addendum=0.07, dedendum=0.08).rot("x", 90).move(cx, L.dist_y + 0.45, cz)
    shaft.join(drive)
    # Fuel pump eccentric.
    shaft.join(ycyl(0.86, L.fuel_pump_y - 0.35, L.fuel_pump_y + 0.35, cx + 0.15, cz, 32, chamfer=0.03))
    # Key for the gear.
    shaft.join(Solid.block(cx - 0.08, cx + 0.08, nose_y + 0.05, L.gear_y0 - 0.05, cz + 0.45, cz + 0.63))
    return shaft


def tappet(L):
    """Hydraulic tappet standing on its foot (z = 0), pushrod seat inside the top."""
    r = L.tappet_d / 2.0
    h = L.tappet_len
    seat = L.tappet_seat
    profile = [
        (r - 0.03, 0.0),
        (r, 0.03),
        (r, 0.72),
        (r - 0.035, 0.78),
        (r - 0.035, 1.10),
        (r, 1.16),
        (r, h - 0.03),
        (r - 0.03, h),
        (0.31, h),
        (0.27, seat + 0.1),
        (0.12, seat),
        (0.0, seat),
    ]
    return Solid.revolve(profile, 24)


def pushrod(L):
    r = L.pushrod_d / 2.0
    n = L.pushrod_len
    return Solid.revolve([(0.0, 0.0), (r * 0.6, 0.02), (r, 0.11), (r, n - 0.11), (r * 0.6, n - 0.02), (0.0, n)], 12)


def build(b, L):
    b.part("eng.cam.camshaft", camshaft(L), origin=(L.cam_x, L.mid_y, L.cam_z))
    bearing = ytube(L.cam_d / 2.0 + 0.058, L.cam_d / 2.0 + 0.001, -0.4, 0.4, segments=40).mesh("cam_bearing")
    for index, y in enumerate(L.cam_bearing_y, start=1):
        b.part("eng.cam.bearing", bearing, at=(L.cam_x, y, L.cam_z), index=index)
    plug = Solid.revolve([(0.0, 0.0), (0.95, 0.0), (1.06, 0.05), (L.cam_d / 2.0 + 0.105, 0.19), (0.0, 0.19)], 40)
    plug.rot("x", -90).move(L.cam_x, L.rear - 0.21, L.cam_z)
    b.part("eng.cam.rear_plug", plug)

    tappet_mesh = tappet(L).mesh("tappet")
    pushrod_mesh = pushrod(L).mesh("pushrod")
    axis = tuple(L.push_axis)
    for index, (y, kind, cylinder) in enumerate(L.valves[1:], start=1):
        lift = L.tappet_lift(kind, cylinder)
        foot = L.pushrod_point(L.cam_base_r + lift, y)
        b.part("eng.top.tappet", tappet_mesh, at=tuple(foot), aim=axis, index=index)
        seat = L.pushrod_point(L.cam_base_r + lift + L.tappet_seat, y)
        b.part("eng.top.pushrod", pushrod_mesh, at=tuple(seat), aim=axis, index=index)
