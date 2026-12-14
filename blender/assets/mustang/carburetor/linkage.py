"""Throttle plates and shafts, the levers and rods on both sides, the pump's lever, the dashpot."""

import math

from mathutils import Matrix, Vector

from f150 import fasteners
from f150.shapes import cyl_between, hex_bar, xcyl, xprism, xtube, ycyl
from f150.solid import Solid, circle, fillet_path, fillet_polygon

from .layout import build_part, build_screws
from .inside import set_screw
from .shapes4 import clip_mesh, coil, screw_mesh, small_nut_mesh, strap, xcoil


def plate(L, x, axis, bore_r, tilt):
    """Throttle plate closed: a disc a little longer than its bore, tipped ``tilt`` about +X."""
    y, z = axis
    disc = Solid.cyl(bore_r - 0.006, -0.025, 0.025, 36).scale(1.0, 1.0 / math.cos(math.radians(tilt)), 1.0)
    return disc.rot("x", tilt).move(x, y, z)


# --------------------------------------------------------------------------- left side


THROTTLE_OUTLINE = [
    (-1.25, 2.30), (-1.12, 2.42), (-0.74, 2.42), (-0.62, 2.28), (-0.57, 1.87), (-0.72, 1.56), (-0.75, 1.22), (-0.62, 0.94), (-0.22, 0.78), (-0.24, 0.5),
    (-0.46, 0.3), (-0.5, -0.06), (-0.44, -0.34), (-0.12, -0.52), (-0.06, -0.8), (-0.28, -0.94), (-0.62, -0.62), (-1.06, -0.1), (-1.22, 0.1), (-1.28, 0.42), (-1.36, 0.84), (-1.14, 0.96), (-1.18, 1.35), (-1.27, 1.6), (-1.16, 1.76), (-1.22, 1.98),
]


def throttle_shaft(L):
    y, z = L.primary
    x0, x1 = L.primary_ends
    lx0, lx1 = L.lever_x
    shaft = xcyl(0.15, x0 + 0.4, x1 - 0.02, y, z, 18)
    shaft.join(xcyl(0.09, x0, x0 + 0.45, y, z, 12), xcyl(0.2, x1 - 0.03, x1 + 0.03, y, z, 18, chamfer=0.02))
    lever = xprism(fillet_polygon(THROTTLE_OUTLINE[::-1], 0.1, 3), lx0, lx1)
    lever.cut(xcyl(0.1, lx0 - 0.2, lx1 + 0.2, -1.05, 1.96, 12), xcyl(0.07, lx0 - 0.2, lx1 + 0.2, -0.92, 0.78, 10))
    # bent tabs: the dashpot's plunger bears on one; the idle speed screw is in the other
    front = Solid.block(lx0 - 0.02, lx1 + 0.26, -1.30, -1.22, 1.86, 2.3)  # bent outboard, clear of the pump rod
    lug = Solid.block(2.5, lx0 + 0.02, -0.75, -0.65, 1.96, 2.22)
    lug.cut(ycyl(0.07, -0.9, -0.5, IDLE_X, IDLE_Z, 10))
    # the eye for a kickdown rod, which a manual car does without
    lever.cut(xcyl(0.085, lx0 - 0.2, lx1 + 0.2, -0.28, -0.72, 12))
    bx, by, bz = L.ball
    stud = xcyl(0.085, lx1 - 0.02, bx, by, bz, 12)
    stud.join(xcyl(0.15, lx1, lx1 + 0.05, by, bz, 14), Solid.sphere(0.14, 16, 10).move(bx, by, bz))
    pin = xcyl(0.06, L.pump_rod_low.x - 0.02, lx0 + 0.02, L.pump_rod_low.y, L.pump_rod_low.z, 10)
    return shaft.join(lever, front, lug, stud, pin)


IDLE_X, IDLE_Z = 2.62, 2.09


def pickup(L):
    x0, x1 = L.arm_x
    pin = (L.pickup_pin.y, L.pickup_pin.z)
    lever = strap([L.primary, (-0.52, 1.12), pin], [0.3, 0.2, 0.14], x0, x1)
    tab = Solid.block(x0, x1 + 0.3, -0.62, -0.54, 0.62, 0.86)
    return lever.cut(xcyl(0.16, 0.0, 4.0, *L.primary, 16)).join(tab, xtube(0.24, 0.155, x1, x1 + 0.1, *L.primary, 18))


def secondary_rod(L):
    a, e = L.pickup_pin, L.secondary_pin
    x0 = L.arm_x[0] - 0.055
    out = L.arm_x[1] + 0.07
    path = [(out, a.y, a.z), (x0, a.y, a.z), (x0, a.y + 0.22, a.z - 0.5), (x0, e.y - 0.28, e.z + 0.5), (x0, e.y, e.z), (out, e.y, e.z)]
    return Solid.pipe(fillet_path(path, 0.35, 4), 0.05, 10)


def secondary_shaft(L):
    y, z = L.secondary
    x0, x1 = L.secondary_ends
    shaft = xcyl(0.14, x0 + 0.4, x1, y, z, 18).join(xcyl(0.085, x0, x0 + 0.45, y, z, 12))
    lever = strap([(L.secondary_pin.y, L.secondary_pin.z), L.secondary, (1.3, 0.5), (1.36, 0.66)], [0.14, 0.24, 0.12, 0.06], *L.arm_x)
    return shaft.join(lever, xcyl(0.19, L.arm_x[1], L.arm_x[1] + 0.04, y, z, 16))


def pump_lever(L):
    v, t = L.pump_pivot, L.pump_rod_top
    px, py = L.pump[0], L.pump[1]
    path = [(px - 0.1, py, v.z), (v.x, v.y, v.z), (t.x - 0.4, v.y + 0.25, v.z - 0.02), (t.x, v.y + 0.75, v.z - 0.12), (t.x, t.y + 0.1, t.z)]
    rail = fillet_path(path, 0.25, 4)
    arm = Solid.sweep([(0.15, -0.035), (0.15, 0.035), (-0.15, 0.035), (-0.15, -0.035)], rail)
    arm.join(ycyl(0.07, v.y - 0.24, v.y + 0.24, v.x, v.z, 10), xcyl(0.12, t.x - 0.035, t.x + 0.035, t.y, t.z, 14))
    arm.join(ycyl(0.045, py - 0.12, py + 0.1, px, v.z, 8))
    return arm


def pump_rod(L):
    a, e = L.pump_rod_top, L.pump_rod_low
    path = [(a.x - 0.1, a.y, a.z), (a.x + 0.09, a.y, a.z), (e.x - 0.04, e.y, e.z), (e.x + 0.02, e.y, e.z)]
    rod = Solid.pipe(fillet_path(path, 0.08, 3), 0.05, 10)
    return rod.join(xtube(0.1, 0.05, e.x - 0.05, e.x + 0.02, e.y, e.z, 12))


def vent_valve(L):
    """Flat arm under the pump lever with a rubber-faced disc over the bowl's vent hole."""
    x, y = 0.86, -2.95
    z = 2.64
    disc = Solid.cyl(0.2, z + 0.07, z + 0.12, 16).move(x, y, 0.0)
    arm = Solid.block(x - 0.07, x + 0.07, y, y + 0.55, z + 0.12, z + 0.15)
    post = Solid.block(x - 0.07, x + 0.07, y + 0.5, y + 0.55, z, z + 0.15)
    return disc.join(arm, post, Solid.cyl(0.04, z + 0.1, z + 0.4, 8).move(x, y, 0.0))


def dashpot(L):
    """The can and its bracket. Drawn about the can's own axis: +Z toward the plunger."""
    r = L.dashpot_r
    can = Solid.revolve([(0.0, -0.42), (0.28, -0.42), (0.42, -0.3), (r - 0.06, -0.06), (r, -0.04), (r, 0.06), (r - 0.06, 0.08), (0.5, 0.3), (0.3, 0.36), (0.3, 0.55), (0.0, 0.55)], 32)
    can.join(Solid.cyl(0.19, -0.95, -0.4, 14))
    axis = Vector(L.dash_dir)
    can.aim(axis, L.dashpot)
    back = L.dashpot - axis * 0.78  # the strap's face, with the locknut on its far side
    strip = [(back.y, back.z + 0.35), (back.y - 0.1, 0.95), (back.y + 0.2, 0.66), (back.y + 0.55, L.joint_low - 0.02), (-1.6, L.joint_low - 0.02)]
    rail = fillet_path([(0.0, a, c) for a, c in strip], 0.22, 4)
    x = L.dashpot.x
    bracket = Solid.sweep([(0.3, -0.04), (0.3, 0.04), (-0.3, 0.04), (-0.3, -0.04)], rail).move(x, 0.0, 0.0)
    foot = Solid.block(1.85, x + 0.3, -2.15, -1.6, L.joint_low - 0.06, L.joint_low + 0.02)
    return can.join(bracket, foot), back


def plunger(L):
    axis = Vector(L.dash_dir)
    tip = tip_reach(L)
    rod = Solid.cyl(0.12, 0.4, tip - 0.1, 14).join(Solid.cyl(0.07, tip - 0.12, tip, 12, chamfer=0.02), Solid.cyl(0.3, tip - 0.24, tip - 0.2, 18))
    return rod.join(coil(0.24, 0.028, tip - 0.2 - 0.55, 4).move(0.0, 0.0, 0.55)).aim(axis, L.dashpot)


def tip_reach(L):
    """Along the dashpot's axis from its middle to the throttle lever's tab."""
    return (-1.30 - L.dashpot.y) / L.dash_dir.y


# --------------------------------------------------------------------------- right side


FAST_X = (-2.58, -2.52)
STOP_X = (-2.52, -2.46)


def fast_idle_lever(L):
    y, z = L.primary
    x0, x1 = FAST_X
    # short and nearly over the shaft, so that at wide open throttle it stays above the base
    lever = strap([(y, z), (-0.66, 0.5)], [0.26, 0.15], x0, x1)
    # out under the cam, with the screw's lug on its end
    shelf = Solid.block(-2.88, x1, -0.78, -0.54, 0.44, 0.5)
    lug = Solid.block(-2.88, -2.64, -0.78, -0.54, 0.36, 0.52, chamfer=0.02)
    return lever.join(shelf, lug)


def throttle_stop(L):
    y, z = L.secondary
    lever = strap([(y, z), (1.01, 0.7)], [0.24, 0.13], *STOP_X)
    return lever.join(Solid.block(STOP_X[0] - 0.22, STOP_X[1], 0.95, 1.03, 0.6, 0.76))


def lockout(L):
    """Hangs from a shoulder screw on the throttle body, swung clear of the secondary lever: a warm engine."""
    lever = strap([(0.3, 0.64), (0.62, 1.02), (0.9, 1.16)], [0.17, 0.1, 0.08], -2.44, -2.38)
    return lever.join(Solid.block(-2.5, -2.38, 0.82, 0.94, 1.08, 1.14))


# --------------------------------------------------------------------------- build


def build(b, L):
    left, right = (1.0, 0.0, 0.0), (-1.0, 0.0, 0.0)
    tiny = screw_mesh(0.112, 0.2)
    for shaft, group, axis, tilt, r, k in (("throttle", "throttle", L.primary, -L.closed, 0.15, 0), ("secondary", "secondary", L.secondary, L.closed, 0.14, 1)):
        face = (0.0, -math.sin(math.radians(tilt)), math.cos(math.radians(tilt)))
        for side, s in (("rh", -1.0), ("lh", 1.0)):
            x = s * L.bore_x[k]
            node = f"eng.carb.{group}_plate_{side}"
            build_part(b, L, node, plate(L, x, axis, L.bore_r[k], tilt), origin=(x, *axis))
            name = ("Right" if side == "rh" else "Left") + (" primary" if k == 0 else " secondary") + " plate screw"
            build_screws(b, L, node + ".screw", name, tiny, [((x + dx, axis[0] + face[1] * r, axis[1] + face[2] * r), face) for dx in (0.3, -0.3)])

    build_part(b, L, "eng.carb.throttle_shaft", throttle_shaft(L), origin=(0.0, *L.primary))
    idle = set_screw(0.13, 0.42, 0.13, 0.14, 0.2)
    b.part("eng.carb.idle_screw", idle, at=tuple(L.p(IDLE_X, -0.56, IDLE_Z)), aim=tuple(L.d(0.0, 1.0, 0.0)))
    build_part(b, L, "eng.carb.secondary_lever", pickup(L), origin=(L.arm_x[0], *L.primary))
    build_part(b, L, "eng.carb.secondary_link", secondary_rod(L), origin=tuple(L.pickup_pin))
    clip = clip_mesh()
    x = L.arm_x[1] + 0.005
    build_screws(b, L, "eng.carb.secondary_link.clip", "Secondary rod clip", clip, [((x, p.y, p.z), left) for p in (L.pickup_pin, L.secondary_pin)])
    build_part(b, L, "eng.carb.secondary_shaft", secondary_shaft(L), origin=(0.0, *L.secondary))
    spring = xcoil(0.24, 0.035, L.arm_x[1] + 0.12, L.arm_x[1] + 0.3, *L.primary, 3)
    build_part(b, L, "eng.carb.secondary_spring", spring)
    build_part(b, L, "eng.carb.throttle_spring", xcoil(0.27, 0.035, L.arm_x[1] + 0.36, L.lever_x[0] - 0.03, *L.primary, 3))

    v = L.pump_pivot
    build_part(b, L, "eng.carb.pump_link", pump_lever(L), origin=tuple(v))
    build_part(b, L, "eng.carb.pump_rod", pump_rod(L), origin=tuple(L.pump_rod_low))
    build_part(b, L, "eng.carb.vent_valve", vent_valve(L))

    can, back = dashpot(L)
    build_part(b, L, "eng.carb.dashpot", can)
    jam = small_nut_mesh(0.38, 0.6, 0.2, "zinc_plated", False)
    axis = L.dash_dir
    build_screws(b, L, "eng.carb.dashpot.nut", "Dashpot locknut", jam, [(tuple(back - axis * 0.04), tuple(-axis))])
    build_part(b, L, "eng.carb.dashpot_plunger", plunger(L))

    # ---- right side
    y, z = L.primary
    build_part(b, L, "eng.carb.fast_idle_lever", fast_idle_lever(L), origin=(FAST_X[0], y, z))
    nut = small_nut_mesh(0.18, 0.375, 0.15)
    build_screws(b, L, "eng.carb.fast_idle_lever.nut", "Fast idle lever nut", nut, [((FAST_X[0], y, z), right)])
    fast = set_screw(0.12, 0.42, 0.12, 0.12, 0.16)
    b.part("eng.carb.fast_idle_screw", fast, at=tuple(L.p(-2.76, -0.66, 0.34)), aim=tuple(L.d(0.0, 0.0, -1.0)))
    y, z = L.secondary
    build_part(b, L, "eng.carb.throttle_stop", throttle_stop(L), origin=(STOP_X[0], y, z))
    build_screws(b, L, "eng.carb.throttle_stop.nut", "Secondary lever nut", nut, [((STOP_X[0], y, z), right)])
    build_part(b, L, "eng.carb.lockout_lever", lockout(L), origin=(-2.41, 0.3, 0.64))
    build_screws(b, L, "eng.carb.lockout_lever.screw", "Lockout lever shoulder screw", screw_mesh(0.16, 0.45), [((-2.44, 0.3, 0.64), right)])
