"""Steering knuckles, ball joints, camber adjusters and steering stops."""

import math

from f150 import fasteners
from f150.shapes import cyl_between, xcyl, xprism, xtube, yprism, zprism
from f150.solid import Solid, circle, hull2d

from ..common import bearings
from . import hardware
from .hardware import stud_points

# Sizes the sources do not print, drawn at these sizes (see docs/VEHICLE_SPEC.md).
DRAWN = {
    "upper_ball_joint_nut": "5/8",  # castellated
    "lower_ball_joint_nut": "9/16",
}

WEB_Y = 1.05  # half thickness of the knuckle's webs


def _across(L, t, r):
    """The two points ``r`` either side of the king pin axis at station ``t``, in (x, z)."""
    x, _, z = L.kp_point(t)
    c, s = math.cos(L.kp), math.sin(L.kp)
    return [(x + r * c, z + r * s), (x - r * c, z - r * s)]


def knuckle(L):
    """Steering knuckle with its spindle studs, in the wheel-end frame."""
    kf, ft = L.knuckle_face, L.knuckle_flange_t
    back = kf - ft
    body = xtube(L.knuckle_flange_r, L.knuckle_bore, back, kf, segments=48, chamfer=0.04)

    u0, u1 = L.knuckle_upper
    upper_boss = cyl_between(L.kp_point(u0), L.kp_point(u1), 1.10, 32)
    top_out, top_in = _across(L, u1, 1.05)
    low_out_u, low_in_u = _across(L, u0, 1.05)
    # the web stops at the plane of the boss's underside, where the ball joint's flange sits
    upper_web = yprism([(kf, 2.3), (kf, L.knuckle_flange_r), top_out, top_in, low_in_u, low_out_u, (back, 2.3)], -WEB_Y, WEB_Y)

    l0, l1 = L.knuckle_lower
    lower_boss = cyl_between(L.kp_point(l0), L.kp_point(l1), 1.20, 32)
    low_out = _across(L, l0, 1.15)[0]
    lower_web = yprism(
        [(back, -2.2), (kf, -2.2), (kf, -2.97), (kf + 0.43, -3.05), (kf + 0.46, -4.4), low_out, (-4.0, -5.3), (-4.0, -2.97), (back, -2.97)],
        -WEB_Y,
        WEB_Y,
    )

    # steering arm, forward to the tie rod's stud
    sx, sy = L.steer_stud
    z0, z1 = L.steer_boss_z
    arm = zprism(hull2d(circle(0.72, 16, 0.0, (sx, sy)) + [(back + 0.04, -2.0), (kf - 0.04, -2.45), (kf - 0.04, -2.9)]), z0 + 0.05, z1 - 0.05)
    boss = Solid.cyl(0.80, z0, z1, 24, chamfer=0.05).move(sx, sy, 0.0)

    # caliper supports at the rear, one above and one below
    rx0, rx1 = L.rail_x
    ry0, ry1 = L.rail_y
    rz = L.rail_z
    supports = []
    for s in (1.0, -1.0):
        root = xprism([(0.9, s * 2.75), (2.3, s * 1.85), (ry0, s * rz), (ry0, s * (rz + 0.9)), (2.2, s * (rz + 0.9))], rx0, kf)
        z_lo, z_hi = sorted((s * rz, s * (rz + 0.9)))
        rail = Solid.block(rx0, rx1, ry0 - 0.02, ry1, z_lo, z_hi, chamfer=0.05)
        supports += [root, rail]

    # the lug the steering stop screws through, on the lower boss
    stop_lug = Solid.block(-5.0, -4.4, 1.0, 1.9, -5.55, -4.85, chamfer=0.05)

    body.fuse(upper_boss, upper_web, lower_boss, lower_web, arm, boss, stop_lug, *supports)
    cuts = [
        cyl_between(L.kp_point(u0 - 0.3), L.kp_point(u1 + 0.3), 0.80, 28),
        cyl_between(L.kp_point(l0 - 0.3), L.kp_point(l1 + 0.3), 0.85, 28),
        cyl_between(L.kp_point(l1 - 0.001), L.kp_point(l1 + 0.3), 0.97, 28),  # room for the snap ring where the web passes
        Solid.cyl(0.31, z0 - 0.2, z1 + 0.2, 16).move(sx, sy, 0.0),
        xcyl(0.16, -5.2, -4.2, 1.55, -5.2, 10),
    ]
    for s in (1.0, -1.0):
        cuts.append(xcyl(L.pin_r + 0.01, rx0 - 0.2, rx1 + 0.2, L.pin_y, s * rz, 14))
    body.cut(*cuts)
    for y, z in stud_points(L.stud_count, L.stud_circle_r, L.stud_first):
        body.join(xcyl(L.spindle_stud_r, back - 0.02, back + L.spindle_stud_len, y, z, 12, chamfer=0.02))
        body.join(xcyl(0.30, back - 0.10, back + 0.01, y, z, 12))
    return body


def _along(L, shape, t):
    """Move a shape drawn along Z from z = 0 onto the king pin axis, its origin at station ``t``."""
    return shape.aim(L.kp_dir, L.kp_point(t))


def upper_ball_joint(L):
    u0, u1 = L.knuckle_upper
    a1 = L.arm_upper[1] + L.camber_flange
    joint = Solid.revolve([(0.0, -0.16), (0.98, -0.12), (0.98, 0.0), (0.795, 0.0), (0.795, u1 - u0 + 0.01), (0.70, u1 - u0 + 0.09), (0.42, u1 - u0 + 0.09), (0.355, a1 - u0), (0.3125, a1 - u0 + 0.04), (0.3125, a1 - u0 + 0.74), (0.26, a1 - u0 + 0.80), (0.0, a1 - u0 + 0.80)], 28)
    joint.join(Solid.cyl(0.11, -0.34, -0.12, 8))  # grease fitting
    return _along(L, joint, u0)


def lower_ball_joint(L):
    l0, l1 = L.knuckle_lower
    a1 = L.arm_lower[1]
    joint = Solid.revolve([(0.0, -0.16), (1.02, -0.12), (1.02, 0.0), (0.845, 0.0), (0.845, l1 - l0 + 0.07), (0.72, l1 - l0 + 0.13), (0.42, l1 - l0 + 0.13), (0.34, a1 - l0), (0.28, a1 - l0 + 0.04), (0.28, a1 - l0 + 0.62), (0.23, a1 - l0 + 0.67), (0.0, a1 - l0 + 0.67)], 28)
    joint.join(Solid.cyl(0.11, -0.34, -0.12, 8))
    return _along(L, joint, l0)


def camber_adjuster(L):
    """The slotted sleeve in the arm's upper ear that the upper ball joint's stud seats in."""
    a0, a1 = L.arm_upper
    height = a1 - a0
    sleeve = Solid.tube(0.555, 0.40, 0.03, height, 28)
    flange = fasteners._crowned_hex(1.30, height, height + L.camber_flange)
    flange.cut(Solid.cyl(0.40, height - 0.1, height + 0.3, 20))
    return _along(L, sleeve.join(flange), a0)


def steering_stop():
    """Stop screw with its jam nut, through the lug on the knuckle. Wheel-end frame."""
    screw = fasteners._crowned_hex(0.5, 0.0, 0.2).join(fasteners._shank(0.3125, 1.3))
    nut = fasteners._crowned_hex(0.5, 0.11, 0.28).rot("x", 180)
    return screw.join(nut).aim((-1.0, 0.0, 0.0), (-5.28, 1.55, -5.2))


def build(b, L):
    upper_nut = hardware.castle_nut_mesh(DRAWN["upper_ball_joint_nut"])
    lower_nut = fasteners.nut_mesh(DRAWN["lower_ball_joint_nut"])
    l0, l1 = L.knuckle_lower
    ring_t = l1 + 0.04
    for name in ("lh", "rh"):
        sd = L.side(name)
        word = "Left" if name == "lh" else "Right"
        pre = f"faxle.{name}"
        up = sd.d(*L.kp_dir)
        b.part(f"{pre}.knuckle", sd.solid(knuckle(L)), origin=sd.p(L.knuckle_face - L.knuckle_flange_t / 2.0))
        b.part(f"{pre}.upper_ball_joint", sd.solid(upper_ball_joint(L)))
        b.part(f"{pre}.lower_ball_joint", sd.solid(lower_ball_joint(L)))
        ring = bearings.snap_ring(1.70 + 0.07, 0.07)
        b.part(f"{pre}.lower_ball_joint_snap_ring", sd.solid(_along(L, ring, ring_t)))
        b.part(f"{pre}.camber_adjuster", sd.solid(camber_adjuster(L)))
        b.part(f"{pre}.steering_stop", sd.solid(steering_stop()))
        b.fasteners(f"{pre}.knuckle.upper_ball_joint_nut", f"{word} upper ball joint nut", upper_nut, [(sd.p(*L.kp_point(L.arm_upper[1] + L.camber_flange)), up)])
        b.fasteners(f"{pre}.knuckle.lower_ball_joint_nut", f"{word} lower ball joint nut", lower_nut, [(sd.p(*L.kp_point(L.arm_lower[1])), up)])
