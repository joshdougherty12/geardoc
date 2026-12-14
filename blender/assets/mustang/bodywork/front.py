"""The nose: fender extensions, headlamps, grille, front bumper, valance, turn lamps and side markers."""

import math

import numpy as np

from f150.shapes import ycyl, yrevolve
from f150.solid import Solid, circle, rrect

from .layout import EDGE
from .place import SIDES, both, frame, put, sided, sign, strip, stuck
from .surface import Sheet, cut, densify, resample, spline, unit

LAMP_R = 2.875


# --------------------------------------------------------------------------- fender extension and headlamps


# the fender extension's front edge down the outside of the outer lamp, as (y, z): it sweeps back past the
# lamp's glass at the lamp's own height, so that the whole lamp shows from in front
OUTER = ((-30.0, 26.4), (-28.6, 25.6), (-27.2, 24.6), (-26.3, 23.4), (-25.9, 22.0), (-26.0, 20.8), (-26.6, 19.6))
BROW = ((21.0, -32.85), (22.5, -32.8), (24.5, -32.7), (26.4, -32.45), (28.0, -31.8), (29.2, -31.0))  # x, y along the top
# the outer lamp's pocket below and inside the lamp: along the floor from the outside in, then up beside the grille
FLOOR = ((30.5, -28.6, 19.55), (28.0, -30.9, 19.55), (26.3, -32.3, 19.6), (26.3, -32.5, 22.0), (26.3, -32.6, 25.0), (26.3, -32.6, 27.8))


def nose_edge(L):
    """The front edge of the fender extension, from the hood gap round to the bumper, as (u, v) on the body skin."""
    s = L.body
    top = [s.ledge(y, x) for x, y in BROW]
    out = [s.low(y, z) for y, z in OUTER]
    return [(-32.9, s.vE + 0.1)] + top + out


def extension(L):
    s = L.body
    y0 = L.NOSE_SEAM - EDGE
    loop = nose_edge(L)
    loop += [s.low(y0, 19.5), s.low(y0, 22.0), s.low(y0, 26.0)]
    for x, y in ((32.0, -24.1), (30.6, -24.4), (28.4, -25.9), (26.0, -27.2), (23.5, -28.6)):
        loop.append(s.ledge(y - EDGE, x))
    loop += [(-29.4 - 2 * EDGE, s.vE + 0.1), (-31.0, s.vE + 0.1)]

    def hem(p):
        x, y, z = p
        seam = y > y0 - 0.3 or (z > 28.0 and y > -32.6 and x < 26.0)  # the fender's seam and the hood gap
        return 0.5 if seam else 0.0  # the front edge runs straight into the lamp's pocket: a sharp brow

    return cut(s, [loop], step=(0.9, 0.8), edge=0.4, hem=hem, rings=(0.3,))


def lamp_bowl(L, count=72):
    """The outer lamp's pocket: from the extension's front edge straight back, then in to the lamp."""
    s = L.body
    rim = densify(nose_edge(L)[4:], 0.25)
    edge = np.array([s.at(*uv)[0] for uv in rim])
    loop = np.vstack([edge, FLOOR])
    loop = resample(np.vstack([loop, loop[:1]]), count + 1)[:-1]
    cx, cy, cz = L.lamp_out
    r = LAMP_R + 0.16
    ang = np.unwrap(np.arctan2(loop[:, 2] - cz, loop[:, 0] - cx))
    ring = np.stack([cx + r * np.cos(ang), np.full(count, cy + 0.25), cz + r * np.sin(ang)], axis=1)
    rows = []
    for t in np.linspace(0.0, 1.0, 14):
        e = t**2.2  # the walls run back before they turn in
        p = loop * (1 - e) + ring * e
        p[:, 1] = loop[:, 1] * (1 - t) + ring[:, 1] * t
        rows.append(p)
    tube_ = ring.copy()
    tube_[:, 1] += 0.8
    sheet = Sheet().grid(rows, closed=True, out=("from", (cx, cy + 14.0, cz)))
    return sheet.grid([ring, tube_], closed=True, out=("from", (cx, cy, cz)))


def sealed_beam(at, aim_y=-1.0):
    """A 5-3/4 inch sealed beam, its glass facing forward, with the fluted lens's rim and its three aiming pads."""
    x, y, z = at
    r = LAMP_R
    # profile: radius against depth behind the middle of the glass
    rim = r * 0.93
    body = yrevolve([(rim, 0.62), (r * 0.97, 0.72), (r, 0.9), (r, 1.15), (r * 0.9, 1.5), (1.6, 3.0), (0.9, 3.4), (0.0, 3.4)], segments=36)
    # the lens: domed, with upright flutes pressed into it
    rows = []
    n = 72
    for j in range(n + 1):
        u = -rim * 0.998 + 2 * rim * 0.998 * j / n
        h = math.sqrt(rim * rim - u * u)
        rows.append([])
        for t in (-1.0, -0.92, -0.75, -0.4, 0.0, 0.4, 0.75, 0.92, 1.0):
            w = h * t
            e = min(1.0, (1.0 - math.hypot(u, w) / rim) * 5.0)
            rows[-1].append((u, 0.62 * (u * u + w * w) / rim**2 + 0.028 * e * (1 + math.cos(2 * math.pi * 12 * j / n)), w))
    lens = Sheet().grid(rows, out=(0.0, -1.0, 0.0))
    for k in range(3):
        a = math.radians(90 + 120 * k)
        body.join(Solid.cyl(0.13, 0.0, 0.2, 8).rot("x", 90).move(r * 0.72 * math.cos(a), 0.42, r * 0.72 * math.sin(a)))
    return lens.solid(body).moved(x, y, z)


def retaining_ring(at, depth=0.5, wide=0.42):
    x, y, z = at
    r = LAMP_R
    section = [(r - 0.12, 0.62), (r + 0.05, 0.42), (r + wide * 0.6, 0.45), (r + wide, 0.65), (r + wide, 0.65 + depth), (r - 0.02, 0.65 + depth)]
    return yrevolve(section, segments=40, closed=True).move(x, y, z)


# --------------------------------------------------------------------------- grille


def opening(L, n=90):
    """The grille opening's edge, all the way round, as points in order."""
    half = L.t.curve("grille.opening")
    right = [(-x, y, z) for x, y, z in half if x > 0.0][::-1]
    left = [p for p in half]
    ring = left + right
    line = resample(np.array(ring + [ring[0]]), n + 1)[:-1]
    # drawn tucked up under the hood's lip
    return np.array([p + np.array([0.0, -0.4 * (1.0 - abs(p[0]) / 26.0), -0.34 if p[2] > 28.0 else 0.0]) for p in line])


def face_y(L, x):
    half = L.t.curve("grille.opening")
    return float(np.interp(abs(x), [0.0, 14.0, 24.6, 26.0], [-37.2, -35.55, -33.3, -32.7]))


def bar_x(L, x0, x1, z, y_off, tall=0.15, deep=0.5):
    """One horizontal bar of the mesh, following the V."""
    xs = [x0] + [x for x in (-24.6, -14.0, 0.0, 14.0, 24.6) if x0 + 0.3 < x < x1 - 0.3] + [x1]
    rings = []
    for x in xs:
        y = face_y(L, x) + y_off
        rings.append([(x, y, z - tall / 2), (x, y + deep, z - tall / 2), (x, y + deep, z + tall / 2), (x, y, z + tall / 2)])
    return Solid.loft(rings)


def mesh(L, recess):
    out = Sheet()
    z0, z1 = 19.75, 28.05
    hole = LAMP_R + 0.62
    cell_z, cell_x = 0.95, 1.9
    x_end = 25.7
    solids = Solid()
    nz = int(round((z1 - z0) / cell_z))
    for i in range(nz + 1):
        z = z0 + (z1 - z0) * i / nz
        d = abs(z - L.lamp_in[2])
        c = math.sqrt(hole**2 - d**2) if d < hole else 0.0
        if c > 0.2:
            spans = [(-x_end, -L.lamp_in[0] - c), (-L.lamp_in[0] + c, L.lamp_in[0] - c), (L.lamp_in[0] + c, x_end)]
        else:
            spans = [(-x_end, x_end)]
        for a, b in spans:
            solids.join(bar_x(L, a, b, z, recess))
    nx = int(round(2 * x_end / cell_x))
    for i in range(nx + 1):
        x = -x_end + 2 * x_end * i / nx
        d = abs(abs(x) - L.lamp_in[0])
        c = math.sqrt(hole**2 - d**2) if d < hole else 0.0
        zc = L.lamp_in[2]
        spans = [(z0, zc - c), (zc + c, z1)] if c > 0.2 else [(z0, z1)]
        y = face_y(L, x) + recess + 0.03
        for a, b in spans:
            solids.join(Solid.block(x - 0.07, x + 0.07, y, y + 0.44, a, b))
    out.solid(solids)
    # the black tunnel between the bright surround and the mesh
    ring = opening(L, 72)
    back = ring.copy()
    back[:, 1] += recess + 0.6
    out.grid([ring, back], closed=True, out=("from", (0.0, 0.0, 24.0)))
    # the cup behind each inner lamp
    # with a grommeted hole in its back where the lamp's wires come in
    for sx in (-1.0, 1.0):
        cup = yrevolve([(hole - 0.08, 0.6), (hole - 0.08, -0.62), (hole + 0.06, -0.62), (hole + 0.06, 2.0), (1.5, 4.4)], segments=40)
        cup.cut(ycyl(0.5, 3.6, 5.2, 0.0, 0.0, 20))
        out.solid(cup.move(sx * L.lamp_in[0], L.lamp_in[1], L.lamp_in[2]))
        grommet = Solid.revolve([(0.4, 4.2), (0.62, 4.2), (0.62, 4.33), (0.5, 4.36), (0.5, 4.44), (0.62, 4.47), (0.62, 4.6), (0.4, 4.6)], 20, closed=True)
        out.solid(grommet.rot("x", -90.0).move(sx * L.lamp_in[0], L.lamp_in[1], L.lamp_in[2]), 1)
    return out


HORSE = [
    (-1.70, 0.42), (-1.62, 0.56), (-1.40, 0.66), (-1.36, 0.80), (-1.26, 0.64), (-0.95, 0.47), (-0.55, 0.34), (0.0, 0.29), (0.5, 0.36), (0.72, 0.31),
    (1.05, 0.42), (1.45, 0.32), (1.74, 0.10), (1.35, 0.17), (1.0, 0.14), (0.84, 0.02), (0.96, -0.24), (1.30, -0.40), (1.64, -0.66), (1.55, -0.74),
    (1.18, -0.55), (0.80, -0.38), (0.66, -0.24), (0.72, -0.50), (1.02, -0.80), (0.92, -0.86), (0.52, -0.58), (0.32, -0.18), (-0.2, -0.11), (-0.55, -0.15),
    (-0.75, -0.36), (-1.15, -0.46), (-1.40, -0.74), (-1.50, -0.68), (-1.30, -0.34), (-0.95, -0.20), (-1.08, -0.07), (-1.45, -0.10), (-1.72, -0.30), (-1.80, -0.21),
    (-1.52, 0.05), (-1.04, 0.10), (-1.08, 0.26), (-1.28, 0.36), (-1.55, 0.31),
]


def horse(scale=1.0, thick=0.12):
    """The running pony, flat on XY, head toward -X."""
    return Solid.prism([(x * scale, y * scale) for x, y in HORSE], 0.0, thick)


def tri_bar(L, recess):
    """The grille's emblem: the pony over three bars (red, white and blue)."""
    x, z = 12.3, 24.2
    y = face_y(L, x) + recess - 0.28
    s = Sheet()
    for k, mat in ((-1, 1), (0, 2), (1, 3)):
        s.solid(Solid.block(x + k * 0.62 - 0.27, x + k * 0.62 + 0.27, y, y + 0.14, z - 2.0, z + 2.0, chamfer=0.03), mat)
    s.solid(Solid.block(x - 1.02, x + 1.02, y + 0.1, y + 0.26, z - 2.06, z + 2.06), 0)
    s.solid(stuck(horse(1.0), (x, y - 0.02, z), (0.0, -1.0, 0.0), (1.0, 0.0, 0.0)), 0)
    return s


# --------------------------------------------------------------------------- bumper, valance, lamps


def bumper_line(points, n):
    """A bumper's top edge from tip to tip, with the outward direction at each point (plan)."""
    right = [(-x, y, z) for x, y, z in points if x > 0.0]
    line = spline(right[::-1] + list(points), n)
    tan = unit(np.gradient(line[:, :2], axis=0))
    return line, np.stack([-tan[:, 1], tan[:, 0]], axis=1)


def front_bumper(L):
    line, out = bumper_line(L.t.curve("bumper.front"), 61)
    out = -out if out[30, 1] > 0 else out
    rows = []
    for (x, y, zt), (ox, oy) in zip(line, out):
        k = max(0.0, min(1.0, (abs(x) - 30.0) / 5.6))  # toward the tips the blade narrows
        zb = 16.4 + 0.25 * k
        h = zt - zb
        # a blade: a flat top, a crisp front edge, a face that leans back, a tight roll under
        prof = [(-1.4, 0.975), (-0.4, 1.0), (0.25, 0.9875), (0.45, 0.9625), (0.56, 0.925), (0.62, 0.87), (0.64, 0.78), (0.52, 0.5625), (0.36, 0.3125), (0.24, 0.156), (0.13, 0.078), (-0.05, 0.025), (-0.3, 0.0), (-1.3, 0.03)]
        rows.append([(x + ox * a, y + oy * a, zb + h * b) for a, b in prof])
    s = Sheet().grid(rows, out=("from", (0.0, 10.0, 18.0)), hard=(1, 6, 12))
    # close the tips
    for row in (rows[0], rows[-1]):
        mid = np.mean(np.array(row), axis=0)
        s.grid([row, [tuple(mid)] * len(row)], out=(0.0, 1.0, 0.0))
    return s


def valance_rows(L):
    s = L.body
    y1 = L.NOSE_SEAM - EDGE
    ends = [s.at(*s.low(y1, z))[0] for z in (19.4, 17.4, 15.4, 13.4, 12.15)]
    top = [(0.0, -36.1), (8.0, -35.0), (16.0, -33.4), (23.0, -31.2), (28.0, -28.6), (31.0, -26.0)]
    mid = [(0.0, -35.6), (8.0, -34.5), (16.0, -32.9), (23.0, -30.6), (27.8, -27.9), (30.6, -25.5)]
    low = [(0.0, -35.0), (8.0, -33.9), (16.0, -32.3), (22.8, -30.0), (27.4, -27.4), (30.2, -25.2)]
    lo2 = [(0.0, -33.8), (8.0, -32.9), (16.0, -31.5), (22.4, -29.4), (26.8, -27.0), (29.6, -25.0)]
    bot = [(0.0, -32.0), (8.0, -31.5), (16.0, -30.5), (21.8, -28.8), (26.0, -26.8), (28.6, -25.0)]
    rows = []
    for pts, zc, z1, end in zip((top, mid, low, lo2, bot), (19.2, 16.6, 14.6, 12.6, 11.2), (19.4, 17.0, 15.0, 13.2, 12.0), ends):
        line = [(x, y, zc + (z1 - zc) * x / 31.0) for x, y in pts] + [tuple(end)]
        rows.append(spline(line, 22))
    rows = np.array(rows)
    # more rows between, along each column
    fine = np.stack([spline(rows[:, j], 10) for j in range(rows.shape[1])], axis=1)
    return fine


def valance(L):
    rows = valance_rows(L)
    s = Sheet().grid(rows, out=(0.0, -1.0, 0.0))
    lip = rows[-1] + np.array([0.0, 1.2, 0.15])
    s.grid([rows[-1], lip], out=(0.0, 0.0, -1.0))
    end = rows[:, -1] + np.array([-0.6, 0.02, 0.0])
    s.grid([rows[:, -1], end], out=(0.0, 1.0, 0.0))
    return both(s)


def on_grid(rows, x, z):
    """The point and normal of a grid of points nearest to (x, z) seen from the front."""
    d = (rows[:, :, 0] - x) ** 2 + (rows[:, :, 2] - z) ** 2
    i, j = np.unravel_index(np.argmin(d), d.shape)
    i, j = min(max(i, 1), rows.shape[0] - 2), min(max(j, 1), rows.shape[1] - 2)
    a, b = rows[i, j + 1] - rows[i, j - 1], rows[i + 1, j] - rows[i - 1, j]
    n = unit(np.cross(b, a))
    if n[1] > 0:
        n = -n
    p = rows[i, j]
    y = p[1] - (n[0] * (x - p[0]) + n[2] * (z - p[2])) / n[1]
    return np.array([x, y, z]), n


def lamp(at, out, along, wide, tall, stand=0.35, bezel=0.2):
    """A bezel (slot 0) with a lens (slot 1) standing on a surface."""
    s = Sheet()
    rim = Solid.rbox(wide + 2 * bezel, tall + 2 * bezel, stand * 0.7, min(wide, tall) * 0.3, rt=0.07, steps=3)
    s.solid(stuck(rim.move(0, 0, -0.12), at, out, along), 0)
    lens = Solid.rbox(wide, tall, stand + 0.05, min(wide, tall) * 0.28, rt=0.16, steps=3)
    s.solid(stuck(lens.move(0, 0, -0.1), at, out, along), 1)
    return s


def build(B, L):
    recess = L.spec.dim("body.layout.grille_recess")
    ext, bowl = extension(L), lamp_bowl(L)
    rows = valance_rows(L)
    for side in SIDES:
        sx = sign(side)
        put(B, f"body.fender_extension_{side}", sided(ext, side))
        h = f"body.headlamp_{side}"
        put(B, f"{h}.door", sided(bowl, side))
        inner, outer = (sx * L.lamp_in[0], *L.lamp_in[1:]), (sx * L.lamp_out[0], *L.lamp_out[1:])
        put(B, f"{h}.lamp_outer", sealed_beam(outer))
        put(B, f"{h}.lamp_inner", sealed_beam(inner))
        B.part(f"{h}.ring_outer", retaining_ring(outer, wide=0.28))
        B.part(f"{h}.ring_inner", retaining_ring(inner, wide=0.5))
    put(B, "body.grille.mesh", mesh(L, recess), material=["paint_matte_black", "rubber_black"])
    ring = opening(L, 96)
    put(B, "body.grille.surround", strip(ring, [(-0.24, -0.45), (0.3, -0.45), (0.3, 0.16), (0.26, 0.2), (-0.2, 0.2), (-0.24, 0.16)], closed=True, up=(0.0, -1.0, 0.0)))
    put(B, "body.grille.emblem", tri_bar(L, recess), material=["chrome", "lens_red", "gauge_white", "paint_ford_blue"])
    put(B, "body.bumper_front", front_bumper(L))
    put(B, "body.valance_front", valance(L))
    for side in SIDES:
        sx = sign(side)
        at, n = on_grid(rows, 20.9, 15.2)
        along = np.array([1.0, -n[0] / n[1], 0.0])
        put(B, f"body.parking_lamp_{side}", sided(lamp(at, n, along, 5.6, 1.8), side), material=["chrome", "lens_amber"])
        uv = L.body.low(-17.6, 15.1)
        at, n = L.body.at(*uv)[0], L.body.normal(*uv)[0]
        put(B, f"body.marker_front_{side}", sided(lamp(at, n, (0.0, 1.0, 0.0), 3.8, 1.6, stand=0.3), side), material=["chrome", "lens_amber"])
        # bumper bracket: rail end to the back of the blade
        arm = Solid.loft(
            [
                [(x, y, z) for x, z in ((xc - 1.0, 14.6), (xc + 1.0, 14.6), (xc + 1.0, 17.8), (xc - 1.0, 17.8))]
                for xc, y in ((15.0, -22.0), (15.0, -28.0), (16.5, -31.5), (17.2, -34.2))
            ]
        )
        if side == "rh":
            arm.mirror("x")
        B.part(f"body.bumper_front_bracket_{side}", arm)
