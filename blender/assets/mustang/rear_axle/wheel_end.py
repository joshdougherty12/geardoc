"""Axle shafts with their bearings and seals, brake drums, wheels and lug nuts.

Drawn for the left with X measured out from the middle of the car, and mirrored for the right.
"""

import math

from f150 import fasteners
from f150.shapes import xcyl, xprism
from f150.solid import Solid, circle, hull2d

from ...common import bearings, gears, kit
from .shapes9 import xrev

TAU = math.tau

# Ford's manual has three push nuts to a drum without saying which studs carry them; these are the ones drawn,
# counted clockwise from the top stud.
PUSH_NUT_STUDS = (0, 2, 3)


def axle_shaft(L, name):
    fx, ft = L.flange_x, L.flange_t
    inner = fx - L.shaft_len[name]
    j = L.brg["bore"] / 2.0
    shoulder = L.brg_x + L.brg["w"] / 2.0  # the bearing is pressed up to here
    sp1 = inner + L.spline_len
    solid = xrev(
        [(L.spline_r - 0.05, inner + 0.08), (L.spline_r - 0.04, sp1), (L.shaft_r, sp1 + 0.4), (L.shaft_r, 25.2), (j, 25.75), (j, shoulder), (0.98, shoulder), (1.02, shoulder + 0.3), (1.30, fx - ft - 0.30), (1.75, fx - ft), (L.flange_r - 0.05, fx - ft), (L.flange_r, fx - ft + 0.05), (L.flange_r, fx - 0.05), (L.flange_r - 0.05, fx), (L.pilot_r, fx), (L.pilot_r, fx + L.pilot_h - 0.08), (L.pilot_r - 0.10, fx + L.pilot_h), (0.45, fx + L.pilot_h), (0.30, fx + L.pilot_h - 0.12)],
        32,
    )
    # the hole a socket goes through to the retainer nuts: on the stud circle, midway between two studs
    r = L.wheel.lug_r
    a = math.radians(36.0)
    solid.cut(xcyl(L.access_d / 2.0, fx - 1.2, fx + 0.5, r * math.sin(a), r * math.cos(a), 18))
    solid.join(gears.spline(2.0 * L.spline_r, L.spline_len, L.splines).rot("y", 90).move(inner, 0.0, 0.0))
    for x, y in L.wheel.lug_points():
        solid.join(xcyl(L.wheel.stud_d / 2.0, fx - 0.02, fx + L.stud_show, x, y, 10, chamfer=0.05))
        solid.join(xcyl(0.36, fx - ft - 0.12, fx - ft + 0.01, x, y, 10))
    return solid


def push_nut(L):
    """Pressed spring nut: a thin dished ring with teeth that bite the stud. Seat at z = 0, stud along +Z."""

    def build():
        r = L.wheel.stud_d / 2.0
        ring = Solid.revolve([(r + 0.02, 0.06), (r + 0.11, 0.0), (0.46, 0.0), (0.46, 0.035), (r + 0.12, 0.035), (r + 0.02, 0.09)], 16, closed=True)
        return ring.cut(*[Solid.block(r - 0.05, r + 0.16, -0.035, 0.035, -0.05, 0.15).rot("z", 90.0 * k) for k in range(4)])

    return kit.custom_mesh(("raxle9_push_nut",), "raxle9_push_nut", build, "zinc_plated")


def drum(L):
    """Brake drum along Z: its outer face (which the wheel sits on) at z = 0, the open side toward -Z."""
    web = L.drum_web
    z_open = L.drum_lip_x - L.wheel_x
    surf = z_open + 0.20  # where the braking surface starts, inside the lip
    surf_end = surf + L.surface_w
    ri, ro, lip = L.drum_r, L.drum_out_r, L.drum_lip_r
    groove = z_open + 0.62
    profile = [
        (L.pilot_r + 0.01, -web),
        (L.pilot_r + 0.01, 0.0),
        (4.55, 0.0),
        (ro - 0.16, -0.20),
        (ro, -0.46),
        (ro, groove + 0.07),
        (ro - 0.09, groove + 0.05),
        (ro - 0.09, groove - 0.05),
        (ro, groove - 0.07),
        (ro + 0.02, z_open + 0.44),
        (lip - 0.04, z_open + 0.40),
        (lip, z_open + 0.34),
        (lip, z_open),
        (L.plate_r + 0.05, z_open),
        (L.plate_r + 0.05, surf - 0.02),
        (ri + 0.04, surf - 0.02),
        (ri, surf + 0.02),
        (ri, surf_end),
        (ri - 0.12, -web - 0.06),
        (4.50, -web),
    ]
    solid = Solid.revolve(profile, 44, closed=True)
    return solid.cut(*[Solid.cyl(0.275, -1.0, 0.5, 10).move(x, y, 0.0) for x, y in L.wheel.lug_points()])


def retainer_plate(L):
    """Plate over the bearing, between the brake's backing plate and the axle flange."""
    x0, t = L.ret_plate_x, L.ret_plate_t
    plate = xprism(_plate_outline(L), x0, x0 + t)
    # its inner rim reaches in through the backing plate's hole to bear on the bearing
    plate.fuse(xrev([(1.06, x0 + 0.1), (1.06, L.brg_x + L.brg["w"] / 2.0 + 0.005), (L.plate_bore_r - 0.03, L.brg_x + L.brg["w"] / 2.0 + 0.005), (L.plate_bore_r - 0.03, x0 + 0.1)], 32, closed=True))
    cuts = [xcyl(1.06, x0 - 1.0, x0 + 1.0, segments=28)]
    cuts += [xcyl(0.205, x0 - 1.0, x0 + 1.0, y, z, 10) for y in (-L.bolt_y, L.bolt_y) for z in (-L.bolt_z, L.bolt_z)]
    return plate.cut(*cuts)


def _plate_outline(L):
    cloud = circle(1.62, 32)
    for y in (-L.bolt_y, L.bolt_y):
        for z in (-L.bolt_z, L.bolt_z):
            cloud += circle(0.42, 16, centre=(y, z))
    return hull2d(cloud)


def build(b, L):
    W = L.wheel
    drum_mesh = drum(L).mesh("raxle9_drum")
    bearing = bearings.needle(L.brg["od"], L.brg["bore"] + 0.16, L.brg["w"])
    bearing.join(Solid.tube(L.brg["bore"] / 2.0 + 0.10, L.brg["bore"] / 2.0, -L.brg["w"] / 2.0, L.brg["w"] / 2.0, 28))
    bearing_mesh = bearing.mesh("raxle9_wheel_bearing")
    seal_mesh = bearings.seal(L.axle_seal_od, 1.30, 0.42).mesh("raxle9_axle_seal")
    nut38 = fasteners.hex_nut_mesh("3/8")
    push = push_nut(L)
    for name in ("lh", "rh"):
        sd = L.side(name)
        s = sd.sign
        word = "Left" if name == "lh" else "Right"
        out = sd.d(1.0)
        spin = 90.0 * s
        pre = f"raxle.{name}"
        b.part(f"{pre}.axle_shaft", sd.solid(axle_shaft(L, name)), origin=sd.p(L.flange_x))
        b.part(f"{pre}.bearing_retainer", sd.solid(retainer_plate(L)), origin=sd.p(L.ret_plate_x))
        seat = L.ret_plate_x + L.ret_plate_t
        # numbered clockwise from the upper front one, seen from outboard on the left
        spots = [(-L.bolt_y, L.bolt_z), (L.bolt_y, L.bolt_z), (L.bolt_y, -L.bolt_z), (-L.bolt_y, -L.bolt_z)]
        b.fasteners(f"{pre}.bearing_retainer.nut", f"{word} axle bearing retainer nut", nut38, [(sd.p(seat, y, z), out) for y, z in spots])
        b.part(f"{pre}.wheel_bearing", bearing_mesh, at=sd.p(L.brg_x), aim=out)
        ring = xrev([(L.brg["bore"] / 2.0, L.ring_x - 0.19), (L.ring_od / 2.0, L.ring_x - 0.19), (L.ring_od / 2.0, L.ring_x + 0.19), (L.brg["bore"] / 2.0, L.ring_x + 0.19)], 28, closed=True)
        b.part(f"{pre}.bearing_ring", sd.solid(ring), origin=sd.p(L.ring_x))
        b.part(f"{pre}.axle_seal", seal_mesh, at=sd.p(L.seal_x), aim=sd.d(-1.0))

        face = sd.p(L.wheel_x)
        b.part(f"{pre}.drum", drum_mesh, at=face, aim=out, spin=spin)
        b.fasteners(f"{pre}.drum.retainer", f"{word} drum push nut", push, [(sd.p(L.wheel_x, s * W.lug_points()[i][0], W.lug_points()[i][1]), out) for i in PUSH_NUT_STUDS])
        W.fit(b, f"{pre}.wheel", name, face, f"{word} rear wheel lug nut")
