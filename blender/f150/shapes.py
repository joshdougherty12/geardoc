"""Shape helpers on top of ``Solid``: shafts and extrusions along X or Y, gears, hex stock.

``Solid`` primitives are built along Z. Engines and axles mostly run along Y
(front to rear) or X (across the truck), so these wrappers build along Z and
turn the result, keeping the cross-section upright:

* ``y*`` helpers: the cross-section is given as (X, Z), the length runs along Y.
* ``x*`` helpers: the cross-section is given as (Y, Z), the length runs along X.

All sizes are inches.
"""

import math

from mathutils import Matrix, Vector

from .solid import Solid, circle

TAU = math.tau


# --------------------------------------------------------------------------- along Y


def ycyl(radius, y0, y1, x=0.0, z=0.0, segments=32, chamfer=0.0, top_radius=None):
    """Cylinder along Y from y0 to y1, centred on (x, z). ``top_radius`` applies at y1."""
    lo, hi = (y0, y1) if y0 <= y1 else (y1, y0)
    solid = Solid.cyl(radius, lo, hi, segments, chamfer, top_radius)
    return solid.rot("x", -90).move(x, 0.0, z)


def ytube(outer, inner, y0, y1, x=0.0, z=0.0, segments=32, chamfer=0.0):
    lo, hi = (y0, y1) if y0 <= y1 else (y1, y0)
    return Solid.tube(outer, inner, lo, hi, segments, chamfer).rot("x", -90).move(x, 0.0, z)


def yrevolve(profile, x=0.0, z=0.0, segments=32, closed=False):
    """Lathe ``(radius, y)`` points around an axis parallel to Y through (x, z)."""
    return Solid.revolve(profile, segments, closed).rot("x", -90).move(x, 0.0, z)


def yprism(outline_xz, y0, y1):
    """Extrude an outline drawn in (X, Z) from y0 to y1."""
    lo, hi = (y0, y1) if y0 <= y1 else (y1, y0)
    return Solid.prism(list(outline_xz), -hi, -lo).rot("x", 90)


def ystack(sections):
    """Loft outlines drawn in (X, Z) placed at Y stations: ``[(y, outline), ...]``."""
    ordered = sorted(sections, key=lambda item: -item[0])
    return Solid.stack([(-y, list(outline)) for y, outline in ordered]).rot("x", 90)


# --------------------------------------------------------------------------- along X


def xcyl(radius, x0, x1, y=0.0, z=0.0, segments=32, chamfer=0.0, top_radius=None):
    """Cylinder along X from x0 to x1, centred on (y, z). ``top_radius`` applies at x1."""
    lo, hi = (x0, x1) if x0 <= x1 else (x1, x0)
    return Solid.cyl(radius, lo, hi, segments, chamfer, top_radius).rot("y", 90).move(0.0, y, z)


def xtube(outer, inner, x0, x1, y=0.0, z=0.0, segments=32, chamfer=0.0):
    lo, hi = (x0, x1) if x0 <= x1 else (x1, x0)
    return Solid.tube(outer, inner, lo, hi, segments, chamfer).rot("y", 90).move(0.0, y, z)


def xprism(outline_yz, x0, x1):
    """Extrude an outline drawn in (Y, Z) from x0 to x1."""
    lo, hi = (x0, x1) if x0 <= x1 else (x1, x0)
    # Build with local (x, y) = (Y, Z) along local z, then map local x->Y, y->Z, z->X.
    solid = Solid.prism(list(outline_yz), lo, hi)
    return solid.transform(Matrix(((0, 0, 1, 0), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1))))


def zprism(outline_xy, z0, z1):
    lo, hi = (z0, z1) if z0 <= z1 else (z1, z0)
    return Solid.prism(list(outline_xy), lo, hi)


# --------------------------------------------------------------------------- general


def cyl_between(p0, p1, radius, segments=16, chamfer=0.0, top_radius=None):
    """Cylinder from point p0 to point p1."""
    a, b = Vector(p0), Vector(p1)
    length = (b - a).length
    return Solid.cyl(radius, 0.0, length, segments, chamfer, top_radius).aim(b - a, a)


def tube_between(p0, p1, outer, inner, segments=16):
    a, b = Vector(p0), Vector(p1)
    return Solid.tube(outer, inner, 0.0, (b - a).length, segments).aim(b - a, a)


def hex_outline(across_flats, phase_deg=0.0):
    return circle(across_flats / math.sqrt(3.0), 6, math.radians(phase_deg))


def hex_bar(across_flats, z0, z1, phase_deg=0.0):
    return Solid.prism(hex_outline(across_flats, phase_deg), z0, z1)


def gear_outline(teeth, pitch_radius, addendum=None, dedendum=None, phase=0.0):
    """Spur gear outline with straight-sided teeth: four points per tooth.

    Addendum and dedendum default to the full-depth proportions for the gear's
    own pitch (1/P and 1.25/P with P = teeth / pitch diameter).
    """
    pitch = teeth / (2.0 * pitch_radius)
    a = addendum if addendum is not None else 1.0 / pitch
    d = dedendum if dedendum is not None else 1.25 / pitch
    tip, root = pitch_radius + a, pitch_radius - d
    step = TAU / teeth
    points = []
    for i in range(teeth):
        base = phase + i * step
        # root, flank up, tip land, flank down (fractions of one tooth pitch)
        for frac, radius in ((0.00, root), (0.22, root), (0.40, tip), (0.60, tip), (0.78, root)):
            if frac == 0.0:
                continue
            ang = base + frac * step
            points.append((radius * math.cos(ang), radius * math.sin(ang)))
    return points


def gear(teeth, pitch_radius, width, bore=0.0, helix_deg=0.0, addendum=None, dedendum=None, phase=0.0, sections=3):
    """Gear standing on z = 0 along Z. ``helix_deg`` twists the teeth (helical gear)."""
    twist = math.tan(math.radians(helix_deg)) * width / pitch_radius if helix_deg else 0.0
    layers = []
    count = sections if helix_deg else 2
    for k in range(count):
        t = k / (count - 1)
        layers.append((width * t, gear_outline(teeth, pitch_radius, addendum, dedendum, phase + twist * t)))
    solid = Solid.stack(layers)
    if bore > 0.0:
        solid.cut(Solid.cyl(bore / 2.0, -1.0, width + 1.0, 24))
    return solid


def bolt_circle(count, radius, phase_deg=0.0, centre=(0.0, 0.0)):
    """Points on a circle, counter-clockwise from ``phase_deg``."""
    return [
        (centre[0] + radius * math.cos(math.radians(phase_deg) + TAU * i / count), centre[1] + radius * math.sin(math.radians(phase_deg) + TAU * i / count))
        for i in range(count)
    ]


def lerp(a, b, t):
    return tuple(a[i] + (b[i] - a[i]) * t for i in range(len(a)))
