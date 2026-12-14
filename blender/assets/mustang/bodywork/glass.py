"""Glass and its bright mouldings, and the windshield pillars (which join the shell's mesh)."""

import numpy as np

from .layout import EDGE
from .place import SIDES, both, put, ruled, sided, strip
from .surface import Sheet, cut, resample, spline, unit

N = 18


def windshield_lines(L):
    """Left half of the windshield's foot and head, from the centre line out, same count."""
    pts = L.t.curve("glass.windshield")
    foot = [p for p in pts if p[1] < 36.0]
    head = [p for p in pts if p[1] > 46.0][::-1]
    mid = [p for p in pts if 36.0 <= p[1] <= 46.0]
    full = lambda half: np.vstack([[(-x, y, z) for x, y, z in half if x > 0.0][::-1], half])
    return spline(full(foot), 2 * N + 1), spline(full(head), 2 * N + 1), mid[0]


def windshield_rows(L, rows=9):
    foot, head, mid = windshield_lines(L)
    p = ruled(foot, head, rows, bow=0.0)
    # the glass bellies out a little, and its side edge runs through the point the reference gives
    side_mid = (p[0, -1] + p[-1, -1]) / 2.0
    x = np.abs(np.linspace(-1.0, 1.0, p.shape[1]))[None, :, None]
    t = np.linspace(0.0, 1.0, rows)[:, None, None]
    shift = np.array([mid[0] - side_mid[0], 0.0, 0.0])
    sgn = np.sign(np.linspace(-1.0, 1.0, p.shape[1]))[None, :, None]
    p = p + 4 * t * (1 - t) * x**2 * sgn * shift[None, None, :]
    n = np.array([0.0, -0.58, 0.81])
    return p + 4 * t * (1 - t) * 0.45 * n[None, None, :]


def PILLAR_TOP(s):
    """Where the windshield pillar joins the roof: (u, v) from the glass's corner round to the side glass."""
    return [s.high(50.0, 22.3), s.side(51.0, 46.3), s.side(54.2, 45.4)]


def pillar_grid(L):
    """The left windshield pillar, foot to head: from the glass's edge round to the door glass."""
    rows = windshield_rows(L)
    n = 16
    s = L.body
    top = resample(np.array(PILLAR_TOP(s)), 7)
    top = np.array([s.at(u, v)[0] for u, v in top])
    edge = resample(rows[:, -1], n)
    crest = spline([(29.25, 36.1, 34.3), (27.95, 39.6, 38.0), (26.6, 43.4, 41.4), (24.95, 48.0, 45.0), tuple(top[3])], n)
    side = np.array([s.at(*s.wall(y, z))[0] for y, z in spline([(38.4, 33.9), (42.0, 36.4), (46.8, 40.2), (50.6, 43.1), (54.2, 45.4)], n)])
    bulge = np.array([0.16, -0.06, 0.16])
    cols = [edge, edge * 0.62 + crest * 0.38 + bulge * 0.8, edge * 0.22 + crest * 0.78 + bulge, crest + bulge, crest * 0.75 + side * 0.25 + bulge * 1.2, crest * 0.35 + side * 0.65 + bulge * 0.7, side]
    grid = np.stack(cols, axis=1)
    # the last rows run into the roof's edge
    for k, w in ((-1, 1.0), (-2, 0.5), (-3, 0.2)):
        target = top + (grid[k] - grid[-1]) if k != -1 else top
        grid[k] = grid[k] * (1 - w) + target * w
    return grid


def pillar(L):
    grid = pillar_grid(L)
    sheet = Sheet().grid(grid, out=(1.0, -0.3, 0.4))
    return sheet.grid(np.stack([grid[:, -1], grid[:, -1] + np.array([-0.5, 0.0, 0.0])], axis=1), out=(0.0, 1.0, 0.0))


def drip_rail(L):
    """The bright rail up the pillar and along the roof over the side glass."""
    s = L.body
    grid = pillar_grid(L)
    a = grid[1:-1, 3]
    na = np.array([[0.75, -0.25, 0.55]] * len(a))
    ys = np.linspace(53.5, 88.0, 24)
    uv = [s.side(y, float(np.interp(y, [53.0, 60.0, 70.0, 80.0, 84.0, 88.0], [46.2, 46.75, 46.55, 45.8, 45.2, 44.2]))) for y in ys]
    b = np.array([s.at(u, v)[0] for u, v in uv])
    nb = np.array([s.normal(u, v)[0] for u, v in uv])
    path = spline(np.vstack([a, b]), 60)
    up = np.vstack([na, nb])
    src = np.linspace(0, 1, len(up))
    up = unit(np.stack([np.interp(np.linspace(0, 1, 60), src, up[:, k]) for k in range(3)], axis=1))
    return strip(path + up * 0.06, [(-0.16, -0.12), (0.16, -0.12), (0.18, 0.1), (0.0, 0.17), (-0.18, 0.1)], frame=up)


def moulding(path, frame_, wide=0.5, tall=0.16, closed=True):
    w, h = wide / 2, tall
    return strip(path, [(-w, -0.06), (w, -0.06), (w, h * 0.45), (w * 0.45, h), (-w * 0.45, h), (-w, h * 0.45)], frame=frame_, closed=closed)


def rear_loop(L):
    """The rear glass's edge on the skin, left half, from the head's centre round to the foot's centre, as (u, v)."""
    s = L.body
    pts = [(0.0, 92.95), (6.0, 92.95), (12.0, 92.95), (17.8, 93.1), (19.1, 93.8), (19.4, 95.2), (20.0, 108.0), (20.6, 118.4), (20.45, 119.9), (19.3, 120.75), (12.0, 121.25), (6.0, 121.4), (0.0, 121.45)]
    line = resample(np.array(pts), 70)
    return [s.high(y, x) if x > 0.01 else (y, 0.0) for x, y in line]


def build(B, L):
    s = L.body
    rows = windshield_rows(L)
    put(B, "body.windshield", Sheet().grid(rows, out=(0.0, -1.0, 1.0)))
    ring = np.vstack([rows[0], rows[1:, -1], rows[-1][::-1][1:], rows[::-1, 0][1:-1]])
    n = np.broadcast_to(np.array([0.0, -0.58, 0.81]), ring.shape).copy()
    n[:, 0] += ring[:, 0] / 60.0
    put(B, "body.windshield_moulding", moulding(ring, n, 0.6))

    loop = rear_loop(L)
    pane = cut(s, [loop], step=(2.4, 1.6), edge=1.2, hem=0.0, lift=-0.06, rows=np.linspace(0.8, 20.0, 12))
    put(B, "body.rear_window", both(pane))
    half = np.array([s.at(u, v)[0] for u, v in loop])
    hn = np.array([s.normal(u, v)[0] for u, v in loop])
    mirror = np.array([-1.0, 1.0, 1.0])
    put(B, "body.rear_window_moulding", moulding(np.vstack([half, (half * mirror)[::-1][1:-1]]), np.vstack([hn, (hn * mirror)[::-1][1:-1]]), 0.55))

    door = [s.wall(y, z) for y, z in spline([(39.3, 33.7), (42.4, 36.3), (46.9, 39.9), (50.8, 42.9), (54.2, 45.3)], 12)]
    door += [s.wall(y, z) for y, z in spline([(54.2, 45.3), (56.5, 45.75), (60.0, 45.95), (66.0, 45.95), (72.0, 45.7), (79.2, 45.15)], 16)[1:]]
    door += [s.wall(y, z) for y, z in ((79.6, 42.0), (80.1, 38.5), (80.8, 33.0))]
    door += [(y, s.vE + 0.05) for y in np.linspace(78.0, 40.0, 10)]
    pane = cut(s, [door], step=(3.0, 1.6), edge=1.4, hem=0.0, lift=-0.12)
    quarter = [s.wall(y, z) for y, z in ((81.2, 34.3), (80.7, 38.5), (80.2, 42.0), (79.8, 44.95))]
    quarter += [s.wall(y, z) for y, z in spline([(79.8, 45.0), (82.0, 44.6), (83.4, 44.1), (84.7, 42.9), (86.6, 40.8), (88.4, 38.7), (89.35, 37.4), (89.5, 36.3), (88.8, 35.55), (87.0, 35.1), (84.0, 34.6)], 24)[1:]]
    qpane = cut(s, [quarter], step=(1.6, 1.2), edge=0.8, hem=0.0, lift=-0.08)
    q3 = np.array([s.at(u, v)[0] for u, v in quarter])
    qn = np.array([s.normal(u, v)[0] for u, v in quarter])
    qpane.solid(moulding(q3 - qn * 0.06, qn, 0.36, 0.12), 1)
    from f150.solid import Solid

    for side in SIDES:
        put(B, f"body.door_{side}.glass", sided(pane, side))
        sheet = sided(qpane, side)
        hinge = (q3[0] + q3[3]) / 2.0 * (np.array([1.0, 1.0, 1.0]) if side == "lh" else mirror)
        put(B, f"body.quarter_window_{side}", sheet, origin=tuple(hinge), material=["glass", "chrome"])
        seal = Sheet().solid(moulding(q3 - qn * 0.16, qn, 0.7, 0.08))
        put(B, f"body.quarter_window_seal_{side}", sided(seal, side))
