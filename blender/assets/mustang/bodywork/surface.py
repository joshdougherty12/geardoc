"""Painted skin: smooth surfaces sampled on a fine grid, and sheet panels cut out of them.

A car's skin has to be smooth to the eye, so nothing here relies on a mesh's own facets for its
shading. A ``Skin`` is a surface P(u, v) sampled far more finely than it is drawn; ``cut`` triangulates
any outline on it and takes each corner's normal from the surface itself. Neighbouring panels cut from
one skin therefore share their highlights across the gap between them.

A ``Sheet`` collects such pieces (and ordinary ``Solid`` shapes) into one mesh with those normals.
Inches throughout.
"""

import math

import bpy
import numpy as np
from mathutils import Vector
from mathutils.geometry import delaunay_2d_cdt

from f150.units import INCH

# --------------------------------------------------------------------------- functions of one variable


def pchip(xs, ys):
    """Monotone cubic through points: never overshoots. Straight lines beyond the ends."""
    x = np.asarray(xs, float)
    y = np.asarray(ys, float)
    h = np.diff(x)
    d = np.diff(y) / h
    m = np.zeros_like(y)
    if len(x) == 2:
        m[:] = d[0]
    else:
        for i in range(1, len(x) - 1):
            if d[i - 1] * d[i] > 0.0:
                w1, w2 = 2.0 * h[i] + h[i - 1], h[i] + 2.0 * h[i - 1]
                m[i] = (w1 + w2) / (w1 / d[i - 1] + w2 / d[i])
        m[0] = ((2 * h[0] + h[1]) * d[0] - h[0] * d[1]) / (h[0] + h[1])
        if m[0] * d[0] <= 0.0:
            m[0] = 0.0
        m[-1] = ((2 * h[-1] + h[-2]) * d[-1] - h[-1] * d[-2]) / (h[-1] + h[-2])
        if m[-1] * d[-1] <= 0.0:
            m[-1] = 0.0

    def f(v):
        v = np.asarray(v, float)
        i = np.clip(np.searchsorted(x, v) - 1, 0, len(x) - 2)
        t = (v - x[i]) / h[i]
        tt = np.clip(t, 0.0, 1.0)
        out = (
            (2 * tt**3 - 3 * tt**2 + 1) * y[i]
            + (tt**3 - 2 * tt**2 + tt) * h[i] * m[i]
            + (-2 * tt**3 + 3 * tt**2) * y[i + 1]
            + (tt**3 - tt**2) * h[i] * m[i + 1]
        )
        out = np.where(v < x[0], y[0] + (v - x[0]) * d[0], out)
        return np.where(v > x[-1], y[-1] + (v - x[-1]) * d[-1], out)

    return f


def kernel(sigma, step):
    n = max(1, int(math.ceil(3.5 * sigma / step)))
    k = np.exp(-0.5 * (np.arange(-n, n + 1) * step / sigma) ** 2)
    return k / k.sum()


def blur(values, sigma, step):
    """Gaussian along the first axis; the ends run on straight."""
    if sigma <= 0.0:
        return values
    k = kernel(sigma, step)
    n = len(k) // 2
    v = np.asarray(values, float)
    ramp = np.arange(n, 0, -1).reshape((n,) + (1,) * (v.ndim - 1))
    head = v[:1] - (v[1:2] - v[:1]) * ramp
    tail = v[-1:] + (v[-1:] - v[-2:-1]) * ramp[::-1]
    padded = np.concatenate([head, v, tail])
    flat = padded.reshape(len(padded), -1)
    out = np.stack([np.convolve(flat[:, i], k, mode="valid") for i in range(flat.shape[1])], axis=1)
    return out.reshape(v.shape)


def track(points, sigma=0.0, step=0.25):
    """A smooth function through ``(x, value)`` points, rounded off over about ``sigma``."""
    points = sorted(points)
    f = pchip([p[0] for p in points], [p[1] for p in points])
    if sigma <= 0.0:
        return f
    xs = np.arange(points[0][0], points[-1][0] + step * 0.5, step)
    ys = blur(f(xs), sigma, step)
    lo, hi = (ys[1] - ys[0]) / step, (ys[-1] - ys[-2]) / step

    def g(v):
        v = np.asarray(v, float)
        out = np.interp(v, xs, ys)
        out = np.where(v < xs[0], ys[0] + (v - xs[0]) * lo, out)
        return np.where(v > xs[-1], ys[-1] + (v - xs[-1]) * hi, out)

    return g


def ease(v, a, b):
    """0 at ``a``, 1 at ``b``, level at both."""
    t = np.clip((np.asarray(v, float) - a) / (b - a), 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


# --------------------------------------------------------------------------- lines


def spline(points, count=None, step=None, closed=False, corner_deg=180.0):
    """Centripetal Catmull-Rom through points, resampled evenly: ``count`` points, or one every ``step``."""
    p = np.asarray(points, float)
    if closed:
        p = np.vstack([p[-1], p, p[0], p[1]])
    else:
        p = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    fine = []
    for i in range(1, len(p) - 2):
        p0, p1, p2, p3 = p[i - 1 : i + 3]
        t = np.concatenate([[0.0], np.cumsum([max(np.linalg.norm(b - a), 1e-6) ** 0.5 for a, b in ((p0, p1), (p1, p2), (p2, p3))])])
        s = np.linspace(t[1], t[2], 24, endpoint=False)[:, None]
        a1 = (t[1] - s) / (t[1] - t[0]) * p0 + (s - t[0]) / (t[1] - t[0]) * p1
        a2 = (t[2] - s) / (t[2] - t[1]) * p1 + (s - t[1]) / (t[2] - t[1]) * p2
        a3 = (t[3] - s) / (t[3] - t[2]) * p2 + (s - t[2]) / (t[3] - t[2]) * p3
        b1 = (t[2] - s) / (t[2] - t[0]) * a1 + (s - t[0]) / (t[2] - t[0]) * a2
        b2 = (t[3] - s) / (t[3] - t[1]) * a2 + (s - t[1]) / (t[3] - t[1]) * a3
        fine.append((t[2] - s) / (t[2] - t[1]) * b1 + (s - t[1]) / (t[2] - t[1]) * b2)
    fine = np.vstack(fine + [p[-2][None, :]])
    return resample(fine, count, step)


def resample(points, count=None, step=None):
    """A polyline's points again, evenly spaced along it, both ends kept."""
    p = np.asarray(points, float)
    s = np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))])
    if count is None:
        count = max(2, int(math.ceil(s[-1] / step)) + 1)
    at = np.linspace(0.0, s[-1], count)
    return np.stack([np.interp(at, s, p[:, i]) for i in range(p.shape[1])], axis=1)


def densify(points, step):
    """The same polyline with no leg longer than ``step``; its own corners stay."""
    out = [np.asarray(points[0], float)]
    for a, b in zip(points, points[1:]):
        a, b = np.asarray(a, float), np.asarray(b, float)
        n = max(1, int(math.ceil(np.linalg.norm(b - a) / step)))
        out += [a + (b - a) * i / n for i in range(1, n + 1)]
    return np.array(out)


def inside(points, loops):
    """Even-odd: which of the 2D points lie inside the loops (holes included)."""
    pts = np.asarray(points, float)
    hit = np.zeros(len(pts), bool)
    for loop in loops:
        a = np.asarray(loop, float)
        b = np.roll(a, -1, axis=0)
        for (x0, y0), (x1, y1) in zip(a, b):
            if y0 == y1:
                continue
            crosses = (pts[:, 1] >= min(y0, y1)) & (pts[:, 1] < max(y0, y1))
            x = x0 + (pts[:, 1] - y0) * (x1 - x0) / (y1 - y0)
            hit ^= crosses & (x > pts[:, 0])
    return hit


def clearance(points, loops):
    """Distance from each 2D point to the nearest edge of the loops."""
    pts = np.asarray(points, float)
    best = np.full(len(pts), 1e9)
    for loop in loops:
        a = np.asarray(loop, float)
        b = np.roll(a, -1, axis=0)
        for p, q in zip(a, b):
            d = q - p
            t = np.clip(((pts - p) * d).sum(axis=1) / max((d * d).sum(), 1e-12), 0.0, 1.0)
            best = np.minimum(best, np.linalg.norm(pts - (p + t[:, None] * d), axis=1))
    return best


# --------------------------------------------------------------------------- sheets


def unit(v):
    v = np.asarray(v, float)
    return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-12)


class Sheet:
    """Corners with their own normals, and the faces between them."""

    def __init__(self):
        self.v = np.zeros((0, 3))
        self.n = np.zeros((0, 3))
        self.f = []
        self.m = []

    def add(self, points, normals, faces, mat=0):
        base = len(self.v)
        self.v = np.vstack([self.v, np.asarray(points, float).reshape(-1, 3)])
        self.n = np.vstack([self.n, unit(np.asarray(normals, float).reshape(-1, 3))])
        self.f += [tuple(base + i for i in face) for face in faces]
        self.m += list(mat) if isinstance(mat, (list, tuple)) else [mat] * len(faces)
        return self

    def join(self, *others, mat=None):
        for other in others:
            if not isinstance(other, Sheet):
                self.solid(other, 0 if mat is None else mat)
                continue
            self.add(other.v, other.n, other.f, list(other.m) if mat is None else mat)
        return self

    def copy(self):
        out = Sheet()
        out.v, out.n, out.f, out.m = self.v.copy(), self.n.copy(), list(self.f), list(self.m)
        return out

    def mirrored(self):
        out = self.copy()
        out.v[:, 0] *= -1.0
        out.n[:, 0] *= -1.0
        out.f = [tuple(reversed(face)) for face in out.f]
        return out

    def moved(self, dx=0.0, dy=0.0, dz=0.0):
        self.v = self.v + np.array([dx, dy, dz])
        return self

    def paint(self, mat):
        self.m = [mat] * len(self.f)
        return self

    def grid(self, rows, mat=0, out=None, closed=False, normals=None, hard=()):
        """A smooth patch through rows of points (all the same length).

        ``out`` is a point or a direction function the outside faces: pass ``("from", point)`` to face
        away from a point, or a vector to face along. ``closed`` joins each row's end to its start.
        ``hard`` lists column numbers across which the shading breaks.
        """
        p = np.asarray(rows, float)
        cuts = [0] + [h for h in hard] + [p.shape[1] - 1]
        if closed:
            p = np.concatenate([p, p[:, :1]], axis=1)
            cuts[-1] = p.shape[1] - 1
        for a, b in zip(cuts, cuts[1:]):
            q = p[:, a : b + 1]
            n = normals[:, a : b + 1] if normals is not None else grid_normals(q, closed and len(cuts) == 2)
            if out is not None:
                if isinstance(out, tuple) and out[0] == "from":
                    want = q - np.asarray(out[1], float)
                else:
                    want = np.broadcast_to(np.asarray(out, float), q.shape)
                if np.sum(n * want) < 0.0:
                    n = -n
            r, c = q.shape[:2]
            faces = []
            for i in range(r - 1):
                for j in range(c - 1):
                    faces.append((i * c + j, i * c + j + 1, (i + 1) * c + j + 1, (i + 1) * c + j))
            self.add(q, n, faces, mat)
        return self

    def solid(self, solid, mat=0, sharp=30.0):
        """A ``Solid``'s faces, with the shading it would have had on its own."""
        mesh = solid.mesh("_sheet", sharp_angle_deg=sharp)
        normals = [tuple(c.vector) for c in mesh.corner_normals]
        points, norms, faces, mats, index = [], [], [], [], {}
        for poly in mesh.polygons:
            face = []
            for loop in poly.loop_indices:
                vi = mesh.loops[loop].vertex_index
                key = (vi, tuple(round(c, 3) for c in normals[loop]))
                if key not in index:
                    index[key] = len(points)
                    points.append([c / INCH for c in mesh.vertices[vi].co])
                    norms.append(normals[loop])
                face.append(index[key])
            faces.append(tuple(face))
            mats.append(mat + poly.material_index)
        bpy.data.meshes.remove(mesh)
        return self.add(points, norms, faces, mats)

    def bounds(self):
        return self.v.min(axis=0), self.v.max(axis=0)

    def triangles(self):
        return sum(len(face) - 2 for face in self.f)

    def mesh(self, name, origin=(0.0, 0.0, 0.0)):
        """A finished mesh datablock in metres about ``origin`` (inches)."""
        v = (self.v - np.asarray(origin, float)) * INCH
        # weld corners that share a place and a normal
        key = np.round(np.hstack([v / INCH * 2000.0, self.n * 500.0])).astype(np.int64)
        _, first, back = np.unique(key, axis=0, return_index=True, return_inverse=True)
        back = back.reshape(-1)
        verts, norms = v[first], unit(self.n[first])
        faces, mats = [], []
        for face, mat in zip(self.f, self.m):
            ring = []
            for i in face:
                j = int(back[i])
                if not ring or ring[-1] != j:
                    ring.append(j)
            if len(ring) > 2 and ring[0] == ring[-1]:
                ring.pop()
            if len(set(ring)) < 3 or len(set(ring)) != len(ring):
                continue
            a = verts[ring]
            area = np.zeros(3)
            for k in range(1, len(ring) - 1):
                area += np.cross(a[k] - a[0], a[k + 1] - a[0])
            if np.linalg.norm(area) < 1e-11:
                continue
            if area @ norms[ring].sum(axis=0) < 0.0:
                ring.reverse()  # the side the normals face is the side that is drawn
            faces.append(ring)
            mats.append(mat)
        seen, keep = set(), []
        for i, ring in enumerate(faces):
            k = tuple(sorted(ring))
            if k not in seen:
                seen.add(k)
                keep.append(i)
        mesh = bpy.data.meshes.new(name)
        mesh.from_pydata(verts.tolist(), [], [faces[i] for i in keep])
        mesh.polygons.foreach_set("material_index", [mats[i] for i in keep])
        mesh.polygons.foreach_set("use_smooth", [True] * len(mesh.polygons))
        mesh.update()
        mesh.normals_split_custom_set_from_vertices([tuple(n) for n in norms])
        mesh.update()
        return mesh


def grid_normals(p, closed=False):
    """Normals of a grid of points: across rows by columns."""
    if closed:
        du = np.gradient(p, axis=0) if p.shape[0] > 1 else np.zeros_like(p)
        ring = p[:, :-1]
        dv = (np.roll(ring, -1, axis=1) - np.roll(ring, 1, axis=1)) / 2.0
        dv = np.concatenate([dv, dv[:, :1]], axis=1)
    else:
        du = np.gradient(p, axis=0)
        dv = np.gradient(p, axis=1)
    return unit(np.cross(dv, du))


# --------------------------------------------------------------------------- skins


class Skin:
    """A surface on a fine grid: rows at ``us``, columns at ``vs`` (both in inches, roughly).

    ``seams`` are column numbers where the surface has a crease. ``soft`` gives, for a seam, how soft it
    is at each row (0: a hard crease; 1: the shading runs straight across).
    """

    def __init__(self, us, vs, points, seams=(), soft=None, flip=False):
        self.us = np.asarray(us, float)
        self.vs = np.asarray(vs, float)
        self.p = np.asarray(points, float)
        self.seams = [0, *seams, len(self.vs) - 1]
        self.bands = []
        for a, b in zip(self.seams, self.seams[1:]):
            du = np.gradient(self.p[:, a : b + 1], self.us, axis=0)
            dv = np.gradient(self.p[:, a : b + 1], self.vs[a : b + 1], axis=1)
            n = unit(np.cross(dv, du))
            self.bands.append(-n if flip else n)
        for k, s in enumerate(seams):
            w = np.asarray(soft[k], float)[:, None] if soft is not None else 0.0
            left, right = self.bands[k], self.bands[k + 1]
            mean = unit(left[:, -1] + right[:, 0])
            # soften over a few columns each side, so the change of shade is gradual
            for j in range(min(4, left.shape[1])):
                t = w * (1.0 - j / 4.0)
                left[:, -1 - j] = unit(left[:, -1 - j] * (1 - t) + mean * t)
                right[:, j] = unit(right[:, j] * (1 - t) + mean * t)

    def _mix(self, u, v):
        u, v = np.atleast_1d(np.asarray(u, float)), np.atleast_1d(np.asarray(v, float))
        fu = np.interp(u, self.us, np.arange(len(self.us)))
        fv = np.interp(v, self.vs, np.arange(len(self.vs)))
        i = np.clip(fu.astype(int), 0, len(self.us) - 2)
        j = np.clip(fv.astype(int), 0, len(self.vs) - 2)
        return i, j, (fu - i)[:, None], (fv - j)[:, None]

    @staticmethod
    def _blend(a, i, j, s, t):
        return (a[i, j] * (1 - s) + a[i + 1, j] * s) * (1 - t) + (a[i, j + 1] * (1 - s) + a[i + 1, j + 1] * s) * t

    def at(self, u, v):
        return self._blend(self.p, *self._mix(u, v))

    def normal(self, u, v, band=None):
        i, j, s, t = self._mix(u, v)
        v = np.atleast_1d(np.asarray(v, float))
        if band is None:
            band = np.array([self.band_of(x) for x in v])
        else:
            band = np.broadcast_to(np.asarray(band), v.shape)
        out = np.zeros((len(v), 3))
        for b, (a, z) in enumerate(zip(self.seams, self.seams[1:])):
            sel = band == b
            if not sel.any():
                continue
            jj = np.clip(j[sel], a, z - 1)
            tt = np.clip(((v[sel] - self.vs[jj]) / (self.vs[jj + 1] - self.vs[jj])), 0.0, 1.0)[:, None]
            out[sel] = self._blend(self.bands[b], i[sel], jj - a, s[sel], tt)
        return unit(out)

    def band_of(self, v):
        for b in range(len(self.seams) - 2):
            if v < self.vs[self.seams[b + 1]]:
                return b
        return len(self.seams) - 2

    def row(self, u):
        """The whole section at ``u``: its points, column by column."""
        f = float(np.interp(u, self.us, np.arange(len(self.us))))
        i = min(int(f), len(self.us) - 2)
        return self.p[i] * (1 - (f - i)) + self.p[i + 1] * (f - i)

    def find(self, u, axis, value, j0=0, j1=None):
        """The ``v`` in columns ``j0..j1`` at which the section at ``u`` reaches ``value`` along ``axis`` (nearest end if it never does)."""
        j1 = len(self.vs) - 1 if j1 is None else j1
        c = self.row(u)[j0 : j1 + 1, axis] - value
        for k in range(len(c) - 1):
            if c[k] == 0.0:
                return float(self.vs[j0 + k])
            if c[k] * c[k + 1] < 0.0:
                t = c[k] / (c[k] - c[k + 1])
                return float(self.vs[j0 + k] + t * (self.vs[j0 + k + 1] - self.vs[j0 + k]))
        return float(self.vs[j0 + int(np.argmin(np.abs(c)))])


HEM = ((0.0, 0.0), (0.04, -0.015), (0.06, -0.06))  # a folded edge: (outward, inward) from the edge of the skin
GAP = 99  # material number of the dark face that lines a panel gap; ``put`` gives it a slot of its own


def cut(skin, loops, step=(1.5, 1.0), edge=0.8, rows=None, hem=0.6, mat=0, lift=0.0, keep=None, turn=1.0, rings=()):
    """A panel of ``skin`` inside closed ``loops`` of (u, v), as a ``Sheet``.

    The edge is folded over and turned in ``hem`` deep (a number, or a function of a point (x, y, z)
    that returns 0 for no return). ``rows`` picks the v lines that carry points; ``lift`` raises the
    whole panel off the skin. ``turn`` -1 turns the edges outward instead of in.
    ``rings`` are distances in from the edge at which to run a line of points round the panel, so that
    the shading along the edge is even.
    """
    outlines = [densify(list(loop) + [loop[0]], edge)[:-1] for loop in loops]
    pts, edges = [], []
    for loop in outlines:
        base = len(pts)
        pts += [tuple(p) for p in loop]
        edges += [(base + i, base + (i + 1) % len(loop)) for i in range(len(loop))]
    allp = np.vstack(outlines)
    (u0, v0), (u1, v1) = allp.min(axis=0), allp.max(axis=0)
    # creases that cross the panel
    for s in skin.seams[1:-1]:
        v = skin.vs[s]
        if v0 < v < v1:
            n = max(2, int((u1 - u0) / edge))
            base = len(pts)
            pts += [(u0 - 0.5 + (u1 - u0 + 1.0) * i / n, v) for i in range(n + 1)]
            edges += [(base + i, base + i + 1) for i in range(n)]
    seam_v = [skin.vs[s] for s in skin.seams[1:-1]]
    vs = rows if rows is not None else np.arange(v0 + step[1] * 0.5, v1, step[1])
    us = np.arange(u0 + step[0] * 0.5, u1, step[0])
    for d in rings:
        for loop in outlines:
            a = np.roll(loop, 1, axis=0)
            b = np.roll(loop, -1, axis=0)
            t = unit(b - a)
            n = np.stack([-t[:, 1], t[:, 0]], axis=1)
            q = loop + n * d
            if inside(loop + n * 0.02, outlines).mean() < 0.5:
                q = loop - n * d
            ok = inside(q, outlines) & (clearance(q, outlines) > 0.9 * d)
            for v in seam_v:
                ok &= abs(q[:, 1] - v) > 0.25 * d
            pts += [tuple(p) for p in q[ok]]
    gap = (max(rings) if rings else 0.0) + min(step) * 0.4
    lattice = np.array([(u, v) for u in us for v in vs if all(abs(v - s) > step[1] * 0.35 for s in seam_v)])
    if len(lattice):
        ok = inside(lattice, outlines)
        ok[ok] = clearance(lattice[ok], outlines) > gap
        pts += [tuple(p) for p in lattice[ok]]
    out, _, faces, *_ = delaunay_2d_cdt([Vector(p) for p in pts], edges, [], 0, 1e-5)
    flat = np.array([tuple(p) for p in out])
    tri = np.array([f for f in faces if len(f) == 3])
    mid = flat[tri].mean(axis=1)
    tri = tri[inside(mid, outlines)]
    mid = flat[tri].mean(axis=1)
    if keep is not None:
        ok = keep(mid)
        tri, mid = tri[ok], mid[ok]
    bands = np.array([skin.band_of(v) for v in mid[:, 1]])
    sheet = Sheet()
    index, order = {}, []
    tris = []
    for t, b in zip(tri, bands):
        face = []
        for i in t:
            k = (int(i), int(b))
            if k not in index:
                index[k] = len(order)
                order.append(k)
            face.append(index[k])
        tris.append(tuple(face))
    uv = flat[[k[0] for k in order]]
    bnd = np.array([k[1] for k in order])
    norm = skin.normal(uv[:, 0], uv[:, 1], bnd)
    points = skin.at(uv[:, 0], uv[:, 1]) + norm * lift
    sheet.add(points, norm, tris, mat)
    # the turned-in edge
    count = {}
    for t, face in zip(tri, tris):
        for a, b, c in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
            k = tuple(sorted((int(t[a]), int(t[b]))))
            count.setdefault(k, []).append((face[a], face[b], face[c], int(t[a]), int(t[b])))
    rim = [v[0] for v in count.values() if len(v) == 1]
    nxt = {}
    for a, b, c, ia, ib in rim:
        nxt.setdefault(ia, []).append((ib, a, b, c))
        nxt.setdefault(ib, []).append((ia, b, a, c))
    depth = hem if callable(hem) else (lambda p: hem)
    # outward direction along the sheet, at each rim corner
    away = {}
    for a, b, c, ia, ib in rim:
        pa, pb, pc = points[a], points[b], points[c]
        along = unit(pb - pa)
        o = (pa + pb) / 2 - pc
        o = o - along * (o @ along)
        for i, vtx in ((ia, a), (ib, b)):
            away.setdefault(i, []).append((unit(o), vtx))
    for a, b, c, ia, ib in rim:
        da, db = depth(points[a]), depth(points[b])
        if da <= 0.0 or db <= 0.0:
            continue
        strip_p, strip_n = [], []
        for i, vtx, d in ((ia, a, da), (ib, b, db)):
            o = unit(np.sum([x[0] for x in away[i]], axis=0))
            n = unit(np.sum([norm[x[1]] for x in away[i]], axis=0))
            o = unit(o - n * (o @ n))
            own = norm[vtx]
            p = points[vtx]
            ring = [p + o * x + n * z * turn for x, z in HEM] + [p + o * HEM[-1][0] - n * d * turn]
            strip_p += ring
            strip_n += [own, unit(n + o), o, o]
        k = len(HEM) + 1
        sheet.add(strip_p, strip_n, [(j, j + 1, k + j + 1, k + j) for j in range(k - 1)], [mat] * (k - 2) + [GAP])
    return sheet
