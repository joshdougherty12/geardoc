"""The painted outside: hood, fenders, doors, roof and quarters, rockers, deck lid, quarter extensions."""

import numpy as np

from . import glass, rear, structure
from .layout import EDGE, HEM_OUT
from .place import SIDES, both, put, sided, sign
from .surface import Sheet, cut, resample, spline

# v lines that carry the panels' points: the body side is cut into these heights
def side_rows(skin):
    v = list(np.linspace(skin.vE, skin.vW, 11)[1:-1]) + list(skin.vW + np.array([0.55, 1.2, 2.4, 4.2, 6.4, 8.8, 11.2, 13.0, 14.6, 16.4, 18.2]))
    return np.array(v)


def arch(L, name, a=0.0, b=1.0, n=34):
    """A wheel opening's edge as (y, z), front to rear."""
    pts = [(y, z) for _, y, z in L.t.curve(name)]
    return spline(pts, n)


RINGS = (0.3, 0.8)  # points just inside a panel's edges
LIP = 0.7  # a wheel opening's turned-in lip


def near_arch(L, name):
    line = arch(L, name, n=300)
    return lambda p: bool(np.min((line[:, 0] - p[1]) ** 2 + (line[:, 1] - p[2]) ** 2) < 0.09)


def fender_outer(L):
    s = L.body
    loop = []
    # along the hood gap and the cowl, front to rear
    for y in np.linspace(-29.4, 34.6, 40):
        loop.append((y, s.vE + 0.1))
    # down the door gap
    for z in (33.9, 33.0, 32.2, 31.2, 30.0, 28.7, 27.5, 26.0, 24.5, 23.0, 21.3, 19.5, 17.0, 15.0, 13.4, 11.8 + EDGE):
        y = L.door_front(z) - EDGE
        loop.append(s.side(y, z))
    ring = [p for p in arch(L, "arch.front")[::-1] if p[1] >= 11.8 + EDGE or p[0] < 0.0]
    loop.append(s.low(15.55, 11.8 + EDGE))
    loop += [s.low(y, z) for y, z in ring if z > 12.3 or y < 0.0]
    for x, y, z in L.t.curve("side.front_lower")[1:3]:
        loop.append(s.low(y, z))
    y0 = L.NOSE_SEAM + EDGE
    loop.append(s.low(y0, 12.05))
    loop.append(s.low(y0, 19.5))
    loop.append(s.low(y0, 26.0))
    for x, y in ((32.0, -24.1), (30.6, -24.4), (28.4, -25.9), (26.0, -27.2), (23.5, -28.6)):
        loop.append(s.ledge(y + EDGE, x))
    near = near_arch(L, "arch.front")

    def hem(p):
        x, y, z = p
        if near(p):
            return LIP
        if z > s.row(y)[s.kE][2] - 0.2 and y < 33.0:
            return 0.8 if abs(y) < structure.NOTCH + 1.0 else 1.3
        return 0.5

    sheet = cut(s, [loop], step=(1.6, 1.0), edge=0.9, rows=side_rows(s), hem=hem, rings=RINGS)
    # the flange under the hood's edge that bolts down on the apron
    n = structure.NOTCH
    for ys in (np.linspace(-23.6, -n, 9), np.linspace(-n, n, 3), np.linspace(n, 19.4, 8)):
        rows = []
        for y in ys:
            fx, _, fz = structure.flange_at(L, y)
            p = s.at(y, s.vE + 0.1)[0]
            rows.append([p + np.array([-0.06, 0.0, -0.1]), (p[0] - 0.12, y, fz + 0.2), (p[0] - 0.22, y, fz + 0.02), (fx - 0.55, y, fz), (fx - 0.6, y, fz - 0.25)][: 2 if len(ys) == 3 else 5])
        sheet.solid(structure.plate(rows), 0)
    return sheet


def door_outer(L):
    s = L.body
    loop = []
    for y in np.linspace(37.0, L.DOOR_REAR - EDGE, 24):
        loop.append((y, s.vE + 0.35))
    for z in (33.0, 31.5, 30.0, 28.5, 27.2, 26.0, 24.0, 21.0, 18.0, 15.0, 13.4, 11.8 + EDGE):
        loop.append(s.side(L.DOOR_REAR - EDGE, z))
    for z in (11.8 + EDGE, 13.4, 15.0, 17.0, 19.5, 21.3, 23.0, 24.5, 26.0, 27.5, 28.7, 30.0, 31.2, 32.2, 33.0):
        loop.append(s.side(L.door_front(z) + EDGE, z))
    return cut(s, [loop], step=(2.2, 1.0), edge=1.1, rows=side_rows(s), hem=0.6, rings=RINGS)


def rocker_outer(L):
    s = L.body
    z1 = 11.8 - EDGE
    loop = [s.low(y, z1) for y in np.linspace(15.75, 93.0, 30)]
    loop += [s.low(92.75, 9.6), s.low(92.6, 8.7)]
    loop += [s.low(y, 8.7) for y in np.linspace(92.0, 16.6, 24)]
    loop += [s.low(16.1, 9.8)]
    return cut(s, [loop], step=(3.0, 0.7), edge=1.5, hem=0.5, rings=(0.3,))


def scoop_loop(L):
    """The quarter scoop's mouth on the skin, as (y, z)."""
    pts = [(y, z) for _, y, z in L.t.curve("scoop.quarter")]
    return [(max(y, 84.15), z) for y, z in pts]


def shell_outer(L):
    """Roof, sail and quarter panel, left half."""
    s = L.body
    t = L.t
    loop = []
    head = [p for p in t.curve("glass.windshield") if p[1] > 46.0][::-1]
    for x, y, z in head:
        loop.append(s.high(y, x) if x > 0 else (y, 0.0))
    loop += glass.PILLAR_TOP(s)[1:-1]
    glass_top = spline([(54.2, 45.4), (60.0, 45.8), (70.0, 45.6), (79.0, 45.0), (83.2, 44.3)], 22)
    loop += [s.side(y, z) for y, z in glass_top]
    loop += [s.side(y, z) for y, z in spline([(84.6, 43.2), (86.6, 41.0), (88.4, 38.9), (89.5, 37.4), (89.7, 36.3), (89.0, 35.5), (87.0, 35.0)], 14)]
    loop += [(85.2, s.vE), (83.2 + EDGE, s.vE + 0.05)]
    y0 = L.DOOR_REAR + EDGE
    for z in (33.4, 32.5, 31.0, 29.5, 28.3, 27.3, 26.2, 24.0, 21.0, 18.0, 15.0, 13.4):
        loop.append(s.side(y0, z))
    loop.append(s.low(y0, 11.75))
    ring = arch(L, "arch.rear", n=40)
    loop += [s.low(y, 11.75) for y in (86.0, 89.0, 91.5)]
    loop += [s.low(y, z) for y, z in ring if z > 11.75 or y > 110.0]
    for y, z in ((125.0, 11.8), (130.0, 12.1), (135.0, 12.5), (138.2, 13.8), (L.TAIL_SEAM - EDGE, 15.0)):
        loop.append(s.low(y, z))
    ys = L.TAIL_SEAM - EDGE
    for z in (18.0, 21.0, 24.0, 26.5, 28.5, 30.0, 31.2):
        loop.append(s.side(ys, z))
    for x in (30.0, 28.0, 26.0, 24.0):
        loop.append(s.high(ys, x))
    x = 22.0 + EDGE
    for y in np.linspace(ys, 126.6 - EDGE, 12):
        loop.append(s.high(y, x))
    for x in (18.0, 12.0, 6.0):
        loop.append(s.high(126.6 - EDGE, x))
    loop.append((126.6 - EDGE, 0.0))
    foot = spline([(0.0, 121.6), (12.0, 121.4), (19.4, 120.9), (20.6, 120.1), (20.75, 118.6)], 12)
    loop.append((121.6, 0.0))
    loop += [s.high(y, x) for x, y in foot[1:]]
    sides = spline([(20.75, 118.6), (20.1, 108.0), (19.55, 95.5)], 14)
    loop += [s.high(y, x) for x, y in sides[1:]]
    loop += [s.high(y, x) for x, y in spline([(19.5, 95.0), (19.2, 93.7), (17.8, 92.95), (12.0, 92.8), (6.0, 92.8)], 10)]
    loop.append((92.8, 0.0))
    hole = [s.side(y, z) for y, z in spline(scoop_loop(L), 36, closed=True)[:-1]]
    rows = np.concatenate([np.linspace(0.0, s.vR, 13)[:-1], np.linspace(s.vR - 3.0, s.vR + 2.5, 8), np.linspace(s.vR + 3.5, s.vE, 5), side_rows(s)])
    near = near_arch(L, "arch.rear")

    def hem(p):
        x, y, z = p
        if x < 0.2 or (z < 11.9 and y < 92.0):
            return 0.0
        return LIP if near(p) else 0.45

    return cut(s, [loop, hole], step=(2.2, 1.0), edge=1.0, rows=np.unique(rows.round(3)), hem=hem, rings=RINGS)


def tail_lip(x):
    """The ducktail's lip: its Y at ``x`` out from the centre line."""
    return float(np.interp(x, [0.0, 22.0, 27.0, 29.6, 31.0], [144.1, 143.8, 143.4, 143.2, 143.4]))


def tail_top(x):
    """The top edge of the tail panel, under the ducktail: (y, z)."""
    return float(np.interp(x, [0.0, 22.0, 29.6, 31.0], [145.5, 145.2, 144.6, 144.2])), float(np.interp(x, [0.0, 22.0, 29.6, 31.0], [31.3, 30.9, 30.2, 29.9]))


def lip_face(L, xs):
    """The ducktail's rear face from its lip down to the tail panel, with the lip rolled over."""
    s = L.body
    rows = []
    for x in xs:
        y = tail_lip(x)
        uv = s.high(y, x)
        p = s.at(*uv)[0]
        n = s.normal(*uv)[0]
        yb, zb = tail_top(x)
        b = np.array([x, yb, zb])
        line = [p, p + np.array([0, 0.13, 0.02]), p + np.array([0, 0.2, -0.12])]
        start = line[-1]
        for k in range(1, 9):
            t = k / 8.0
            q = start * (1 - t) + b * t
            q = q + np.array([0.0, -0.35 * 4 * t * (1 - t), 0.0])  # a hollow under the lip
            line.append(q)
        line.append(b + np.array([0.0, -0.5, 0.0]))
        rows.append(line)
    return rows


def deck_outer(L):
    s = L.body
    loop = [(126.6 + EDGE, 0.0)]
    x1 = 22.0 - EDGE
    for x in (6.0, 12.0, 18.0, x1):
        loop.append(s.high(126.6 + EDGE, x))
    for y in np.linspace(127.5, tail_lip(x1), 18):
        loop.append(s.high(y, x1))
    for x in (18.0, 12.0, 6.0):
        loop.append(s.high(tail_lip(x), x))
    loop.append((tail_lip(0.0), 0.0))
    rows = np.linspace(1.0, s.vE, 16)

    def hem(p):
        x, y, z = p
        return 0.0 if x < 0.2 or y > tail_lip(x) - 0.05 else 0.6

    top = cut(s, [loop], step=(1.2, 1.0), edge=0.9, rows=rows, hem=hem, rings=RINGS)
    top.grid(lip_face(L, np.linspace(0.0, x1 + HEM_OUT, 14)), out=(0.0, 1.0, 0.0))
    top.solid(tail_end(L, x1))
    return both(top)


def tail_end(L, x):
    """The wall that closes the ducktail's hollow where lid and extension meet."""
    s = L.body
    top = [tuple(s.at(*s.high(y, x))[0] - np.array([0.0, 0.0, 0.1])) for y in np.linspace(140.6, tail_lip(x), 9)]
    foot = [(x, y, 31.3 if y < 144.6 else 31.0) for y in np.linspace(140.6, 144.9, 9)]
    return structure.plate([top, foot])


CORNER = ((143.4, 33.6), (143.6, 32.0), (143.9, 31.0), (144.3, 29.8), (144.9, 28.0), (145.5, 26.2), (146.0, 24.5), (146.4, 22.9), (146.5, 21.5), (146.5, 20.4))


def corner_line(L):
    """The quarter extension's rear edge as (u, v) on the skin: from the lip's outer end, where the
    shoulder meets the ducktail, down the tail to the bumper, leaning back as the tail does."""
    s = L.body
    return [(tail_lip(31.0), s.vS)] + [s.face(y, z) for y, z in CORNER]


def extension_outer(L):
    """The quarter extension: the end of the ducktail and the corner beside the tail lamps."""
    s = L.body
    x0 = 22.0 + EDGE
    y0 = L.TAIL_SEAM + EDGE
    corner = corner_line(L)
    loop = [s.high(y, x0) for y in np.linspace(y0, tail_lip(x0), 6)]
    for x in (24.0, 26.0, 27.5, 28.8, 29.6, 30.2):
        loop.append(s.high(tail_lip(x), x))
    loop += corner
    loop += [s.low(y0, 20.4), s.low(y0, 22.9)]
    loop += [s.face(y0, z) for z in (25.0, 27.0, 28.8, 30.2, 31.6, 32.8, 33.8)]
    loop.append((y0, s.vS))
    for x in (30.0, 28.0, 26.0, 24.0):
        loop.append(s.high(y0, x))

    def hem(p):
        x, y, z = p
        return 0.45 if y < y0 + 0.1 or x < x0 + 0.1 else 0.0

    sheet = cut(s, [loop], step=(0.9, 0.8), edge=0.6, hem=hem, rings=(0.3,))
    # the ducktail's rear face, from its lip down to the tail panel
    inner_x = 29.2
    face = lip_face(L, [x0 - HEM_OUT, 24.0, 26.0, 27.5, 28.8, inner_x])
    sheet.grid(face, out=(0.0, 1.0, 0.0))
    # the end face beside the tail lamps: from the corner in to just over the tail panel's edge
    from .rear import tail_rows

    edge = tail_rows(L, 24)[:-1][:, -1]
    inner = np.vstack([np.array(face[-1][:-1]), edge[1:] + np.array([-0.3, 0.05, 0.0])])
    outer = np.array([s.at(*uv)[0] for uv in corner])
    foot = 21.4  # the bumper's top hides the rest

    def by_height(line, n):
        """The line's points at ``n`` heights from its top down to ``foot``."""
        z0 = line[0][2]
        t = (z0 - line[:, 2]) / (z0 - foot)
        want = np.linspace(0.0, 1.0, n)
        return np.stack([np.interp(want, t, line[:, k]) for k in range(3)], axis=1)

    n = 40
    a, b = by_height(inner, n), by_height(outer, n)
    rows = [[a[i] + (b[i] - a[i]) * c for c in np.linspace(0.0, 1.0, 5)] for i in range(n)]
    rows.append([p + np.array([0.0, -1.2, -0.4]) for p in rows[-1]])  # tucked in under the bumper
    sheet.grid(rows, out=(0.5, 1.0, 0.0))
    sheet.solid(tail_end(L, x0))
    return sheet


def hood_outer(L):
    h = L.hood
    u0, u1 = h.us[0] + 0.05, h.us[-1] - EDGE
    w = h.half - 0.1
    loop = [(u0, v) for v in np.linspace(-w, w, 24)] + [(u, w) for u in np.linspace(u0, u1, 34)[1:]] + [(u1, v) for v in np.linspace(w, -w, 20)[1:]] + [(u, -w) for u in np.linspace(u1, u0, 34)[1:-1]]
    return cut(h, [loop], step=(1.5, 1.6), edge=1.0, hem=lambda p: 1.1 if p[1] < -32.0 else 0.6, rings=RINGS)


def build(B, L):
    fender, door, rocker, shell, ext = fender_outer(L), door_outer(L), rocker_outer(L), shell_outer(L), extension_outer(L)
    door.solid(structure.door_inner(L), 0, 40.0)
    rocker.solid(structure.sill(L), 0, 40.0)
    d = L.spec.dim
    B.assembly("body.hood", at=(0.0, d("body.layout.hood_hinge_y"), d("body.layout.hood_hinge_z")))
    B.assembly("body.deck_lid", at=(0.0, d("body.layout.deck_hinge_y"), d("body.layout.deck_hinge_z")))
    for side in SIDES:
        B.assembly(f"body.door_{side}", at=(sign(side) * d("body.layout.door_hinge_x"), d("body.layout.door_hinge_y"), 22.5))
    put(B, "body.hood.panel", hood_outer(L).join(structure.hood_inner(L)))
    put(B, "body.deck_lid.panel", deck_outer(L).join(structure.deck_inner(L)))
    shell.join(glass.pillar(L))
    shell.solid(glass.drip_rail(L), 1)
    shell.join(rear.tail_panel(L))
    shell.solid(structure.jambs(L), 0, 40.0)
    shell.solid(structure.gutter(L), 0, 40.0)
    put(B, "body.unibody.shell", both(shell), material=["paint_laser_red", "chrome"])
    for side in SIDES:
        put(B, f"body.fender_{side}", sided(fender, side))
        put(B, f"body.door_{side}.shell", sided(door, side))
        put(B, f"body.unibody.rocker_{side}", sided(rocker, side))
        put(B, f"body.quarter_extension_{side}", sided(ext, side))
