"""Spindles, splash shields, axle shafts and joints, hubs and rotors, wheel bearings, locking hubs, wheels and lug nuts."""

import math

from f150 import fasteners
from f150.shapes import bolt_circle, xcyl, xprism
from f150.solid import Solid

from ..common import bearings, gears, joints, wheels
from . import hardware
from .hardware import outboard, stud_points

TAU = math.tau

# Sizes the sources do not print, drawn at these sizes (see docs/VEHICLE_SPEC.md).
DRAWN = {
    "lug_nut_hex": 0.8125,  # the same nut as the rear wheels
    "hub_cap_screw": ("10", 1.0),
}

VANES = 36


def hub_rotor(L):
    """Hub with its five wheel studs, and the rotor the studs clamp behind the hub flange. Along Z, wheel face at z = 0."""
    W = L.wheels
    ob, ib, sl = L.outer_bearing, L.inner_bearing, L.hub_seal
    zi, zo, ft = L.hub_in, L.hub_out, L.flange_t
    r_seal, r_icup, r_ocup = sl["od"] / 2.0, ib["od"] / 2.0, ob["od"] / 2.0
    ib_out = L.inner_brg_x + ib["w"] / 2.0 + 0.02
    ob_in = L.outer_brg_x - ob["w"] / 2.0 - 0.02
    ob_out = L.outer_brg_x + ob["w"] / 2.0 + 0.02
    r_in = L.rotor_hole_r - 0.01
    pilot = W.centre_bore / 2.0 - 0.05
    bore, ring = L.barrel_bore, L.lock_ring_x
    hub = Solid.revolve(
        [
            (r_seal, zi),
            (r_in, zi),
            (r_in, -ft),
            (L.hub_flange_r, -ft),
            (L.hub_flange_r, 0.0),
            (pilot, 0.0),
            (pilot, 0.40),
            (L.barrel_r, 0.52),
            (L.barrel_r, zo),
            (bore, zo),
            (bore, ring + 0.055),
            (bore + 0.05, ring + 0.055),
            (bore + 0.05, ring - 0.055),
            (bore, ring - 0.055),
            (bore, ob_out),
            (r_ocup, ob_out),
            (r_ocup, ob_in),
            (1.25, ob_in),
            (1.25, ib_out),
            (r_icup, ib_out),
            (r_icup, zi + sl["w"] + 0.02),
            (r_seal, zi + sl["w"] + 0.02),
        ],
        48,
        closed=True,
    )
    back = -ft - L.hat_t  # inboard face of the rotor hat, where the stud heads sit
    for x, y in bolt_circle(W.studs, W.bolt_circle / 2.0, 90.0):
        hub.join(Solid.cyl(W.stud_d / 2.0, back - 0.02, back + L.wheel_stud_len, 12, chamfer=0.03).move(x, y, 0.0))
        hub.join(Solid.cyl(0.36, back - 0.12, back + 0.01, 12).move(x, y, 0.0))

    # The rotor: a hat, two braking plates and the cooling vanes between them.
    plate = 0.40
    zob, zin = L.rotor_out, L.rotor_in
    hat = Solid.revolve(
        [
            (L.rotor_hole_r, -ft),
            (L.hat_ro, -ft),
            (L.hat_ro, zob + 0.12),
            (L.hat_ro + 0.12, zob),
            (L.rotor_r, zob),
            (L.rotor_r, zob - plate),
            (L.hat_ri, zob - plate),
            (L.hat_ri, back),
            (L.rotor_hole_r, back),
        ],
        64,
        closed=True,
    )
    hub.join(hat, Solid.tube(L.rotor_r, L.hat_ri + 0.35, zin, zin + plate, 64))
    for k in range(VANES):
        vane = Solid.block(L.hat_ri + 0.45, L.rotor_r - 0.06, -0.06, 0.06, zin + plate - 0.01, zob - plate + 0.01)
        hub.join(vane.rot("z", 360.0 * (k + 0.5) / VANES))
    return hub


def spindle(L):
    """Spindle with the needle bearing and seal in its inboard end. Along Z, wheel face at z = 0."""
    ib, ob, nb = L.inner_bearing, L.outer_bearing, L.spindle_bearing
    zp = L.knuckle_face - 0.17  # the pilot that enters the knuckle
    zf0, zf1 = L.spindle_face - L.spindle_flange_t, L.spindle_face
    r_i, r_o = ib["bore"] / 2.0, ob["bore"] / 2.0
    ib_in, ib_out = L.inner_brg_x - ib["w"] / 2.0, L.inner_brg_x + ib["w"] / 2.0
    ob_in = L.outer_brg_x - ob["w"] / 2.0
    seal_r = L.hub_seal["bore"] / 2.0
    pocket_r = nb["od"] / 2.0 + 0.005
    pocket_z = zp + 0.14 + nb["w"] + 0.03
    solid = Solid.revolve(
        [
            (pocket_r, zp),
            (L.knuckle_bore - 0.03, zp),
            (L.knuckle_bore - 0.03, zf0),
            (L.spindle_flange_r, zf0),
            (L.spindle_flange_r, zf1),
            (seal_r + 0.22, zf1),
            (seal_r, zf1 + 0.12),
            (seal_r, ib_in),
            (r_i, ib_in),
            (r_i, ib_out + 0.05),
            (r_o + 0.04, ib_out + 0.30),
            (r_o, ob_in - 0.15),
            (r_o, L.spindle_tip - 0.06),
            (r_o - 0.05, L.spindle_tip),
            (L.spindle_bore, L.spindle_tip),
            (L.spindle_bore, pocket_z),
            (pocket_r, pocket_z),
        ],
        48,
        closed=True,
    )
    holes = [Solid.cyl(L.spindle_stud_r + 0.02, zf0 - 0.1, zf1 + 0.1, 12).move(x, y, 0.0) for x, y in bolt_circle(L.stud_count, L.stud_circle_r, 90.0 - L.stud_first)]
    # keyway for the adjusting nut's key, along the top of the thread
    holes.append(Solid.block(-0.09, 0.09, r_o - 0.09, r_o + 0.1, L.nut_x - 0.1, L.spindle_tip + 0.1))
    solid.cut(*holes)
    solid.join(bearings.needle(nb["od"], nb["bore"], nb["w"]).move(0.0, 0.0, zp + 0.14 + nb["w"] / 2.0))
    solid.join(Solid.tube(nb["od"] / 2.0, nb["bore"] / 2.0 + 0.01, zp + 0.01, zp + 0.12, 28))
    return solid


def splash_shield(L):
    """Stamped shield between the knuckle and the spindle, open at the rear for the caliper. Wheel-end frame."""
    x0, t = L.knuckle_face, L.shield_t
    dish = 0.16
    solid = Solid.revolve(
        [(L.knuckle_bore, x0), (3.3, x0), (3.9, x0 + dish), (6.0, x0 + dish), (6.0, x0 + dish + t), (3.88, x0 + dish + t), (3.28, x0 + t), (L.knuckle_bore, x0 + t)],
        56,
        closed=True,
    ).rot("y", 90)
    gap = [(3.05 * math.cos(math.radians(a)), 3.05 * math.sin(math.radians(a))) for a in range(-75, 76, 15)]
    gap += [(7.0 * math.cos(math.radians(a)), 7.0 * math.sin(math.radians(a))) for a in range(75, -76, -15)]
    cuts = [xprism(gap, x0 - 0.5, x0 + 1.0), Solid.block(x0 - 0.5, x0 + 1.0, -1.35, 2.2, -7.0, -2.92)]
    for y, z in stud_points(L.stud_count, L.stud_circle_r, L.stud_first):
        cuts.append(xcyl(L.spindle_stud_r + 0.02, x0 - 0.2, x0 + 0.3, y, z, 12))
    return solid.cut(*cuts)


def seal_stack():
    """Thrust washer, slinger, V-seal and plastic spacer on the shaft, between the yoke and the spindle. Along Z from z = 0."""
    bore = 0.76
    stack = Solid.tube(1.12, bore, 0.0, 0.06, 32)
    stack.join(Solid.revolve([(bore, 0.06), (1.25, 0.06), (1.5, 0.13), (1.5, 0.16), (1.25, 0.10), (bore, 0.10)], 32, closed=True))
    stack.join(Solid.revolve([(bore, 0.11), (1.0, 0.11), (1.12, 0.27), (1.02, 0.27), (0.95, 0.20), (bore, 0.27)], 32, closed=True))
    stack.join(Solid.tube(1.2, bore, 0.28, 0.40, 32, chamfer=0.02))
    return stack


def outer_shaft(L):
    """Outer axle shaft: yoke, bearing journal, and the splines the locking hub rides on. Wheel-end frame."""
    j = -L.j
    nb = L.spindle_bearing
    shoulder = j + L.yoke_depth
    yoke = joints.yoke(L.joint_span, L.joint_cap_d, L.yoke_depth, 0.86, 0.06, ear_w=L.joint_cap_d * 1.5).rot("y", -90).move(j, 0.0, 0.0)
    spline0 = L.body_x[0] - 0.10
    r = L.outer_d / 2.0
    yoke.join(
        xcyl(0.75, shoulder, L.knuckle_face - 0.17 + 0.02, segments=28),
        xcyl(nb["bore"] / 2.0, L.knuckle_face - 0.2, L.spindle_face + 0.2, segments=28),
        xcyl(r - 0.02, L.spindle_face + 0.15, spline0 + 0.05, segments=24),
        gears.spline(L.outer_d, L.lock_ring_x - 0.04 - spline0, L.outer_splines).rot("y", 90).move(spline0, 0.0, 0.0),
        xcyl(r - 0.09, L.lock_ring_x - 0.05, L.lock_ring_x + 0.05, segments=20),
        xcyl(r - 0.01, L.lock_ring_x + 0.04, L.shaft_tip, segments=24, chamfer=0.04),
    )
    return yoke


def inner_shaft(L, name):
    """Inner axle shaft from its splined end to its yoke. Wheel-end frame (drawn for the left, mirrored for the right)."""
    j = -L.j
    x0 = j - L.inner_len[name]
    if name == "lh":
        count, dia, spline_len, plain = L.inner_splines, L.inner_d, 2.1, 1.0  # into the differential side gear
    else:
        count, dia, spline_len, plain = L.slip_splines, L.slip_d, 4.9, 2.3  # into the slip yoke; the boot clamps behind the splines
    yoke = joints.yoke(L.joint_span, L.joint_cap_d, L.yoke_depth, 0.86, 0.55, ear_w=L.joint_cap_d * 1.5).rot("z", 90).rot("y", 90).move(j, 0.0, 0.0)
    hub_end = j - L.yoke_depth - 0.55
    body_r, neck_r = L.inner_d / 2.0, L.neck_d / 2.0
    yoke.join(
        gears.spline(dia, spline_len, count).rot("y", 90).move(x0, 0.0, 0.0),
        xcyl(body_r, x0 + spline_len - 0.05, x0 + spline_len + plain, segments=24),
        Solid.revolve([(body_r, x0 + spline_len + plain - 0.05), (neck_r, x0 + spline_len + plain + 0.6), (neck_r, hub_end - 2.2), (body_r, hub_end - 1.5), (body_r, hub_end + 0.05)], 24).rot("y", 90),
    )
    return yoke


def axle_shaft(L, name):
    """Inner shaft, outer joint and outer shaft as they sit, wheels straight ahead."""
    cross = joints.cross(L.joint_span, L.joint_cap_d).rot("y", 90).move(-L.j, 0.0, 0.0)
    return inner_shaft(L, name).join(cross, outer_shaft(L))


def hub_body(L):
    """Locking hub body: the splined ring that drives the wheel hub, and the splined sleeve on the axle shaft inside it. Along Z."""
    z0, z1 = L.body_x
    ring = gears.spline(2.0 * L.barrel_bore - 0.02, z1 - z0, 30, depth=0.07).move(0.0, 0.0, z0)
    cuts = [Solid.cyl(1.06, z0 - 0.1, z1 + 0.1, 40)]
    for x, y in bolt_circle(6, L.cap_screw_r, 90.0):
        cuts.append(Solid.cyl(0.085, z1 - 0.45, z1 + 0.1, 8).move(x, y, 0.0))
    ring.cut(*cuts)
    sleeve = gears.spur(20, 0.94, z1 - z0 - 0.1, 0.12).move(0.0, 0.0, z0 + 0.05)
    sleeve.cut(Solid.cyl(L.outer_d / 2.0 + 0.012, z0 - 0.1, z1 + 0.1, 24))
    # the sliding clutch ring between them, and the back plate that keeps it in
    ring.join(sleeve, Solid.tube(1.07, 0.96, z0 + 0.2, z0 + 0.75, 40), Solid.tube(1.07, 0.80, z0, z0 + 0.08, 40))
    return ring


def hub_cap(L):
    """Locking hub cap with its dial. Along Z; it seats on the end of the hub barrel."""
    zo = L.hub_out
    zs = L.lock_ring_x + 0.10
    cap = Solid.revolve(
        [
            (0.85, zs),
            (L.barrel_bore - 0.02, zs),
            (L.barrel_bore - 0.02, zo),
            (1.85, zo),
            (1.85, zo + 0.47),
            (1.77, zo + 0.55),
            (1.05, zo + 0.55),
            (1.0, zo + 0.69),
            (0.0, zo + 0.69),
            (0.0, zo + 0.38),
            (0.85, zo + 0.38),
        ],
        48,
        closed=True,
    )
    cuts = []
    for x, y in bolt_circle(6, L.cap_screw_r, 90.0):
        cuts.append(Solid.cyl(0.19, zo + 0.30, zo + 0.7, 12).move(x, y, 0.0))
        cuts.append(Solid.cyl(0.105, zs - 0.1, zo + 0.35, 8).move(x, y, 0.0))
    cap.cut(*cuts)
    # the dial's grip, drawn in the FREE position
    cap.join(Solid.block(-0.82, 0.82, -0.15, 0.15, zo + 0.68, zo + 0.86, chamfer=0.04).rot("z", 30.0))
    return cap


def build(b, L):
    W = L.wheels
    ob, ib, sl = L.outer_bearing, L.inner_bearing, L.hub_seal
    rotor_mesh = hub_rotor(L).mesh("faxle_hub_rotor")
    spindle_mesh = spindle(L).mesh("faxle_spindle")
    stack_mesh = seal_stack().mesh("faxle_shaft_seal_stack")
    body_mesh = hub_body(L).mesh("faxle_hub_body")
    cap_mesh = hub_cap(L).mesh("faxle_hub_cap")
    outer_mesh = bearings.tapered(ob["bore"], ob["od"], ob["w"], rollers=18).mesh("faxle_outer_bearing")
    inner_mesh = bearings.tapered(ib["bore"], ib["od"], ib["w"], rollers=20).mesh("faxle_inner_bearing")
    seal_mesh = bearings.seal(sl["od"], sl["bore"], sl["w"]).mesh("faxle_grease_seal")
    lock_ring = bearings.snap_ring(2.0 * L.barrel_bore, 0.09).mesh("faxle_lock_ring")
    shaft_ring = bearings.snap_ring(L.outer_d - 0.10, 0.07).mesh("faxle_shaft_snap_ring")
    lug_nut = wheels.lug_nut_mesh("1/2", DRAWN["lug_nut_hex"])
    spindle_nut = fasteners.nut_mesh("3/8")  # 3/8-24 self-locking nuts in the parts catalog: a plain hex outside, no washer
    bearing_nut = hardware.big_nut_mesh("wheel_bearing_nut", "wheel_bearing_nut", L.nut_hex, L.nut_h, 2.0 * L.spindle_thread_r)
    cap_screw = hardware.socket_screw_mesh(*DRAWN["hub_cap_screw"])

    for name in ("lh", "rh"):
        sd = L.side(name)
        word = "Left" if name == "lh" else "Right"
        pre = f"faxle.{name}"
        out = sd.d(1.0)
        place = outboard(sd)

        b.part(f"{pre}.spindle", spindle_mesh, at=sd.p(0.0), **place)
        b.part(f"{pre}.splash_shield", sd.solid(splash_shield(L)))
        b.fasteners(
            f"{pre}.spindle.nut",
            f"{word} spindle nut",
            spindle_nut,
            [(sd.p(L.spindle_face, sd.sign * y, z), out) for y, z in stud_points(L.stud_count, L.stud_circle_r, L.stud_first)],
        )
        b.part(f"{pre}.axle_shaft", sd.solid(axle_shaft(L, name)), origin=sd.p(-L.j))
        b.part(f"{pre}.shaft_seal_stack", stack_mesh, at=sd.p(-L.j + L.yoke_depth), **place)

        b.part(f"{pre}.grease_seal", seal_mesh, at=sd.p(L.seal_x), **place)
        # the inner bearing's large end faces the spindle's shoulder; the outer bearing's faces the adjusting nut
        b.part(f"{pre}.inner_bearing", inner_mesh, at=sd.p(L.inner_brg_x), **place)
        b.part(f"{pre}.hub_rotor", rotor_mesh, at=sd.p(0.0), **place)
        b.part(f"{pre}.outer_bearing", outer_mesh, at=sd.p(L.outer_brg_x), aim=sd.d(-1.0))
        b.fasteners(f"{pre}.hub_rotor.bearing_nut", f"{word} wheel bearing adjusting nut", bearing_nut, [(sd.p(L.nut_x), out)])

        b.part(f"{pre}.hub_body", body_mesh, at=sd.p(0.0), **place)
        b.part(f"{pre}.lock_ring", lock_ring, at=sd.p(L.lock_ring_x), **place)
        b.part(f"{pre}.shaft_snap_ring", shaft_ring, at=sd.p(L.lock_ring_x), **place)
        b.part(f"{pre}.hub_cap", cap_mesh, at=sd.p(0.0), **place)
        seat = L.hub_out + 0.30
        b.fasteners(
            f"{pre}.hub_cap.screw",
            f"{word} hub cap screw",
            cap_screw,
            [(sd.p(seat, sd.sign * y, z), out) for y, z in stud_points(6, L.cap_screw_r, 0.0)],
        )

        # the shared wheel mesh has the outer face of its mounting pad at z = 0, so the pad's thickness goes behind it
        b.part(f"{pre}.wheel", W.mesh(), at=sd.p(W.disc_t), material=W.materials, **place)
        r = W.bolt_circle / 2.0
        # numbered clockwise from the top stud, seen from outboard
        b.fasteners(
            f"{pre}.wheel.lug_nut",
            f"{word} front wheel lug nut",
            lug_nut,
            [(sd.p(W.disc_t, sd.sign * y, z), out) for y, z in stud_points(W.studs, r, 0.0)],
        )
