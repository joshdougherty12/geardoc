"""Shapes several drivetrain modules share: gears on shafts along Y, thrust bearings, mixed-cap joint crosses."""

import math

from mathutils import Matrix, Vector

from f150.shapes import gear_outline
from f150.solid import Solid

TAU = math.tau


def local_angle(dx, dz):
    """Angle, in the section of a gear drawn along Y, of the direction (dx, dz) in the truck's X-Z plane."""
    return math.atan2(-dz, dx)


def ygear(g, y0, y1, x=0.0, z=0.0, toward=None, tooth=True, y_ref=None, sections=4):
    """Gear ``g`` (a layout ``Gear``) along Y from y0 to y1 on the axis (x, z).

    ``toward`` = (dx, dz): a tooth centre (``tooth=True``) or a gap centre points that
    way at the station ``y_ref``, so two gears drawn with opposite settings mesh.
    """
    width = y1 - y0
    step = TAU / g.teeth
    rate = math.tan(math.radians(g.helix)) / g.pitch_r if g.helix else 0.0  # twist, radians per inch
    target = local_angle(*toward) if toward is not None else 0.0
    ref = y0 if y_ref is None else y_ref
    phase0 = target - (0.5 * step if tooth else 0.0) - rate * (ref - y0)
    count = sections if g.helix else 2
    layers = []
    for k in range(count):
        t = k / (count - 1)
        layers.append((width * t, gear_outline(g.teeth, g.pitch_r, g.tip_r - g.pitch_r, g.pitch_r - g.root_r, phase0 + rate * width * t)))
    return Solid.stack(layers).rot("x", -90).move(x, y0, z)


def ring_gear_y(teeth, tip_r, root_r, y0, y1, x=0.0, z=0.0, phase=0.0):
    """Plain straight-toothed ring (clutch teeth, splines) along Y."""
    pitch = (tip_r + root_r) / 2.0
    outline = gear_outline(teeth, pitch, tip_r - pitch, pitch - root_r, phase)
    return Solid.stack([(0.0, outline), (y1 - y0, outline)]).rot("x", -90).move(x, y0, z)


def bore_y(solid, radius, y0, y1, x=0.0, z=0.0, segments=28):
    """Cut a round hole along Y through ``solid`` (which has to be one closed shape)."""
    return solid.cut(Solid.cyl(radius, y0 - 0.2, y1 + 0.2, segments).rot("x", -90).move(x, 0.0, z))


def thrust_bearing(od, bore, thickness, rollers):
    """Roller thrust bearing: a thin cage with radial rollers. Axis Z, standing on z = 0."""
    ro, ri = od / 2.0, bore / 2.0
    solid = Solid.tube(ro, ri, thickness * 0.3, thickness * 0.7, 32)
    length = (ro - ri) * 0.78
    mid = (ro + ri) / 2.0
    for i in range(rollers):
        a = TAU * i / rollers
        roller = Solid.cyl(thickness / 2.0, -length / 2.0, length / 2.0, 6).rot("y", 90).move(mid, 0.0, thickness / 2.0).rot("z", math.degrees(a))
        solid.join(roller)
    return solid


def frame(x_axis, y_axis, z_axis, origin=(0.0, 0.0, 0.0)):
    """4x4 matrix that takes a solid's own X, Y and Z to the given directions and its origin to ``origin``."""
    x, y, z = Vector(x_axis).normalized(), Vector(y_axis).normalized(), Vector(z_axis).normalized()
    o = Vector(origin)
    return Matrix(((x.x, y.x, z.x, o.x), (x.y, y.y, z.y, o.y), (x.z, y.z, z.z, o.z), (0.0, 0.0, 0.0, 1.0)))


def cross(span, cap_x, cap_y, cap_len=0.68):
    """U-joint cross whose two pairs of caps may differ in diameter. Shaft axis Z, caps along X and Y."""
    half = span / 2.0
    small = min(cap_x, cap_y)
    tr = small * 0.31
    solid = Solid.sphere(small * 0.62, 16, 8).scale(1.0, 1.0, 0.8)
    for axis, cap_d in (("x", cap_x), ("y", cap_y)):
        arm = Solid.cyl(tr, -half + 0.05, half - 0.05, 16)
        shoulders = Solid.cyl(tr * 1.35, -(half - cap_len - 0.04), half - cap_len - 0.04, 16)
        caps = Solid.cyl(cap_d / 2.0, half - cap_len, half, 20, chamfer=0.03).join(Solid.cyl(cap_d / 2.0, -half, -half + cap_len, 20, chamfer=0.03))
        pair = arm.join(shoulders, caps)
        pair.rot("y" if axis == "x" else "x", 90)
        solid.join(pair)
    return solid


def band2d(points, width):
    """Outline of a strip of ``width`` that follows a 2D polyline (mitred corners)."""
    half = width / 2.0
    left, right = [], []
    count = len(points)
    for i, (x, y) in enumerate(points):
        ax, ay = points[max(i - 1, 0)]
        bx, by = points[min(i + 1, count - 1)]
        # directions of the segments before and after this point
        d0 = (x - ax, y - ay) if i > 0 else (bx - x, by - y)
        d1 = (bx - x, by - y) if i < count - 1 else d0
        n0 = math.hypot(*d0)
        n1 = math.hypot(*d1)
        u0 = (d0[0] / n0, d0[1] / n0)
        u1 = (d1[0] / n1, d1[1] / n1)
        mx, my = -(u0[1] + u1[1]), u0[0] + u1[0]  # sum of the two left normals
        m = math.hypot(mx, my)
        mx, my = mx / m, my / m
        scale = half / max(mx * -u0[1] + my * u0[0], 0.3)
        left.append((x + mx * scale, y + my * scale))
        right.append((x - mx * scale, y - my * scale))
    return left + right[::-1]


def arc_band(r_in, r_out, a0_deg, a1_deg, centre=(0.0, 0.0), steps=24):
    """Outline of part of a ring between two angles (degrees, counter-clockwise)."""
    outer, inner = [], []
    for k in range(steps + 1):
        a = math.radians(a0_deg + (a1_deg - a0_deg) * k / steps)
        outer.append((centre[0] + r_out * math.cos(a), centre[1] + r_out * math.sin(a)))
        inner.append((centre[0] + r_in * math.cos(a), centre[1] + r_in * math.sin(a)))
    return outer + inner[::-1]


def perimeter_points(outline, count, start=0.0):
    """``count`` points equally spaced along a closed outline, the first ``start`` of one spacing along."""
    closed = list(outline) + [outline[0]]
    lengths = [0.0]
    for a, b in zip(closed, closed[1:]):
        lengths.append(lengths[-1] + math.dist(a, b))
    total = lengths[-1]
    points = []
    for i in range(count):
        target = total * ((i + start) % count) / count
        for k in range(1, len(closed)):
            if lengths[k] >= target:
                t = (target - lengths[k - 1]) / max(lengths[k] - lengths[k - 1], 1e-9)
                points.append((closed[k - 1][0] + (closed[k][0] - closed[k - 1][0]) * t, closed[k - 1][1] + (closed[k][1] - closed[k - 1][1]) * t))
                break
    return points


def fixed_yoke(L, cap_d, bore_r):
    """Transfer case output yoke: U-bolt saddles toward +Z, hub toward -Z, bored right through for the shaft and its nut."""
    from ..common import joints

    solid = joints.yoke(L.joint_span, cap_d, L.yoke_depth, L.yoke_hub_r, L.yoke_hub, saddle=True, base_t=L.yoke_base)
    return solid.cut(Solid.cyl(bore_r, -L.yoke_depth - L.yoke_hub - 0.1, -L.yoke_depth + L.yoke_base + 0.1, 20))
