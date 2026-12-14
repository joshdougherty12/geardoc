"""The car's outside shape as smooth surfaces, made from the reference's tables.

``BodySkin`` is the left half of the whole car from the fender fronts to the ducktail: at every half
inch of Y, the section from the roof's centre line (behind the windshield) or the hood gap (ahead of
it) out and down to the sill. Its columns follow the car's own lines:

    C  centre of the roof            R  roof rail, then the sail's crest
    E  hood gap, foot of the side glass, foot of the sail
    S  the shoulder: the fender's top edge, the door's top and the quarter's kick-up
    W  the widest point: the body-side crease, as far back as the quarter scoop
    B  the sill

The shoulder and the crease are stamped lines: the section turns most of its corner there, and the
shading breaks along them.
"""

import numpy as np

from .surface import Skin, blur, ease, kernel, pchip, resample, spline, track

STEP = 0.5
NC, NR, NE, NW = 24, 20, 34, 34  # columns from C to R, R to E, E to W, W to B
NS = 16  # of the columns from E to W, those from E to the shoulder

# Where each section of the table crosses line E.
EDGE_AT = {-32.0: (20.7, 28.9), -27.0: (21.5, 31.4), 0.0: (23.3, 33.8), 25.0: (26.0, 34.5), 58.0: (29.8, 33.8), 80.0: (29.8, 33.9), 95.0: (29.0, 35.4), 108.0: (27.2, 35.4), 122.0: (25.3, 34.6), 141.0: (22.0, 33.5)}

# The side below the crease, down to 8.6 in, at the stations whose sections stop short of it (at a wheel
# opening's lip or a valance): the skin there carries on behind the opening, so that cut edges sit right.
BELOW = {
    -32.0: [(29.4, 27.2), (29.3, 24.0), (29.0, 20.0), (28.0, 16.5), (26.0, 12.1), (24.0, 8.6)],
    -27.0: [(32.4, 26.6), (32.3, 24.0), (32.1, 20.0), (31.2, 16.5), (28.6, 12.1), (26.0, 8.6)],
    0.0: [(35.2, 27.5), (34.8, 26.9), (34.95, 25.4), (34.85, 22.0), (34.6, 18.0), (34.4, 15.0), (33.6, 11.2), (32.0, 8.6)],
    95.0: [(35.65, 28.0), (35.55, 24.0), (35.4, 20.0), (35.0, 15.2), (33.8, 11.2), (32.0, 8.6)],
    108.0: [(35.9, 28.0), (35.9, 26.6), (35.75, 22.0), (35.4, 18.0), (34.9, 15.0), (33.7, 11.2), (32.0, 8.6)],
    122.0: [(34.35, 26.0), (34.3, 22.0), (34.1, 18.0), (33.9, 15.0), (33.4, 11.8), (32.4, 8.6)],
    141.0: [(32.0, 27.0), (32.0, 22.0), (31.5, 18.5), (30.2, 15.9), (26.0, 8.6)],
}

RIDGE = (0.5, 7.0)  # the hood ridge: height on the centre line, and how far out it dies away
REACH = (0.9, 2.0)  # the shoulder corner is made over this far either side of it: fenders and quarters, door

RISE = [(140.4, 0.0), (141.3, 0.12), (142.2, 0.62), (143.2, 1.32), (144.2, 1.86), (146.0, 2.6)]  # the ducktail above the deck's own fall


def _split(section, y):
    """One table section as (C to R, R to E, E to W, W to B) polylines; the first two are None ahead of the roof."""
    ex, ez = EDGE_AT[y]
    e = min(range(len(section)), key=lambda i: abs(section[i][0] - ex) + abs(section[i][1] - ez))
    w = max(range(len(section)), key=lambda i: (round(section[i][0], 3), -i))
    return section[: e + 1], section[e : w + 1], section[w:]


class BodySkin(Skin):
    def __init__(self, tables):
        t = tables
        hood, cowl = t.curve("hood.outline"), t.curve("cowl.outline")
        sail, belt, rail = t.curve("sail.base"), t.curve("belt"), t.curve("roof.rail")
        crease = t.curve("side.crease")
        shoulder = sorted((y, x, z) for x, y, z in t.curve("side.shoulder"))
        ys = np.arange(-34.0, 147.0 + STEP / 2, STEP)

        # line E
        edge = [(-34.0, 20.6, 28.0)] + [(y, x + 0.09, z) for x, y, z in hood if x > 20.0]
        edge += [(27.0, cowl[3][0], cowl[3][2]), (31.0, 27.75, 34.5), (34.6, 28.6, 34.3), (38.0, 29.4, 33.95), (42.0, 29.8, 33.75)]
        edge += [(y, x, z) for x, y, z in belt if y >= 50.0]
        edge += [(y, x, z) for x, y, z in sail if y > 90.0] + [(141.0, 22.3, 33.47), (147.0, 22.0, 33.2)]
        ex, ez = track([(y, x) for y, x, _ in edge], 1.6)(ys), track([(y, z) for y, _, z in edge], 1.6)(ys)
        # line W
        wide = [(y, x, z) for x, y, z in crease]
        z_at = dict(t.plan["Waist Z"])
        wide += [(y, x, z_at[y]) for y, x in t.plan["Waist"] if y > 91.0]
        wide += [(-34.0, 28.2, 27.0)]
        wx, wz = track([(y, x) for y, x, _ in wide], 1.6)(ys), track([(y, z) for y, _, z in wide], 2.0)(ys)
        # the roof's centre line and rail
        top = [(y, z) for x, y, z in t.curve("silhouette.top") if 47.0 <= y <= 140.5]
        top += [(46.0, 47.45), (145.0, 33.75), (148.0, 33.5)]
        cz = track(top, 1.5)(ys)
        rails = [(y, x, z) for x, y, z in rail] + [(47.0, 22.0, 46.3), (141.0, 21.3, 33.62), (147.0, 21.0, 33.4)]
        rx, rz = track([(y, x) for y, x, _ in rails], 2.0)(ys), track([(y, z) for y, _, z in rails], 2.0)(ys)

        # shapes between those lines, at the table's stations
        roof, sail_, side, low = {}, {}, {}, {}
        for y, section in sorted(t.sections.items()):
            inner, upper, lower = _split(section, y)
            lower = BELOW.get(y, lower)
            # the shoulder is a stamped line: the table point nearest it is a corner of the section, and
            # the curve is drawn through the points either side of it separately so as not to round it off
            at = np.array([np.interp(y, [c[0] for c in shoulder], [c[k] for c in shoulder]) for k in (1, 2)])
            k = int(np.clip(np.argmin(np.linalg.norm(np.array(upper) - at, axis=1)), 1, len(upper) - 2))
            p = np.vstack([spline(upper[: k + 1], NS + 1), spline(upper[k:], NE - NS + 1)[1:]])
            (x0, z0), (x1, z1) = upper[0], upper[-1]
            side[y] = np.stack([(p[:, 0] - x0) / (x1 - x0), (p[:, 1] - z1) / (z0 - z1)], axis=1)
            q = spline(lower, NW + 1)
            side_x, side_z = q[:, 0] - lower[0][0], (lower[0][1] - q[:, 1]) / (lower[0][1] - 8.6)
            low[y] = np.stack([side_x, side_z], axis=1)
            if y >= 50.0:
                rxx, rzz = np.interp(y, ys, rx), np.interp(y, ys, rz)
                k = min(range(len(inner)), key=lambda i: (inner[i][0] - rxx) ** 2 + (inner[i][1] - rzz) ** 2)
                if y > 140.0:
                    k = len(inner) - 2
                head, foot = inner[: k + 1], inner[k:]
                f = pchip([c[0] / head[-1][0] for c in head], [(head[0][1] - c[1]) / (head[0][1] - head[-1][1]) for c in head])
                u = np.linspace(0.0, 1.0, NC + 1)
                roof[y] = np.stack([u, f(u)], axis=1)
                s = resample(foot, NR + 1) if len(foot) == 2 else spline(foot, NR + 1)
                (x0, z0), (x1, z1) = foot[0], foot[-1]
                sail_[y] = np.stack([(s[:, 0] - x0) / max(x1 - x0, 1e-6), (z0 - s[:, 1]) / max(z0 - z1, 1e-6)], axis=1)

        def between(shapes):
            at = sorted(shapes)
            a = np.stack([shapes[y] for y in at])
            out = np.zeros((len(ys),) + a.shape[1:])
            for j in range(a.shape[1]):
                for k in range(2):
                    f = pchip(at, a[:, j, k])
                    out[:, j, k] = f(np.clip(ys, at[0], at[-1]))
            return out

        roof, sail_, side, low = between(roof), between(sail_), between(side), between(low)
        parts = []
        u = roof[:, :, 0]
        parts.append(np.stack([u * rx[:, None], cz[:, None] - roof[:, :, 1] * (cz - rz)[:, None]], axis=2))
        parts.append(np.stack([rx[:, None] + sail_[:, :, 0] * (ex - rx)[:, None], rz[:, None] - sail_[:, :, 1] * (rz - ez)[:, None]], axis=2))
        parts.append(np.stack([ex[:, None] + side[:, :, 0] * (wx - ex)[:, None], wz[:, None] + side[:, :, 1] * (ez - wz)[:, None]], axis=2))
        parts.append(np.stack([wx[:, None] + low[:, :, 0], wz[:, None] - low[:, :, 1] * (wz - 8.6)[:, None]], axis=2))
        section = np.concatenate([parts[0], parts[1][:, 1:], parts[2][:, 1:], parts[3][:, 1:]], axis=1)
        self.kR, self.kE, self.kW, self.kB = NC, NC + NR, NC + NR + NE, NC + NR + NE + NW
        self.kS = self.kE + NS

        # round the crest and the valley off, and smooth along the car
        section = self._round(section, ys)
        section = blur(section, 0.9, STEP)
        section = blur(self._stamp(section, ys), 0.4, STEP)
        # the ducktail
        rise = pchip([r[0] for r in RISE], [r[1] for r in RISE])(ys) * (ys > RISE[0][0])
        across = 1.0 - ease(section[:, :, 0], 25.5, 31.9)
        section[:, :, 1] += rise[:, None] * across

        points = np.zeros(section.shape[:2] + (3,))
        points[:, :, 0], points[:, :, 1], points[:, :, 2] = section[:, :, 0], ys[:, None], section[:, :, 1]
        ref = points[int((105.0 + 34.0) / STEP)]
        vs = np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(ref, axis=0), axis=1))])
        soft_e = ease(ys, 88.0, 94.0)
        soft_s = 0.25 * self.door
        soft_w = ease(ys, 80.0, 93.0)
        super().__init__(ys, vs, points, seams=(self.kE, self.kS, self.kW), soft=(soft_e, soft_s, soft_w))
        self.bands[0][:, 0, 0] = 0.0  # the left and right halves meet level
        self.vR, self.vE, self.vS, self.vW, self.vB = (float(vs[k]) for k in (self.kR, self.kE, self.kS, self.kW, self.kB))

    def _stamp(self, section, ys):
        """Pull the shoulder's round into a tight stamped corner: a rational quadratic Bezier between the
        tangents ``REACH`` in either side of it, weighted hard towards where they meet."""
        out = section.copy()
        e, k, w_ = self.kE, self.kS, self.kW
        # softer across the door, whose top rolls over to the belt
        self.door = ease(ys, 30.0, 40.0) * (1.0 - ease(ys, 82.0, 90.0))
        weight = 10.0 - 7.0 * self.door
        reach = REACH[0] + (REACH[1] - REACH[0]) * self.door
        t = np.linspace(0.0, 1.0, 241)[:, None]
        for i in range(len(ys)):
            p = section[i, e : w_ + 1]
            s = np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))])
            at = lambda x: np.array([np.interp(x, s, p[:, 0]), np.interp(x, s, p[:, 1])])
            sk = s[k - e]
            sa, sb = max(sk - reach[i], s[2]), min(sk + reach[i], s[-3])
            p0, p2 = at(sa), at(sb)
            t0, t2 = p0 - at(sa - 0.3), at(sb + 0.3) - p2
            m = np.array([t0, t2]).T
            if abs(np.linalg.det(m)) < 1e-9:
                continue
            r = np.linalg.solve(m, p2 - p0)
            if r[0] <= 0.0 or r[1] <= 0.0:
                continue
            c = p0 + t0 * r[0]
            w = weight[i]
            q = ((1 - t) ** 2 * p0 + 2 * w * t * (1 - t) * c + t**2 * p2) / ((1 - t) ** 2 + 2 * w * t * (1 - t) + t**2)
            head, tail = p[s < sa], p[s > sb]
            line = np.vstack([head, q, tail])
            d = np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(line, axis=0), axis=1))])
            apex = d[len(head) + 120]
            # each column keeps its share of its own half
            new = np.where(np.arange(len(s)) <= k - e, s / sk * apex, apex + (s - sk) / (s[-1] - sk) * (d[-1] - apex))
            out[i, e : w_ + 1] = np.stack([np.interp(new, d, line[:, 0]), np.interp(new, d, line[:, 1])], axis=1)
        return out

    def _round(self, section, ys):
        out = section.copy()
        fine = 0.1
        for i, y in enumerate(ys):
            if y < 46.0:
                continue
            p = section[i]
            s = np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))])
            at = np.arange(0.0, s[self.kW], fine)
            q = np.stack([np.interp(at, s, p[:, k]) for k in range(2)], axis=1)
            g = blur(q, 1.1, fine)
            rail = float(np.interp(y, [134.0, 141.0], [1.0, 0.3]))
            foot = float(ease(y, 88.5, 95.0))
            near = rail * np.exp(-(((s - s[self.kR]) / 2.4) ** 4)) + foot * np.exp(-(((s - s[self.kE]) / 2.6) ** 4))
            near = np.clip(near, 0.0, 1.0)[:, None]
            smooth = np.stack([np.interp(s, at, g[:, k]) for k in range(2)], axis=1)
            ok = s < s[self.kW] - 4.0
            out[i][ok] = (p * (1 - near) + smooth * near)[ok]
        return out

    # ---- finding a place on the skin -----------------------------------------

    def side(self, y, z):
        """(u, v) of the body side (below the hood gap, the belt or the sail's crest) at height ``z``."""
        j0 = self.kR if y > 48.0 else self.kE
        return (float(y), self.find(y, 2, z, j0, self.kB))

    def wall(self, y, z):
        """(u, v) of the side glass at height ``z``, from the roof rail down to the belt."""
        return (float(y), self.find(y, 2, z, self.kR, self.kE))

    def face(self, y, z):
        """(u, v) at height ``z`` on the side below the shoulder (behind the door the quarter's top
        rises from the sail's foot to the shoulder, so ``side`` would find the top first)."""
        return (float(y), self.find(y, 2, z, self.kS, self.kB))

    def low(self, y, z):
        """(u, v) at height ``z`` at or below the crease."""
        return (float(y), self.find(y, 2, z, self.kW, self.kB))

    def high(self, y, x):
        """(u, v) of the roof, deck or quarter top, ``x`` out from the centre line."""
        return (float(y), self.find(y, 0, x, 0, self.kW))

    def ledge(self, y, x):
        """(u, v) on the top of the fender or quarter, ``x`` out, outboard of line E."""
        return (float(y), self.find(y, 0, x, self.kE, self.kW))


class HoodSkin(Skin):
    """The hood from side to side: u runs front to rear (the profile's own Y), v across (inches at the rear edge)."""

    def __init__(self, tables, body):
        outline = tables.curve("hood.outline")
        front = [(x, y) for x, y, _ in outline if y < -32.0]
        rear = [(x, y) for x, y, _ in outline if y > 18.0]
        profile = [(y, z) for _, y, z in tables.curve("silhouette.top") if y <= 19.0]
        self.half = 25.0
        yf = pchip([p[0] for p in sorted(front)], [p[1] for p in sorted(front)])
        yr = pchip([p[0] for p in sorted(rear)], [p[1] for p in sorted(rear)])
        top = track(profile, 0.7)
        u0, u1 = profile[0][0], 18.8
        us = np.linspace(u0, u1, 130)
        vs = np.linspace(-self.half, self.half, 121)
        points = np.zeros((len(us), len(vs), 3))
        for j, v in enumerate(vs):
            a = abs(v) / self.half
            fore = (yf(a * 20.6) - u0) * (1.0 - ease(us, u0, 8.0))
            aft = (yr(a * self.half) - u1) * ease(us, 0.0, u1)
            y = us + fore + aft
            edge = body.p[:, body.kE]
            xe = np.interp(y, edge[:, 1], edge[:, 0]) - 0.09
            ze = np.interp(y, edge[:, 1], edge[:, 2])
            zt = top(us)
            fall = 0.45 * a + 0.55 * a**3  # nearly flat either side of the ridge, rolling off only near the fenders
            # the centre ridge: two flats meeting in a stamped V down the middle, from the nose to the cowl
            peak = RIDGE[0] * max(0.0, 1.0 - a * self.half / RIDGE[1]) ** 1.1 * ease(us, u0 + 0.5, u0 + 5.0)
            points[:, j] = np.stack([np.sign(v) * a * xe, y, zt - fall * (zt - ze) + peak], axis=1)
        middle = len(vs) // 2
        super().__init__(us, vs, points, seams=(middle,), soft=(np.zeros(len(us)),))

    def find_xy(self, x, y):
        """(u, v) of the point of the hood above (x, y)."""
        d = (self.p[:, :, 0] - x) ** 2 + (self.p[:, :, 1] - y) ** 2
        i, j = np.unravel_index(np.argmin(d), d.shape)
        u, v = self.us[i], self.vs[j]
        for _ in range(12):
            p = self.at(u, v)[0]
            du = (self.at(u + 0.2, v)[0] - self.at(u - 0.2, v)[0]) / 0.4
            dv = (self.at(u, v + 0.2)[0] - self.at(u, v - 0.2)[0]) / 0.4
            m = np.array([[du[0], dv[0]], [du[1], dv[1]]])
            step = np.linalg.solve(m, np.array([x - p[0], y - p[1]]))
            u, v = float(np.clip(u + step[0], self.us[0], self.us[-1])), float(np.clip(v + step[1], self.vs[0], self.vs[-1]))
        return u, v

    def z(self, x, y):
        u, v = self.find_xy(x, y)
        return float(self.at(u, v)[0][2])
