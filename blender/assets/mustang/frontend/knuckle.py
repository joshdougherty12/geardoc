"""Spindles and steering arms, splash shields, hubs with their rotors, wheel bearings, grease caps and wheels."""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import bolt_circle, cyl_between, xcyl, xprism, ycyl, zprism
from f150.solid import Solid, circle, lugs, rrect

from ...common import bearings, kit
from . import forms

TAU = math.tau

# Sizes the sources do not print, drawn at these sizes.
DRAWN = {
    "joint_nut": "9/16",
    "shield_bolt": ("5/16", 0.5),
}

VANES = 36


# ---- hub and rotor ----------------------------------------------------------------------------


def _hub_rotor(L):
    """Hub, rotor and five studs in one casting, in place on the left."""
    x, ft, fr = L.wheel_x, L.flange_t, L.flange_r
    ob, ib = L.outer_brg, L.inner_brg
    ro, ri, p = L.rotor_r, L.rotor_ri, L.rotor_plate
    r_o, r_i = ob["od"] / 2.0, ib["od"] / 2.0
    ob_in = ob["x"] - ob["w"] / 2.0 - 0.02
    ib_out = ib["x"] + ib["w"] / 2.0 + 0.02
    seal_in = L.hub_in + L.seal_w
    hat = fr - 0.30
    body = forms.xrev(
        [
            (L.seal_od / 2.0, L.hub_in),
            (L.hub_in_r, L.hub_in),
            (L.hub_in_r, 27.5),
            (1.40, 28.0),
            (1.40, x - ft - 0.35),
            (1.62, x - ft - 0.10),
            (hat - 0.25, x - ft - 0.10),
            (hat, x - ft - 0.35),
            (hat, L.rotor_out - p),
            (ro, L.rotor_out - p),
            (ro, L.rotor_out),
            (ri, L.rotor_out),
            (ri, L.rotor_out - 0.03),
            (fr + 0.12, L.rotor_out - 0.03),
            (fr, L.rotor_out + 0.10),
            (fr, x - 0.06),
            (fr - 0.06, x),
            (L.barrel_r + 0.06, x),
            (L.barrel_r, x + 0.06),
            (L.barrel_r, L.hub_out - 0.05),
            (L.barrel_r - 0.05, L.hub_out),
            (0.99, L.hub_out),
            (0.99, L.hub_out - 0.06),
            (r_o, L.hub_out - 0.06),
            (r_o, ob_in),
            (0.72, ob_in),
            (0.72, ib_out),
            (r_i, ib_out),
            (r_i, seal_in),
            (L.seal_od / 2.0, seal_in),
        ],
        44,
        closed=True,
    )
    body.join(forms.xrev([(ri - 0.22, L.rotor_in), (ro, L.rotor_in), (ro, L.rotor_in + p), (ri - 0.22, L.rotor_in + p)], 44, closed=True))
    slot0, slot1 = L.rotor_in + p - 0.01, L.rotor_out - p + 0.01
    for k in range(VANES):
        vane = Solid.block(slot0, slot1, ri - 0.20, ro - 0.05, -0.08, 0.08)
        body.join(vane.rot("x", 360.0 * k / VANES))
    for dy, dz in L.wheel.lug_points():
        body.join(xcyl(L.wheel.stud_d / 2.0, x - 0.02, x + L.stud_show, dy, dz, 12, chamfer=0.05))
        body.join(xcyl(0.36, x - ft - 0.20, x - ft - 0.09, dy, dz, 12))
    return body


def _cone(brg):
    """Bearing cone with its rollers and cage, along Z: the rollers' big ends toward -Z."""
    ri, ro, h, w = brg["bore"] / 2.0, brg["od"] / 2.0, brg["w"] / 2.0, brg["w"]
    wall = ro - ri
    solid = Solid.revolve(
        [(ri, -h), (ri + wall * 0.46, -h), (ri + wall * 0.46, -h + w * 0.15), (ri + wall * 0.32, -h + w * 0.18), (ri + wall * 0.15, h * 0.84), (ri + wall * 0.24, h * 0.84), (ri + wall * 0.24, h), (ri, h)],
        20,
        closed=True,
    )
    count = 13
    r_big, r_small = wall * 0.19, wall * 0.15
    c_big, c_small = ri + wall * 0.53, ri + wall * 0.36
    for k in range(count):
        a = TAU * k / count
        p0 = Vector((c_big * math.cos(a), c_big * math.sin(a), -h + w * 0.21))
        p1 = Vector((c_small * math.cos(a), c_small * math.sin(a), h * 0.76))
        solid.join(Solid.cyl(r_big, 0.0, (p1 - p0).length, 6, top_radius=r_small).aim(p1 - p0, p0))
    return solid


def _cup(brg):
    """Bearing cup along Z, its wide mouth toward -Z."""
    ri, ro, h, w = brg["bore"] / 2.0, brg["od"] / 2.0, brg["w"] / 2.0, brg["w"]
    wall = ro - ri
    return Solid.revolve([(ro, -h * 0.72), (ro, h), (ri + wall * 0.54, h), (ri + wall * 0.76, -h * 0.72)], 24, closed=True)


def _nut_lock():
    """Stamped slotted cap that goes over the adjusting nut: seat side at z = 0, open toward -Z."""
    lock = Solid.revolve([(0.36, 0.0), (0.66, 0.0), (0.72, -0.05), (0.72, -0.30), (0.67, -0.30), (0.67, -0.07), (0.36, -0.05)], 24, closed=True)
    for k in range(8):
        lock.join(Solid.block(0.40, 0.64, -0.10, 0.10, -0.02, 0.16).rot("z", 45.0 * k + 22.5))
    return lock


def _grease_cap(L):
    x0, x1, r = L.hub_out, L.cap_x, L.cap_r - 0.05
    return forms.xrev(
        [(0.98, x0 - 0.14), (0.98, x0), (L.cap_r + 0.06, x0 + 0.005), (L.cap_r + 0.06, x0 + 0.06), (r, x0 + 0.09), (r - 0.04, x1 - 0.22), (r - 0.14, x1 - 0.08), (r - 0.32, x1), (0.0, x1)],
        32,
    )


# ---- spindle ------------------------------------------------------------------------------------


def _spindle(L):
    """Stub, upright with an eye top and bottom, steering arm: one forging."""
    f = L.spindle_face
    ib, ob = L.inner_brg, L.outer_brg
    ri, ro = ib["bore"] / 2.0, ob["bore"] / 2.0
    sh = L.shoulder_x
    stub = forms.xrev(
        [
            (0.0, 25.2),
            (1.6, 25.2),
            (2.40, 25.62),
            (2.40, f),
            (1.35, f),
            (1.10, f + 0.10),
            (L.seal_land_r, f + 0.22),
            (L.seal_land_r, sh),
            (ri, sh),
            (ri, ib["x"] + ib["w"] / 2.0 + 0.05),
            (ri - 0.06, ib["x"] + ib["w"] / 2.0 + 0.25),
            (ro + 0.06, ob["x"] - ob["w"] / 2.0 - 0.3),
            (ro, ob["x"] - ob["w"] / 2.0),
            (ro, L.tip_x - 0.06),
            (ro - 0.06, L.tip_x),
            (0.0, L.tip_x),
        ],
        36,
    )
    # upright: (z, middle x, width in x, depth in y)
    rows = [(-3.92, 25.22, 1.35, 1.40), (-3.5, 25.42, 1.15, 1.45), (-2.6, 25.48, 1.0, 1.55), (-1.4, 25.40, 1.05, 2.1), (0.0, 25.35, 1.2, 2.6), (1.4, 25.38, 1.10, 2.1), (2.6, 25.38, 1.05, 1.55), (3.5, 25.30, 1.20, 1.45), (4.3, 24.98, 1.35, 1.40), (4.6, 24.85, 1.20, 1.25)]
    upright = Solid.stack([(z, rrect(w, d, 0.30, 3, centre=(x, 0.0))) for z, x, w, d in rows])
    eyes = []
    for z0, z1 in (L.eye_up, L.eye_lo):
        p0, p1 = L.kp(z0), L.kp(z1)
        eyes.append(cyl_between(p0, p1, 0.78, 28, chamfer=0.06))
        mid = (z0 + z1) / 2.0
        eyes.append(zprism(lugs([(L.kp(mid).x, 0.0, 0.66), (25.1, 0.0, 0.66)], 0.6, 6), mid - 0.33, mid + 0.33))
    # steering arm: back, in and a little down to the tie rod's stud
    t = L.tie_out
    eye_z = t.z + 0.95
    path = [((25.50, -0.2, -0.75), 0.80, 1.3), ((25.28, 1.6, -0.85), 0.90, 1.15), ((24.75, 3.3, -1.1), 0.78, 0.92), ((24.0, 5.0, eye_z + 0.02), 0.72, 0.85), ((t.x + 0.05, t.y - 0.2, eye_z), 0.66, 0.85)]
    rings = []
    for (x, y, z), h, w in path:
        rings.append([(x + px, y, z + pz) for px, pz in rrect(w, h, 0.26, 3)])
    arm = Solid.loft(rings)
    eye = Solid.cyl(0.62, eye_z - 0.36, eye_z + 0.36, 24, chamfer=0.05).move(t.x, t.y, 0.0)
    # the ear the lower caliper bolt goes through
    by = L.low_bolt_y
    ear = xprism(lugs([(by, 0.0, 0.55), (1.2, 0.0, 1.0)], 0.5, 8), 25.5, L.plate_x - L.plate_t / 2.0)
    upright.fuse(stub, *eyes, arm, eye, ear)
    ux, uz = L.up_bolt
    upright.cut(ycyl(0.26, -3.0, 3.0, ux, uz, 14), xcyl(0.24, 25.0, 27.0, by, 0.0, 14))
    for z0, z1 in (L.eye_up, L.eye_lo):
        upright.cut(cyl_between(L.kp(z0 - 0.3), L.kp(z1 + 0.3), 0.29, 16))
    return upright


def _shield_bolts(L):
    return [(L.shield_bolt_r * math.cos(math.radians(a)), L.shield_bolt_r * math.sin(math.radians(a))) for a in (90.0, 210.0, 330.0)]


def _shield(L):
    """Dished splash shield, cut away at the upper rear for the caliper."""
    x0, x1, t, r = L.spindle_face + L.gasket_t, L.shield_x, L.shield_t, L.shield_r
    shield = forms.xrev(
        [(1.36, x0), (2.5, x0), (3.0, x1 - t), (r - 0.12, x1 - t), (r, x1 + 0.10), (r - 0.07, x1 + 0.12), (r - 0.16, x1), (2.96, x1), (2.46, x0 + t), (1.36, x0 + t)],
        44,
        closed=True,
    )
    gap = [L.yz(t_, r_) for t_, r_ in ((-4.35, 1.75), (-1.0, 1.50), (1.1, 1.62), (4.35, 1.75), (4.35, 8.0), (-4.35, 8.0))]
    gap = gap[::-1] if _area(gap) < 0.0 else gap
    ear = circle(0.85, 20, centre=(L.low_bolt_y, 0.0))
    shield.cut(xprism(gap, x0 - 1.0, x1 + 1.0))
    shield.cut(xprism(ear, x0 - 1.0, x1 + 1.0))
    return shield


def _area(points):
    return 0.5 * sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(points, points[1:] + points[:1]))


def build(b, L):
    castle = forms.castle_nut(DRAWN["joint_nut"], 0.80)
    ob, ib = L.outer_brg, L.inner_brg
    cone_o, cup_o = _cone(ob).mesh("fe_outer_cone"), _cup(ob).mesh("fe_outer_cup")
    cone_i, cup_i = _cone(ib).mesh("fe_inner_cone"), _cup(ib).mesh("fe_inner_cup")
    seal = bearings.seal(L.seal_od, 2.0 * L.seal_land_r, L.seal_w).mesh("fe_hub_seal")
    washer = Solid.tube(0.72, 0.385, 0.0, 0.12, 24)
    washer.join(Solid.block(-0.09, 0.09, -0.40, -0.32, 0.0, 0.12))
    washer = washer.mesh("fe_spindle_washer")
    lock = _nut_lock().mesh("fe_nut_lock")
    for name, word in L.sides:
        sd, pre = L.side(name), f"faxle.{name}"
        s, out, inward = sd.sign, sd.d(1.0), sd.d(-1.0)
        hub = _hub_rotor(L)
        b.part(f"{pre}.hub_rotor", sd.solid(hub), origin=(s * L.wheel_x, 0.0, 0.0))
        b.fasteners(f"{pre}.hub_rotor.bearing_nut", f"{word} wheel bearing nut", fasteners.nut_mesh("3/4", "hex", L.nut_hex, 0.40), [(sd.p(L.nut_x), out)])
        b.part(f"{pre}.outer_bearing", cone_o, at=sd.p(ob["x"]), aim=inward)
        b.part(f"{pre}.outer_cup", cup_o, at=sd.p(ob["x"]), aim=inward)
        b.part(f"{pre}.inner_bearing", cone_i, at=sd.p(ib["x"]), aim=out)
        b.part(f"{pre}.inner_cup", cup_i, at=sd.p(ib["x"]), aim=out)
        b.part(f"{pre}.grease_seal", seal, at=sd.p(L.hub_in + L.seal_w / 2.0), aim=out)
        b.part(f"{pre}.spindle_washer", washer, at=sd.p(L.nut_x - 0.12), aim=out)
        b.part(f"{pre}.nut_lock", lock, at=sd.p(L.nut_x + 0.43), aim=out)
        pin = Solid.cyl(0.05, -0.50, 0.52, 8).join(Solid.torus(0.085, 0.045, 10, 6).rot("x", 90).move(0.0, 0.0, 0.58))
        for e in (-1.0, 1.0):
            pin.join(Solid.pipe([(0.0, 0.0, -0.46), (0.02, e * 0.04, -0.56), (0.0, e * 0.26, -0.62)], 0.035, 6))
        b.part(f"{pre}.spindle_cotter", pin, at=sd.p(L.nut_x + 0.53), aim=(0.0, 0.0, 1.0))
        b.part(f"{pre}.grease_cap", sd.solid(_grease_cap(L)), origin=sd.p(L.hub_out))

        b.part(f"{pre}.spindle", sd.solid(_spindle(L)), origin=sd.p(*L.kp(0.0)))
        up, lo = L.kp(L.eye_up[0]), L.kp(L.eye_lo[1])
        b.fasteners(f"{pre}.spindle.upper_ball_joint_nut", f"{word} upper ball joint nut", castle, [(sd.p(*up), sd.d(*(-L.kingpin)))])
        b.fasteners(f"{pre}.spindle.lower_ball_joint_nut", f"{word} lower ball joint nut", castle, [(sd.p(*lo), sd.d(*L.kingpin))])
        f = L.spindle_face
        gasket = forms.xrev([(1.36, f), (2.40, f), (2.40, f + L.gasket_t), (1.36, f + L.gasket_t)], 28, closed=True)
        b.part(f"{pre}.shield_gasket", sd.solid(gasket))
        b.part(f"{pre}.splash_shield", sd.solid(_shield(L)))
        b.fasteners(f"{pre}.splash_shield.bolt", f"{word} splash shield bolt", fasteners.bolt_mesh(*DRAWN["shield_bolt"], finish="zinc_plated"), [(sd.p(f + L.gasket_t + L.shield_t, y, z), out) for y, z in _shield_bolts(L)])
        L.wheel.fit(b, f"{pre}.wheel", name, (s * L.wheel_x, 0.0, 0.0), f"{word} front wheel lug nut")
