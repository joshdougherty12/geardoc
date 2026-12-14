"""Shapes the chassis modules share: bent pipes and tubes, U-bolt clamps, clips and small hardware."""

import math

from mathutils import Matrix, Vector

from f150 import fasteners
from f150.shapes import cyl_between
from f150.solid import Solid, circle

from ...chassis import plumbing
from ...common import kit
from ...drivetrain.parts import band2d, frame

SHEET = 0.12
TUBE_NUT_AF = 0.44


def smooth(points, bend, degrees=15.0):
    """Centre line through ``points`` with its corners rounded to ``bend``, a point every ``degrees`` of turn."""
    pts = [Vector(p) for p in points]
    out = [pts[0]]
    for prev, cur, nxt in zip(pts, pts[1:], pts[2:]):
        a, b = (prev - cur), (nxt - cur)
        la, lb = a.length, b.length
        a.normalize()
        b.normalize()
        turn = math.pi - a.angle(b)
        if turn < math.radians(2.0):
            out.append(cur)
            continue
        tan = math.tan(turn / 2.0)
        back = min(bend * tan, 0.48 * la, 0.48 * lb)
        radius = back / tan
        centre = cur + (a + b).normalized() * (radius / math.cos(turn / 2.0))
        v0, v1 = cur + a * back - centre, cur + b * back - centre
        axis = v0.cross(v1).normalized()
        steps = max(1, round(math.degrees(turn) / degrees))
        out += [centre + Matrix.Rotation(turn * k / steps, 3, axis) @ v0 for k in range(steps + 1)]
    out.append(pts[-1])
    return out


def tube(points, radius, bend=0.75, segments=8, degrees=20.0):
    return Solid.pipe(smooth(points, bend, degrees), radius, segments)


def hose(points, radius, bend=1.5, segments=12, degrees=18.0):
    return Solid.pipe(smooth(points, bend, degrees), radius, segments)


def along(points, y):
    """Where a centre line first crosses station ``y``: the point, and the way the line runs there."""
    for a, b in zip(points, points[1:]):
        if a.y != b.y and (a.y - y) * (b.y - y) <= 0.0:
            return a.lerp(b, (y - a.y) / (b.y - a.y)), (b - a).normalized()
    raise ValueError(f"the line does not cross y {y}")


def local(axis, up, origin):
    """Frame whose Z runs along ``axis`` and whose Y is as near ``up`` as it can be: (matrix, x, y, z)."""
    z = Vector(axis).normalized()
    y = Vector(up)
    y = (y - z * y.dot(z)).normalized()
    x = y.cross(z)
    return frame(x, y, z, origin), x, y, z


class UClamp:
    """A muffler clamp: a 3/8 in U-bolt over the pipe, a stamped saddle, and two nuts on the legs."""

    ROD = 0.1875

    def __init__(self, centre, axis, legs, pipe_r):
        self.centre, self.axis, self.legs, self.pipe_r = Vector(centre), Vector(axis), Vector(legs), pipe_r
        self.matrix, self.x, self.y, _z = local(axis, -self.legs, self.centre)
        self.rc = pipe_r + self.ROD
        self.ear = -(pipe_r + 0.08)

    def solid(self):
        rc, ear = self.rc, self.ear
        end = ear - SHEET - 0.66
        arc = [(rc * math.cos(math.radians(a)), rc * math.sin(math.radians(a)), 0.0) for a in range(0, 181, 20)]
        out = Solid.pipe([(rc, end, 0.0)] + arc + [(-rc, end, 0.0)], self.ROD, 8)
        seat_r = self.pipe_r + SHEET / 2.0
        seat = [(seat_r * math.cos(math.radians(a)), seat_r * math.sin(math.radians(a))) for a in range(222, 319, 16)]
        flat = ear - SHEET / 2.0
        outline = band2d([(-rc - 0.42, flat), (-rc + 0.22, flat)] + seat + [(rc - 0.22, flat), (rc + 0.42, flat)], SHEET)
        saddle = Solid.prism(outline, -0.42, 0.42)
        # the saddle's turned-down sides
        for side in (-1.0, 1.0):
            for k in (-1.0, 1.0):
                saddle.join(Solid.block(k * rc - 0.42, k * rc + 0.42, ear - SHEET - 0.14, ear - SHEET + 0.02, side * 0.42 - 0.05, side * 0.42 + 0.05))
        return out.join(saddle).transform(self.matrix)

    def nuts(self):
        y = self.ear - SHEET
        d = -self.y
        return [(tuple(self.centre + self.x * (s * self.rc) + self.y * y), tuple(d)) for s in (1.0, -1.0)]


def pinch_clamp(hose_od):
    """Spring pinch clamp: a band round local Z with two crimped ears on +X."""

    def build():
        r = hose_od / 2.0
        band = Solid.tube(r + 0.03, r - 0.01, -0.16, 0.16, 20)
        for s in (-1.0, 1.0):
            band.join(Solid.block(r, r + 0.26, s * 0.07 - 0.03, s * 0.07 + 0.03, -0.14, 0.14))
        return band

    return kit.custom_mesh(("pinch_clamp", round(hose_od, 3)), f"pinch_clamp_{hose_od:g}", build, "zinc_plated")


def hairpin(size=1.0, across="y"):
    """Hairpin clip, pulled off along +Z; its legs straddle a pin at the origin, ``across`` the pin."""

    def build():
        w = 0.028 * size
        path = [(0.0, -0.11 * size, -0.28 * size), (0.0, -0.11 * size, 0.2 * size)]
        path += [(0.0, 0.17 * size * math.cos(math.radians(a)), 0.36 * size + 0.17 * size * math.sin(math.radians(a))) for a in range(200, -21, -44)]
        path += [(0.0, 0.11 * size, 0.2 * size), (0.0, 0.13 * size, -0.28 * size)]
        s = Solid.pipe(path, w, 6)
        return s.rot("z", 90.0) if across == "x" else s

    return kit.custom_mesh(("hairpin", size, across), f"hairpin_{across}_{size:g}", build, "steel_machined")


def horseshoe(size=1.0):
    """Flat horseshoe clip, pulled off along +Z; it lies across the Y axis."""

    def build():
        s = Solid.prism([(-0.42 * size, -0.4 * size), (-0.24 * size, -0.4 * size), (-0.24 * size, 0.05 * size), (-0.12 * size, 0.22 * size), (0.12 * size, 0.22 * size), (0.24 * size, 0.05 * size), (0.24 * size, -0.4 * size), (0.42 * size, -0.4 * size), (0.42 * size, 0.3 * size), (0.2 * size, 0.46 * size), (-0.2 * size, 0.46 * size), (-0.42 * size, 0.3 * size)], -0.04, 0.04)
        return s.rot("x", 90.0)

    return kit.custom_mesh(("horseshoe", size), f"horseshoe_{size:g}", build, "zinc_plated")


def tube_nut(tube_r=0.094, af=TUBE_NUT_AF):
    return plumbing.tube_nut_mesh(tube_r * 2.0, af)


def hex_screw(length=0.5, af=0.375, head=0.17, washer=0.56):
    """Hex washer head screw."""

    def build():
        s = fasteners._crowned_hex(af, 0.04, 0.04 + head)
        s.join(Solid.cyl(washer / 2.0, 0.0, 0.05, 16), fasteners._shank(0.2, length))
        return s

    return kit.custom_mesh(("hex_screw", length, af), f"hex_screw_{af:g}x{length:g}", build, "zinc_plated")


def flange_nut(nominal="5/16"):
    """Nut with an integral flange."""

    def build():
        af, h = fasteners.HEX_NUT[nominal]
        s = fasteners._crowned_hex(af, 0.05, 0.05 + h)
        s.join(Solid.revolve([(af * 0.72, 0.0), (af * 0.74, 0.04), (af * 0.5, 0.12), (0.0, 0.12)], 18))
        return s

    return kit.custom_mesh(("flange_nut", nominal), f"flange_nut_{nominal.replace('/', '-')}", build, "zinc_plated")


def pclip(point, axis, up, tube_r, reach, width=0.45, foot=0.75):
    """A strap round a tube, its tail going ``reach`` up to the panel and a foot along it. Returns (solid, hole, up)."""
    m, x, y, z = local(axis, up, Vector(point))
    r = tube_r + 0.035
    loop = [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for a in range(150, 421, 30)]
    path = [(loop[0][0], loop[0][1])] + loop[1:]
    path += [(r + 0.04, r + 0.1), (r + 0.1, reach - 0.03), (r + 0.1 + foot, reach - 0.03)]
    s = Solid.prism(band2d(path, 0.06), -width / 2.0, width / 2.0).transform(m)
    hole = Vector(point) + x * (r + 0.1 + foot * 0.6) + y * (reach - 0.06)
    return s, tuple(hole), tuple(-y)


def saddle_clip(point, axis, panel, tube_r, gap, width=0.5, foot=0.62):
    """A strap over a tube that lies ``gap`` off a panel (``panel`` points at it), one foot on the panel. Returns (solid, hole, out)."""
    m, x, y, z = local(axis, panel, Vector(point))
    r = tube_r + 0.03
    path = [(-r, min(gap - 0.05, r + 0.04)), (-r, 0.0)]
    path += [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for a in range(210, 331, 30)]
    path += [(r, 0.0), (r, gap - 0.03), (r + foot, gap - 0.03)]
    s = Solid.prism(band2d(path, 0.05), -width / 2.0, width / 2.0).transform(m)
    hole = Vector(point) + x * (r + foot * 0.55) + y * (gap - 0.055)
    return s, tuple(hole), tuple(-y)


def grommet(point, direction, bore_r=0.1, outer_r=0.3):
    return plumbing.grommet(point, direction, bore_r, outer_r, 0.24)


def plate(a, b, across, width, thick):
    """Flat bar from ``a`` to ``b``, ``width`` along ``across``."""
    a, b = Vector(a), Vector(b)
    u = (b - a).normalized()
    w = Vector(across)
    w = (w - u * w.dot(u)).normalized()
    n = u.cross(w).normalized()
    ring = lambda p: [p + w * (sx * width / 2.0) + n * (sz * thick / 2.0) for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    return Solid.loft([ring(a), ring(b)])


def strap(points, across, width, thick):
    """A bent bar through ``points``, ``width`` along ``across`` (one direction for all of it)."""
    pts = [Vector(p) for p in points]
    w = Vector(across).normalized()
    rings = []
    for i, p in enumerate(pts):
        back = (p - pts[i - 1]).normalized() if i > 0 else None
        fore = (pts[i + 1] - p).normalized() if i < len(pts) - 1 else None
        u = ((back or fore) + (fore or back)).normalized()
        n = u.cross(w).normalized()
        k = 1.0 / max(u.dot(fore or back), 0.5)
        rings.append([p + w * (sx * width / 2.0) + n * (sz * thick * k / 2.0) for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
    return Solid.loft(rings)


def ring_between(a, b, outer, inner, segments=24):
    a, b = Vector(a), Vector(b)
    return Solid.tube(outer, inner, 0.0, (b - a).length, segments).aim(b - a, a)


__all__ = ["band2d", "circle", "frame"]
