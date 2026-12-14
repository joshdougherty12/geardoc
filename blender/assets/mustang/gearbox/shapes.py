"""Shapes the gearbox's modules share: gears on shafts along Y, synchronizer teeth, rings, lofts between outlines."""

import math

from mathutils import Matrix, Vector

from f150.solid import Solid, circle

TAU = math.tau

# One tooth as (fraction of the tooth pitch, 0 = root or 1 = tip).
TOOTH = ((0.14, 0.0), (0.385, 1.0), (0.615, 1.0), (0.86, 0.0))


def tooth_outline(teeth, tip_r, root_r, phase=0.0):
    """Straight-sided teeth, four points each; ``phase`` is where the first tooth space is centred."""
    step = TAU / teeth
    points = []
    for i in range(teeth):
        for frac, up in TOOTH:
            a = phase + (i + frac) * step
            r = root_r + (tip_r - root_r) * up
            points.append((r * math.cos(a), r * math.sin(a)))
    return points


def local_angle(dx, dz):
    """Angle, in the section of a gear drawn along Y, of the direction (dx, dz) in the X-Z plane."""
    return math.atan2(-dz, dx)


def ygear(g, y0, y1, x=0.0, z=0.0, toward=(1.0, 0.0), tooth=True, y_ref=None, offset=0.0, sections=3):
    """Gear ``g`` along Y from y0 to y1 on the axis (x, z).

    ``toward`` = (dx, dz): a tooth centre (``tooth=True``) or a space centre points that way at the
    station ``y_ref``, turned on by ``offset`` radians: two gears drawn with opposite settings mesh.
    """
    width = y1 - y0
    step = TAU / g.teeth
    rate = math.tan(math.radians(g.helix)) / g.pitch_r if g.helix else 0.0  # twist, radians an inch
    ref = y0 if y_ref is None else y_ref
    phase = local_angle(*toward) + offset - (0.5 * step if tooth else 0.0) - rate * (ref - y0)
    count = sections if g.helix else 2
    layers = []
    for k in range(count):
        t = k / (count - 1)
        layers.append((width * t, tooth_outline(g.teeth, g.tip_r, g.root_r, phase + rate * width * t)))
    return Solid.stack(layers).rot("x", -90).move(x, y0, z)


def toothed(teeth, tip_r, root_r, y0, y1, x=0.0, z=0.0, phase=0.0):
    """Straight-toothed bar along Y: synchronizer teeth and splines."""
    outline = tooth_outline(teeth, tip_r, root_r, phase)
    return Solid.stack([(0.0, outline), (y1 - y0, outline)]).rot("x", -90).move(x, y0, z)


def bored(solid, radius, y0, y1, x=0.0, z=0.0, segments=32):
    """Cut a round hole along Y through ``solid`` (one closed shape)."""
    return solid.cut(Solid.cyl(radius, y0 - 0.2, y1 + 0.2, segments).rot("x", -90).move(x, 0.0, z))


def c_ring(inner, outer, y0, y1, gap_deg=30.0, gap_at=90.0, x=0.0, z=0.0, steps=18):
    """Flat snap ring round an axis along Y, its gap facing ``gap_at`` degrees (from +X toward +Z)."""
    a0, a1 = gap_at + gap_deg / 2.0, gap_at + 360.0 - gap_deg / 2.0
    rings = []
    for k in range(steps + 1):
        a = math.radians(a0 + (a1 - a0) * k / steps)
        c, s = math.cos(a), math.sin(a)
        rings.append([(x + inner * c, y0, z + inner * s), (x + outer * c, y0, z + outer * s), (x + outer * c, y1, z + outer * s), (x + inner * c, y1, z + inner * s)])
    return Solid.loft(rings)


def arc_band(r_in, r_out, a0, a1, centre=(0.0, 0.0), steps=20):
    """Outline of part of a ring between two angles (degrees)."""
    outer, inner = [], []
    for k in range(steps + 1):
        a = math.radians(a0 + (a1 - a0) * k / steps)
        outer.append((centre[0] + r_out * math.cos(a), centre[1] + r_out * math.sin(a)))
        inner.append((centre[0] + r_in * math.cos(a), centre[1] + r_in * math.sin(a)))
    return outer + inner[::-1]


def polar(outline, centre, count):
    """Radius of a closed outline at ``count`` equal angles round ``centre`` (the outline has to be star-shaped from there)."""
    cx, cz = centre
    out = []
    n = len(outline)
    for k in range(count):
        a = TAU * k / count
        dx, dz = math.cos(a), math.sin(a)
        best = 0.0
        for i in range(n):
            ax, az = outline[i][0] - cx, outline[i][1] - cz
            bx, bz = outline[(i + 1) % n][0] - cx, outline[(i + 1) % n][1] - cz
            ex, ez = bx - ax, bz - az
            det = ex * dz - ez * dx
            if abs(det) < 1e-12:
                continue
            t = (az * dx - ax * dz) / det
            if -1e-9 <= t <= 1.0 + 1e-9:
                r = (ax + ex * t) * dx + (az + ez * t) * dz
                best = max(best, r)
        out.append(best)
    return out


def polar_ring(radii, centre, y, inset=0.0):
    """3D ring at station ``y`` from radii at equal angles round ``centre`` (x, z)."""
    count = len(radii)
    return [(centre[0] + (r - inset) * math.cos(TAU * k / count), y, centre[1] + (r - inset) * math.sin(TAU * k / count)) for k, r in enumerate(radii)]


def blend(a, b, t):
    return [p + (q - p) * t for p, q in zip(a, b)]


def frame(x_axis, y_axis, z_axis, origin=(0.0, 0.0, 0.0)):
    """4x4 matrix taking a solid's own X, Y and Z to the given directions and its origin to ``origin``."""
    x, y, z = Vector(x_axis).normalized(), Vector(y_axis).normalized(), Vector(z_axis).normalized()
    o = Vector(origin)
    return Matrix(((x.x, y.x, z.x, o.x), (x.y, y.y, z.y, o.y), (x.z, y.z, z.z, o.z), (0.0, 0.0, 0.0, 1.0)))


def lug(points, radius, steps=8):
    """Outline wrapped round circles at the points (a point may carry its own radius)."""
    from f150.solid import lugs

    return lugs(points, radius, steps)


def polygon_x(points_yz, x0, x1):
    """Plate in the Y-Z plane between two X."""
    from f150.shapes import xprism

    return xprism(points_yz, x0, x1)


def circle2(radius, count, centre=(0.0, 0.0)):
    return circle(radius, count, 0.0, centre)
