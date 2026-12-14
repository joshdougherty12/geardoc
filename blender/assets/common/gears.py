"""Gear-shaped solids: bevel and crown gears, splines, internal gears, chain."""

import math

from f150.shapes import gear_outline
from f150.solid import Solid

TAU = math.tau

# One tooth as (fraction of the tooth pitch, 0 = root or 1 = tip).
_TOOTH = ((0.22, 0.0), (0.40, 1.0), (0.60, 1.0), (0.78, 0.0))


def spline(diameter, length, count, depth=None):
    """Splined shaft along Z from z = 0: ``diameter`` is over the tops of the splines."""
    d = depth if depth is not None else max(0.035, diameter * 0.045)
    outline = gear_outline(count, diameter / 2.0 - d / 2.0, addendum=d / 2.0, dedendum=d / 2.0)
    return Solid.stack([(0.0, outline), (length, outline)])


def spur(teeth, tip_radius, width, depth, helix_deg=0.0, sections=3, phase=0.0):
    """Gear along Z from z = 0, sized by its tip radius and whole tooth depth."""
    pitch_radius = tip_radius - depth * 0.45
    twist = math.tan(math.radians(helix_deg)) * width / pitch_radius if helix_deg else 0.0
    count = sections if helix_deg else 2
    layers = []
    for k in range(count):
        t = k / (count - 1)
        layers.append((width * t, gear_outline(teeth, pitch_radius, depth * 0.45, depth * 0.55, phase + twist * t)))
    return Solid.stack(layers)


def cone_gear(teeth, r0, r1, length, depth0, depth1=None, spiral_deg=0.0, layers=4, phase=0.0):
    """Bevel-type gear along Z: tip radius ``r0`` at z = 0 and ``r1`` at z = length.

    The teeth are ridges on the cone. ``spiral_deg`` is how far the teeth turn
    about the axis from one end to the other.
    """
    d1 = depth1 if depth1 is not None else depth0 * (r1 / r0)
    sections = []
    for k in range(layers + 1):
        t = k / layers
        tip = r0 + (r1 - r0) * t
        depth = depth0 + (d1 - depth0) * t
        outline = gear_outline(teeth, tip - depth * 0.45, depth * 0.45, depth * 0.55, phase + math.radians(spiral_deg) * t)
        sections.append((length * t, outline))
    return Solid.stack(sections)


def crown_gear(teeth, r_outer, r_inner, z_outer, z_inner, tooth_h, bore_r=None, spiral_deg=0.0, layers=5, back_z=0.0):
    """Ring gear with its teeth on one face (hypoid or bevel ring gear, differential side gear).

    Axis Z, back face at ``back_z``, teeth facing +Z. The tooth roots run from
    ``(r_outer, z_outer)`` to ``(r_inner, z_inner)``; the tips stand ``tooth_h``
    above them. ``bore_r`` is the hole through the middle (default: ``r_inner``).
    """
    step = TAU / teeth

    def ring(radius, z_root, height, twist):
        points = []
        for i in range(teeth):
            for frac, up in _TOOTH:
                angle = twist + (i + frac) * step
                points.append((radius * math.cos(angle), radius * math.sin(angle), z_root + height * up))
        return points

    spiral = math.radians(spiral_deg)
    rings = [ring(r_outer, back_z, 0.0, 0.0), ring(r_outer, z_outer - 0.02, 0.0, 0.0)]
    for k in range(layers + 1):
        t = k / layers
        radius = r_outer + (r_inner - r_outer) * t
        rings.append(ring(radius, z_outer + (z_inner - z_outer) * t, tooth_h * (1.0 - 0.3 * t), spiral * t))
    hole = bore_r if bore_r is not None else r_inner
    if hole < r_inner - 1e-6:
        rings.append(ring(r_inner - 0.02, z_inner, 0.0, spiral))
        rings.append(ring(hole, z_inner, 0.0, spiral))
    rings.append(ring(hole, back_z, 0.0, spiral if hole < r_inner - 1e-6 else spiral))
    return Solid.loft(rings, closed=True)


def internal_gear(teeth, pitch_radius, outer_radius, width, depth):
    """Ring with teeth on the inside, along Z from z = 0."""
    body = Solid.cyl(outer_radius, 0.0, width, 64)
    outline = gear_outline(teeth, pitch_radius, depth * 0.55, depth * 0.45)
    return body.cut(Solid.stack([(-0.1, outline), (width + 0.1, outline)]))


def chain_loop(centres, r1, r2, width, thickness, pitch):
    """Silent (inverted-tooth) chain around two sprockets, drawn as a band of links.

    In the XY plane: sprocket 1 at the origin with pitch radius ``r1``, sprocket 2
    at ``(centres, 0)`` with ``r2``. The band is ``width`` wide along Z, centred on z = 0.
    """
    nx = (r1 - r2) / centres
    ny = math.sqrt(max(1.0 - nx * nx, 0.0))
    upper = math.atan2(ny, nx)
    half = pitch / 2.0
    samples = []  # (x, y, outward normal x, outward normal y)

    def arc_points(cx, radius, a0, a1):
        count = max(3, int(abs(a1 - a0) * radius / half))
        for i in range(count):
            a = a0 + (a1 - a0) * i / count
            samples.append((cx + radius * math.cos(a), radius * math.sin(a), math.cos(a), math.sin(a)))

    def line_points(p0, p1, normal):
        length = math.hypot(p1[0] - p0[0], p1[1] - p0[1])
        count = max(2, int(length / half))
        for i in range(count):
            t = i / count
            samples.append((p0[0] + (p1[0] - p0[0]) * t, p0[1] + (p1[1] - p0[1]) * t, normal[0], normal[1]))

    arc_points(centres, r2, -upper, upper)
    line_points((centres + r2 * nx, r2 * ny), (r1 * nx, r1 * ny), (nx, ny))
    arc_points(0.0, r1, upper, TAU - upper)
    line_points((r1 * nx, -r1 * ny), (centres + r2 * nx, -r2 * ny), (nx, -ny))

    outer, inner = [], []
    for index, (x, y, ox, oy) in enumerate(samples):
        ridge = 0.06 * thickness if index % 2 else 0.0
        notch = 0.28 * thickness if index % 2 else 0.0
        out = thickness / 2.0 - ridge
        inn = thickness / 2.0 - notch
        outer.append((x + ox * out, y + oy * out))
        inner.append((x - ox * inn, y - oy * inn))
    z0, z1 = -width / 2.0, width / 2.0
    rings = [
        [(x, y, z0) for x, y in outer],
        [(x, y, z1) for x, y in outer],
        [(x, y, z1) for x, y in inner],
        [(x, y, z0) for x, y in inner],
    ]
    return Solid.loft(rings, closed=True)
