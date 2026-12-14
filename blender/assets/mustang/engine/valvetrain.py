"""Camshaft, its bearings, and the tappets, pushrods, rockers, valves and springs.

The two heads are one casting turned end for end, so every bank part is one mesh placed sixteen
times, each at its own place in the cycle.
"""

import math

from f150 import fasteners
from f150.shapes import gear, ycyl, yprism, ytube
from f150.solid import Solid

from .layout import unit

TAU = math.tau


# --------------------------------------------------------------------------- camshaft


def _clip(polygon, n, limit):
    """The part of a convex polygon with p.n <= limit."""
    out = []
    for i, a in enumerate(polygon):
        b = polygon[(i + 1) % len(polygon)]
        da, db = a[0] * n[0] + a[1] * n[1] - limit, b[0] * n[0] + b[1] * n[1] - limit
        if da <= 0.0:
            out.append(a)
        if (da < 0.0 < db) or (db < 0.0 < da):
            t = da / (da - db)
            out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
    return out


def lobe_outline(base, lift, half, nose_deg):
    """(X, Z) outline of a lobe that just touches a flat tappet at every angle, its nose at ``nose_deg``."""
    polygon = [(-2.0, -2.0), (2.0, -2.0), (2.0, 2.0), (-2.0, 2.0)]
    phases, p = [], -180.0
    while p < 180.0:
        phases.append(p)
        p += 4.0 if abs(p) < half + 6.0 else 12.0
    for phase in phases:
        rise = lift * 0.5 * (1.0 + math.cos(math.pi * phase / half)) if abs(phase) < half else 0.0
        polygon = _clip(polygon, unit(nose_deg + phase), base + rise)
    clean = []
    for q in polygon:
        if not clean or math.hypot(q[0] - clean[-1][0], q[1] - clean[-1][1]) > 0.012:
            clean.append(q)
    return clean


def camshaft(L):
    cam = ycyl(0.5, -20.4, L.cam_y[-1], segments=20)
    for y in L.cam_y:
        cam.join(ycyl(L.cam_jr, y - 0.36, y + 0.36, segments=36, chamfer=0.03))
    # ends: the nose the sprocket sits on, and the plain rear end
    nose = ycyl(0.62, -21.55, L.front, segments=24, chamfer=0.03).join(ycyl(0.8, L.front, -20.2, segments=24))
    cam.join(nose)
    for side, _index, kind, cyl in L.valves():
        y = L.along(side, kind, cyl, L.pushrod_dy)
        outline = lobe_outline(L.cam_base, L.lobe_lift[kind], L.half[kind], L.nose_deg(side, kind, cyl))
        cam.join(yprism(outline, y - L.lobe_w / 2.0, y + L.lobe_w / 2.0))
    drive = gear(14, L.dist_gear_r - 0.06, 0.62, helix_deg=40.0, addendum=0.06, dedendum=0.08, sections=3).rot("x", -90).move(0.0, L.dist_y - 0.31, 0.0)
    cam.join(drive)
    return cam.move(0.0, 0.0, L.cam_z)


# --------------------------------------------------------------------------- valves and springs


def valve(L, kind):
    """Head's face at z = 0, tip up the stem."""
    r, s = L.valve_r[kind], L.stem_r
    profile = [(0.0, 0.0), (r - 0.04, 0.0), (r, 0.03), (r, 0.07), (r - 0.11, 0.17), (r * 0.62, 0.27), (0.32, 0.46), (0.21, 0.68), (s, 1.0), (s, L.valve_len - 0.03), (s - 0.03, L.valve_len), (0.0, L.valve_len)]
    return Solid.revolve(profile, 24)


def spring(L):
    """Round its own origin: the seat at z = 0, the top at the installed height."""
    wire, turns, per = 0.09, 5.5, 12
    r, h = L.spring_r - wire, L.spring_h - 2.0 * wire
    path = []
    steps = int(turns * per)
    dead = 0.8  # closed turns at each end
    for i in range(steps + 1):
        t = i / per
        # the two end turns lie nearly flat, the rest share the height
        if t < dead:
            z = 0.06 * t / dead
        elif t > turns - dead:
            z = h - 0.06 * (turns - t) / dead
        else:
            z = 0.06 + (h - 0.12) * (t - dead) / (turns - 2.0 * dead)
        path.append((r * math.cos(TAU * t), r * math.sin(TAU * t), wire + z))
    return Solid.pipe(path, wire, 6)


def retainer(L):
    """Round the stem; z = 0 is the underside that bears on the spring. The keys are drawn with it."""
    r, s = L.spring_r, L.stem_r + 0.002
    return Solid.revolve([(s, -0.12), (0.34, -0.12), (0.46, 0.0), (r - 0.03, 0.0), (r - 0.03, 0.07), (0.44, 0.13), (0.4, 0.17), (s, 0.2)], 24, closed=True)


def stem_seal(L):
    s = L.stem_r + 0.004
    return Solid.revolve([(s, 0.36), (s, 0.28), (0.34, 0.2), (0.34, -0.1), (0.4, -0.1), (0.4, 0.26), (0.28, 0.36)], 20, closed=True)


# --------------------------------------------------------------------------- rocker gear


def _trough(stations, inset=0.0, top=0.0):
    """A boat-shaped solid along x: each station is (x, bottom, top, half width)."""
    rings = []
    for x, z0, z1, w in stations:
        w, z0, z1 = w - inset, z0 + inset, z1 + top
        r = min(0.16, w * 0.6)
        rings.append([(x, -w, z1), (x, -w, z0 + r), (x, -w + r * 0.3, z0 + r * 0.3), (x, -w + r, z0), (x, w - r, z0), (x, w - r * 0.3, z0 + r * 0.3), (x, w, z0 + r), (x, w, z1)])
    return Solid.loft(rings)


def rocker(L):
    """Stamped trough on its half-ball fulcrum, round the pivot: valve end toward -x, pushrod cup toward +x."""
    tip_z = L.valve_tip_rel
    cup_x, cup_z = L.pushrod_arm, L.cup_u - L.pivot_u
    hull = [
        (-L.valve_arm - 0.3, tip_z + 0.06, tip_z + 0.2, 0.2),
        (-L.valve_arm - 0.12, tip_z, tip_z + 0.3, 0.25),
        (-L.valve_arm + 0.16, tip_z, tip_z + 0.32, 0.28),
        (-1.0, -0.08, 0.42, 0.34),
        (-0.52, -0.4, 0.34, 0.44),
        (0.0, -0.54, 0.24, 0.5),
        (0.46, -0.48, 0.16, 0.44),
        (cup_x - 0.12, cup_z - 0.1, 0.06, 0.34),
        (cup_x + 0.16, cup_z - 0.06, 0.02, 0.3),
        (cup_x + 0.32, cup_z + 0.08, 0.0, 0.24),
    ]
    inner = [
        (-L.valve_arm + 0.1, tip_z + 0.02, tip_z + 0.5, 0.22),
        (-1.0, -0.08, 0.6, 0.34),
        (-0.52, -0.4, 0.5, 0.44),
        (0.0, -0.54, 0.5, 0.5),
        (0.46, -0.48, 0.5, 0.44),
        (cup_x - 0.06, cup_z - 0.02, 0.4, 0.32),
        (cup_x + 0.14, cup_z + 0.06, 0.4, 0.28),
    ]
    arm = _trough(hull).cut(_trough(inner, inset=0.1, top=0.3))
    # rails that keep the rocker's end over the valve's tip
    for s in (-1.0, 1.0):
        y0, y1 = sorted((s * (L.stem_r + 0.02), s * 0.25))
        arm.join(Solid.block(-L.valve_arm - 0.16, -L.valve_arm + 0.16, y0, y1, tip_z - 0.12, tip_z + 0.08))
    # fulcrum: half a ball, flat on top square to the stud, drilled for it
    ball = Solid.sphere(0.44, 20, 10)
    ball.cut(Solid.block(-1.0, 1.0, -1.0, 1.0, L.stud_seat, 1.0))
    ball.rot("y", L.stud_lean)
    return arm.join(ball)


def pushrod(L):
    r, n = L.pushrod_r, L.pushrod_len
    return Solid.revolve([(0.0, 0.0), (r * 0.7, 0.045), (r, r), (r, n - r), (r * 0.7, n - 0.045), (0.0, n)], 14)


def tappet(L):
    """Foot at z = 0."""
    r, n = L.tappet_r, L.tappet_len
    return Solid.revolve([(0.0, 0.0), (r - 0.03, 0.0), (r, 0.03), (r, 1.02), (r - 0.05, 1.06), (r - 0.05, 1.36), (r, 1.4), (r, n - 0.03), (r - 0.04, n), (0.3, n), (0.3, n - 0.06), (0.2, n - 0.06), (0.14, L.tappet_seat + 0.02), (0.0, L.tappet_seat)], 20)


# --------------------------------------------------------------------------- build


def build(b, L):
    b.part("eng.cam.camshaft", camshaft(L), origin=(0.0, -11.0, L.cam_z))
    shell = ytube(L.cam_bore_r, L.cam_jr + 0.002, -0.39, 0.39, segments=32).mesh("cam_bearing")
    for k, y in enumerate(L.cam_y, start=1):
        b.part("eng.cam.bearing", shell, at=(0.0, y, L.cam_z), index=k)
    plug = Solid.revolve([(0.0, 0.0), (L.cam_bore_r - 0.06, 0.0), (L.cam_bore_r, 0.05), (L.cam_bore_r, 0.2), (L.cam_bore_r - 0.06, 0.2), (L.cam_bore_r - 0.1, 0.08), (0.0, 0.08)], 32)
    b.part("eng.cam.rear_plug", plug, at=(0.0, -0.55, L.cam_z), aim=(0.0, 1.0, 0.0))

    cosv, sinv = math.cos(math.radians(L.valve_angle)), math.sin(math.radians(L.valve_angle))
    L.valve_tip_rel = L.valve_u + L.valve_len * cosv - L.pivot_u

    valve_mesh = {kind: valve(L, kind).mesh(f"{kind}_valve") for kind in ("intake", "exhaust")}
    spring_mesh = spring(L).mesh("valve_spring")
    retainer_mesh = retainer(L).mesh("spring_retainer")
    seal_mesh = stem_seal(L).mesh("stem_seal")
    rocker_mesh = rocker(L).mesh("rocker")
    pushrod_mesh = pushrod(L).mesh("pushrod")
    tappet_mesh = tappet(L).mesh("tappet")
    stud_mesh = Solid.revolve([(L.pushrod_r + 0.03, -1.95), (L.pushrod_r + 0.03, 0.66), (0.13, 0.72)], 12).mesh("rocker_stud")
    nut = fasteners.nut_mesh("3/8")

    for side, index, kind, cyl in L.valves():
        y_valve = L.along(side, kind, cyl, L.valve_dy)
        y_stud = L.along(side, kind, cyl, L.stud_dy)
        y_push = L.along(side, kind, cyl, L.pushrod_dy)
        drop, rise = L.valve_drop(kind, cyl), L.tappet_rise(kind, cyl)
        stem = L.d(side, cosv, sinv)  # up the valve's stem
        lean = L.rot(side, L.valve_angle)
        face = L.p(side, L.valve_u, L.valve_v, y_valve)

        b.part(f"eng.head_{side}.valve_{index}", valve_mesh[kind], at=face - stem * drop, rot=lean)
        b.part(f"eng.head_{side}.retainer_{index}", retainer_mesh, at=face + stem * (L.spring_top - drop), rot=lean)
        b.part(f"eng.head_{side}.valve_spring_{index}", _shortened(b, L, spring_mesh, drop), at=face + stem * L.spring_seat, aim=stem)
        b.part(f"eng.head_{side}.stem_seal_{index}", seal_mesh, at=face + stem * 3.8, rot=lean)

        pivot = L.p(side, L.pivot_u, L.pivot_v, y_stud)
        swing = -math.degrees(drop / L.valve_arm)
        b.part(f"eng.top_{side}.rocker_{index}", rocker_mesh, at=pivot, rot=L.rot(side, swing))
        stud_dir = L.d(side, math.cos(math.radians(L.stud_lean)), math.sin(math.radians(L.stud_lean)))
        b.part(f"eng.head_{side}.rocker_stud", stud_mesh, at=pivot, rot=L.rot(side, L.stud_lean), index=index)
        b.fasteners(f"eng.top_{side}.rocker_{index}.nut", f"Rocker nut, No. {cyl} {kind}", nut, [(pivot + stud_dir * L.stud_seat, stud_dir)])

        push = L.d(side, L.cup_u - L.pushrod_seat_u, L.cup_v - L.tappet_v)
        b.part(f"eng.top_{side}.pushrod_{index}", pushrod_mesh, at=L.p(side, L.pushrod_seat_u, L.tappet_v, y_push) + push * rise, aim=push)
        up = L.d(side, 1.0)
        b.part(f"eng.top_{side}.tappet_{index}", tappet_mesh, at=L.p(side, L.tappet_foot_u + rise, L.tappet_v, y_push), aim=up)


def _shortened(b, L, mesh, drop):
    """The spring as it stands under a valve already open: the same coils, closer together."""
    if drop < 1e-4:
        return mesh
    shorter = mesh.copy()
    k = 1.0 - drop / L.spring_h
    for vertex in shorter.vertices:
        vertex.co.z *= k
    shorter.update()
    return shorter
