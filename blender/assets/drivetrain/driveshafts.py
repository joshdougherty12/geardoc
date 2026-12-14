"""Front and rear driveshafts and their four universal joints.

Ford's chart gives each shaft's length and tube diameter; the lengths are drawn as the distance
between joint centres. Where each axle's pinion yoke sits, and which end carries the slip joint, are estimates.
"""

from mathutils import Vector

from f150.solid import Solid

from ..common import gears, joints
from .parts import cross, frame

YOKE_DEPTH = 1.7  # joint centre to the hub of the shaft's own yokes
SLIP_LEN = 2.6  # slip yoke barrel
X = Vector((1.0, 0.0, 0.0))


def shaft(L, length, tube_r):
    """Driveshaft along Z from the transfer case joint (origin) to the axle joint: slip yoke, splined stub, tube, weld yoke."""
    span, cap = L.joint_span, L.cap_d
    slip = joints.yoke(span, cap, YOKE_DEPTH, 1.0, SLIP_LEN).rot("x", 180)
    weld = joints.yoke(span, cap, YOKE_DEPTH, tube_r * 0.72, 1.0).move(0.0, 0.0, length)
    z0 = YOKE_DEPTH + SLIP_LEN
    stub = Solid.cyl(0.60, z0 - 0.3, z0 + 1.5, 20).join(gears.spline(1.375, 1.2, 16, depth=0.07).move(0.0, 0.0, z0 + 0.05))
    tube = Solid.revolve([(0.80, z0 + 1.3), (tube_r, z0 + 2.3), (tube_r, length - YOKE_DEPTH - 1.6), (tube_r * 0.72, length - YOKE_DEPTH - 0.9)], 40)
    return tube.join(weld).join(slip, stub, material=1)


def build(b, L):
    two = ["paint_chassis_black", "steel_machined"]
    # (shaft, its joints, case joint, axle joint, tube radius, cap size of the pair held in each fixed yoke)
    for name, start, end, tube_r, case_cap, axle_cap in (
        ("rear", L.rear_joint, L.rear_axle_joint, L.rear_tube_r, L.cap_d, L.cap_d_large),
        ("front", L.front_joint, L.front_axle_joint, L.front_tube_r, L.cap_d_large, L.cap_d),
    ):
        w = (end - start).normalized()
        across = X.cross(w).normalized()  # the shaft's own yokes hold the caps on this axis
        third = w.cross(across).normalized()
        solid = shaft(L, (end - start).length, tube_r).transform(frame(across, third, w, start))
        b.part(f"driveline.{name}_shaft", solid, origin=tuple((start + end) / 2.0), material=two)
        for where, point, fixed_cap in (("case", start, case_cap), ("axle", end, axle_cap)):
            # the pair of caps held by the transfer case yoke or the axle's pinion yoke lies across the truck
            joint = cross(L.joint_span, fixed_cap, L.cap_d).transform(frame(X, across, X.cross(across), point))
            b.part(f"driveline.{name}_joint_{where}", joint, origin=tuple(point))
