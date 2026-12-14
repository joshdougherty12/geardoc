"""Shapes the wiring modules share: a wire, a bundle and its tape, a plug, a ring terminal."""

import math

import bmesh
from mathutils import Matrix, Vector

from f150.solid import Solid, _frames

from .layout import SPACING, WIRE_R


def rounded(points, radius, fixed=None, fine=25.0):
    """A polyline with its corners rounded: one point for a bend under ``fine`` degrees, then one more for each ``fine`` degrees.

    ``fixed`` marks points to leave alone (they are already part of a curve). Returns (point, source) pairs, where
    source is the place along the original polyline: corner number plus a fraction of the side after it.
    """
    pts = [Vector(p) for p in points]
    out = [(pts[0], 0.0)]
    for i in range(1, len(pts) - 1):
        p = pts[i]
        a, b = pts[i - 1] - p, pts[i + 1] - p
        la, lb = a.length, b.length
        turn = math.pi - a.angle(b) if la > 1e-6 and lb > 1e-6 else 0.0
        if (fixed and fixed[i]) or turn < math.radians(fine):
            out.append((p, float(i)))
            continue
        d = min(radius * math.tan(turn / 2.0), 0.45 * la, 0.45 * lb)
        e, f = p + a * (d / la), p + b * (d / lb)
        steps = 1 if turn < math.radians(2.4 * fine) else 2 if turn < math.radians(4.0 * fine) else 3
        for k in range(steps + 1):
            v = k / steps
            out.append((e * (1.0 - v) ** 2 + p * (2.0 * v * (1.0 - v)) + f * v ** 2, i + (d / lb if v > 0.5 else -d / la) * abs(2.0 * v - 1.0)))
    out.append((pts[-1], float(len(pts) - 1)))
    return out


def tube(paths, radius, sides=6, striped=False):
    """One or more wires along polylines. A striped wire has its second material down two opposite faces."""
    bm = bmesh.new()
    for path in paths:
        pts = [Vector(path[0])]
        for p in path[1:]:
            if (Vector(p) - pts[-1]).length > 0.02:
                pts.append(Vector(p))
        rings = []
        for origin, _t, n, b in _frames(pts):
            rings.append([bm.verts.new(origin + n * (radius * math.cos(math.tau * k / sides)) + b * (radius * math.sin(math.tau * k / sides))) for k in range(sides)])
        for lo, hi in zip(rings, rings[1:]):
            for k in range(sides):
                f = bm.faces.new((lo[k], lo[(k + 1) % sides], hi[(k + 1) % sides], hi[k]))
                if striped and k % (sides // 2) == 0:
                    f.material_index = 1
        bm.faces.new(rings[0][::-1])
        bm.faces.new(rings[-1])
    return Solid(bm)


def oriented(solid, at, out, up=(0.0, 0.0, 1.0)):
    """A shape drawn with +Z as ``out`` and +Y as ``up``, stood at a point. Its +X is the right of someone looking at it."""
    w = Vector(out).normalized()
    v = Vector(up)
    v = v - w * v.dot(w)
    if v.length < 1e-4:
        v = Vector((0.0, 1.0, 0.0)) - w * w.y
    v.normalize()
    u = v.cross(w)
    m = Matrix((u, v, w)).transposed().to_4x4()
    m.translation = Vector(at)
    return solid.transform(m)


def lug(at, axis, reach, hole=0.16, wide=0.3, thick=0.07, barrel=0.1):
    """A ring terminal lying at ``at`` square to ``axis``, its crimp toward the direction ``reach``."""
    axis = Vector(axis).normalized()
    s = Solid.tube(wide, hole, -thick / 2.0, thick / 2.0, 10)
    s.join(Solid.block(-0.13, 0.13, wide * 0.8, wide + 0.2, -thick / 2.0, thick / 2.0))
    s.join(Solid.cyl(barrel, 0.0, 0.34, 8).rot("x", -90).move(0.0, wide + 0.1, 0.0))
    return oriented(s, at, axis, reach)


def plug_solid(q, tab=True, collar=0.55):
    """A plain rectangular plug: a chamfered block, a collar round it and a lock tab on top."""
    w, h, l = q.wide, q.tall, q.length
    s = Solid.block(-w / 2.0, w / 2.0, -h / 2.0, h / 2.0, -l / 2.0, l / 2.0, chamfer=0.04)
    c = -l / 2.0 + l * collar
    s.join(Solid.block(-w / 2.0 - 0.05, w / 2.0 + 0.05, -h / 2.0 - 0.05, h / 2.0 + 0.05, c - 0.05, c + 0.05))
    if tab:
        s.join(Solid.block(-min(0.14, w * 0.3), min(0.14, w * 0.3), h / 2.0, h / 2.0 + 0.11, -l * 0.32, l * 0.3))
    return oriented(s, q.at, q.out, q.up)


def lattice(rings=4):
    """Places for wires in a round bundle, packed like logs, nearest the middle first."""
    out = []
    for a in range(-rings, rings + 1):
        for b in range(-rings, rings + 1):
            x, y = SPACING * (a + b / 2.0), SPACING * b * math.sqrt(3.0) / 2.0
            if math.hypot(x, y) < rings * SPACING + 0.01:
                out.append((x, y))
    return sorted(out, key=lambda p: (round(math.hypot(*p), 3), math.atan2(p[1], p[0])))


class Trunk:
    """A bundle's centre line. Places along it are stations: the number of a corner, plus a fraction of the side after it."""

    BEND = 1.6

    def __init__(self, points, flat=None):
        self.corners = [Vector(p) for p in points]
        pairs = rounded(self.corners, self.BEND, fine=16.0)
        self.pts = [p for p, _ in pairs]
        self.stations = [s for _, s in pairs]
        self.frames = [(n, b) for _o, _t, n, b in _frames(self.pts)]
        self.flat = [self._flat(i, flat or {}) for i in range(len(self.pts))]
        self.row = {}  # wire -> its place in the row where the bundle is flat
        self.uses = {}  # wire -> [(station, station, where it comes from, where it goes)]
        self.slots = {}

    def _flat(self, i, flat):
        """Which way the row of wires lies where the bundle is a flat strip; a short vector on the way to it; None where it is round."""
        s = self.stations[i]
        k = min(int(s), len(self.corners) - 2)
        a, b = flat.get(k), flat.get(k + 1)
        f = s - k
        row = (a or Vector()) * (1.0 - f) + (b or Vector()) * f
        if row.length < 0.02:
            return None
        weight = (1.0 - f if a is not None else 0.0) + (f if b is not None else 0.0)
        p = self.pts
        t = (p[min(i + 1, len(p) - 1)] - p[max(i - 1, 0)]).normalized()
        row = row - t * row.dot(t)
        return row.normalized() * min(weight, 1.0)

    def _offset(self, i, slot, wire=None):
        n, b = self.frames[i]
        round_ = n * slot[0] + b * slot[1]
        row = self.flat[i]
        if row is None or wire not in self.row:
            return round_
        return round_ * (1.0 - row.length) + row * self.row[wire]

    def _locate(self, s):
        for k in range(len(self.stations) - 1):
            a, b = self.stations[k], self.stations[k + 1]
            if a - 1e-9 <= s <= b + 1e-9:
                return k, (s - a) / (b - a)
        raise ValueError(f"station {s} is off the bundle (0 to {self.stations[-1]:g})")

    def at(self, s, slot=(0.0, 0.0), wire=None):
        k, f = self._locate(s)
        a, b = (self.pts[i] + self._offset(i, slot, wire) for i in (k, k + 1))
        return a.lerp(b, f)

    def frame(self, s):
        k, f = self._locate(s)
        return self.frames[k if f < 0.5 else k + 1]

    def use(self, wire, a, b, before, after):
        self.uses.setdefault(wire, []).append((a, b, before, after))

    def assign(self):
        """Give each wire its place in the bundle: the ones that go furthest in the middle, the rest toward their exits."""
        free = lattice()

        def length(w):
            return -sum(abs(b - a) for a, b, _p, _q in self.uses[w])

        for wire in sorted(self.uses, key=lambda w: (length(w), w)):
            want = Vector((0.0, 0.0))
            for a, b, before, after in self.uses[wire]:
                for s, point in ((a, before), (b, after)):
                    if point is not None:
                        n, m = self.frame(s)
                        d = point - self.at(s)
                        v = Vector((d.dot(n), d.dot(m)))
                        if v.length > 0.1:
                            want += v.normalized()
            if want.length > 0.1:
                want.normalize()
            best = min(free, key=lambda p: math.hypot(*p) - 0.06 * (Vector(p).normalized().dot(want) if math.hypot(*p) > 0.01 else 0.0))
            free.remove(best)
            self.slots[wire] = best
        flat = [s for s, row in zip(self.stations, self.flat) if row is not None]
        if flat:
            middle = (flat[0] + flat[-1]) / 2.0
            through = [w for w in self.uses if any(min(a, b) < middle < max(a, b) for a, b, _p, _q in self.uses[w])]
            through.sort(key=lambda w: max(max(a, b) for a, b, _p, _q in self.uses[w]))
            for i, w in enumerate(through):
                self.row[w] = (i - (len(through) - 1) / 2.0) * SPACING
            for w in self.uses:
                self.row.setdefault(w, 0.0)

    def run(self, wire, a, b):
        slot = self.slots[wire]
        lo, hi = min(a, b), max(a, b)
        mid = [self.at(s, slot, wire) for s in self.stations if lo + 0.02 < s < hi - 0.02]
        pts = [self.at(lo, slot, wire)] + mid + [self.at(hi, slot, wire)]
        return pts if a <= b else pts[::-1]

    def radius(self, s):
        """How thick the tape is there: round the outermost wire that passes."""
        out = 0.0
        for wire, uses in self.uses.items():
            if any(min(a, b) - 1e-6 <= s <= max(a, b) + 1e-6 for a, b, _p, _q in uses):
                out = max(out, math.hypot(*self.slots[wire]))
        return out + WIRE_R + 0.035

    def tape(self, a, b, sides=12):
        """The bundle's covering between two stations."""
        marks = {a, b}
        marks.update(s for s in self.stations if a < s < b)
        # thinner after each place where the outermost wire leaves
        for uses in self.uses.values():
            for ua, ub, _p, _q in uses:
                for s in (ua, ub):
                    k = min(int(s), len(self.corners) - 2)
                    step = 0.3 / (self.corners[k + 1] - self.corners[k]).length
                    if a + step < s < b - step and abs(self.radius(s - step) - self.radius(s + step)) > 0.05:
                        marks.update((s - step, s + step))
        marks = sorted(marks)
        keep = [marks[0]]
        for s in marks[1:]:
            if (self.at(s) - self.at(keep[-1])).length > 0.1:
                keep.append(s)
        rows = [self.flat[self._locate(s)[0]] for s in keep]
        if self.row and len(keep) > 2 and all(r is not None and r.length > 0.99 for r in rows[1:-1]):
            wide = max(self.row.values()) + WIRE_R + 0.02
            rings = []
            for k, s in enumerate(keep):
                at = self.at(s)
                t = (self.at(keep[min(k + 1, len(keep) - 1)]) - self.at(keep[max(k - 1, 0)])).normalized()
                row = rows[k] if 0 < k < len(keep) - 1 else rows[min(max(k, 1), len(keep) - 2)]
                row = (row - t * row.dot(t)).normalized()
                thin = t.cross(row) * (WIRE_R + 0.001)
                row = row * wide
                rings.append([tuple(at + row * u + thin * v) for u, v in ((-1.0, -0.55), (-0.93, -1.0), (0.93, -1.0), (1.0, -0.55), (1.0, 0.55), (0.93, 1.0), (-0.93, 1.0), (-1.0, 0.55))])
            return Solid.loft(rings)
        return Solid.pipe([tuple(self.at(s)) for s in keep], 0.1, sides, radii=[self.radius(s) for s in keep])
