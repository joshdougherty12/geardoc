"""Shapes the cabin is made of: sheets, upholstery, small screws, strokes of lettering."""

import math

import bmesh
import numpy as np
from mathutils import Vector

from f150.solid import Solid

from ...common.kit import custom_mesh

TAU = math.tau


# --------------------------------------------------------------------------- lines


def smooth(points, count):
    """``count`` points along a smooth line through ``points`` (Catmull-Rom by chord length), evenly spaced."""
    pts = np.array(points, dtype=float)
    chord = np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))])
    ext = np.vstack([2 * pts[0] - pts[1], pts, 2 * pts[-1] - pts[-2]])
    t_ext = np.concatenate([[chord[0] - (chord[1] - chord[0])], chord, [chord[-1] + (chord[-1] - chord[-2])]])
    fine = []
    for i in range(1, len(ext) - 2):
        p0, p1, p2, p3 = ext[i - 1 : i + 3]
        t0, t1, t2, t3 = t_ext[i - 1 : i + 3]
        for t in np.linspace(t1, t2, 12, endpoint=False):
            a1 = (t1 - t) / (t1 - t0) * p0 + (t - t0) / (t1 - t0) * p1
            a2 = (t2 - t) / (t2 - t1) * p1 + (t - t1) / (t2 - t1) * p2
            a3 = (t3 - t) / (t3 - t2) * p2 + (t - t2) / (t3 - t2) * p3
            b1 = (t2 - t) / (t2 - t0) * a1 + (t - t0) / (t2 - t0) * a2
            b2 = (t3 - t) / (t3 - t1) * a2 + (t - t1) / (t3 - t1) * a3
            fine.append((t2 - t) / (t2 - t1) * b1 + (t - t1) / (t2 - t1) * b2)
    fine.append(pts[-1])
    fine = np.array(fine)
    along = np.concatenate([[0.0], np.cumsum(np.linalg.norm(np.diff(fine, axis=0), axis=1))])
    at = np.linspace(0.0, along[-1], count)
    return [tuple(float(np.interp(a, along, fine[:, k])) for k in range(fine.shape[1])) for a in at]


def interp(x, xs, ys):
    return float(np.interp(x, xs, ys))


def ease(x, x0, x1):
    """0 below x0, 1 above x1, an S between."""
    t = min(1.0, max(0.0, (x - x0) / (x1 - x0)))
    return t * t * (3.0 - 2.0 * t)


# --------------------------------------------------------------------------- surfaces


def sheet(rows, thickness):
    """A closed skin ``thickness`` deep under a grid of points (``rows`` of equal length).

    The grid is the visible face; its other side lies along the grid's own normals,
    to the side that (across x along) points away from. A negative thickness puts it on the other.
    """
    grid = np.array([[tuple(p) for p in row] for row in rows], dtype=float)
    du = np.gradient(grid, axis=1)
    dv = np.gradient(grid, axis=0)
    n = np.cross(du, dv)
    n /= np.maximum(np.linalg.norm(n, axis=2, keepdims=True), 1e-9)
    back = grid - n * thickness
    solid = Solid()
    bm = solid.bm
    m, k = grid.shape[:2]
    a = [[bm.verts.new(grid[i, j]) for j in range(k)] for i in range(m)]
    b = [[bm.verts.new(back[i, j]) for j in range(k)] for i in range(m)]
    for i in range(m - 1):
        for j in range(k - 1):
            bm.faces.new((a[i][j], a[i][j + 1], a[i + 1][j + 1], a[i + 1][j]))
            bm.faces.new((b[i + 1][j], b[i + 1][j + 1], b[i][j + 1], b[i][j]))
    edge = [(0, j) for j in range(k)] + [(i, k - 1) for i in range(1, m)] + [(m - 1, j) for j in range(k - 2, -1, -1)] + [(i, 0) for i in range(m - 2, 0, -1)]
    for (i0, j0), (i1, j1) in zip(edge, edge[1:] + edge[:1]):
        bm.faces.new((a[i0][j0], b[i0][j0], b[i1][j1], a[i1][j1]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return solid


def normals2d(points):
    """Unit normals on the left of a 2D line's direction of travel."""
    pts = np.array(points, dtype=float)
    d = np.gradient(pts, axis=0)
    d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-9)
    return [(-dz, dy) for dy, dz in d]


def upholstery(profile, base, strip, x0=0.0, under=None):
    """A cushion: a padded face lofted along a (y, z) ``profile``, its sides running in to ``base``.

    ``strip(i, u)`` gives the face across the seat at point ``i`` (``u`` = 0 to 1 along the profile)
    as [(x, standoff), ...], left out of the profile's own line by the standoff. ``under(x, y, z)``,
    if given, moves a point of the underside clear of what it sits on.
    """
    normal = normals2d(profile)
    count = len(profile)
    rings = []
    for i, ((y, z), (by, bz), (ny, nz)) in enumerate(zip(profile, base, normal)):
        # flat at both ends, so that the last section is a clean edge
        full = 0.0 if i in (0, count - 1) else 1.0
        across = [(x, h * full) for x, h in strip(i, i / (count - 1))]
        face = [(x0 + x, y + ny * h, z + nz * h) for x, h in across]
        left, right = x0 + across[0][0] * 0.985, x0 + across[-1][0] * 0.985
        if under is None:
            ring = [(left, by, bz)] + face + [(right, by, bz)]
        else:
            low = [under(right + (left - right) * k / 12.0, by, bz) for k in range(13)]
            ring = [low[-1]] + face + low[:-1]
        rings.append(ring)
    return Solid.loft(rings)


def pleated(half, zone, pleats, depth, bolster, edge=0.9, steps=4, seam=0.28):
    """One ``strip`` for ``upholstery``: rounded edges, smooth bolsters, ``pleats`` across +-``zone``."""
    out = []
    for a in (90, 60, 30, 0):
        s, c = math.sin(math.radians(a)), math.cos(math.radians(a))
        out.append((-half + edge * (1.0 - s), bolster - edge * (1.0 - c)))
    out[0] = (-half, bolster - edge)
    # rows above run from the top in; put them edge first
    out = [(-half, bolster - edge), (-half + edge * 0.13, bolster - edge * 0.5), (-half + edge * 0.5, bolster - edge * 0.13), (-half + edge, bolster)]
    mid = (half - edge + zone) / 2.0
    out.append((-mid, bolster + 0.12))
    out.append((-zone - 0.35, bolster * 0.75))
    out.append((-zone, -seam))
    width = 2.0 * zone / pleats
    for k in range(pleats):
        for j in range(1, steps + 1):
            t = j / steps
            h = depth * math.sin(math.pi * t) ** 0.7 if t < 1.0 else 0.0
            if k == pleats - 1 and j == steps:
                h = -seam
            out.append((-zone + width * (k + t), h))
    left = out[:6]
    out += [(-x, h) for x, h in reversed(left)]
    return out


def bar(path, thick, wide):
    """A flat bar ``thick`` across the car, along a path of (x, y, z) that runs mostly in one YZ plane.

    ``wide`` is its depth in that plane: one number, or one for each point.
    """
    pts = [Vector(p) for p in path]
    widths = list(wide) if isinstance(wide, (list, tuple)) else [wide] * len(pts)
    rings = []
    for i, p in enumerate(pts):
        a, b = pts[max(i - 1, 0)], pts[min(i + 1, len(pts) - 1)]
        d = Vector((0.0, (b - a).y, (b - a).z)).normalized()
        n = Vector((0.0, -d.z, d.y)) * (widths[i] / 2.0)
        x = Vector((thick / 2.0, 0.0, 0.0))
        rings.append([p - x - n, p + x - n, p + x + n, p - x + n])
    return Solid.loft(rings)


def strap(path, across, wide, thick=0.07):
    """Flat webbing along a path; ``across`` is the direction its width runs in."""
    pts = [Vector(p) for p in path]
    side = Vector(across).normalized()
    rings = []
    for i, p in enumerate(pts):
        a, b = pts[max(i - 1, 0)], pts[min(i + 1, len(pts) - 1)]
        d = (b - a).normalized()
        w = (side - d * side.dot(d)).normalized()
        n = d.cross(w) * (thick / 2.0)
        w = w * (wide / 2.0)
        rings.append([p - w - n, p + w - n, p + w + n, p - w + n])
    return Solid.loft(rings)


def piping(path, radius=0.11, segments=6):
    return Solid.pipe([tuple(p) for p in path], radius, segments)


# --------------------------------------------------------------------------- flat drawing on a dial


SEG = {
    "a": ((0.0, 1.0), (0.6, 1.0)),
    "b": ((0.6, 1.0), (0.6, 0.5)),
    "c": ((0.6, 0.5), (0.6, 0.0)),
    "d": ((0.0, 0.0), (0.6, 0.0)),
    "e": ((0.0, 0.0), (0.0, 0.5)),
    "f": ((0.0, 0.5), (0.0, 1.0)),
    "g": ((0.0, 0.5), (0.6, 0.5)),
    "r": ((0.6, 0.0), (0.6, 1.0)),  # whole right side
    "l": ((0.0, 0.0), (0.0, 1.0)),  # whole left side
    "i": ((0.3, 0.0), (0.3, 1.0)),
    "x": ((0.0, 0.5), (0.6, 0.0)),
    "y": ((0.0, 0.5), (0.6, 1.0)),
    "m": ((0.0, 1.0), (0.3, 0.45)),
    "n": ((0.3, 0.45), (0.6, 1.0)),
    "z": ((0.0, 1.0), (0.6, 0.0)),
}
GLYPH = {
    "0": "alrd", "1": "r", "2": "abged", "3": "argd", "4": "fgr", "5": "afgcd", "6": "algcd", "7": "ar", "8": "alrdg", "9": "afgr",
    "A": "alrg", "B": "alrdg", "C": "ald", "E": "algd", "F": "alg", "H": "lrg", "I": "i", "K": "lyx", "L": "ld", "M": "lmnr",
    "N": "lzr", "O": "alrd", "P": "alby"[:3] + "g", "R": "albgx", "T": "ai", "U": "ldr", "X": "xy", " ": "",
}


def stroke(p, q, width, z0=0.0, height=0.012):
    """A thin raised line from p to q in the local XY plane (a box without its underside)."""
    a, b = Vector((*p, 0.0)), Vector((*q, 0.0))
    d = (b - a).normalized() * (width / 2.0)
    n = Vector((-d.y, d.x, 0.0))
    a, b = a - d * 0.6, b + d * 0.6
    solid = Solid()
    bm = solid.bm
    low = [bm.verts.new((v.x, v.y, z0)) for v in (a - n, b - n, b + n, a + n)]
    top = [bm.verts.new((v.x, v.y, z0 + height)) for v in (a - n, b - n, b + n, a + n)]
    bm.faces.new(top)
    for i in range(4):
        j = (i + 1) % 4
        bm.faces.new((low[i], low[j], top[j], top[i]))
    return solid


def lettering(text, centre, height, width=0.035, z0=0.0):
    """Text in strokes, centred on a point of the local XY plane."""
    out = Solid()
    pitch = 0.88
    x = centre[0] - height * (pitch * (len(text) - 1) + 0.6) / 2.0
    y = centre[1] - height / 2.0
    for char in text:
        for key in GLYPH[char]:
            (x0, y0), (x1, y1) = SEG[key]
            out.join(stroke((x + x0 * height, y + y0 * height), (x + x1 * height, y + y1 * height), width, z0))
        x += pitch * height
    return out


def polar(angle_deg, radius):
    """Point on a dial, the angle clockwise from straight up as the driver sees it."""
    a = math.radians(angle_deg)
    return (radius * math.sin(a), radius * math.cos(a))


# --------------------------------------------------------------------------- small hardware (fastener frame)


def screw_mesh(head=0.17, length=0.5, finish="steel_black_oxide", shank=0.085):
    """Oval-head trim screw: head radius ``head``; low and cheap, since there are hundreds."""

    def build():
        s = Solid.revolve([(head, 0.0), (head * 0.8, head * 0.42), (0.0, head * 0.55)], 12)
        s.join(Solid.revolve([(0.0, -length), (shank, 0.0)], 6))
        return s

    return custom_mesh(("cabin_screw", head, length, finish, shank), f"cabin_screw_{head:g}x{length:g}_{finish}", build, finish)


def hex_mesh(across, height, length, finish="zinc_plated", flange=0.0):
    """Hex head or nut (``length`` 0 for a nut), with a flange of that radius under it."""

    def build():
        s = Solid.cyl(across / math.sqrt(3.0), 0.06 if flange else 0.0, height, 6, chamfer=0.03)
        if flange:
            s.join(Solid.cyl(flange, 0.0, 0.07, 12))
        if length:
            s.join(Solid.cyl(across * 0.3, -length, 0.0, 8))
        return s

    return custom_mesh(("cabin_hex", across, height, length, finish, flange), f"cabin_hex_{across:g}x{length:g}_{finish}", build, finish)


def clip_mesh(finish="plastic_natural"):
    """Push-in trim clip."""

    def build():
        s = Solid.cyl(0.2, 0.0, 0.06, 8)
        s.join(Solid.revolve([(0.0, -0.45), (0.09, -0.36), (0.13, -0.2), (0.07, 0.0)], 6))
        return s

    return custom_mesh(("cabin_clip", finish), f"cabin_clip_{finish}", build, finish)


def knob(radius, length, segments=16, waist=0.8):
    """A turned knob along +Z from z = 0."""
    return Solid.revolve([(radius * 0.45, 0.0), (radius * 0.45, length * 0.35), (radius * waist, length * 0.45), (radius, length * 0.62), (radius, length * 0.92), (radius * 0.85, length)], segments)
