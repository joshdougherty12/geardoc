"""Hood scoop, pins, cowl panel, wipers, mirror, handles, seals, hinges and latches, stripes, scripts, mouldings and emblems."""

import math

import numpy as np

from f150 import fasteners
from f150.shapes import cyl_between, xcyl, xprism, ycyl
from f150.solid import Solid, fillet_path

from ...common import kit
from . import letters
from .front import horse
from .glass import windshield_rows
from .layout import EDGE
from .place import SIDES, both, put, sided, sign, strip, stuck
from .skins import lip_face
from .structure import flange_at, plate, seal_path
from .surface import Sheet, cut, resample, spline, unit

FORE = (0.0, 1.0, 0.0)
DECAL = 0.035  # how far a stripe stands off the paint


# --------------------------------------------------------------------------- hood scoop, lamps, pins


def scoop_shape(L):
    """The scoop's surface as rows across, front to rear, and its foot on the hood."""
    foot = [(p[1], p[0]) for p in L.t.curve("scoop.hood")]
    crown = [(p[1], p[2]) for p in L.t.curve("scoop.hood_top")][1:]
    ys = np.concatenate([np.linspace(-8.2, -5.0, 5), np.linspace(-3.6, 17.3, 22)])
    halves = spline([(a, b) for a, b in foot[1:-1]] + [(17.4, 4.6)], 60)
    width = lambda y: float(np.interp(y, halves[:, 0], halves[:, 1]))
    top = lambda y: float(np.interp(y, spline(crown, 60)[:, 0], spline(crown, 60)[:, 1]))
    rows = []
    # across: a nearly flat top, a sharp stamped edge, then a side that stands up straight and flares into the hood
    flat = np.linspace(-1.0, 1.0, 13)
    down = (1.0, 0.75, 0.45, 0.18)  # from the foot up to just under the edge
    for y in ys:
        w = max(width(y), 5.6) if y < -5 else width(y)
        wt = w - min(0.55, 0.08 * w)
        h0 = max(top(y) - L.hood.z(0.0, y), 0.03)
        pts = [(-(wt + (w - wt) * t**2.2), 1.0 - t) for t in down]
        pts += [(s * wt, None) for s in flat]
        pts += [(wt + (w - wt) * t**2.2, 1.0 - t) for t in down[::-1]]
        row = []
        for x, k in pts:
            base = L.hood.z(x, y) + 0.02
            edge = base + h0 * 0.93
            z = base + h0 * (1.0 - 0.07 * (x / wt) ** 2) if k is None else base + (edge - base) * k
            lean = -0.9 * (1.0 if k is None else k) if y < -8.0 else 0.0  # the mouth leans forward at the top
            row.append((x, y + lean * 0.6, z))
        rows.append(row)
    return np.array(rows)


def hood_scoop(L):
    rows = scoop_shape(L)
    sheet = Sheet().grid(rows, out=(0.0, 0.0, 1.0), hard=(4, 16))
    # the mouth: a rolled lip, then a black duct
    lip = rows[0]
    mid = np.array([0.0, lip[0][1], L.hood.z(0.0, -8.2)])
    inner = lip * np.array([0.93, 1.0, 1.0])
    inner[:, 2] = mid[2] + (lip[:, 2] - mid[2]) * 0.86 + 0.02
    inner[:, 1] = lip[:, 1] + 0.12
    front = lip.copy()
    front[:, 1] -= 0.06
    sheet.grid([lip, front * 0.7 + inner * 0.3 + np.array([0, -0.08, 0]), inner], out=(0.0, -1.0, 0.0))
    back = inner.copy()
    back[:, 1] += 9.0
    back[:, 2] = np.maximum(inner[:, 2] - 0.4, [L.hood.z(p[0], p[1]) for p in back])
    sheet.grid([inner, back], mat=1, out=(0.0, 0.0, -1.0))
    foot = np.array([[p[0], p[1], min(p[2], L.hood.z(p[0], p[1]))] for p in back])
    sheet.grid([back, foot], mat=1, out=(0.0, -1.0, 0.0))
    return sheet


def scoop_lamp(L, side):
    x = sign(side) * 5.6
    rows = scoop_shape(L)
    d = (rows[:, :, 0] - x) ** 2 + (rows[:, :, 1] - 13.4) ** 2
    i, j = np.unravel_index(np.argmin(d), d.shape)
    p = rows[i, j]
    out = (0.0, 0.75, 0.66)
    lens = Solid.rbox(1.6, 0.8, 0.5, 0.3, rt=0.14, steps=3).move(0, 0, -0.1)
    rim = Solid.rbox(1.95, 1.15, 0.5, 0.42, rt=0.1, steps=3).move(0, 0, -0.35)
    s = Sheet()
    s.solid(stuck(lens, p, out, (1.0, 0.0, 0.0)), 0)
    s.solid(stuck(rim, p, out, (1.0, 0.0, 0.0)), 1)
    return s


PIN_AT = (14.3, -21.7)


def hood_spot(L, x, y):
    uv = L.hood.find_xy(x, y)
    return L.hood.at(*uv)[0], L.hood.normal(*uv)[0] * (1.0 if L.hood.normal(*uv)[0][2] > 0 else -1.0)


def pin_clip(L, side):
    """The hairpin clip through the pin, and the lanyard that keeps it."""
    sx = sign(side)
    x, y = sx * PIN_AT[0], PIN_AT[1]
    p, n = hood_spot(L, x, y)
    z = p[2] + 0.62
    r = 0.055
    loop = [(x - sx * 0.75, y - 0.1, z), (x + sx * 0.2, y, z), (x + sx * 1.1, y + 0.05, z), (x + sx * 1.55, y + 0.1, z), (x + sx * 1.75, y + 0.3, z), (x + sx * 1.55, y + 0.5, z), (x + sx * 1.1, y + 0.46, z), (x + sx * 0.5, y + 0.34, z), (x - sx * 0.05, y + 0.3, z), (x - sx * 0.6, y + 0.5, z)]
    clip = Solid.pipe(spline(loop, 30).tolist(), r, 8)
    ring = Solid.torus(0.32, 0.04, 16, 6).rot("x", 90).move(x + sx * 2.05, y + 0.3, z - 0.1)
    end = hood_spot(L, sx * 20.0, -23.4)[0]
    a = np.array([x + sx * 2.35, y + 0.3, z - 0.2])
    mid1 = hood_spot(L, x + sx * 3.4, y + 1.9)[0] + np.array([0, 0, 0.07])
    mid2 = hood_spot(L, x + sx * 4.8, y + 0.8)[0] + np.array([0, 0, 0.07])
    cable = Solid.pipe(spline([a, mid1, mid2, end + np.array([0, 0, 0.1])], 24).tolist(), 0.05, 7)
    tab = stuck(Solid.rbox(0.7, 0.7, 0.16, 0.3, rt=0.06, steps=4), end, hood_spot(L, sx * 20.0, -23.4)[1], (1.0, 0.0, 0.0))
    return clip.join(ring, cable, tab)


# --------------------------------------------------------------------------- cowl, wipers, mirror, handles


def cowl_panel(L):
    s = L.body
    side = []
    for y in np.linspace(20.75, 34.4, 10):
        p = s.at(y, s.vE)[0]
        side.append(p + np.array([-0.12, 0.0, -0.02]))
    side = np.array(side)
    n = len(side)
    hood_rear = spline([(0.0, 19.0), (12.0, 19.4), (25.1, 20.6)], 24)
    foot = windshield_rows(L)[0]
    foot = foot[foot[:, 0] >= -1e-6]
    rows = []
    for k in range(n):
        t = k / (n - 1)
        row = []
        for u in np.linspace(0.0, 1.0, 15):
            fx = u * 25.1
            fy = float(np.interp(fx, hood_rear[:, 0], hood_rear[:, 1])) + 0.14
            uv = L.hood.find_xy(min(fx, 24.6), 18.6)
            fz = float(np.interp(u, [0.0, 0.5, 0.8, 1.0], [35.58, 35.42, 34.98, side[0][2]]))
            rx = u * 28.4
            ry = float(np.interp(rx, foot[:, 0], foot[:, 1])) + 0.15
            rz = float(np.interp(rx, foot[:, 0], foot[:, 2])) - 0.02
            p = np.array([fx, fy, fz]) * (1 - t) + np.array([rx, ry, rz]) * t
            e = np.array([25.1, hood_rear[-1][1] + 0.14, side[0][2]]) * (1 - t) + np.array([28.4, float(np.interp(28.4, foot[:, 0], foot[:, 1])) + 0.15, float(np.interp(28.4, foot[:, 0], foot[:, 2])) - 0.02]) * t
            p = p + (side[k] - e) * u**2
            row.append(p)
        rows.append(row)
    rows = np.array(rows)
    sheet = Sheet().grid(rows, out=(0.0, 0.0, 1.0))
    lip = rows[0] + np.array([0.0, 0.12, -1.6])
    sheet.grid([rows[0], lip], mat=1, out=(0.0, -1.0, 0.0))  # seen down the hood's rear gap: dark
    edge = rows[:, -1] + np.array([0.02, 0.0, -0.5])
    sheet.grid([rows[:, -1], edge], mat=1, out=(1.0, 0.0, 0.0))
    sheet = both(sheet)
    # air slots
    for sx in (-1.0, 1.0):
        for x in np.arange(2.6, 21.0, 1.35):
            i = 4
            j = int(np.argmin(abs(rows[i, :, 0] - x)))
            z = float(np.interp(x, rows[i, :, 0], rows[i, :, 2]))
            y = float(np.interp(x, rows[i, :, 0], rows[i, :, 1]))
            slope = (rows[i + 1, j, 2] - rows[i - 1, j, 2]) / (rows[i + 1, j, 1] - rows[i - 1, j, 1])
            slot = Solid.rbox(0.42, 3.4, 0.05, 0.2, steps=3).rot("x", math.degrees(math.atan(slope))).move(sx * x, y, z - 0.005)
            sheet.solid(slot, 1)
    return sheet


def wiper(L, side):
    rows = windshield_rows(L, 25)
    n = unit(np.array([0.0, -0.58, 0.81]))

    def on_glass(x, t, lift):
        i = t * 24
        a, b = rows[int(i)], rows[min(int(i) + 1, 24)]
        row = a * (1 - i % 1) + b * (i % 1)
        return np.array([x, np.interp(x, row[:, 0], row[:, 1]), np.interp(x, row[:, 0], row[:, 2])]) + n * lift

    x0 = 17.0 if side == "lh" else -2.0
    blade = [on_glass(x0 - 1.5 - 15.0 * t, 0.055 + 0.05 * t, 0.2) for t in np.linspace(0.0, 1.0, 7)]
    out = strip(blade, [(-0.05, -0.2), (0.05, -0.2), (0.12, 0.12), (0.0, 0.3), (-0.12, 0.12)], up=tuple(n))
    root = on_glass(x0, 0.0, 0.0) + np.array([0.0, -1.5, -0.15])
    out.join(Solid.cyl(0.52, -0.3, 0.35, 16, chamfer=0.1).aim((0.0, -0.1, 1.0), tuple(root)))
    mid = on_glass(x0 - 9.0, 0.08, 0.62)
    bend = root * 0.55 + mid * 0.45 + np.array([0.0, 0.0, 0.35])
    arm = [root + np.array([0, 0, 0.35]), bend, mid]
    out.join(strip(arm, [(-0.24, -0.06), (0.24, -0.06), (0.16, 0.08), (-0.16, 0.08)], up=(0.0, 0.0, 1.0)))
    return out


def mirror(L):
    """The left outside mirror: a body-colored shell with its glass to the rear."""
    cx, cy, cz = 36.4, 44.0, 35.7
    rings = []
    from f150.solid import rrect

    for y, k in ((-2.3, 0.18), (-2.1, 0.5), (-1.5, 0.78), (-0.5, 0.94), (0.6, 1.0), (1.2, 1.0), (1.32, 0.97)):
        rings.append([(cx + a, cy + y - 0.06 * a, cz + b) for a, b in rrect(5.6 * k, 3.5 * k, 1.0 * k, 5)])
    shell = Solid.loft(rings)
    s = Sheet()
    s.solid(shell, 0, 40.0)
    glass = Solid.loft([[(cx + a, cy + y - 0.06 * a, cz + b) for a, b in rrect(5.0, 2.95, 0.8, 5)] for y in (1.2, 1.38)])
    s.solid(glass, 1)
    uv = L.body.side(42.6, 33.0)
    p, n = L.body.at(*uv)[0], L.body.normal(*uv)[0]
    foot = []
    for t in np.linspace(0.0, 1.0, 5):
        c = (p - n * 0.15) * (1 - t) + np.array([cx - 1.6, cy - 0.4, cz - 1.2]) * t
        w, d = 1.1 - 0.3 * t + 0.8 * (1 - t) ** 3, 2.6 - 1.0 * t + 1.2 * (1 - t) ** 3
        foot.append([(c[0] + a, c[1] + b, c[2] - 0.35 * a * (1 - t)) for a, b in rrect(w, d, 0.45 * w, 4)])
    s.solid(Solid.loft(foot), 0, 40.0)
    return s


def handle(L):
    s = L.body
    uv = s.side(78.5, 31.2)
    p, n = s.at(*uv)[0], s.normal(*uv)[0]
    out = Sheet()
    plate_ = Solid.rbox(6.6, 1.75, 0.2, 0.8, rt=0.08, steps=5).move(0, 0, -0.08)
    out.solid(stuck(plate_, p, n, FORE), 0)
    out.solid(stuck(Solid.rbox(5.6, 0.75, 0.05, 0.3, steps=3).move(0.1, -0.35, 0.1), p, n, FORE), 1)
    grip = Solid.loft([[(x, a, b + 0.1) for a, b in ((-0.1 - w, 0.12), (-0.1 - w, 0.3), (0.05, 0.42), (0.62, 0.28), (0.62, 0.02))] for x, w in ((-3.0, 0.1), (-2.6, 0.5), (0.0, 0.62), (2.4, 0.5), (2.9, 0.1))])
    out.solid(stuck(grip, p, n, FORE), 0)
    return out


def door_parts(B, L, side):
    s = L.body
    sx = sign(side)
    d = f"body.door_{side}"
    put(B, f"{d}.handle", sided(handle(L), side), material=["chrome", "paint_matte_black"])
    uv = s.low(80.6, 26.9) if False else s.side(80.6, 28.4)
    p, n = s.at(*uv)[0], s.normal(*uv)[0]
    lock = Sheet()
    body = Solid.revolve([(0.62, -0.1), (0.62, 0.08), (0.5, 0.16), (0.4, 0.14), (0.0, 0.16)], 24)
    body.join(Solid.block(-0.04, 0.04, -0.22, 0.22, 0.14, 0.18))
    lock.solid(stuck(body, p, n, FORE))
    put(B, f"{d}.lock", sided(lock, side))
    latch = Solid.rbox(1.3, 3.2, 0.5, 0.2).rot("x", -90).move(31.75, 82.75, 25.6)
    latch.join(ycyl(0.42, 82.9, 83.14, 31.75, 25.8, 16))
    striker = Solid.rbox(1.4, 3.0, 0.14, 0.2, steps=3).rot("x", 90).move(31.8, 83.52, 25.6)
    striker.join(ycyl(0.25, 83.0, 83.5, 31.9, 25.8, 14))
    for shape, name in ((latch, f"{d}.latch"), (striker, f"body.door_striker_{side}")):
        if sx < 0:
            shape.mirror("x")
        B.part(name, shape)
    # belt weatherstrip, along the top of the door skin
    path = [s.at(y, s.vE + 0.22)[0] for y in np.linspace(38.4, 82.6, 16)]
    up = [s.normal(y, s.vE + 0.4)[0] for y in np.linspace(38.4, 82.6, 16)]
    seal = strip(path, [(-0.3, -0.1), (0.12, -0.1), (0.1, 0.08), (-0.26, 0.2)], frame=up)
    if sx < 0:
        seal.mirror("x")
    B.part(f"{d}.belt_seal", seal)
    # hinges
    hx, hy = L.spec.dim("body.layout.door_hinge_x"), L.spec.dim("body.layout.door_hinge_y")
    for name, z in (("upper", 27.5), ("lower", 17.5)):
        h = Solid.block(31.3, 33.1, hy - 1.15, hy - 0.95, z - 1.4, z + 1.4, chamfer=0.05)
        h.join(Solid.block(32.75, 33.15, hy - 1.0, hy + 0.1, z - 1.25, z - 0.45), Solid.block(32.75, 33.15, hy - 1.0, hy + 0.1, z + 0.45, z + 1.25))
        h.join(Solid.cyl(0.27, z - 1.45, z + 1.45, 14, chamfer=0.05).move(hx, hy, 0.0))
        h.join(Solid.block(32.8, 33.15, hy - 0.1, hy + 0.7, z - 0.42, z + 0.42), Solid.block(31.4, 33.2, hy + 0.62, hy + 0.8, z - 1.3, z + 1.3, chamfer=0.05))
        if name == "lower":
            h.join(Solid.block(30.7, 31.0, hy - 1.0, hy + 4.0, z + 1.7, z + 2.0))
        if sx < 0:
            h.mirror("x")
        B.part(f"body.door_hinge_{side}_{name}", h)
    # weatherstrip round the opening
    low = [(29.0, L.door_front(z) + 1.75, z) for z in (33.6, 31.0, 28.0, 24.0, 20.0, 17.0)]
    low += [(29.0, L.door_front(15.2) + 2.6, 15.2)] + [(28.9, y, 15.15) for y in (42.0, 55.0, 70.0, 79.0)]
    low += [(29.0, L.DOOR_REAR - 1.75, z) for z in (17.0, 20.0, 24.0, 28.0, 31.0, 33.6)]
    ring = Solid.pipe(spline(low, 60).tolist(), 0.27, 7)
    top = [s.at(*s.wall(y, z))[0] - s.normal(*s.wall(y, z))[0] * 0.42 for y, z in ((39.6, 34.6), (43.0, 37.2), (47.0, 40.4), (50.9, 43.3), (54.3, 45.5), (58.0, 45.95), (66.0, 46.0), (74.0, 45.7), (82.0, 44.7))]
    ring.join(Solid.pipe(spline(top, 40).tolist(), 0.24, 7))
    if sx < 0:
        ring.mirror("x")
    B.part(f"body.door_seal_{side}", ring)


# --------------------------------------------------------------------------- quarter scoop


def quarter_scoop(L):
    """The dished panel behind the scoop's mouth: in from the door's edge, back behind the quarter's lip."""
    s = L.body
    sheet = Sheet()
    rows = []
    for y in np.linspace(83.9, 94.6, 13):
        k = float(np.clip((y - 84.0) / 7.6, 0.0, 1.0))
        deep = 0.5 + 1.15 * k * k * (3 - 2 * k)
        zt = float(np.interp(y, [84.0, 88.0, 91.4], [32.5, 33.3, 33.4])) + 0.1
        zb = float(np.interp(y, [84.0, 89.6, 91.6], [26.8, 26.5, 26.6]))
        row = []
        for t in np.linspace(0.0, 1.0, 15):
            uv = s.side(y, zb + (zt - zb) * t)
            p, n = s.at(*uv)[0], s.normal(*uv)[0]
            edge = min(1.0, 5.0 * min(t, 1 - t)) ** 0.5
            row.append(p - n * (0.42 + (deep - 0.42) * edge))
        rows.append(row)
    sheet.grid(rows[:11], out=(1.0, 0.0, 0.0))
    sheet.grid(rows[10:], mat=1, out=(1.0, 0.0, 0.0))
    outer = [r + (np.array([s.at(*s.side(93.0, p[2]))[0] for p in r]) - r) * 0.96 for r in [np.array(rows[-2])]][0]
    sheet.grid([rows[-2], outer], mat=1, out=(0.0, -1.0, 0.0))
    return sheet


# --------------------------------------------------------------------------- stripes and badges


def band(L, loop):
    return cut(L.body, [loop], step=(2.5, 0.7), edge=0.8, hem=0.0, lift=DECAL)


def rocker_stripe(L, y0, y1):
    """A black band between two pinstripes; ``y0`` and ``y1`` give the ends at a height."""
    z0, z1 = L.numbers("body.layout.stripe_rocker")[:2]
    pin, gap = 0.18, 0.22
    out = Sheet()
    for a, b in ((z0, z0 + pin), (z0 + pin + gap, z1 - pin - gap), (z1 - pin, z1)):
        m = (a + b) / 2
        ys = lambda z: np.linspace(y0(z), y1(z), 16)
        loop = [L.body.low(y, a) for y in ys(a)] + [L.body.low(y1(m), m)] + [L.body.low(y, b) for y in ys(b)[::-1]] + [L.body.low(y0(m), m)]
        out.join(band(L, loop))
    return out


def arch_y(L, name, side):
    pts = [(z, y) for _, y, z in L.t.curve(name) if (y > 0.0 if name == "arch.front" else y < 108.0)]
    pts.sort()
    return lambda z: float(np.interp(z, [p[0] for p in pts], [p[1] for p in pts])) + side * 0.35


def stripes(B, L, side):
    g = 0.14
    af, ar = arch_y(L, "arch.front", 1.0), arch_y(L, "arch.rear", -1.0)
    df0, df1 = (lambda z: L.door_front(z) - g), (lambda z: L.door_front(z) + g)
    dr0, dr1 = (lambda z: L.DOOR_REAR - g), (lambda z: L.DOOR_REAR + g)
    f, d = f"body.fender_{side}", f"body.door_{side}"
    put(B, f"{f}.stripe_rocker", sided(rocker_stripe(L, af, df0), side))
    put(B, f"{d}.stripe_rocker", sided(rocker_stripe(L, df1, dr0), side))
    put(B, f"body.stripe_rocker_{side}", sided(rocker_stripe(L, dr1, ar), side))


# --------------------------------------------------------------------------- Mustang script and wheel opening mouldings

# The script's strokes, in x-heights: slanted, joined, the M standing tall.
SCRIPT = [
    [(0.0, 0.05), (0.18, 0.9), (0.42, 1.85), (0.55, 2.15), (0.66, 1.7), (0.74, 0.9), (0.82, 0.25), (0.98, 0.9), (1.18, 1.75), (1.32, 2.15), (1.42, 1.6), (1.46, 0.75), (1.5, 0.2), (1.62, 0.02), (1.8, 0.15),
     (1.96, 0.62), (2.04, 0.95), (2.04, 0.5), (2.1, 0.08), (2.28, 0.0), (2.46, 0.3), (2.6, 0.78), (2.66, 0.98), (2.66, 0.5), (2.7, 0.1), (2.84, 0.02), (3.02, 0.2),
     (3.2, 0.62), (3.32, 1.0), (3.46, 0.62), (3.48, 0.28), (3.36, 0.04), (3.18, 0.04), (3.3, 0.12), (3.56, 0.16), (3.78, 0.42), (3.98, 1.1), (4.12, 1.75),
     (4.04, 1.0), (3.98, 0.35), (4.06, 0.04), (4.26, 0.08), (4.48, 0.42), (4.7, 0.9), (4.58, 0.98), (4.36, 0.82), (4.28, 0.42), (4.38, 0.06), (4.58, 0.22), (4.74, 0.88),
     (4.76, 0.4), (4.84, 0.06), (5.02, 0.1), (5.18, 0.55), (5.3, 0.98), (5.32, 0.5), (5.34, 0.02), (5.42, 0.5), (5.6, 0.92), (5.78, 0.9), (5.84, 0.5), (5.86, 0.1), (6.02, 0.04), (6.2, 0.3),
     (6.42, 0.88), (6.3, 0.98), (6.1, 0.8), (6.04, 0.4), (6.14, 0.08), (6.34, 0.2), (6.48, 0.9), (6.44, 0.1), (6.34, -0.6), (6.08, -0.92), (5.8, -0.8), (5.84, -0.5), (6.3, -0.22), (7.1, 0.0)],
    [(3.72, 1.12), (4.08, 1.18), (4.42, 1.18)],  # the t's bar
]


def script(L):
    """The chrome Mustang script, left fender: raised strokes with bevelled edges, bent to the skin."""
    from .surface import spline as smooth

    y0, y1 = L.numbers("body.layout.script_y")[:2]
    z0 = L.spec.dim("body.layout.script_z")
    span = max(x + 0.25 * y for line in SCRIPT for x, y in line)
    k = (y1 - y0) / span  # inches per x-height
    w, t = 0.15, 0.09
    out = Sheet()
    for line in SCRIPT:
        pts = smooth([(x + 0.25 * y, y) for x, y in line], step=0.05)  # slanted 14 degrees
        tan = np.gradient(pts, axis=0)
        tan /= np.maximum(np.linalg.norm(tan, axis=1, keepdims=True), 1e-9)
        nrm = np.stack([-tan[:, 1], tan[:, 0]], axis=1)
        rings = []
        for (u, v), (nu, nv) in zip(pts, nrm):
            ring = []
            for a, h in ((-w / 2, 0.0), (-w * 0.32, t), (w * 0.32, t), (w / 2, 0.0)):
                uu, vv = u * k + nu * a, v * k + nv * a
                uv = L.body.side(y0 + uu, z0 + vv)
                p, n = L.body.at(*uv)[0], L.body.normal(*uv)[0]
                ring.append(tuple(p + n * (h + 0.01)))
            rings.append(ring)
        out.solid(Solid.loft(rings), 0, sharp=35.0)
    return out


def arch_moulding(L, name, keep):
    """A thin bright moulding over a wheel opening's lip, as a Sheet."""
    s = L.body
    edge = [(y, z) for y, z in spline([(p[1], p[2]) for p in L.t.curve(name)], 160) if keep(y, z)]
    wide, proud = L.numbers("body.layout.arch_moulding")[:2]
    rows = []
    for k, (y, z) in enumerate(edge):
        uv = s.low(y, z) if z < s.row(y)[s.kW][2] else s.side(y, z)
        p, n = s.at(*uv)[0], s.normal(*uv)[0]
        a = np.array(edge[min(k + 1, len(edge) - 1)]) - np.array(edge[max(k - 1, 0)])
        tan = unit(np.array([0.0, a[0], a[1]]))
        tan = unit(tan - n * (tan @ n))
        out = unit(np.cross(n, tan))  # in the skin, away from the opening
        mid = np.array([0.0, 108.0 if name == "arch.rear" else 0.0, 13.0])
        if out @ (p - mid) < 0.0:
            out = -out
        section = [(-0.05, -0.12), (-0.03, 0.05), (0.04, proud * 0.8), (wide * 0.35, proud), (wide * 0.8, proud * 0.75), (wide, 0.0)]
        rows.append([p + out * a_ + n * h for a_, h in section])
    sheet = Sheet()
    sheet.grid(rows, out=None, normals=None, hard=(1, 2))
    return sheet


def emblem(L, side):
    uv = L.body.side(93.0, 40.3)
    p, n = L.body.at(*uv)[0], L.body.normal(*uv)[0]
    if side == "rh":
        p, n = p * np.array([-1, 1, 1]), n * np.array([-1, 1, 1])
    s = Sheet()
    along = (0.0, sign(side), 0.0)
    s.solid(stuck(Solid.revolve([(1.55, -0.2), (1.55, 0.14), (1.45, 0.22), (1.32, 0.16), (1.32, -0.2)], 36, closed=True), p, n, along), 0)
    s.solid(stuck(Solid.cyl(1.4, -0.1, 0.12, 36), p, n, along), 1)
    s.solid(stuck(horse(0.66, 0.1).move(0, 0, 0.1), p, n, along), 0)
    return s


def deck_letters(L):
    out = Solid()
    text, total = "MUSTANG", 29.0
    h = 1.0
    xs = np.linspace(total / 2 - 0.5, -total / 2 + 0.5, len(text))  # read from behind: left is +X
    for ch, x in zip(text, xs):
        line = np.array(lip_face(L, [abs(x)])[0])[2:-1]
        z = 33.4
        y = float(np.interp(-z, -line[:, 2], line[:, 1]))
        k = int(np.argmin(abs(line[:, 2] - z)))
        t = line[min(k + 1, len(line) - 1)] - line[k - 1]
        n = unit(np.array([0.0, -t[2], t[1]]))
        one = letters.letter(ch, h, 0.22, 0.14).move(-letters.width(ch, h) / 2, -h / 2, 0.0)
        out.join(stuck(one, (x, y - 0.02, z), n, (-1.0, 0.0, 0.0)))
    return out


# --------------------------------------------------------------------------- hood and lid ironmongery


def hood_iron(B, L):
    d = L.spec.dim
    for side in SIDES:
        sx = sign(side)
        # hinge: a plate on the apron, two links, a strap under the hood, and the spring
        x = 23.85
        plate_ = xprism([(9.4, 29.2), (16.9, 29.2), (17.2, 31.6), (9.2, 31.2)], x - 0.16, x)
        strap_z = min(L.hood.z(21.2, 3.0), L.hood.z(21.2, 9.0)) - 0.78
        strap = Solid.block(20.4, 22.0, 2.0, 10.0, strap_z - 0.16, strap_z, chamfer=0.04)
        strap.join(Solid.block(21.9, 22.05, 4.0, 13.0, strap_z - 1.0, strap_z))
        for a, b in (((23.4, 11.0, 30.2), (22.2, 8.0, strap_z - 0.6)), ((23.4, 15.8, 30.6), (22.2, 12.4, strap_z - 0.6))):
            strap.join(cyl_between(a, b, 0.2, 8))
            strap.join(cyl_between((x, a[1], a[2]), (23.1, a[1], a[2]), 0.28, 12))
        spring = kit.extension_spring((23.2, 9.8, 29.6), (22.9, 17.4, 32.3), 0.5, 0.075, turns=13, segments=10)
        unit_ = plate_.join(strap, spring)
        if sx < 0:
            unit_.mirror("x")
        B.part(f"body.hood_hinge_{side}", unit_)
        bolt = fasteners.hex_bolt_mesh("5/16", 0.8)
        B.fasteners(f"body.hood_hinge_{side}.bolt", "Hood hinge bolt", bolt, [((sx * (x - 0.16), yy, zz), (-sx, 0.0, 0.0)) for yy, zz in ((10.1, 30.8), (13.3, 30.2), (16.6, 29.7))])
        # pins
        px, py = sx * PIN_AT[0], PIN_AT[1]
        p, n = hood_spot(L, px, py)
        B.part(f"body.hood.pin_plate_{side}", stuck(Solid.revolve([(1.2, 0.01), (1.2, 0.05), (1.05, 0.12), (0.35, 0.12), (0.3, 0.05), (0.3, 0.01)], 32, closed=True), p, n, (1.0, 0.0, 0.0)))
        base = 30.9
        pin = Solid.revolve([(0.0, p[2] + 1.15), (0.1, p[2] + 1.13), (0.19, p[2] + 0.95), (0.19, base - 0.8), (0.0, base - 0.8)], 16).move(px, py, 0.0)
        pin.join(Solid.cyl(0.42, base - 0.1, base + 0.12, 6).move(px, py, 0.0), Solid.cyl(0.36, base + 0.12, base + 0.4, 6).move(px, py, 0.0))
        pin.join(Solid.block(min(px, px - sx * 0.1) - 0.7, max(px, px) + 0.7, py - 2.6, py + 0.7, base - 0.28, base - 0.1))
        B.part(f"body.hood_pin_{side}", pin)
        B.part(f"body.hood_clip_{side}", pin_clip(L, side))
        # fender to apron
        seats = []
        for y in (-21.0, -13.0, -5.0, 3.0, 10.5, 17.2):
            fx, _, fz = flange_at(L, y)
            seats.append(((sx * fx, y, fz + 0.06), (0.0, 0.0, 1.0)))
        B.fasteners(f"body.fender_{side}.apron_bolt", "Fender bolt", fasteners.bolt_mesh("5/16", 0.9, "washer"), seats)
    seats = []
    for sx in (1, -1):
        strap_z = min(L.hood.z(21.2, 3.0), L.hood.z(21.2, 9.0)) - 0.78
        seats += [((sx * 21.0, y, strap_z - 0.16), (0.0, 0.0, -1.0)) for y in (3.4, 8.6)]
    B.fasteners("body.hood.hinge_bolt", "Hood bolt", fasteners.bolt_mesh("5/16", 0.9, "washer"), seats)
    # latch
    support = strip([(0.0, -23.4, 31.03), (0.0, -25.2, 31.0), (0.0, -29.0, 30.1), (0.0, -33.6, 29.4)], [(-2.2, -0.5), (-2.1, -0.5), (-2.1, -0.06), (2.1, -0.06), (2.1, -0.5), (2.2, -0.5), (2.2, 0.06), (-2.2, 0.06)])
    B.part("body.hood_latch_support", support)
    B.fasteners("body.hood_latch_support.bolt", "Latch support bolt", fasteners.bolt_mesh("5/16", 0.8, "washer"), [((-1.4, -24.0, 31.08), (0, 0, 1)), ((0.0, -23.8, 31.08), (0, 0, 1)), ((1.4, -24.0, 31.08), (0, 0, 1))])
    latch = Solid.rbox(3.0, 2.0, 0.16, 0.4, rt=0.04).move(0.0, -31.2, 29.78)
    latch.join(Solid.block(-0.9, -0.75, -32.0, -30.4, 29.8, 30.9), Solid.block(0.75, 0.9, -32.0, -30.4, 29.8, 30.9), xcyl(0.16, -0.95, 0.95, -31.2, 30.5, 12), Solid.block(-0.2, 0.2, -31.8, -30.8, 29.9, 30.6))
    latch.join(Solid.pipe([(0.0, -30.8, 29.8), (1.6, -31.6, 29.6), (2.4, -34.4, 28.9), (2.4, -36.0, 28.3)], 0.12, 8))
    B.part("body.hood_latch", latch)
    z = L.hood.z(0.0, -31.2) - 0.7
    striker = Solid.rbox(2.6, 1.8, 0.14, 0.4).move(0.0, -31.2, z)
    striker.join(Solid.pipe(fillet_path([(-0.55, -31.2, z), (-0.55, -31.2, z - 1.2), (0.55, -31.2, z - 1.2), (0.55, -31.2, z)], 0.3, 4), 0.14, 10))
    B.part("body.hood.striker", striker)


def lid_iron(B, L):
    from .rear import deck_point

    x0 = L.spec.dim("body.layout.deck_hinge_x")
    bolt_seats = []
    under = lambda y: deck_point(L, x0, y)[0][2] - 0.72
    for side in SIDES:
        sx = sign(side)
        path = [(x0, 122.6, 33.4), (x0, 123.6, 32.2), (x0, 125.2, 31.9), (x0, 126.6, 32.9), (x0, 127.3, 34.6), (x0, 128.4, under(128.4) - 0.1), (x0, 130.0, under(130.0)), (x0, 133.6, under(133.6))]
        arm = strip(spline(path, 26), [(-0.45, -0.16), (0.45, -0.16), (0.45, 0.0), (-0.45, 0.0)], up=(0.0, 0.3, 1.0) if False else (0.0, -0.5, 1.0))
        arm.join(Solid.block(x0 - 1.2, x0 + 1.2, 121.6, 123.4, 32.8, 35.2, chamfer=0.1))
        if sx < 0:
            arm.mirror("x")
        B.part(f"body.deck_lid_hinge_{side}", arm)
        y = 123.2 if side == "lh" else 124.1
        bar = [(x0 - 0.2, y - 0.6, 33.2), (x0 - 1.2, y - 0.4, 33.0), (x0 - 2.0, y, 33.9), (0.0, y, 35.2), (-x0 + 2.4, y, 33.9), (-x0 + 1.4, y - 0.3, 33.1)]
        B.part(f"body.deck_lid_torsion_bar_{side}", Solid.pipe(fillet_path([(sx * a, b, c) for a, b, c in bar], 0.6, 4), 0.2, 8))
        for yy in (130.4, 132.8):
            bolt_seats.append(((sx * x0, yy, under(yy) - 0.17), (0.0, 0.0, -1.0)))
    B.fasteners("body.deck_lid.hinge_bolt", "Deck lid bolt", fasteners.bolt_mesh("5/16", 0.8, "washer"), bolt_seats)
    B.part("body.deck_lid_seal", strip(seal_path(L), [(-0.35, -0.12), (0.35, -0.12), (0.2, 0.17), (-0.2, 0.17)]))
    lz = L.body.at(141.2, 0.0)[0][2] - 0.75
    latch = Solid.block(-1.2, 1.2, 140.4, 142.2, lz - 1.5, lz, chamfer=0.1)
    latch.join(Solid.block(-0.4, 0.4, 142.0, 142.6, lz - 1.8, lz - 0.6, chamfer=0.05))
    B.part("body.deck_lid.latch", latch)
    striker = Solid.block(-1.4, 1.4, 142.3, 145.2, 30.9, 31.05)
    striker.join(Solid.pipe(fillet_path([(-0.5, 142.4, 31.0), (-0.5, 142.4, lz - 1.1), (0.5, 142.4, lz - 1.1), (0.5, 142.4, 31.0)], 0.25, 4), 0.14, 10))
    B.part("body.deck_lid_striker", striker)
    B.part("body.deck_lid.letters", deck_letters(L))


def build(B, L):
    put(B, "body.hood.scoop", hood_scoop(L), material=["paint_laser_red", "paint_matte_black"])
    put(B, "body.cowl_panel", cowl_panel(L), material=["paint_laser_red", "paint_matte_black"])
    scoop = quarter_scoop(L)
    for side in SIDES:
        put(B, f"body.hood.turn_lamp_{side}", scoop_lamp(L, side), material=["lens_amber", "paint_laser_red"])
        put(B, f"body.unibody.scoop_{side}", sided(scoop, side), material=["paint_laser_red", "paint_matte_black"])
        B.part(f"body.wiper_{side}", wiper(L, side))
        door_parts(B, L, side)
        stripes(B, L, side)
        put(B, f"body.fender_{side}.script", sided(script(L), side))
        put(B, f"body.fender_{side}.arch_moulding", sided(arch_moulding(L, "arch.front", lambda y, z: z > 12.4), side))
        put(B, f"body.arch_moulding_rear_{side}", sided(arch_moulding(L, "arch.rear", lambda y, z: z > 11.9), side))
        put(B, f"body.emblem_{side}", emblem(L, side), material=["chrome", "paint_matte_black"])
    d = L.spec.dim
    put(B, "body.mirror", mirror(L), origin=(d("body.layout.door_hinge_x"), d("body.layout.door_hinge_y"), 22.5), material=["paint_laser_red", "chrome"])
    hood_iron(B, L)
    lid_iron(B, L)
