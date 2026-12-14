"""The tail: tail panel, lamps, gas cap, bumper, valance, louvers and the pedestal spoiler."""

import math

import numpy as np

from f150 import fasteners
from f150.solid import Solid, circle, rrect

from . import letters
from .front import bumper_line, lamp, on_grid
from .layout import EDGE
from .place import SIDES, both, frame, put, sided, sign, strip, stuck
from .surface import Sheet, resample, spline, unit

TAIL_N = np.array([0.0, 0.948, 0.318])  # the way the tail panel faces


# --------------------------------------------------------------------------- tail panel


def tail_rows(L, n=16):
    from .skins import tail_top

    """The left half of the tail panel, top to bottom, centre out."""
    xs = np.linspace(0.0, 1.0, 25)
    rows = []
    for t in np.linspace(0.0, 1.0, n):
        row = []
        for u in xs:
            x = u * (29.4 + 1.1 * t)
            yt, zt = tail_top(x)
            yb = float(np.interp(x, [0.0, 22.0, 30.5], [148.25, 147.85, 146.5]))
            zb = 23.0
            y = yt + (yb - yt) * t - 0.45 * 4 * t * (1 - t)
            row.append((x, y, zt + (zb - zt) * t))
        rows.append(row)
    rows = np.array(rows)
    tail = rows[-1] + np.array([0.0, -0.6, -2.2])
    return np.concatenate([rows, tail[None]], axis=0)


def tail_panel(L):
    """Drawn with the shell."""
    sheet = Sheet().grid(tail_rows(L), out=(0.0, 1.0, 0.0))
    return sheet


def on_tail(L, x, z):
    rows = tail_rows(L, 40)[:-1]
    p, n = on_grid_rear(rows, abs(x), z)
    if x < 0:
        p, n = p * np.array([-1, 1, 1]), n * np.array([-1, 1, 1])
    return p, n


def on_grid_rear(rows, x, z):
    p, n = on_grid(rows, x, z)
    return p, (-n if n[1] < 0 else n)


def tail_lamp(L, x, z, wide=2.8, tall=6.0):
    """(bezel, lens) of one lens unit at (x, z) on the tail panel."""
    p, n = on_tail(L, x, z)
    n = unit(np.array([0.0, n[1], n[2]]))
    along = (1.0, 0.0, 0.0)
    shell = Solid.rbox(wide, tall, 1.0, 0.3, rt=0.14, steps=3)
    shell.cut(Solid.rbox(wide - 0.62, tall - 0.62, 2.0, 0.22).move(0, 0, 0.45))
    bezel = stuck(shell.move(0, 0, -0.12), p, n, along)
    lens = Solid.rbox(wide - 0.6, tall - 0.6, 0.62, 0.22, rt=0.2, steps=3)
    for k in range(-2, 3):
        lens.join(Solid.block(-(wide - 1.1) / 2, (wide - 1.1) / 2, k * 0.85 - 0.05, k * 0.85 + 0.05, 0.55, 0.66))
    return bezel, stuck(lens.move(0, 0, 0.1), p, n, along)


def gas_cap(L, z):
    p, n = on_tail(L, 0.0, z)
    body = Solid.revolve([(2.72, -0.15), (2.72, 0.4), (2.6, 0.62), (2.3, 0.7), (2.22, 0.58), (2.1, 0.52), (0.0, 0.58)], 48)
    s = Sheet()
    s.solid(stuck(body, p, n, (1.0, 0.0, 0.0)), 0)
    # black ring, GT letters, hinge and finger tab
    ring = Solid.tube(2.18, 1.7, 0.5, 0.6, 40)
    s.solid(stuck(ring, p, n, (1.0, 0.0, 0.0)), 1)
    gt = letters.word("GT", 1.1, 0.2, 0.16, gap=0.22).move(0, 0, 0.54)
    s.solid(stuck(gt, p, n, (-1.0, 0.0, 0.0)), 1)
    tab = Solid.rbox(1.1, 0.5, 0.3, 0.2, rt=0.08).move(0, -2.75, 0.2)
    s.solid(stuck(tab, p, n, (1.0, 0.0, 0.0)), 0)
    return s


# --------------------------------------------------------------------------- bumper and valance


def rear_bumper(L):
    line, out = bumper_line(L.t.curve("bumper.rear"), 61)
    out = -out if out[30, 1] < 0 else out
    rows = []
    for (x, y, zt), (ox, oy) in zip(line, out):
        zb = 16.6 + 2.4 * (1.0 - float(np.clip((abs(x) - 6.3) / 0.9, 0.0, 1.0)))
        h = zt - zb
        # a blade like the front one: a flat top, a crisp top edge, an upright face, a tight roll under
        prof = [(-1.6, 0.975), (-0.5, 1.0), (-0.05, 0.995), (0.14, 0.975), (0.24, 0.94), (0.28, 0.88), (0.29, 0.72), (0.23, 0.5), (0.12, 0.3), (-0.08, 0.15), (-0.38, 0.06), (-0.72, 0.012), (-1.0, 0.0), (-1.7, 0.03)]
        rows.append([(x + ox * a, y + oy * a, zb + h * b) for a, b in prof])
    s = Sheet().grid(rows, out=("from", (0.0, 130.0, 20.0)), hard=(1, 12))
    for row in (rows[0], rows[-1]):
        mid = np.mean(np.array(row), axis=0)
        s.grid([row, [tuple(mid)] * len(row)], out=(0.0, -1.0, 0.0))
    return s


def rear_valance_rows(L):
    cx = 18.2
    cw, ct = 5.6, 2.4
    xs = np.unique(np.concatenate([np.linspace(0.0, 30.4, 32), [cx - cw / 2 - 0.02, cx - cw / 2, cx + cw / 2, cx + cw / 2 + 0.02], np.linspace(cx - cw / 2, cx + cw / 2, 9)]))
    xs = xs[np.concatenate([[True], np.diff(xs) > 0.015])]
    rows = []
    for x in xs:
        zt = 18.2
        yt = float(np.interp(x, [0.0, 14.0, 22.0, 26.0, 28.8, 30.4], [146.6, 146.4, 145.7, 144.6, 143.0, 140.6]))
        zb = float(np.interp(x, [0.0, 14.0, 22.0, 27.0, 30.4], [13.6, 13.7, 13.7, 14.2, 15.4]))
        yb = float(np.interp(x, [0.0, 14.0, 25.0, 28.6, 30.4], [143.0, 143.0, 142.4, 141.4, 140.3]))
        d = abs(x - cx) / (cw / 2)
        if d <= 1.0:
            rise = ct * 0.95 * (1.0 - d**4) ** 0.5 if d < 0.999 else 0.0
            k = rise / (zt - zb)
            zb, yb = zb + rise, yb + (yt - yb) * k
        col = []
        for t in np.linspace(0.0, 1.0, 9):
            bow = 0.5 * 4 * t * (1 - t)
            col.append((x, yt + (yb - yt) * t + bow, zt + (zb - zt) * t))
        col.append((x, yb - 0.8, zb + 0.05))
        rows.append(col)
    return np.array(rows).transpose(1, 0, 2)


def rear_valance(L):
    rows = rear_valance_rows(L)
    return both(Sheet().grid(rows, out=(0.0, 1.0, -0.3), hard=()))


# --------------------------------------------------------------------------- louvers


def glass_point(L, x, y, lift):
    s = L.body
    uv = s.high(y, abs(x)) if abs(x) > 0.01 else (y, 0.0)
    p, n = s.at(*uv)[0], s.normal(*uv)[0]
    p = p + n * lift
    return np.array([math.copysign(p[0], x) if x else 0.0, p[1], p[2]])


def louver_hinge_at(L, side):
    x = sign(side) * L.spec.dim("body.layout.louver_hinge_x")
    return glass_point(L, x, 90.6, 0.28)


def louvers(L):
    """Frame and slats, with the chrome leaf of each hinge (slot 1)."""
    s = Sheet()
    count = 6
    base = L.spec.dim("body.layout.louver_standoff")
    half = lambda y: float(np.interp(y, [91.4, 108.0, 122.0], [20.0, 20.9, 21.6]))
    y0, y1 = 92.0, 121.9
    pitch = (y1 - 0.9 - y0) / count
    for k in range(count):
        a = y0 + 0.7 + pitch * k
        rows = []
        for dy, h in ((0.0, base - 0.5), (0.05, base - 0.05), (0.2, base + 0.06), (pitch * 0.35, base + 0.5), (pitch * 0.7, base + 0.86), (pitch * 1.02, base + 1.12), (pitch * 1.06, base + 1.02), (pitch * 1.05, base + 0.62)):
            y = a + dy
            w = half(min(y, 121.9)) - 0.75
            rows.append([glass_point(L, w * u, y, h) for u in np.linspace(-1.0, 1.0, 17)])
        rows = np.array(rows)
        s.grid(rows[:3], out=(0.0, -0.8, 0.6))
        s.grid(rows[2:6], out=(0.0, 0.0, 1.0))
        s.grid(rows[5:], out=(0.0, 1.0, 0.0))
    # side rails, head and foot
    rail = [(-0.75, -0.75), (0.75, -0.75), (0.75, 0.25), (0.55, 0.42), (-0.55, 0.42), (-0.75, 0.25)]
    for sx in (-1.0, 1.0):
        path = [glass_point(L, sx * (half(y) - 0.4), y, base) for y in np.linspace(y0 - 0.4, y1 + 0.2, 14)]
        ups = [L.body.normal(*L.body.high(y, half(y) - 0.4))[0] * np.array([sx, 1, 1]) for y in np.linspace(y0 - 0.4, y1 + 0.2, 14)]
        s.solid(strip(path, rail, frame=ups))
        # cheeks closing the slats' ends
        for k in range(count):
            a = y0 + 0.7 + pitch * k
            pts = [(a, base), (a + pitch * 1.03, base + 1.1), (a + pitch * 1.03, base)]
            face = [glass_point(L, sx * (half(y) - 0.75), min(y, y1), h) for y, h in pts]
            n = [(sx, 0.0, 0.2)] * 3
            s.add(face, n, [(0, 1, 2)])
    head = [(-0.8, -0.75), (0.8, -0.75), (0.8, 0.1), (0.5, 0.25), (-0.5, 0.25), (-0.8, 0.1)]
    for y in (y0 + 0.1, y1 - 0.2):
        path = [glass_point(L, x, y, base) for x in np.linspace(-half(y) + 0.9, half(y) - 0.9, 17)]
        ups = [(0.0, 0.25, 1.0)] * 17
        s.solid(strip(path, head, frame=ups))
    for side in SIDES:
        h = louver_hinge_at(L, side)
        a = glass_point(L, h[0], 91.1, base + 0.28)
        b = glass_point(L, h[0], 93.0, base + 0.3)
        s.solid(hinge_leaf(h, a, b, 1.5), 1)
    return s


def hinge_leaf(knuckle, near, far, wide):
    """A strap from a hinge's knuckle over to a leaf lying from ``near`` to ``far``."""
    pts = [np.array(knuckle), np.array(near), np.array(far)]
    rings = []
    for p in pts:
        rings.append([(p[0] - wide / 2, p[1], p[2]), (p[0] + wide / 2, p[1], p[2]), (p[0] + wide / 2, p[1], p[2] + 0.09), (p[0] - wide / 2, p[1], p[2] + 0.09)])
    strap = Solid.loft(rings)
    k = Solid.cyl(0.17, -wide * 0.2, wide * 0.2, 14).rot("y", 90).move(knuckle[0], knuckle[1], knuckle[2] + 0.02)
    return strap.join(k)


def body_leaf(L, side):
    """The hinge's fixed leaf on the roof, and where its two screws go."""
    k = louver_hinge_at(L, side)
    x = k[0]
    a, b = glass_point(L, x, 90.2, 0.02), glass_point(L, x, 86.8, 0.02)
    uv = L.body.high(88.5, abs(x))
    n = L.body.normal(*uv)[0] * np.array([math.copysign(1, x), 1, 1])
    m = (a + b) / 2
    plate = Solid.rbox(1.5, 3.6, 0.14, 0.35, rt=0.06, steps=4)
    stuck(plate, m, n, (1.0, 0.0, 0.0))
    for sx in (-1.0, 1.0):
        plate.join(Solid.cyl(0.17, sx * 0.3 if sx > 0 else -0.75, 0.75 if sx > 0 else -0.3, 14).rot("y", 90).move(k[0], k[1], k[2] + 0.02))
        plate.join(Solid.block(k[0] + (0.3 if sx > 0 else -0.72), k[0] + (0.72 if sx > 0 else -0.3), a[1] - 0.1, k[1] + 0.05, a[2] + 0.02, k[2] + 0.1))
    d = unit(b - a)
    seats = [m + n * 0.14 - d * 0.9, m + n * 0.14 + d * 0.9]
    return plate, [(tuple(p), tuple(n)) for p in seats]


def louver_latch(L, side):
    x = sign(side) * 13.0
    base = L.spec.dim("body.layout.louver_standoff")
    n = L.body.normal(*L.body.high(122.6, abs(x)))[0] * np.array([sign(side), 1, 1])
    p = glass_point(L, x, 123.0, 0.02)
    plate = Solid.rbox(2.2, 1.3, 0.12, 0.25, rt=0.05, steps=3)
    plate.join(Solid.rbox(0.9, 1.5, 0.5, 0.2, rt=0.15, steps=3).move(0, 0.75, 0.05))
    plate.join(Solid.rbox(0.7, 0.9, 0.2, 0.15, rt=0.06, steps=3).move(0, 1.3, base - 0.05))
    stuck(plate, p, n, (-1.0, 0.0, 0.0))
    seats = [p + n * 0.12 + np.array([dx, 0.12, 0.0]) for dx in (-0.78, 0.78)]
    return plate, [(tuple(q), tuple(n)) for q in seats]


# --------------------------------------------------------------------------- spoiler


def deck_point(L, x, y):
    s = L.body
    uv = s.high(y, abs(x))
    p, n = s.at(*uv)[0], s.normal(*uv)[0]
    return p * np.array([math.copysign(1, x), 1, 1]), n * np.array([math.copysign(1, x), 1, 1])


WING_Y = (136.2, 142.4)  # leading and trailing edge at the pedestal


def wing_section(chord, thick, tilt):
    """Airfoil outline (y along the chord, z up), leading edge at the origin, nose down by ``tilt``."""
    top, bottom = [], []
    for t in np.linspace(0.0, 1.0, 9):
        h = thick * 2.2 * (math.sqrt(t) * 0.75 - t * 0.45 - t * t * 0.3 + 0.0)
        top.append((t * chord, h))
        bottom.append((t * chord, -h * 0.35))
    pts = top + bottom[::-1][1:-1]
    c, s = math.cos(tilt), math.sin(tilt)
    return [(a * c - b * s, a * s + b * c) for a, b in pts]


def wing_z(L):
    p, _ = deck_point(L, L.spec.dim("body.layout.spoiler_pedestal_x"), 136.85)
    return p[2] + L.spec.dim("body.layout.spoiler_height")


def wing(L):
    curve = L.t.curve("spoiler.wing")
    span = max(p[0] for p in curve)
    z0 = wing_z(L) - 0.2
    rings = []
    for u in (-1.0, -0.985, -0.95, -0.85, -0.5, 0.0, 0.5, 0.85, 0.95, 0.985, 1.0):
        a = abs(u)
        k = 1.0 if a < 0.8 else 1.0 - 0.85 * ((a - 0.8) / 0.2) ** 2.2
        chord = 6.2 * (0.35 + 0.65 * k)
        lead = WING_Y[0] + (6.2 - chord) * 0.62
        thick = 0.7 * (0.3 + 0.7 * k)
        rings.append([(u * span, lead + y, z0 + z) for y, z in wing_section(chord, thick, math.radians(7.0))])
    return Solid.loft(rings)


def pedestal(L, side):
    """A leaning, blade-like stanchion with a flat foot on the lid."""
    sx = sign(side)
    x = sx * L.spec.dim("body.layout.spoiler_pedestal_x")
    p, n = deck_point(L, x, 136.85)
    z1 = wing_z(L) + 0.1
    rings = []
    for t in np.linspace(0.0, 1.0, 7):
        c = p + n * 0.2
        y = c[1] + 0.35 + 2.0 * t
        z = c[2] + (z1 - c[2]) * t
        length = 4.6 - 0.9 * t + 0.6 * (2 * t - 1) ** 4
        wide = 0.95 - 0.2 * t + 0.35 * (1 - t) ** 6
        rings.append([(x + a, y + b, z) for a, b in rrect(wide, length, wide * 0.48, 4)])
    blade = Solid.loft(rings)
    foot = Solid.rbox(2.0, 5.6, 0.22, 0.9, rt=0.08, steps=5)
    stuck(foot, p + n * 0.1, n, (0.0, 1.0, 0.0) if False else (1.0, 0.0, 0.0))
    blade.join(foot)
    # studs through the lid
    for y in stud_ys(L):
        q, m = deck_point(L, x, y)
        blade.join(fasteners.stud("1/4", 1.5).aim(-m, q + m * 0.1))
    return blade


def stud_ys(L):
    y0 = 126.6
    return y0 + L.spec.dim("body.spoiler.front_hole"), y0 + L.spec.dim("body.spoiler.rear_hole")


def stud_seats(L, side):
    x = sign(side) * L.spec.dim("body.layout.spoiler_pedestal_x")
    seats = []
    for y in stud_ys(L):
        q, m = deck_point(L, x, y)
        seats.append((tuple(q - m * 0.55), tuple(-m)))
    return seats


def build(B, L):
    d = L.spec.dim
    z = d("body.layout.tail_lens_z")
    for side in SIDES:
        sx = sign(side)
        t = f"body.tail_lamp_{side}"
        house = Solid()
        for name, x in (("inner", 19.4), ("middle", 23.1), ("outer", 26.9)):
            bezel, lens = tail_lamp(L, sx * x, z)
            B.part(f"{t}.bezel_{name}", bezel)
            B.part(f"{t}.lens_{name}", lens)
            p, n = on_tail(L, sx * x, z)
            house.join(stuck(Solid.rbox(2.5, 5.4, 1.5, 0.3, rt=0.3).rot("x", 180).move(0, 0, -0.3), p, n, (1.0, 0.0, 0.0)))
        p, n = on_tail(L, sx * 23.1, z)
        house.join(stuck(Solid.rbox(9.6, 6.2, 0.06, 0.4).move(0, 0, -0.75), p, n, (1.0, 0.0, 0.0)))
        B.part(f"{t}.housing", house)
        uv = L.body.low(137.7, 20.3)
        at, nn = L.body.at(*uv)[0], L.body.normal(*uv)[0]
        put(B, f"body.marker_rear_{side}", sided(lamp(at, nn, (0.0, 1.0, 0.0), 3.5, 1.5, stand=0.3), side), material=["chrome", "lens_red"])
    put(B, "body.gas_cap", gas_cap(L, 26.0), material=["chrome", "paint_matte_black"])
    put(B, "body.bumper_rear", rear_bumper(L))
    put(B, "body.valance_rear", rear_valance(L))
    rows = rear_valance_rows(L)[:-1]
    for side in SIDES:
        sx = sign(side)
        arm = Solid.loft([[(x, y, zz) for x, zz in ((xc - 0.9, 17.4), (xc + 0.9, 17.4), (xc + 0.9, 20.2), (xc - 0.9, 20.2))] for xc, y in ((21.5, 141.0), (21.5, 144.0), (21.0, 146.6))])
        if side == "rh":
            arm.mirror("x")
        B.part(f"body.bumper_rear_bracket_{side}", arm)
        at, n = on_grid_rear(rows, 24.6, 15.7)
        s = Sheet()
        along = (1.0, 0.0, 0.0)
        s.solid(stuck(Solid.revolve([(1.65, -0.2), (1.65, 0.2), (1.52, 0.4), (1.3, 0.42), (1.25, 0.3)], 36), at, n, along), 0)
        s.solid(stuck(Solid.revolve([(1.28, -0.1), (1.28, 0.32), (0.95, 0.42), (0.0, 0.5)], 36), at, n, along), 1)
        put(B, f"body.backup_lamp_{side}", sided(s, side), material=["chrome", "lens_clear"])

    # louvers: the assembly's origin is the hinge line at the roof
    hinge = louver_hinge_at(L, "lh")
    B.assembly("body.louver", at=(0.0, hinge[1], hinge[2]))
    put(B, "body.louver.slats", louvers(L), material=["paint_matte_black", "chrome"])
    loop = []
    for x, y in [(u, 91.9) for u in np.linspace(-19.2, 19.2, 15)] + [(w, y) for y, w in zip(np.linspace(93.0, 121.0, 10), np.linspace(20.1, 21.2, 10))]:
        loop.append(glass_point(L, x, y, 0.12))
    loop += [glass_point(L, x, 121.9, 0.12) for x in np.linspace(20.6, -20.6, 15)]
    loop += [glass_point(L, -w, y, 0.12) for y, w in zip(np.linspace(121.0, 93.0, 10), np.linspace(21.2, 20.1, 10))]
    B.part("body.louver.gasket", strip(loop, [(-0.3, -0.1), (0.3, -0.1), (0.2, 0.2), (-0.2, 0.2)], closed=True))
    roof = fasteners.machine_screw_mesh("12", 0.9, "pan", "zinc_plated")
    flat = fasteners.machine_screw_mesh("8", 0.6, "pan", "steel_black_oxide")
    for side in SIDES:
        leaf, seats = body_leaf(L, side)
        B.part(f"body.louver.hinge_{side}", leaf)
        B.fasteners(f"body.louver.hinge_{side}.roof_screw", "Louver hinge screw", roof, seats)
        latch, seats = louver_latch(L, side)
        B.part(f"body.louver.latch_{side}", latch)
        B.fasteners(f"body.louver.latch_{side}.screw", "Louver latch screw", flat, seats)

    build_spoiler(B, L)


def build_spoiler(B, L):
    d = L.spec.dim
    B.assembly("body.spoiler", at=(0.0, d("body.layout.deck_hinge_y"), d("body.layout.deck_hinge_z")))  # it rides on the lid
    B.part("body.spoiler.wing", wing(L))
    nut = fasteners.nut_mesh("1/4", "washer", finish="zinc_plated")
    screw = fasteners.machine_screw_mesh("8", 0.4, "pan", "zinc_plated")
    allen = allen_mesh()
    x0 = L.spec.dim("body.layout.spoiler_pedestal_x")
    zw = wing_z(L)
    for side in SIDES:
        sx = sign(side)
        x = sx * x0
        B.part(f"body.spoiler.pedestal_{side}", pedestal(L, side))
        p, n = deck_point(L, x, 136.85)
        B.part(f"body.spoiler.gasket_{side}", stuck(Solid.rbox(2.2, 5.8, 0.1, 0.95, steps=5), p, n, (1.0, 0.0, 0.0)))
        # the two plates inside the wing: outside and inside of the stanchion
        zc = zw + 0.18
        for name, off in (("retainer", sx * 1.0), ("pivot_plate", -sx * 1.0)):
            plate = Solid.rbox(1.0, 3.6, 0.07, 0.2, steps=3).rot("x", 7.0).move(x + off, 139.2, zw - 0.16)
            B.part(f"body.spoiler.{name}_{side}", plate)
            seats = []
            for k in (-1.25, 0.0, 1.25):
                seats.append(((x + off + (0.22 if k == 0.0 else -0.12) * 1.0, 139.2 + k, zw - 0.16 - 0.0 + k * math.tan(math.radians(7.0))), (0.0, math.sin(math.radians(7.0)), -1.0)))
            B.fasteners(f"body.spoiler.{name}_{side}.screw", "Spoiler plate screw", screw, seats)
        B.fasteners(f"body.spoiler.pedestal_{side}.nut", "Pedestal nut", nut, stud_seats(L, side))
        B.fasteners(f"body.spoiler.pedestal_{side}.pivot_bolt", "Wing angle bolt", allen, [((x + sx * 0.48, 139.6, zw - 0.75), (sx, 0.0, 0.0))])


def allen_mesh():
    """Socket-head cap screw, 1/4 x 3/4."""
    from ...common import kit

    def build_():
        head = Solid.cyl(0.19, 0.0, 0.25, 20, chamfer=0.02)
        head.cut(Solid.prism(circle(0.108, 6), 0.1, 0.4))
        return head.join(fasteners._shank(0.25, 0.75))

    return kit.custom_mesh(("allen", "1/4", 0.75), "allen_1-4x0.75", build_, "steel_black_oxide")
