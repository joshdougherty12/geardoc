"""Universal joints, yokes and shafts with splined ends."""

import math

from f150.shapes import xcyl, xprism, ycyl
from f150.solid import Solid, arc

from .gears import spline

TAU = math.tau


def cross(span, cap_d, cap_len=0.68, trunnion_d=None, body_r=None):
    """U-joint cross with its four bearing caps, centred on the origin.

    The shaft axis is Z: one pair of caps lies along X, the other along Y.
    ``span`` is over the outside faces of opposite caps.
    """
    half = span / 2.0
    tr = (trunnion_d if trunnion_d is not None else cap_d * 0.62) / 2.0
    br = body_r if body_r is not None else cap_d * 0.62
    solid = Solid.sphere(br, 16, 8).scale(1.0, 1.0, 0.8)
    for axis in ("x", "y"):
        arm = Solid.cyl(tr, -half + 0.05, half - 0.05, 16)
        shoulders = Solid.cyl(tr * 1.35, -(half - cap_len - 0.04), half - cap_len - 0.04, 16)
        caps = Solid.cyl(cap_d / 2.0, half - cap_len, half, 20, chamfer=0.03).join(
            Solid.cyl(cap_d / 2.0, -half, -half + cap_len, 20, chamfer=0.03)
        )
        pair = arm.join(shoulders, caps)
        pair.rot("y" if axis == "x" else "x", 90)
        solid.join(pair)
    return solid


def yoke(span, cap_d, depth, hub_r, hub_len, ear_w=None, ear_t=None, bore=0.0, saddle=False, base_t=None):
    """Yoke for one pair of caps. Axis Z, joint centre at the origin, caps along X.

    The ears reach down to ``z = -depth`` where they join a round hub of radius
    ``hub_r`` that runs on to ``z = -depth - hub_len``. ``bore`` drills the hub
    (a slip yoke or a tube yoke). ``saddle=True`` leaves the cap seats open on
    the +Z side: the half-round seats of a U-bolt yoke.
    """
    half = span / 2.0
    width = ear_w if ear_w is not None else cap_d * 1.55
    thick = ear_t if ear_t is not None else cap_d * 0.52
    r = width / 2.0
    solid = None
    for side in (-1.0, 1.0):
        if saddle:
            outline = [(-r, 0.0), (-r, -depth), (r, -depth), (r, 0.0)]
        else:
            outline = [(-r, -depth), (r, -depth)] + arc(r, 0.0, 180.0, 12)
        x0, x1 = side * (half - thick), side * half
        ear = xprism(outline, min(x0, x1), max(x0, x1))
        solid = ear if solid is None else solid.fuse(ear)
    if base_t is None:
        base_t = max(depth - cap_d * 0.75, depth * 0.35)
    bridge = Solid.block(-half, half, -r, r, -depth, -depth + base_t)
    hub = Solid.cyl(hub_r, -depth - hub_len, -depth + 0.02, 32, chamfer=0.04)
    solid.fuse(bridge, hub)
    cuts = [xcyl(cap_d / 2.0, -half - 0.5, half + 0.5, segments=24)]
    if bore > 0.0:
        cuts.append(Solid.cyl(bore / 2.0, -depth - hub_len - 0.5, -depth + base_t * 0.5, 24))
    solid.cut(*cuts)
    return solid


def flange_yoke(span, cap_d, depth, flange_r, flange_t, ear_w=None, ear_t=None, holes=0, hole_circle=0.0, hole_d=0.0):
    """Yoke on a round bolting flange (flange face at ``z = -depth - flange_t``)."""
    solid = yoke(span, cap_d, depth, flange_r, flange_t, ear_w, ear_t)
    if holes:
        cutters = []
        for i in range(holes):
            a = TAU * (i + 0.5) / holes
            cutters.append(
                Solid.cyl(hole_d / 2.0, -depth - flange_t - 0.2, -depth + 0.3, 12).move(hole_circle / 2.0 * math.cos(a), hole_circle / 2.0 * math.sin(a), 0.0)
            )
        solid.cut(*cutters)
    return solid


def joint_u_bolt(cap_d, rod_d=0.3125, leg=1.25):
    """U-bolt that clamps one bearing cap into a half-round yoke seat.

    The cap's axis is X and its centre the origin; the legs point to -Z.
    """
    r = cap_d / 2.0 + rod_d / 2.0
    path = [(0.0, -r, -leg)] + [(0.0, r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for a in range(180, -1, -15)] + [(0.0, r, -leg)]
    return Solid.pipe(path, rod_d / 2.0, 10)


def shaft(sections, segments=32):
    """Stepped shaft along Z from ``[(z0, z1, diameter), ...]`` as one solid of overlapping lengths."""
    solid = None
    for z0, z1, d in sections:
        piece = Solid.cyl(d / 2.0, z0, z1, segments, chamfer=min(0.03, d * 0.05))
        solid = piece if solid is None else solid.join(piece)
    return solid


def splined_end(diameter, length, count, at_z=0.0):
    """Splined length of a shaft starting at ``at_z`` and running toward +Z."""
    return spline(diameter, length, count).move(0.0, 0.0, at_z)
