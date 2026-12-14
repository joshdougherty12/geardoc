"""Small shapes the carburetor's modules share."""

import math

from assets.common import kit
from f150 import fasteners
from f150.shapes import xprism
from f150.solid import Solid, circle, hull2d, rrect

ZINC, DICHROMATE = "zinc_plated", "zinc_dichromate"


def slab(x, y0, y1, r, z0, z1, steps=5):
    """Rounded rectangle from -x to x and y0 to y1, standing from z0 to z1."""
    return Solid.prism(rrect(2.0 * x, y1 - y0, r, steps, centre=(0.0, (y0 + y1) / 2.0)), z0, z1)


def tub(x, y0, y1, r, z0, z1, rb, steps=5):
    """``slab`` with its bottom edge rounded to ``rb``."""
    rings = []
    for k in range(steps + 1):
        a = math.radians(90.0 * k / steps)
        inset, z = rb * (1.0 - math.sin(a)), z0 + rb * (1.0 - math.cos(a))
        rings.append((z, rrect(2.0 * (x - inset), y1 - y0 - 2.0 * inset, max(r - inset, 0.02), steps, centre=(0.0, (y0 + y1) / 2.0))))
    rings.append((z1, rrect(2.0 * x, y1 - y0, r, steps, centre=(0.0, (y0 + y1) / 2.0))))
    return Solid.stack(rings)


def strap(points, radii, x0, x1, steps=5):
    """Flat link through (y, z) points: each stretch wraps its two ends' circles."""
    parts = []
    rs = radii if isinstance(radii, (list, tuple)) else [radii] * len(points)
    for k in range(len(points) - 1):
        cloud = circle(rs[k], steps * 4, centre=points[k]) + circle(rs[k + 1], steps * 4, centre=points[k + 1])
        parts.append(xprism(hull2d(cloud), x0, x1))
    return parts[0].fuse(*parts[1:]) if len(parts) > 1 else parts[0]


def screw_mesh(d, length, head=1.75, height=0.6, finish=ZINC, washer=False):
    """Little slotted screw, drawn with few facets."""

    def build():
        r, h = d * head / 2.0, d * height
        base = d * 0.2 if washer else 0.0
        body = Solid.revolve([(r, base), (r, base + h * 0.75), (r * 0.78, base + h), (0.0, base + h * 1.05)], 14)
        w = max(0.022, d * 0.11)
        body.cut(Solid.block(-r * 2.0, r * 2.0, -w, w, base + h * 0.5, base + h * 2.0))
        if washer:
            body.join(Solid.cyl(r * 1.08, 0.0, base, 14))
        return body.join(Solid.cyl(d / 2.0, -length, base + 0.005, 8))

    key = ("carb_screw", d, length, head, height, finish, washer)
    return kit.custom_mesh(key, f"carb_screw_{d:g}x{length:g}_{finish}_{int(washer)}", build, finish)


def small_nut_mesh(d, af, t, finish=ZINC, washer=True):
    def build():
        base = 0.04 if washer else 0.0
        nut = Solid.prism(circle(af / math.sqrt(3.0), 6), base, base + t)
        if washer:
            nut.join(Solid.cyl(af * 0.62, 0.0, base, 16))
        return nut.join(Solid.cyl(d / 2.0, base + t - 0.01, base + t + 0.06, 10))

    return kit.custom_mesh(("carb_nut", d, af, t, finish, washer), f"carb_nut_{d:g}_{finish}", build, finish)


def clip_mesh():
    """E-clip on a 1/8 in rod end; it lies flat on z = 0."""

    def build():
        ring = Solid.tube(0.13, 0.066, 0.0, 0.025, 16)
        return ring.cut(Solid.block(-0.2, -0.02, -0.055, 0.055, -0.1, 0.1))

    return kit.custom_mesh(("carb_e_clip",), "carb_e_clip", build, fasteners.DEFAULT_FINISH)


def coil(radius, wire, length, turns, segments=10):
    """Open spring along +Z from z = 0."""
    return kit.compression_spring((0.0, 0.0, 0.0), (0.0, 0.0, length), radius, wire, turns, segments)


def xcoil(radius, wire, x0, x1, y, z, turns):
    return coil(radius, wire, x1 - x0, turns).rot("y", 90).move(x0, y, z)


def octagon(cx, cy, hx, hy, corner):
    return [
        (cx + hx, cy - hy + corner), (cx + hx, cy + hy - corner), (cx + hx - corner, cy + hy), (cx - hx + corner, cy + hy),
        (cx - hx, cy + hy - corner), (cx - hx, cy - hy + corner), (cx - hx + corner, cy - hy), (cx + hx - corner, cy - hy),
    ]
