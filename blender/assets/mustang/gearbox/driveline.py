"""Driveshaft: slip yoke, tube, two universal joints, and the U-bolts at the pinion flange."""

import math

from mathutils import Vector

from f150.solid import Solid

from ...common import gears, joints
from . import hardware
from .shapes import c_ring, frame

X = Vector((1.0, 0.0, 0.0))
DEPTH = 1.55  # joint centre to the hub of each yoke
CAP_LEN = 0.66
U_LEG = 2.18  # U-bolt legs, from the caps' centre line to their ends
U_X = 1.4525  # out from the middle, where the pinion flange's ears are drilled
FLANGE_BACK = 1.62  # caps' centre line to the back of the flange's ears


def axes(L):
    """(along the shaft, across): the shaft's own yokes hold their caps on ``across``."""
    w = (L.rear_joint - L.front_joint).normalized()
    across = X.cross(w).normalized()
    if across.z < 0.0:
        across = -across
    return w, across


def cross(span, cap_x, cap_y):
    """Joint cross, shaft axis Z, caps along X and Y of their own diameters."""
    half = span / 2.0
    small = min(cap_x, cap_y)
    tr = small * 0.31
    solid = Solid.sphere(small * 0.60, 16, 8).scale(1.0, 1.0, 0.85)
    for axis, cap_d in (("x", cap_x), ("y", cap_y)):
        arm = Solid.cyl(tr, -half + 0.05, half - 0.05, 16)
        shoulders = Solid.cyl(tr * 1.35, -(half - CAP_LEN - 0.04), half - CAP_LEN - 0.04, 16)
        caps = Solid.cyl(cap_d / 2.0, half - CAP_LEN, half, 18, chamfer=0.03).join(Solid.cyl(cap_d / 2.0, -half, -half + CAP_LEN, 18, chamfer=0.03))
        dust = [Solid.cyl(cap_d / 2.0 * 0.93, s * (half - CAP_LEN) - 0.05, s * (half - CAP_LEN) + 0.05, 14) for s in (-1.0, 1.0)]
        pair = arm.join(shoulders, caps, *dust)
        pair.rot("y" if axis == "x" else "x", 90)
        solid.join(pair)
    return solid


def slip_yoke(L):
    """Along +Z to the joint at the origin: forged ears, a thrust collar, a smooth barrel splined inside."""
    reach = L.cap_d * 0.80  # the ears' ends stand this far past the joint centre
    barrel_end = -(L.slip_len - reach)
    solid = joints.yoke(L.cap_span + 0.30, L.cap_d, DEPTH, 1.02, 0.35, ear_w=1.72, ear_t=0.62)
    barrel = Solid.cyl(L.slip_r, barrel_end, -DEPTH - 0.2, 36, chamfer=0.05)
    solid.fuse(barrel)
    sr = L.out_spline[1]
    solid.cut(gears.spline(2.0 * (sr + 0.008), -DEPTH - 0.15 - barrel_end + 0.2, L.output_splines, depth=0.066).move(0.0, 0.0, barrel_end - 0.2))
    return solid


def shaft(L, length):
    """Tube with a forged yoke welded in each end, from the front joint (origin) along +Z."""
    r = L.tube_r
    span = L.cap_span + 0.30
    ends = []
    for k in (0, 1):
        y = joints.yoke(span, L.cap_d, DEPTH, 1.12, 0.55, ear_w=1.72, ear_t=0.62)
        ends.append(y.rot("x", 180) if k == 0 else y.move(0.0, 0.0, length))
    a = DEPTH + 0.45
    tube = Solid.revolve([(1.10, a), (r - 0.10, a + 0.55), (r, a + 0.72), (r, length - a - 0.72), (r - 0.10, length - a - 0.55), (1.10, length - a)], 32)
    weld = [Solid.torus(r - 0.06, 0.07, 28, 4).move(0.0, 0.0, z) for z in (a + 0.66, length - a - 0.66)]
    weight = Solid.tube(r + 0.06, r - 0.02, 0.0, 0.8, 28).cut(Solid.block(-2.0, 2.0, -2.0, 0.9, -1.0, 2.0)).move(0.0, 0.0, length - a - 2.0)
    return tube.join(*ends, *weld, weight)


def clip_mesh(L):
    """Outside snap ring over a cap, its axis +Z."""
    r = L.cap_d / 2.0
    return c_ring(r - 0.16, r + 0.03, 0.0, 0.055, 50.0).rot("x", 90).mesh("joint_clip")


def u_bolt(L):
    """Round a cap (axis X), legs toward -Z."""
    rod = 0.3125
    r = L.cap_big / 2.0 + rod / 2.0
    leg = L.u_spacing / 2.0
    points = [(0.0, -leg, -U_LEG), (0.0, -leg, 0.0)]
    for a in range(165, 14, -15):
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        points.append((0.0, leg * c, r * s))
    points += [(0.0, leg, 0.0), (0.0, leg, -U_LEG)]
    return Solid.pipe(points, rod / 2.0, 12)


def build(b, L):
    f, r = L.front_joint, L.rear_joint
    w, across = axes(L)
    length = (r - f).length
    y_axis = Vector((0.0, 1.0, 0.0))

    # slip yoke: straight on the gearbox's axis, its caps across the car
    b.part("driveline.slip_yoke", slip_yoke(L).transform(frame(X, Vector((0.0, 0.0, -1.0)), y_axis, f)), origin=tuple(f))
    b.part("driveline.rear_shaft", shaft(L, length).transform(frame(across, w.cross(across), w, f)), origin=tuple((f + r) / 2.0))

    front = cross(L.cap_span, L.cap_d, L.cap_d).transform(frame(X, across, X.cross(across), f))
    b.part("driveline.rear_joint_case", front, origin=tuple(f))
    u = L.pinion_dir
    rear = cross(L.cap_span, L.cap_big, L.cap_d).transform(frame(X, across, X.cross(across), r))
    b.part("driveline.rear_joint_axle", rear, origin=tuple(r))

    clip = clip_mesh(L)
    half = L.cap_span / 2.0
    for i, d in enumerate((X, -X, across, -across), 1):
        b.part("driveline.rear_joint_case_clips", clip, at=tuple(f + d * (half + 0.001)), aim=tuple(d), index=i)
    for i, d in enumerate((across, -across), 1):
        b.part("driveline.rear_joint_axle_clips", clip, at=tuple(r + d * (half + 0.001)), aim=tuple(d), index=i)

    up = X.cross(-u).normalized()
    nut = hardware.nut("5/16")
    bolt = u_bolt(L)
    for n, s in ((1, 1.0), (2, -1.0)):
        at = r + X * (s * U_X)
        # its own +Z faces forward off the flange, its legs run back through the ears
        turned = bolt.copy().transform(frame(X, (-u).cross(X), -u, at))
        b.part(f"driveline.u_bolt_{n}", turned, origin=tuple(at))
        placed = [(tuple(at + u * FLANGE_BACK + up * (k * L.u_spacing / 2.0)), tuple(u)) for k in (1.0, -1.0)]
        b.fasteners(f"driveline.u_bolt_{n}.nut", f"Rear joint U-bolt {n} nut", nut, placed)
