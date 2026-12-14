"""What the panels hang on: floor, rails, firewall and cowl box, aprons and shock towers, radiator support,
wheelhouses, and the door, hood and lid inners. Plain sheet: it shows only when panels come off."""

import math

import bmesh
import numpy as np

from f150 import fasteners
from f150.shapes import cyl_between, xcyl, xprism, yprism, ycyl, zprism
from f150.solid import Solid, circle, fillet_path

from .layout import EDGE
from .place import SIDES, both, put, sided, sign, strip
from .surface import Sheet, cut, resample, spline

# --------------------------------------------------------------------------- plain sheet


def plate(rows, keep=None, closed=False):
    """An open sheet through rows of points. ``keep(i, j)`` says whether to draw the cell."""
    bm = bmesh.new()
    vs = [[bm.verts.new(tuple(float(c) for c in p)) for p in row] for row in rows]
    n = len(vs[0])
    for i in range(len(vs) - 1):
        for j in range(n if closed else n - 1):
            if keep is not None and not keep(i, j):
                continue
            a, b = vs[i][j], vs[i][(j + 1) % n]
            c, d = vs[i + 1][(j + 1) % n], vs[i + 1][j]
            ring = []
            for v in (a, b, c, d):
                if all((v.co - w.co).length > 1e-5 for w in ring):
                    ring.append(v)
            if len(ring) > 2:
                bm.faces.new(ring)
    loose = [v for v in bm.verts if not v.link_faces]
    bmesh.ops.delete(bm, geom=loose, context="VERTS")
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return Solid(bm)


def _both(solid):
    """A left shape and its mirror image."""
    other = solid.copy()
    other.mirror("x")
    return solid.join(other)


def curve_at(points, axis, value):
    """The point of a curve where its coordinate ``axis`` is ``value``."""
    p = np.array(sorted(points, key=lambda q: q[axis]), float)
    return np.array([np.interp(value, p[:, axis], p[:, k]) for k in range(3)])


# --------------------------------------------------------------------------- floor

WELL_X, WELL_Y = 17.2, 121.5  # the trunk floor drops here to carry the tank
WELL_Z = 17.5
WHEELHOUSE_X, WHEELHOUSE_R = 24.0, 15.7


def floor_z(L, x, y):
    pts = L.t.curve("inside.floor")
    z = float(curve_at(pts, 1, y)[2])
    crown = [(p[1], p[2]) for p in L.t.curve("inside.tunnel")]
    if y <= 99.0:
        c = float(np.interp(y, [q[0] for q in crown], [q[1] for q in crown]))
        hw = float(np.interp(y, [18.8, 90.0], [9.6, 6.6]))
        t = min(abs(x) / hw, 1.0)
        if c > z:
            z += (c - z) * (1.0 if t < 0.35 else 0.5 + 0.5 * math.cos(math.pi * (t - 0.35) / 0.65))
    if y > WELL_Y and abs(x) <= WELL_X:
        z = WELL_Z
    return z


def wheelhouse(L):
    """The left rear one, from the quarter's lip in to its inner wall."""
    lip = spline(L.t.curve("arch.rear"), 29)
    a0 = math.atan2(lip[0][2] - 13.0, lip[0][1] - L.axle_y)
    a1 = math.atan2(lip[-1][2] - 13.0, lip[-1][1] - L.axle_y)
    a0 = a0 + 2 * math.pi if a0 < 0 else a0
    rows = []
    for i, p in enumerate(lip):
        a = a0 + (a1 - a0) * i / (len(lip) - 1)

        def ring(x, r):
            return (x, L.axle_y + r * math.cos(a), 13.0 + r * math.sin(a))

        wall = ring(WHEELHOUSE_X, WHEELHOUSE_R - 0.8)
        # the inner wall stops at the underside of the rail, so the axle, its brake tube and the parking cable pass below
        foot = max(float(curve_at(L.t.curve("inside.rear_rail"), 1, wall[1])[2]), 18.6 if abs(wall[1] - L.axle_y) < 9.0 else 12.0)
        rows.append([(p[0] - 0.75, p[1], p[2]), ring(32.0, 15.2), ring(28.0, WHEELHOUSE_R), ring(25.0, WHEELHOUSE_R), ring(24.2, WHEELHOUSE_R - 0.2), wall, (WHEELHOUSE_X, wall[1], min(foot, max(wall[2], 12.0)))])
    return plate(rows)


def floor(L):
    half = [0.0, 2.2, 3.4, 4.4, 5.4, 6.4, 7.4, 8.4, 9.6, 12.0, 14.9, 17.1, 17.3, 20.0, 22.0, 24.0, 25.7, 28.2]
    xs = [-x for x in half[:0:-1]] + half
    ys = [18.25, 20.0, 22.5, 24.8, 27.5, 30.0, 34.0, 38.0, 42.0, 46.0, 52.0, 58.0, 64.0, 70.0, 74.0, 76.0, 78.0, 82.0, 86.0, 90.0, 92.4, 95.0, 97.0, 99.0, 101.0, 103.0, 106.0, 112.0, 118.5, 121.3, 121.6, 124.0, 126.0, 130.0, 134.0, 138.0, 142.6, 144.4]
    rows = [[(x, y, floor_z(L, x, y)) for x in xs] for y in ys]

    def keep(i, j):
        y0, y1 = ys[i], ys[i + 1]
        x = max(abs(xs[j]), abs(xs[j + 1]))
        if y0 >= 92.4 and x > 24.1:
            return False
        if y0 >= 38.0 and y1 <= 46.0 and min(xs[j], xs[j + 1]) >= -2.3 and max(xs[j], xs[j + 1]) <= 3.5:
            return False  # the shift lever comes up here
        return not (x <= 15.0 and y0 >= 124.0 and y1 <= 142.6)

    out = plate(rows, keep)
    side = wheelhouse(L)
    # the wells either side of the trunk, and the sheet from the floor up to the tail panel
    drop = []
    for y in (122.5, 126.0, 130.0, 135.0, 139.0, 143.0):
        low = L.body.at(*L.body.low(min(y, 139.9), 14.6))[0]
        drop.append([(24.0, y, floor_z(L, 24.0, y)), (25.0, y, 16.5), (low[0] - 0.6, y, 15.2)])
    side.join(plate(drop))
    out.join(_both(side))
    back = [[(x, 144.4, floor_z(L, x, 144.4)), (x, 146.2, 20.4), (x, 147.0 - 0.0009 * x * x, 21.6)] for x in xs if abs(x) <= 24.0]
    out.join(plate(back))
    return out.cut(cyl_between(CABLE_TOE[0], CABLE_TOE[1], 0.45, 16))


# --------------------------------------------------------------------------- rails


BRAKE_CABLE = ((12.3, 29.6, 7.43), (12.94, 28.84, 7.41), (13.58, 28.06, 7.44), (17.9, 24.25, 7.87))  # the parking brake cable through the left front rail (``mustang_chassis``)
CABLE_TOE = ((22.4, 21.36, 11.6), (22.7, 21.3, 14.4))  # and where it comes straight up through the floor, in a grommet at (22.6, 21.3)
GAUGE_GROMMET = (-1.0, 29.8, 0.46)  # X, Z and the radius in its groove, of the gauge feed grommet in the firewall (``mustang_electrical``)
TRANS_BOLT = (10.5, 31.1, 7.5)  # the transmission crossmember's end bolts, X either side (``ford_toploader_4spd``)
TRANS_TILT = -4.12  # degrees: the gearbox, and so the bolts, lean nose up


def beam(points):
    """A box section along ``(x, y, z bottom, z top, width)`` stations."""
    return Solid.loft([[(x - w / 2, y, a), (x + w / 2, y, a), (x + w / 2, y, b), (x - w / 2, y, b)] for x, y, a, b, w in points])


def rails(L):
    out = Solid()
    front = L.t.curve("inside.front_rail")
    stations = []
    for y in (-26.3, -10.0, 5.0, 11.0, 11.5, 11.9, 13.3, 13.7, 16.0, 18.3, 20.0, 22.5, 24.8, 26.2, 27.5, 30.0, 38.3, 42.0):
        x, _, z = curve_at(front, 1, y)
        top = z + 4.5
        if y > 14.0:
            top = min(top, floor_z(L, 18.0, max(y, 18.25)) - 0.15)  # under the toe board and floor
        relief = 0.16 if 11.9 <= y <= 13.3 else 0.0  # the inner face steps out round the steering gear's adjuster nut
        stations.append((x + relief / 2, y, z, max(top, z + 0.4), 3.4 - relief))
    front_rail = beam(stations)
    side = Solid()
    rear = L.t.curve("inside.rear_rail")
    stations = []
    for x, y, z in resample(np.array(rear), 26):
        top = min(z + 4.0, floor_z(L, 18.5, y) - 0.1)
        stations.append((x, y, z, top, 2.6))
    side.join(beam(stations))
    # torque boxes, rail to rocker
    side.join(Solid.block(16.6, 27.4, 26.0, 33.0, 7.0, 8.5), Solid.block(19.8, 27.4, 79.0, 83.5, 7.6, 12.6))
    # front spring hanger, round the eye
    ey, ez = L.spring_eye
    x0, x1 = L.spring_x - 1.45, L.spring_x + 1.45
    shape = [(ey - 3.2, 13.3), (ey + 4.2, 14.0), (ey + 2.2, ez - 0.9), (ey + 0.9, ez - 1.5), (ey - 0.9, ez - 1.5), (ey - 2.0, ez - 0.4)]
    for x in (x0, x1):
        side.join(xprism(shape, x - 0.06, x + 0.06))
    side.join(plate([[(x0, y, z), (x1, y, z)] for y, z in (shape[5], shape[0], shape[1])]))
    # lower control arm box, and the strut rod's bracket
    px, pz = L.spec.dim("faxle.layout.lower_pivot_x"), 13.0 + L.spec.dim("faxle.layout.lower_pivot_z")
    cheek = [(16.7, 13.1), (13.2, 13.1), (9.4, 11.6), (px - 1.2, pz + 0.3), (px - 0.9, pz - 0.8), (px + 0.9, pz - 0.9), (13.6, 11.2), (16.7, 12.2)]
    for y in (-2.35, 2.35):
        side.join(yprism(cheek, y - 0.08, y + 0.08))
    side.join(plate([[(x, -2.35, z), (x, 2.35, z)] for x, z in cheek[1:5]]))
    sx, sy, sz = L.spec.dim("faxle.layout.strut_front_x"), L.spec.dim("faxle.layout.strut_front_y"), 13.0 + L.spec.dim("faxle.layout.strut_front_z")
    face = yprism([(sx - 1.6, 13.4), (sx + 1.5, 13.4), (sx + 1.5, sz - 0.6), (sx + 0.8, sz - 1.4), (sx - 0.8, sz - 1.4), (sx - 1.6, sz - 0.6)], sy - 0.08, sy + 0.08)
    face.cut(ycyl(0.55, sy - 1.0, sy + 1.0, sx, sz, 20))
    side.join(face)
    for x in (sx - 1.55, sx + 1.45):
        side.join(plate([[(x, sy, 13.4), (x, sy - 3.4, 13.4)], [(x, sy, sz - 0.6), (x, sy - 0.9, sz - 0.2)]]))
    out.join(_both(side))
    # the parking brake's front cable runs through the left rail, from the pedal to the equalizer
    cutters = [cyl_between(a, b, 0.4, 16) for a, b in zip(BRAKE_CABLE, BRAKE_CABLE[1:])]
    cutters += [Solid.sphere(0.4, 16, 8).move(*p) for p in BRAKE_CABLE[1:-1]]
    left = front_rail.copy().cut(*cutters)
    out.join(left, front_rail.copy().mirror("x"))
    # crossmembers: at the radiator, under the engine between the arm boxes, at the rear shocks, at the tail
    out.join(Solid.block(-13.3, 13.3, -25.8, -24.1, 11.4, 13.2, chamfer=0.2))
    drop = [(-px + 0.6, 0.0, pz - 1.2), (-px + 3.0, 0.0, pz - 1.9), (px - 3.0, 0.0, pz - 1.9), (px - 0.6, 0.0, pz - 1.2)]
    out.join(Solid.pipe(fillet_path(drop, 1.5, 4), 0.7, 14))
    mid = (L.shock_lh + L.shock_rh) / 2.0
    top = floor_z(L, 12.0, mid) - 0.1
    hat = [(mid - 2.6, top), (mid - 1.5, top - 1.5), (mid + 1.5, top - 1.5), (mid + 2.6, top)]
    out.join(xprism(hat, -19.8, 19.8))
    out.join(Solid.block(-20.2, 20.2, 142.7, 144.3, 16.3, WELL_Z - 0.05))
    # under the floor, a bracket at each end of the transmission crossmember: a plate down from the floor
    # just outboard of the crossmember's end, and a tongue with a sleeve that reaches in under its top, between
    # its two flanges, for the fore-aft bolt
    bx, by, bz = TRANS_BOLT
    y0, y1 = by - 1.32, by + 1.32
    side = Solid.block(bx + 0.55, bx + 0.7, y0, y1, bz - 0.45, floor_z(L, bx + 0.6, by) + 0.15)
    side.join(Solid.block(bx + 0.28, bx + 0.56, y0, y1, bz - 0.24, bz + 0.16))
    side.join(Solid.tube(0.3, 0.25, y0, y1, 16).rot("x", -90.0).move(bx, 0.0, bz))
    side.rot("x", TRANS_TILT, about=(0.0, by, bz))  # square to the bolt, which leans with the engine and gearbox
    out.join(_both(side))
    return out


# --------------------------------------------------------------------------- firewall and cowl


def firewall(L):
    y = L.firewall_y
    outline = [(26.5, 12.0), (26.5, 33.2), (0.0, 33.6), (-26.5, 33.2), (-26.5, 12.0), (-20.0, 12.0), (-18.0, 16.0), (-9.6, 16.0), (-8.0, 17.6), (-6.0, 19.4), (-3.4, 20.3), (3.4, 20.3), (6.0, 19.4), (8.0, 17.6), (9.6, 16.0), (18.0, 16.0), (20.0, 12.0)]
    out = yprism(outline, y, y + 0.1)
    out.cut(ycyl(1.5, y - 1.0, y + 1.0, L.column[0], L.column[2], 28))  # the steering column
    out.cut(ycyl(GAUGE_GROMMET[2], y - 1.0, y + 1.0, GAUGE_GROMMET[0], GAUGE_GROMMET[1], 24))  # the gauge feed wires' grommet
    # stiffening beads
    for x0, x1, z in ((-21.0, 21.0, 31.9), (-25.0, -14.0, 22.4), (14.0, 25.0, 22.4)):
        out.join(Solid.rbox(x1 - x0, 0.9, 0.25, 0.4, rt=0.18, steps=3).rot("x", 90).move((x0 + x1) / 2, y + 0.02, z))
    # cowl box
    foot = spline([(-x, a, z) for x, a, z in L.t.curve("glass.windshield")[:4][:0:-1]] + [tuple(p) for p in L.t.curve("glass.windshield")[:4]], 23)
    rows = []
    for x, a, z in foot:
        x = float(np.clip(x, -26.0, 26.0))
        rows.append([(x, y + 0.1, 30.3), (x, a - 1.6, 30.3), (x, a - 0.7, z - 0.6), (x, a - 0.5, z - 0.35), (x, a + 0.2, z - 0.1)])
    out.join(plate(rows))
    for sx in (-1, 1):
        out.join(plate([[(sx * 26.0, y, 30.3), (sx * 26.0, y, 33.2)], [(sx * 26.0, 33.0, 30.3), (sx * 26.0, 33.4, 34.6)]]))
    return out


# --------------------------------------------------------------------------- aprons and towers

# (x, z) of the apron's wall, rail to top. STEEP is beside the tower, where the tire swings in at full lock.
STEEP = [(16.9, 13.0), (17.0, 16.0), (17.3, 17.4), (18.0, 19.6), (18.6, 21.4), (19.6, 23.0), (22.0, 25.0), (24.2, 26.5), (24.2, 28.5), (23.9, 30.6)]
SHELF_F = [(16.9, 13.0), (17.0, 16.0), (17.2, 17.4), (17.5, 19.4), (18.2, 20.4), (20.5, 20.7), (23.2, 21.1), (24.2, 22.2), (24.2, 27.5), (23.4, 29.6)]
SHELF_R = [(16.9, 13.0), (17.0, 16.0), (19.0, 17.4), (19.3, 19.4), (19.6, 20.4), (20.5, 20.7), (23.2, 21.1), (24.2, 22.2), (24.3, 28.5), (24.3, 31.4)]
TOWER = [  # z, inner wall x, its half length, and where its sides meet the apron: half length
    (17.4, 14.75, 6.2, 8.6), (19.6, 14.75, 6.1, 8.5), (21.4, 14.75, 6.0, 8.4), (23.0, 14.85, 5.8, 8.2), (25.0, 15.2, 5.5, 7.8),
    (26.5, 15.6, 5.3, 7.4), (28.5, 16.0, 4.9, 6.9), (30.6, 16.8, 4.3, 6.2), (32.0, 17.4, 3.9, 5.6),
]


NOTCH = 1.7  # the flanges stop this far either side of the tower's middle, round the shock bracket's outer foot


def flange_at(L, y):
    """The apron's top flange, where the fender bolts down: its middle."""
    return curve_at(L.t.curve("inside.apron"), 1, y)


def wall(L, section, y):
    """The apron's section at Y, carried up to the top flange: (x, y, z) points."""
    fx, _, fz = flange_at(L, y)
    pts = [(x, y, z) for x, z in section]
    return pts + [(fx + 0.75, y, fz - 0.06), (fx - 0.65, y, fz - 0.06)]


def apron(L):
    out = Solid()
    near = np.array([p[1] for p in STEEP])  # heights at which the wall meets the tower's side

    def half(z):
        return float(np.interp(z, [t[0] for t in TOWER], [t[3] for t in TOWER]))

    def seam(s):
        row = []
        for x, _, z in wall(L, STEEP, 0.0):
            y = s * half(min(z, 32.0))
            row.append((x, y, z))
        fx, _, fz = flange_at(L, s * 5.6)
        row[-2:] = [(fx + 0.75, s * 5.6, fz - 0.06), (fx - 0.65, s * 5.6, fz - 0.06)]
        return row

    blend = lambda a, b, t: [(p[0] * (1 - t) + q[0] * t, p[1] * (1 - t) + q[1] * t) for p, q in zip(a, b)]
    out.join(plate([seam(-1.0), wall(L, blend(STEEP, SHELF_F, 0.55), -10.4), wall(L, SHELF_F, -12.6), wall(L, SHELF_F, -18.0), wall(L, SHELF_F, -24.0)]))
    out.join(plate([seam(1.0), wall(L, blend(STEEP, SHELF_R, 0.6), 10.6), wall(L, SHELF_R, 12.6), wall(L, SHELF_R, L.firewall_y)]))
    # over the tower: the flange, and a lip down to the cap
    for s in (-1.0, 1.0):
        top = []
        for y in (s * NOTCH, s * 5.6):
            fx, _, fz = flange_at(L, y)
            top.append([(24.2, y, 32.0), (fx + 0.75, y, fz - 0.06), (fx - 0.65, y, fz - 0.06)])
        out.join(plate(top))
    # the tower: a box open to the wheel
    x_side = lambda z: float(np.interp(z, near, [p[0] for p in STEEP]))
    levels = []
    for z, xi, yi, yo in TOWER:
        xo = x_side(z) if z < 31.0 else 24.2
        r = min(1.4, (xo - xi) * 0.45)
        path = fillet_path([(xo, -yo, z), (xi, -yi, z), (xi, yi, z), (xo, yo, z)], r, 4)
        levels.append([tuple(p) for p in path])
    out.join(plate(levels))
    # the cap, with the hole the shock and spring tool go through, and the spring's seat under it
    cx = L.spec.dim("faxle.layout.spring_top_x")
    cap = [(p[0], p[1]) for p in levels[-1]]
    ring = circle(1.9, 24, centre=(cx, 0.0))
    out.join(zprism(cap, 31.92, 32.04).cut(zprism(ring, 31.0, 33.0)))
    seat = Solid.revolve([(1.9, 31.95), (1.75, 30.62), (1.75, 30.5), (3.05, 30.5), (3.2, 30.9), (3.3, 31.95)], 28, closed=True).move(cx, 0.0, 0.0)
    out.join(seat)
    return out


# --------------------------------------------------------------------------- radiator support


def radiator_support(L):
    y = -24.0
    half = [p for p in L.t.curve("inside.radiator_support")]
    outline = [(x, z) for x, _, z in half] + [(-x, z) for x, _, z in half[::-1] if x > 0.0]
    sheet = yprism(outline, y - 0.06, y + 0.06)
    sheet.cut(yprism([(a, b) for a, b in _rr(0.0, 21.25, 25.0, 15.5, 1.0)], y - 1.0, y + 1.0))
    for sx in (-1, 1):
        sheet.cut(yprism(_rr(sx * 18.6, 24.4, 6.6, 6.0, 1.6), y - 1.0, y + 1.0))
    # bead round the radiator's opening, top tie bar, bottom lip
    ring = [(a, y - 0.1, b) for a, b in _rr(0.0, 21.25, 25.8, 16.3, 1.2)]
    sheet.join(strip(ring, [(-0.3, 0.0), (0.0, 0.22), (0.3, 0.0)], closed=True, up=(0.0, -1.0, 0.0)))
    sheet.join(strip([(-22.6, y + 0.5, 30.5), (0.0, y + 0.5, 30.85), (22.6, y + 0.5, 30.5)], [(-0.8, -0.6), (0.8, -0.6), (0.8, 0.12), (-0.8, 0.12)]))
    # the splash pan from here forward under the grille
    pan = []
    for x in np.linspace(-25.0, 25.0, 13):
        yv = float(np.interp(abs(x), [0, 8, 16, 23, 28], [-35.2, -34.1, -32.6, -30.4, -27.8]))
        pan.append([(x, y - 0.1, 14.2), (x, yv + 2.2, 18.0), (x, yv, 18.9)])
    sheet.join(plate(pan))
    return sheet


def _rr(cx, cy, w, h, r):
    from f150.solid import rrect

    return [(cx + a, cy + b) for a, b in rrect(w, h, r, 4)]


# --------------------------------------------------------------------------- splash shields


def splash_front(L):
    y = -18.6
    s = L.body
    rows = []
    for z in np.linspace(12.6, 27.5, 8):
        edge = s.at(*s.side(y, z))[0][0] - 0.5
        inner = float(np.interp(z, [13.0, 17.4, 20.4, 21.1, 22.2], [17.0, 17.3, 18.2, 23.3, 24.3]))
        rows.append([(inner + (edge - inner) * t, y + 1.2 * t * t, z) for t in np.linspace(0.0, 1.0, 6)])
    return plate(rows)


def splash_rear(L):
    s = L.body
    rows = []
    for z in np.linspace(10.2, 27.0, 9):
        y = 16.9 + 0.5 * (z - 10.2) / 16.8
        edge = s.at(*s.side(y, z))[0][0] - 0.55
        inner = float(np.interp(z, [10.2, 16.0, 17.4, 20.4, 21.1, 22.2], [17.2, 17.3, 19.2, 19.8, 23.3, 24.4]))
        rows.append([(inner + (edge - inner) * t, y, z) for t in np.linspace(0.0, 1.0, 5)])
    return plate(rows)


# --------------------------------------------------------------------------- door openings


def jambs(L):
    """The hinge pillar, the lock pillar, and the cowl side ahead of the hinge pillar: left side."""
    s = L.body
    front, rear = [], []
    for z in (11.9, 13.5, 16.0, 20.0, 24.0, 28.0, 31.0, 33.0, 33.9):
        y = L.door_front(z)
        x = float(np.interp(z, [31.0, 33.0, 34.0], [32.3, 30.6, 29.2]))
        cols = [(x, 27.6), (x, y - 0.35), (min(31.3, x - 0.1), y - 0.3), (min(31.2, x - 0.2), y + 0.6), (min(30.3, x - 0.4), y + 0.75), (29.2, y + 1.4), (28.2, y + 1.5), (27.6, y - 0.3), (26.6, L.firewall_y + 0.05)]
        front.append([(a, b, z) for a, b in cols])
        y = L.DOOR_REAR
        x = max(s.at(*s.side(y + 1.0, min(z, 33.5)))[0][0] - 0.75, 30.6)
        cols = [(x, y + 5.0), (x, y + 0.35), (31.3, y + 0.3), (31.2, y - 0.6), (30.3, y - 0.75), (29.4, y - 1.4), (28.2, y - 1.5), (27.6, y + 0.3), (27.6, y + 8.0)]
        rear.append([(a, b, z) for a, b in cols])
    return plate(front).join(plate(rear))


def sill(L):
    """Inner faces of the rocker."""
    rows = []
    for y in (17.0, 34.0, 58.0, 82.0, 92.6):
        rows.append([(33.0, y, 11.5), (30.6, y, 11.75), (30.4, y, 14.4), (30.0, y, 14.85), (27.6, y, 14.9), (27.4, y, 14.6), (27.4, y, 8.9), (27.9, y, 8.45), (31.6, y, 8.5)])
    out = plate(rows)
    for row in (rows[0], rows[-1]):
        mid = np.mean(np.array(row), axis=0)
        out.join(plate([row, [tuple(mid)] * len(row)]))
    return out


TUB = [  # the door's inner stamping: x, distance in from the door's end edges, height of the bottom edge
    (None, 0.16, 12.05), (31.2, 0.2, 12.15), (30.95, 1.0, 15.0), (30.2, 1.6, 15.4), (29.2, 2.1, 16.0),
]
INNER_X = [(12.0, 29.6), (16.0, 29.15), (22.0, 28.7), (33.6, 28.95)]


def door_inner(L):
    s = L.body
    zs = [33.3, 31.5, 29.0, 26.5, 23.5, 20.0, 17.0]
    loops = []
    for x, a, zb in TUB:
        front = [(L.door_front(z) + a, z) for z in zs] + [(L.door_front(zb) + a, zb)]
        rear = [(L.DOOR_REAR - a, zb)] + [(L.DOOR_REAR - a, z) for z in zs[::-1]]
        y0, y1 = front[-1][0], rear[0][0]
        bottom = [(y0 + (y1 - y0) * t, zb) for t in (0.25, 0.5, 0.75)]
        loop = []
        for y, z in front + bottom + rear:
            if x is None:
                px = s.at(*s.side(y, max(z, 12.0)))[0][0] - 0.5
            elif x == TUB[-1][0]:
                px = float(np.interp(z, [p[0] for p in INNER_X], [p[1] for p in INNER_X]))
            else:
                px = x - max(0.0, (z - 31.0)) * 0.6
            loop.append((px, y, z))
        loops.append(loop)
    out = plate(loops)
    last = loops[-1]
    n = len(zs) + 1
    face = []
    for k in range(n):
        a, b = last[k], last[-1 - k]
        face.append([tuple(np.array(a) * (1 - t) + np.array(b) * t) for t in (0.0, 0.25, 0.5, 0.75, 1.0)])
    return out.join(plate(face))


# --------------------------------------------------------------------------- hood and lid inners


def rounded(u0, u1, v0, v1, r=1.6):
    from f150.solid import rrect

    return [((u0 + u1) / 2 + a, (v0 + v1) / 2 + b) for a, b in rrect(u1 - u0, v1 - v0, r, 4)]


def hood_inner(L):
    h = L.hood
    u0, u1 = h.us[0] + 0.6, h.us[-1] - 0.35
    w = h.half - 0.35
    outer = [(u0, v) for v in np.linspace(-w, w, 12)] + [(u, w) for u in np.linspace(u0, u1, 16)[1:]] + [(u1, v) for v in np.linspace(w, -w, 12)[1:]] + [(u, -w) for u in np.linspace(u1, u0, 16)[1:-1]]
    # two round holes give the shock absorbers' top ends room
    sx = L.spec.dim("faxle.layout.spring_top_x")
    holes = [[h.find_xy(s * sx + 1.25 * math.cos(a), 1.25 * math.sin(a))[:2] for a in np.linspace(0.0, 2 * math.pi, 17)[:-1]] for s in (-1.0, 1.0)]
    for a, b in ((u0 + 6.5, -13.5), (-10.5, 2.0), (5.0, u1 - 4.0)):
        for c, d in ((-w + 3.6, -1.4), (1.4, w - 3.6)):
            holes.append(rounded(a, b, c, d))
    return cut(h, [outer, *holes], step=(4.0, 4.0), edge=2.0, lift=-0.62, turn=-1.0, hem=lambda p: 0.0 if abs(p[0]) > 19.5 or p[1] < -33.0 or p[1] > 16.5 else 0.4)


def deck_inner(L):
    s = L.body
    v1 = lambda u: s.high(u, 21.7)
    outer = [(127.0, 0.0), s.high(127.0, 8.0), s.high(127.0, 16.0), v1(127.0)] + [v1(u) for u in np.linspace(130.0, 142.4, 6)] + [s.high(142.4, 14.0), s.high(142.4, 7.0), (142.4, 0.0)]
    hole = rounded(130.0, 139.4, 1.6, 17.6, 1.4)
    sheet = cut(s, [outer, hole], step=(3.0, 3.0), edge=1.6, lift=-0.62, turn=-1.0, rows=np.linspace(1.0, s.vE, 9), hem=lambda p: 0.4 if 1.2 < p[0] < 18.5 and 129.0 < p[1] < 140.5 else 0.0)
    return both(sheet)


def gutter(L):
    """The channel round the trunk opening, left half: joined to the shell."""
    s = L.body
    rows = []

    def ring(y, x, dy, dx):
        out = []
        for t, h in ((0.12, 0.4), (0.0, 0.95), (-0.9, 1.0), (-1.15, 0.72)):
            uv = s.high(y - dy * t, max(x + dx * t, 0.01))
            p, n = s.at(*uv)[0], s.normal(*uv)[0]
            if x < 0.02:
                p[0] = 0.0
            out.append(tuple(p - n * h))
        return out

    for x in (0.0, 5.0, 10.0, 15.0, 19.5):
        rows.append(ring(126.5, x, 1.0, 0.0))
    k = math.sqrt(0.5)
    rows.append(ring(126.7, 21.7, k, k))
    for y in np.linspace(129.0, 142.6, 8):
        rows.append(ring(y, 22.05, 0.0, 1.0))
    return plate(rows)


def seal_path(L):
    s = L.body
    half = [(x, 127.35) for x in (0.0, 5.0, 10.0, 15.0, 19.0)] + [(20.6, 127.8), (21.0, 129.5)] + [(21.0, y) for y in (133.0, 137.0, 141.0, 142.4)]
    out = []
    for x, y in spline(half, 24):
        uv = s.high(y, max(x, 0.01))
        p, n = s.at(*uv)[0], s.normal(*uv)[0]
        out.append(p - n * 0.8)
    return [(-x, y, z) for x, y, z in out[:0:-1]] + [tuple(p) for p in out]


# --------------------------------------------------------------------------- braces


def export_brace(L):
    leg = fillet_path([p for p in L.t.curve("brace.export")], 4.0, 5)
    half = [tuple(p) for p in leg]
    path = [(-x, y, z) for x, y, z in half[:-1]] + half[::-1]
    path = [(-x, y, z) for x, y, z in half] + half[::-1][1:]
    body = strip(path, [(-1.1, -0.25), (-1.0, -0.28), (-0.85, 0.12), (-0.55, 0.14), (-0.4, -0.06), (0.4, -0.06), (0.55, 0.14), (0.85, 0.12), (1.0, -0.28), (1.1, -0.25), (0.95, 0.2), (-0.95, 0.2)])
    for sx in (-1, 1):
        x, y, z = L.t.curve("brace.export")[0]
        body.join(Solid.rbox(3.6, 1.8, 0.16, 0.6, rt=0.05, steps=4).move(sx * (x - 0.6), y, 32.04))
    body.join(Solid.rbox(9.0, 1.9, 0.18, 0.4, rt=0.05, steps=3).rot("x", 90).move(0.0, L.firewall_y - 0.02, 33.0))
    return body


def monte_carlo(L):
    half = fillet_path([p for p in L.t.curve("bar.monte_carlo")], 8.0, 6)
    half = [tuple(p) for p in half]
    path = [(-x, y, z) for x, y, z in half[:-1]] + half[::-1]
    body = Solid.pipe(path, 0.55, 14)
    seats = []
    for sx in (1, -1):
        body.join(Solid.rbox(3.4, 1.2, 0.22, 0.5, rt=0.06, steps=4).move(sx * 20.1, -3.75, 32.04))
        for x in (20.0, 21.3):
            seats.append(((sx * x, -3.75, 32.26), (0.0, 0.0, 1.0)))
    return body, seats


def build(B, L):
    put(B, "body.unibody.floor", floor(L))
    put(B, "body.unibody.rails", rails(L))
    put(B, "body.unibody.firewall", firewall(L))
    put(B, "body.unibody.radiator_support", radiator_support(L))
    for side in SIDES:
        a = apron(L)
        if side == "rh":
            a.mirror("x")
        B.part(f"body.unibody.apron_{side}", a)
        f, r = splash_front(L), splash_rear(L)
        seats = [(19.5, 13.6), (19.5, 18.6), (28.6, 25.4), (25.4, 25.4)]
        places = []
        for x, z in seats:
            inner = float(np.interp(z, [13.0, 17.4, 20.4, 21.1, 22.2], [17.0, 17.3, 18.2, 23.3, 24.3]))
            edge = L.body.at(*L.body.side(-18.6, z))[0][0] - 0.5
            t = (x - inner) / (edge - inner)
            y = float(np.interp(t, np.linspace(0, 1, 6), 1.2 * np.linspace(0, 1, 6) ** 2)) - 18.6
            places.append(((sign(side) * x, y, z), (0.0, 1.0, 0.0)))
        if side == "rh":
            f.mirror("x"), r.mirror("x")
        B.part(f"body.splash_shield_front_{side}", f)
        B.part(f"body.splash_shield_rear_{side}", r)
        B.fasteners(f"body.splash_shield_front_{side}.bolt", "Splash shield bolt", fasteners.bolt_mesh("1/4", 0.6, "washer"), places)
    put(B, "body.export_brace", export_brace(L))
    bar, seats = monte_carlo(L)
    B.part("body.monte_carlo_bar", bar)
    B.fasteners("body.monte_carlo_bar.bolt", "Monte Carlo bar bolt", fasteners.hex_bolt_mesh("3/8", 1.1), seats)
