"""Gearshift housing (top cover) with its rails, forks, gates, detents and interlock, and the shift lever."""

import math

from f150 import fasteners
from f150.shapes import xcyl, ycyl, yprism, ytube, zprism
from f150.solid import Solid, fillet_path, rrect

from ..common import kit
from .parts import arc_band, band2d

# Sizes the sources do not print, drawn like this (see docs/VEHICLE_SPEC.md).
DRAWN = {
    "backup_switch_hex": 0.875,  # the thread is printed (9/16-18); the hex is not
    "backup_switch_thread_d": 0.5625,
}

GATE_HALF_Y = 0.56  # each gate, fore and aft of the lever
SLOT_HALF_Y = 0.27  # the slot the lever's lower end sits in
DETENT_SPRING = 0.80  # the 1 in spring as installed
BALL_R = 0.1875
SWITCH_Y = 6.40  # behind the front face of the case


def cover_body_half_w(L):
    return (L.case_w - 1.1) / 2.0


def switch_seat(L):
    return (cover_body_half_w(L) + 0.16, L.c0 + SWITCH_Y, L.rail_z), (1.0, 0.0, 0.0)


def detent_top(L):
    return L.rail_z + L.rail_r + 2.0 * BALL_R + DETENT_SPRING


def housing(L):
    z0 = L.case_top + L.gasket_t
    y0, y1 = L.cover_y
    ym = (y0 + y1) / 2.0
    w = L.case_w
    ty = L.tower_y
    hw = cover_body_half_w(L)
    seat, _ = switch_seat(L)
    body = zprism(rrect(w, L.cover_len, 0.45, 4, (0.0, ym)), z0, z0 + L.cover_flange_t)
    body.fuse(
        Solid.rbox(2.0 * hw, L.cover_len - 0.9, L.cover_top - z0 - 0.1, 0.9, rt=0.45).move(0.0, ym, z0 + 0.1),
        Solid.revolve([(2.05, L.cover_top - 0.25), (1.50, L.cover_top + 0.75), (1.45, L.tower_top)], 40).move(0.0, ty, 0.0),
        # the ridge over the three detent springs
        Solid.rbox(4.3, 1.0, detent_top(L) + 0.22 - (L.cover_top - 0.3), 0.3, rt=0.22).move(0.0, L.detent_y, L.cover_top - 0.3),
        xcyl(0.55, hw - 0.2, seat[0], seat[1], seat[2], 20),
    )
    c_y0, c_y1 = L.cover_cavity_y
    cuts = [
        Solid.block(-(hw - 0.30), hw - 0.30, c_y0, c_y1, z0 - 0.1, L.cover_top - 0.30),
        Solid.revolve([(0.62, L.cover_top - 0.6), (0.62, L.pivot_z - 0.62), (0.80, L.pivot_z - 0.30), (0.80, L.tower_top + 0.1)], 28).move(0.0, ty, 0.0),
        xcyl(BALL_R + 0.008, -L.rail_x["rev"], L.rail_x["rev"], L.interlock_y, L.rail_z, 12),
        xcyl(DRAWN["backup_switch_thread_d"] / 2.0 + 0.004, hw - 0.6, seat[0] + 0.1, seat[1], seat[2], 16),
    ]
    for key, x in L.rail_x.items():
        cuts.append(ycyl(L.rail_r + 0.004, L.c0 + 0.55, L.c0 + 10.0, x, L.rail_z, 20))
        cuts.append(Solid.cyl(BALL_R + 0.012, L.rail_z, detent_top(L) + 0.04, 12).move(x, L.detent_y, 0.0))
    return body.cut(*cuts)


def gasket(L):
    y0, y1 = L.cover_y
    ym = (y0 + y1) / 2.0
    plate = zprism(rrect(L.case_w, L.cover_len, 0.45, 4, (0.0, ym)), L.case_top, L.case_top + L.gasket_t)
    return plate.cut(zprism(rrect(L.case_w - 1.3, L.cover_len - 1.4, 0.3, 4, (0.0, ym)), L.case_top - 0.1, L.case_top + 0.2))


def gate(L, x_rail, x0, x1):
    """A lug on a rail with the cross slot the lever's lower end works in."""
    ty, rz = L.tower_y, L.rail_z
    lug = Solid.block(x0, x1, ty - GATE_HALF_Y, ty + GATE_HALF_Y, rz, rz + 1.0, chamfer=0.04)
    lug.fuse(ycyl(0.50, ty - GATE_HALF_Y, ty + GATE_HALF_Y, x_rail, rz, 20))
    lug.cut(
        Solid.block(x0 - 0.1, x1 + 0.1, ty - SLOT_HALF_Y, ty + SLOT_HALF_Y, rz + 0.42, rz + 1.2),
        ycyl(L.rail_r, ty - 1.0, ty + 1.0, x_rail, rz, 20),
    )
    return lug


def fork_ring(r_in, r_out, y, thickness, clip_z):
    """The part of a shift fork that straddles its groove: the upper arc of a ring about the mainshaft."""
    ring = yprism(arc_band(r_in, r_out, 0.0, 180.0, steps=28), y - thickness / 2.0, y + thickness / 2.0)
    return ring.cut(Solid.block(-r_out - 1.0, r_out + 1.0, y - 1.0, y + 1.0, -1.0, clip_z))


def fork_34(L):
    y, rz = L.fork34_y, L.rail_z
    r_groove = L.sync_sleeve_r - 0.34
    t = 0.22
    solid = fork_ring(r_groove + 0.07, L.sync_sleeve_r + 0.30, y, t, 0.62)
    solid.fuse(
        Solid.block(-0.45, 0.45, y - t / 2.0, y + t / 2.0, L.sync_sleeve_r, rz),
        ycyl(0.55, y - 0.50, L.tower_y + GATE_HALF_Y, 0.0, rz, 20),
        Solid.block(-0.525, 0.525, L.tower_y - GATE_HALF_Y, L.tower_y + GATE_HALF_Y, rz, rz + 1.0, chamfer=0.04),
    )
    return solid.cut(
        Solid.block(-0.7, 0.7, L.tower_y - SLOT_HALF_Y, L.tower_y + SLOT_HALF_Y, rz + 0.42, rz + 1.2),
        ycyl(L.rail_r, y - 1.0, L.tower_y + 1.0, 0.0, rz, 20),
    )


def fork_12(L):
    y, rz = L.fork12_y, L.rail_z
    x = L.rail_x["12"]
    t = 0.18
    solid = fork_ring(1.99, 2.62, y, t, 0.33)
    neck = yprism([(x - 0.50, rz), (x + 0.50, rz), (-0.15, 2.50), (-1.35, 2.20)], y - t / 2.0, y + t / 2.0)
    solid.fuse(neck, ycyl(0.55, y - 0.50, y + 0.50, x, rz, 20))
    return solid.cut(ycyl(L.rail_r, y - 1.0, y + 1.0, x, rz, 20))


def reverse_arm(L):
    """Arm from the reverse rail down the left side of the case to the groove in the reverse idler."""
    y, rz = L.arm_y, L.rail_z
    x = L.rail_x["rev"]
    ix, iz = L.idler
    t = 0.20
    path = [(x, rz), (2.90, rz - 0.20), (3.36, L.case_top - 0.60), (3.36, iz + 0.95)]
    solid = yprism(band2d(path, 0.22), y - t / 2.0, y + t / 2.0)
    ring = yprism(arc_band(0.84, 1.25, -12.0, 192.0, (ix, iz), 24), y - t / 2.0, y + t / 2.0)
    solid.fuse(ring, ycyl(0.52, y - 0.45, y + 0.33, x, rz, 20))
    return solid.cut(ycyl(L.rail_r, y - 1.0, y + 1.0, x, rz, 20))


def gate_rev(L):
    """Reverse gate: the lug, and the spring-loaded plunger the lever has to push past."""
    x = L.rail_x["rev"]
    ty, rz = L.tower_y, L.rail_z
    lug = gate(L, x, x - 0.525, x + 0.525)
    z = rz + 0.72
    yb = ty + SLOT_HALF_Y + 0.145  # the plunger lives in the lug's rear wall
    housing_ = xcyl(0.145, x - 0.525, x + 1.60, yb, z, 12)
    plunger = xcyl(0.09, x - 0.70, x - 0.50, yb, z, 10)
    spring = kit.compression_spring((x + 0.55, yb, z), (x + 1.58, yb, z), 0.19, 0.03, 7, 8)
    return lug.join(housing_, plunger, spring)


def detent_mesh():
    ball = Solid.sphere(BALL_R, 12, 8)
    spring = kit.compression_spring((0.0, 0.0, BALL_R), (0.0, 0.0, BALL_R + DETENT_SPRING), 0.14, 0.03, 6, 8)
    return ball.join(spring).mesh("trans_detent")


def backup_switch():
    """Back-up lamp switch in the fastener frame: seat at z = 0, thread toward -Z."""
    r = DRAWN["backup_switch_thread_d"] / 2.0
    metal = fasteners._crowned_hex(DRAWN["backup_switch_hex"], 0.0, 0.26)
    metal.join(Solid.cyl(r, -0.42, 0.0, 16, chamfer=0.03), Solid.cyl(0.09, -0.62, -0.42, 8))
    body = Solid.cyl(0.36, 0.26, 0.90, 20, chamfer=0.04)
    for sx in (-0.13, 0.13):
        body.join(Solid.block(sx - 0.02, sx + 0.02, -0.09, 0.09, 0.90, 1.18))
    return metal.join(body, material=1)


def lever(L):
    """Shift lever: ball, lower end and the cane up to the knob."""
    ty, pz = L.tower_y, L.pivot_z
    ball = Solid.sphere(0.72, 24, 12).move(0.0, ty, pz)
    lower = Solid.revolve([(0.34, pz - 0.55), (0.24, pz - 1.3), (0.21, L.lever_tip_z + 0.08), (0.15, L.lever_tip_z)], 14).move(0.0, ty, 0.0)
    top = pz + L.lever_h
    path = fillet_path([(0.0, ty, pz + 0.5), (0.0, ty, pz + 6.0), (0.0, ty + 5.0, pz + 15.5), (0.0, ty + 5.0, top - 1.75)], 2.5, 8)
    radii = [0.32 - 0.07 * i / (len(path) - 1) for i in range(len(path))]
    cane = Solid.pipe(path, 0.3, 14, radii=radii)
    knob = Solid.sphere(1.0, 20, 12).scale(1.0, 1.0, 0.92).move(0.0, ty + 5.0, top - 0.92)
    return ball.join(lower, cane).join(knob, material=1)


def cap(L):
    zt = L.tower_top
    profile = [(1.50, zt - 0.45), (1.56, zt - 0.45), (1.56, zt + 0.15), (1.02, zt + 0.42), (0.50, zt + 0.42), (0.50, zt + 0.36), (0.99, zt + 0.36), (1.50, zt + 0.10)]
    return Solid.revolve(profile, 36, closed=True).move(0.0, L.tower_y, 0.0)


def lever_spring(L):
    ty, pz = L.tower_y, L.pivot_z
    seat = Solid.tube(0.74, 0.42, pz + 0.60, pz + 0.66, 24).move(0.0, ty, 0.0)
    coil = kit.compression_spring((0.0, ty, pz + 0.70), (0.0, ty, L.tower_top + 0.31), 0.58, 0.045, 3, 12)
    return seat.join(coil)


def boot(L):
    zt = L.tower_top
    wall = 0.06
    outer = [(1.72, zt - 0.55), (1.72, zt + 0.30)]
    top, n = zt + 4.2, 5
    for i in range(n):
        t0, t1 = i / n, (i + 0.5) / n
        r0 = 1.72 + (0.62 - 1.72) * t0
        r1 = 1.72 + (0.62 - 1.72) * t1
        outer.append((r0 + 0.10, zt + 0.30 + (top - 0.5 - zt - 0.30) * t0 + 0.15))
        outer.append((r1 - 0.16, zt + 0.30 + (top - 0.5 - zt - 0.30) * t1 + 0.15))
    outer += [(0.48, top - 0.45), (0.42, top)]
    inner = [(r - wall, z) for r, z in outer]
    return Solid.revolve(outer + inner[::-1], 32, closed=True).move(0.0, L.tower_y, 0.0)


def build(b, L):
    c0 = L.c0
    rz = L.rail_z
    ty = L.tower_y

    b.part("trans.top.gasket", gasket(L), origin=(0.0, ty, L.case_top))
    b.part("trans.top.housing", housing(L), origin=(0.0, ty, L.case_top + L.gasket_t))
    seat, out = switch_seat(L)
    b.part("trans.top.backup_switch", backup_switch(), at=seat, aim=out, material=["zinc_plated", "plastic_black"])

    for key in ("12", "34", "rev"):
        x = L.rail_x[key]
        y0, y1 = L.rail_y[key]
        rail = ycyl(L.rail_r, y0, y1, x, rz, 20, chamfer=0.03)
        if key == "34":
            rail.cut(xcyl(0.10, -0.5, 0.5, L.interlock_y, rz, 8))
        b.part(f"trans.top.rail_{key}", rail, origin=(x, (y0 + y1) / 2.0, rz))

    b.part("trans.top.fork_34", fork_34(L), origin=(0.0, L.fork34_y, rz))
    r0 = L.sync_sleeve_r - 0.34 + 0.02
    for index, sx in ((1, 1.0), (2, -1.0)):
        x0, x1 = sorted((sx * r0, sx * (r0 + 0.5)))
        pad = Solid.block(x0, x1, L.fork34_y - 0.13, L.fork34_y + 0.13, -0.13, 0.62)
        b.part("trans.top.fork_insert_34", pad, index=index)
    b.part("trans.top.fork_12", fork_12(L), origin=(L.rail_x["12"], L.fork12_y, rz))
    for index, sx in ((1, 1.0), (2, -1.0)):
        x0, x1 = sorted((sx * 1.97, sx * (1.97 + 0.3125)))
        pad = Solid.block(x0, x1, L.fork12_y - 0.11, L.fork12_y + 0.11, -0.42, 0.33)
        b.part("trans.top.fork_insert_12", pad, index=index)
    b.part("trans.top.reverse_arm", reverse_arm(L), origin=(L.rail_x["rev"], L.arm_y, rz))

    x12 = L.rail_x["12"]
    b.part("trans.top.gate_12", gate(L, x12, x12 - 0.525, x12 + 0.525), origin=(x12, ty, rz))
    b.part("trans.top.gate_rev", gate_rev(L), origin=(L.rail_x["rev"], ty, rz))

    detent = detent_mesh()
    for index, key in enumerate(("12", "34", "rev"), start=1):
        b.part("trans.top.detent", detent, at=(L.rail_x[key], L.detent_y, rz + L.rail_r + BALL_R), index=index)
    for index, sx in ((1, 1.0), (2, -1.0)):
        xc = sx * L.rail_x["rev"] / 2.0
        b.part("trans.top.interlock_plunger", xcyl(BALL_R, xc - 0.289, xc + 0.289, L.interlock_y, rz, 12, chamfer=0.05), index=index)
    b.part("trans.top.interlock_pin", xcyl(0.094, -0.258, 0.258, L.interlock_y, rz, 8))

    b.part("trans.shifter.lever", lever(L), origin=(0.0, ty, L.pivot_z), material=["steel_machined", "plastic_black"])
    b.part("trans.shifter.spring", lever_spring(L), origin=(0.0, ty, L.pivot_z + 0.6))
    b.part("trans.shifter.cap", cap(L), origin=(0.0, ty, L.tower_top))
    b.part("trans.shifter.boot", boot(L), origin=(0.0, ty, L.tower_top))
