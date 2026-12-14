"""Differential case and gears, side bearings and caps, and the drive pinion with its bearings and flange."""

import math

from f150 import fasteners
from f150.shapes import bolt_circle, xcyl, xprism, ycyl, ytube
from f150.solid import Solid, arc

from ..common import bearings, gears, joints

DRAWN = {
    "lock_bolt": ("5/16", 1.25),
}


def case(L):
    r_hub = L.side_bearing["bore"] / 2.0
    x0, x1 = L.case_x
    lh_end = L.side_bearing_x["lh"] + L.side_bearing["w"] / 2.0 + 0.03
    rh_end = L.side_bearing_x["rh"] - L.side_bearing["w"] / 2.0 - 0.03
    flange0, flange1 = L.ring_back_x, L.ring_back_x + L.case_flange_t
    gb = L.side_gear_back
    cr = L.case_cavity_r
    outer = [
        (0.72, rh_end),
        (r_hub, rh_end),
        (r_hub, x0 - 0.30),
        (1.15, x0 - 0.30),
        (1.15, x0),
        (1.9, x0),
        (L.case_r, x0 + 0.7),
        (L.case_r, flange0),
        (L.case_flange_r, flange0),
        (L.case_flange_r, flange1),
        (1.15, flange1),
        (1.15, flange1 + 0.22),
        (r_hub, flange1 + 0.22),
        (r_hub, lh_end),
        (0.72, lh_end),
    ]
    inner = [(0.72, gb + 0.45), (1.05, gb + 0.45), (1.05, gb), (cr, gb), (cr, -gb), (1.05, -gb), (1.05, -gb - 0.45), (0.72, -gb - 0.45)]
    solid = Solid.revolve(outer + inner, 48, closed=True).rot("y", 90)
    cuts = []
    # two windows, front and rear
    for sy in (-1.0, 1.0):
        cuts.append(Solid.block(-1.35, 1.35, sy * 1.2, sy * 4.0, -1.5, 1.5, chamfer=0.3))
    # the differential pinion shaft's bore and its lock bolt
    cuts.append(Solid.cyl(L.pin_d / 2.0, -4.0, 4.0, 20))
    cuts.append(ycyl(0.34, L.lock_bolt_seat_y, 3.0, 0.0, L.lock_bolt_z, 14))
    cuts.append(ycyl(0.17, -1.2, L.lock_bolt_seat_y + 0.1, 0.0, L.lock_bolt_z, 10))
    # ring gear bolt holes
    for y, z in bolt_circle(10, L.ring_bolt_circle / 2.0, 18.0):
        cuts.append(xcyl(0.235, flange0 - 0.1, flange1 + 0.1, y, z, 12))
    solid.cut(*cuts)
    return solid.move(L.diff_x, 0.0, 0.0)


def ring_gear(L):
    depth = L.ring_back_x - L.ring_root_x
    rise = (L.ring_r - L.ring_inner_r) / (L.ring_teeth / L.pinion_teeth)
    gear = gears.crown_gear(L.ring_teeth, L.ring_r, L.ring_inner_r, depth, depth + rise, L.ring_tooth_h, bore_r=L.case_r + 0.01, spiral_deg=24.0)
    holes = [Solid.cyl(0.2, -0.1, 0.72, 10).move(y, z, 0.0) for y, z in bolt_circle(10, L.ring_bolt_circle / 2.0, 18.0)]
    gear.cut(*holes)
    # local +Z (the teeth) points to the truck's right, toward the pinion
    return gear.rot("y", -90).move(L.diff_x + L.ring_back_x, 0.0, 0.0)


def side_gear(L):
    """Side gear with its thrust washer, back (thrust) face at z = 0 and teeth toward +Z."""
    gear = gears.crown_gear(16, L.side_gear_r, 0.95, 0.50, 0.92, 0.30, bore_r=0.67)
    gear.join(Solid.tube(1.0, 0.67, -0.42, 0.02, 32))
    gear.join(Solid.tube(L.side_gear_r - 0.1, 1.02, -0.045, 0.0, 32))
    return gear


def spider_gear(L):
    """Differential pinion gear with its thrust washer: large end at z = 0, small end toward +Z."""
    z_small, z_big = L.spider_z
    r_small, r_big = L.spider_r
    gear = gears.cone_gear(10, r_big, r_small, z_big - z_small, 0.30)
    gear.cut(Solid.cyl(L.pin_d / 2.0 + 0.005, -1.0, 3.0, 20))
    gear.join(Solid.tube(r_big - 0.08, L.pin_d / 2.0 + 0.02, -0.05, 0.0, 28))
    return gear


def bearing_cap(L, outboard):
    """Side bearing cap drawn round the bearing centre; ``outboard`` is +1 or -1 (which way the cast triangle points)."""
    cup_r = L.side_bearing["od"] / 2.0
    half = L.cap_w / 2.0
    ear_y, ear_z = L.cap_bolt_y, 2.50
    outline = [(0.0, -ear_z), (ear_y, -ear_z), (ear_y, -1.50)] + arc(2.02, -47.0, 47.0, 14) + [(ear_y, 1.50), (ear_y, ear_z), (0.0, ear_z)]
    cap = xprism(outline, -half, half)
    cuts = [xcyl(cup_r, -half - 0.1, half + 0.1, segments=40)]
    for z in (-L.cap_bolt_z, L.cap_bolt_z):
        cuts.append(ycyl(0.27, -0.1, ear_y + 0.1, 0.0, z, 12))
    cap.cut(*cuts)
    cap.bevel(0.04, 60.0)
    cap.join(_triangle(outboard))
    return cap


def _triangle(outboard):
    """The cast triangle on the crown of a cap, pointing outboard."""
    pts = [(-0.22 * outboard, -0.2), (0.26 * outboard, 0.0), (-0.22 * outboard, 0.2)]
    if outboard < 0:
        pts.reverse()
    # outline in (X, Z), raised a little toward +Y on the cap's crown
    from f150.shapes import yprism

    return yprism(pts, 2.0, 2.05)


def drive_pinion(L):
    """Pinion head and shaft, drawn in place."""
    dx, pz = L.diff_x, L.pinion_z
    y_big, y_small = L.pinion_head
    r_big, r_small = L.pinion_head_r
    head = gears.cone_gear(L.pinion_teeth, r_big, r_small, y_small - y_big, 0.42, spiral_deg=-34.0)
    head.rot("x", -90).move(dx, y_big, pz)
    rb, fb = L.rear_bearing, L.front_bearing
    shaft_front = L.joint_y + 0.92
    parts = [
        ycyl(rb["bore"] / 2.0, rb["y"] - rb["w"] / 2.0 - 0.1, y_big + 0.02, dx, pz, 32),
        ycyl(0.74, fb["y"] + fb["w"] / 2.0, rb["y"] - rb["w"] / 2.0, dx, pz, 28, chamfer=0.03),
        ycyl(fb["bore"] / 2.0, fb["y"] - fb["w"] / 2.0 - 0.05, fb["y"] + fb["w"] / 2.0 + 0.02, dx, pz, 28),
        ycyl(0.375, shaft_front, shaft_front + 0.5, dx, pz, 16, chamfer=0.03),
    ]
    spline = gears.spline(1.22, (fb["y"] - fb["w"] / 2.0) - (shaft_front + 0.4), 28).rot("x", -90).move(dx, shaft_front + 0.4, pz)
    return head.join(spline, *parts)


def pinion_flange(L):
    """U-bolt (half-round) flange for the 1330 joint, drawn in place: hub on the pinion splines, saddles forward."""
    depth = 1.9
    hub_len = (L.flange_hub_y - L.joint_y) - depth
    # No holes for the U-bolts: the count of the driveshaft's U-bolt nuts is not verified, so neither is drawn.
    solid = joints.yoke(L.joint_span, L.joint_cap_d, depth, 1.0, hub_len, ear_w=2.1, saddle=True, base_t=0.45, bore=1.22)
    return solid.rot("x", 90).move(L.diff_x, L.joint_y, L.pinion_z)


def build(b, L):
    dx, pz = L.diff_x, L.pinion_z

    # ---- differential ----------------------------------------------------------
    b.part("raxle.diff.case", case(L), origin=(dx, 0.0, 0.0))
    b.part("raxle.diff.ring_gear", ring_gear(L), origin=(dx + L.ring_back_x, 0.0, 0.0))
    seat_x = dx + L.ring_back_x + L.case_flange_t
    b.fasteners(
        "raxle.diff.ring_gear.bolt",
        "Ring gear bolt",
        fasteners.bolt_mesh("7/16", 0.75),
        [((seat_x, y, z), (1.0, 0.0, 0.0)) for y, z in bolt_circle(10, L.ring_bolt_circle / 2.0, 18.0)],
    )

    pin = Solid.cyl(L.pin_d / 2.0, -2.48, 2.48, 24, chamfer=0.04)
    pin.cut(ycyl(0.17, -1.0, 1.0, 0.0, L.lock_bolt_z, 10))
    b.part("raxle.diff.pinion_shaft", pin, at=(dx, 0.0, 0.0))
    nominal, length = DRAWN["lock_bolt"]
    b.fasteners(
        "raxle.diff.pinion_shaft.lock_bolt",
        "Differential pinion shaft lock bolt",
        fasteners.bolt_mesh(nominal, length),
        [((dx, L.lock_bolt_seat_y, L.lock_bolt_z), (0.0, 1.0, 0.0))],
    )

    spider = spider_gear(L).mesh("raxle_diff_pinion_gear")
    z_big = L.spider_z[1]
    b.part("raxle.diff.pinion_gear", spider, index=1, at=(dx, 0.0, z_big), aim=(0.0, 0.0, -1.0))
    b.part("raxle.diff.pinion_gear", spider, index=2, at=(dx, 0.0, -z_big), aim=(0.0, 0.0, 1.0), spin=18.0)
    side = side_gear(L).mesh("raxle_diff_side_gear")
    b.part("raxle.diff.side_gear", side, index=1, at=(dx + L.side_gear_back, 0.0, 0.0), aim=(-1.0, 0.0, 0.0))
    b.part("raxle.diff.side_gear", side, index=2, at=(dx - L.side_gear_back, 0.0, 0.0), aim=(1.0, 0.0, 0.0), spin=11.25)

    sb = L.side_bearing
    bearing = bearings.tapered(sb["bore"], sb["od"], sb["w"], rollers=18).mesh("raxle_diff_bearing")
    shim = bearings.ring(sb["od"] - 0.02, sb["od"] - 0.62, L.shim_t).mesh("raxle_diff_shim")
    cap_bolt = fasteners.bolt_mesh("1/2", 2.125)
    for name, sign in (("lh", 1.0), ("rh", -1.0)):
        x = dx + L.side_bearing_x[name]
        b.part(f"raxle.diff.bearing_cap_{name}", bearing_cap(L, sign), at=(x, 0.0, 0.0))
        b.fasteners(
            f"raxle.diff.bearing_cap_{name}.bolt",
            f"{'Left' if name == 'lh' else 'Right'} differential bearing cap bolt",
            cap_bolt,
            [((x, L.cap_bolt_y, z), (0.0, 1.0, 0.0)) for z in (L.cap_bolt_z, -L.cap_bolt_z)],
        )
        b.part(f"raxle.diff.bearing_{name}", bearing, at=(x, 0.0, 0.0), aim=(sign, 0.0, 0.0))
        b.part(f"raxle.diff.shim_{name}", shim, at=(x + sign * sb["w"] / 2.0, 0.0, 0.0), aim=(sign, 0.0, 0.0))

    # ---- drive pinion ------------------------------------------------------------
    rb, fb = L.rear_bearing, L.front_bearing
    b.part("raxle.pinion.gear", drive_pinion(L), origin=(dx, L.pinion_head[0], pz))
    # the rear bearing's large end faces the pinion head; the front bearing's faces the flange
    b.part("raxle.pinion.rear_bearing", bearings.tapered(rb["bore"], rb["od"], rb["w"], rollers=18), at=(dx, rb["y"], pz), aim=(0.0, -1.0, 0.0))
    b.part("raxle.pinion.shim", bearings.ring(2.3, rb["bore"] + 0.01, L.pinion_head[0] - (rb["y"] + rb["w"] / 2.0)), at=(dx, L.pinion_head[0], pz), aim=(0.0, -1.0, 0.0))
    b.part("raxle.pinion.front_bearing", bearings.tapered(fb["bore"], fb["od"], fb["w"], rollers=16), at=(dx, fb["y"], pz), aim=(0.0, 1.0, 0.0))
    y0, y1 = fb["y"] + fb["w"] / 2.0 + 0.02, rb["y"] - rb["w"] / 2.0 - 0.02
    mid = (y0 + y1) / 2.0
    spacer = Solid.revolve([(0.78, y0), (0.92, y0), (0.92, mid - 0.35), (1.06, mid), (0.92, mid + 0.35), (0.92, y1), (0.78, y1), (0.78, mid + 0.3), (0.94, mid), (0.78, mid - 0.3)], 28, closed=True)
    b.part("raxle.pinion.spacer", spacer.rot("x", -90).move(dx, 0.0, pz))
    slinger_y = fb["y"] - fb["w"] / 2.0 - 0.06
    b.part("raxle.pinion.slinger", Solid.revolve([(0.62, -0.02), (1.05, -0.02), (1.22, 0.05), (1.22, 0.08), (1.05, 0.02), (0.62, 0.02)], 28, closed=True), at=(dx, slinger_y, pz), aim=(0.0, -1.0, 0.0))
    b.part("raxle.pinion.seal", bearings.seal(2.94, 2.0, 0.40), at=(dx, L.seal_y, pz), aim=(0.0, 1.0, 0.0))
    b.part("raxle.pinion.flange", pinion_flange(L), origin=(dx, L.joint_y, pz))
    b.fasteners("raxle.pinion.flange.nut", "Pinion nut", fasteners.nut_mesh("3/4"), [((dx, L.joint_y + 1.45, pz), (0.0, -1.0, 0.0))])
