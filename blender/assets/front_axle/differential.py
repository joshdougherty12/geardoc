"""Carrier, differential and drive pinion, the right stub shaft with its slip joint, the filler plug and the vent."""

import math

from f150 import fasteners
from f150.shapes import bolt_circle, xcyl, xprism, ycyl, yprism, yrevolve
from f150.solid import Solid, arc, fillet_path

from ..common import bearings, gears, joints, kit
from .arms import fill_plug_seat

# Printed in Ford's parts catalog (see docs/VEHICLE_SPEC.md).
RING_GEAR_BOLT = ("3/8", 0.9375)
CAP_BOLT = ("1/2", 2.25)
PINION_NUT = "3/4"
PINION_WASHER_OD = 1.5
FILL_PLUG_THREAD = 1.05  # a 3/4-14 pipe thread measures 1.05 in over the threads

# Sizes the sources do not print, drawn at these sizes (see docs/VEHICLE_SPEC.md).
DRAWN = {
    "carrier_bolt": ("3/8", 1.0),
}

RING_PHASE = 18.0


def carrier(L):
    """Carrier housing: the differential opens to the front, where the left axle arm bolts on; the pinion enters from the rear."""
    dx, pz, fy, ft = L.diff_x, L.pinion_z, L.face_y, L.flange_plate_t
    pin, pout, sb, stub = L.pinion_inner, L.pinion_outer, L.side_bearing, L.stub_bearing
    body = Solid.revolve(L.body_profile, 48).rot("y", 90).move(dx, 0.0, 0.0)
    nose = yrevolve([(3.0, 0.8), (2.9, pin["y"] + 0.35), (2.25, pin["y"] + 1.3), (1.95, pout["y"] - 0.3), (1.80, L.nose_y)], dx, pz, 40)
    tube = xcyl(L.stub_tube_r, L.stub_tube_end, dx - 5.5, segments=40)
    collar = xcyl(L.stub_tube_r + 0.15, L.stub_tube_end, L.stub_tube_end + 1.35, segments=40, chamfer=0.05)
    # cast ribs from the pinion nose to the body
    ribs = [Solid.prism([(sx * 1.6, 7.4), (sx * 4.6, 2.6), (sx * 4.6, 0.6), (sx * 1.6, 2.2)], pz - 0.2, pz + 0.2).move(dx, 0.0, 0.0) for sx in (-1.0, 1.0)]
    body.fuse(nose, tube, collar, *ribs)
    body.cut(Solid.block(-40.0, 40.0, -20.0, fy, -12.0, 12.0))
    body.fuse(yprism(L.cover_outline(), fy, fy + ft))

    half = sb["w"] / 2.0
    cup_r = sb["od"] / 2.0
    lh, rh = dx + L.side_bearing_x["lh"], dx + L.side_bearing_x["rh"]
    pockets = [(rh - half - 0.03, rh + half + L.shim_t + 0.02), (dx + L.cavity_profile[-1][1] - 0.02, lh + half + 0.03)]
    cuts = [
        Solid.revolve(L.cavity_profile, 40).rot("y", 90).move(dx, 0.0, 0.0),
        xcyl(1.0, L.stub_tube_end - 1.0, L.left_neck_x + 1.0, segments=32),
        xcyl(stub["od"] / 2.0 + 0.004, L.stub_tube_end - 0.2, L.stub_tube_end + 1.2, segments=32),
        # drive pinion: head clearance, inner cup, passage, outer cup, seal
        ycyl(1.85, 0.4, L.pinion_head[1] + 0.12, dx, pz, 36),
        ycyl(pin["od"] / 2.0, L.pinion_head[1] + 0.05, pin["y"] + pin["w"] / 2.0 + 0.02, dx, pz, 36),
        ycyl(1.20, pin["y"], pout["y"], dx, pz, 32),
        ycyl(pout["od"] / 2.0, pout["y"] - pout["w"] / 2.0 - 0.02, pout["y"] + pout["w"] / 2.0 + 0.02, dx, pz, 32),
        ycyl(1.47, pout["y"] + pout["w"] / 2.0, L.nose_y + 0.2, dx, pz, 32),
        # vent
        Solid.cyl(0.14, vent_seat_z(L) - 0.9, vent_seat_z(L) + 0.6, 10).move(*vent_xy(L), 0.0),
    ]
    for x0, x1 in pockets:
        # the front half of each bearing seat is in its cap
        cuts.append(Solid.block(x0, x1, fy - 0.2, 0.0, -2.62, 2.62))
        cuts.append(xcyl(cup_r, x0, x1, segments=40))
    for bx in (lh, rh):
        for z in (-L.cap_bolt_z, L.cap_bolt_z):
            cuts.append(ycyl(0.22, -0.1, 1.0, bx, z, 12))
    for x, z in L.cover_bolt_points():
        cuts.append(ycyl(0.20, fy - 0.1, fy + ft + 0.1, x, z, 10))
    body.cut(*cuts)
    # the ratio tag, under the top bolt
    tx, tz = L.cover_bolt_points()[0]
    body.join(Solid.block(tx - 0.3, tx + 1.0, fy + ft, fy + ft + 0.025, tz - 0.3, tz + 0.3))
    return body


def vent_xy(L):
    return (L.diff_x + 3.0, 3.0)  # behind the frame crossmember that passes over the carrier


def vent_seat_z(L):
    """Height of the carrier's skin under the vent fitting."""
    x, y = vent_xy(L)
    rel = x - L.diff_x
    for (r0, x0), (r1, x1) in zip(L.body_profile, L.body_profile[1:]):
        if x0 <= rel <= x1:
            r = r0 + (r1 - r0) * (rel - x0) / (x1 - x0)
            return math.sqrt(r * r - y * y)
    raise ValueError("the vent is off the carrier")


def case(L):
    r_hub = L.side_bearing["bore"] / 2.0
    half = L.side_bearing["w"] / 2.0
    x0, x1 = L.case_x
    rh_end = L.side_bearing_x["rh"] - half - 0.03
    lh_end = L.side_bearing_x["lh"] + half + 0.03
    flange1 = L.ring_back_x
    flange0 = flange1 - L.case_flange_t
    rh_shoulder = L.side_bearing_x["rh"] + half + L.shim_t
    lh_shoulder = L.side_bearing_x["lh"] - half - L.shim_t
    gb, cr = L.side_gear_back, L.case_cavity_r
    outer = [
        (0.72, rh_end),
        (r_hub, rh_end),
        (r_hub, rh_shoulder),
        (1.2, rh_shoulder),
        (1.2, flange0),
        (L.case_flange_r, flange0),
        (L.case_flange_r, flange1),
        (L.case_r, flange1),
        (L.case_r, x1 - 0.7),
        (1.9, x1),
        (1.2, x1),
        (1.2, lh_shoulder),
        (r_hub, lh_shoulder),
        (r_hub, lh_end),
        (0.72, lh_end),
    ]
    inner = [(0.72, gb + 0.45), (1.05, gb + 0.45), (1.05, gb), (cr, gb), (cr, -gb), (1.05, -gb), (1.05, -gb - 0.45), (0.72, -gb - 0.45)]
    solid = Solid.revolve(outer + inner, 48, closed=True).rot("y", 90)
    cuts = [Solid.block(-1.35, 1.35, sy * 1.2, sy * 4.0, -1.5, 1.5, chamfer=0.3) for sy in (-1.0, 1.0)]
    cuts.append(Solid.cyl(L.cross_shaft_r, -4.0, 4.0, 20))
    for y, z in bolt_circle(10, L.ring_bolt_r, RING_PHASE):
        cuts.append(xcyl(0.20, flange0 - 0.1, flange1 + 0.1, y, z, 12))
    solid.cut(*cuts)
    return solid.move(L.diff_x, 0.0, 0.0)


def ring_gear(L):
    depth = L.ring_root_x - L.ring_back_x
    rise = (L.ring_r - L.ring_inner_r) / (L.ring_teeth / L.pinion_teeth)
    gear = gears.crown_gear(L.ring_teeth, L.ring_r, L.ring_inner_r, depth, depth + rise, L.ring_tooth_h, bore_r=L.case_r + 0.01, spiral_deg=-24.0)
    # the gear is turned so its teeth face the truck's left: a hole wanted at (y, z) is drilled at local (-z, y)
    holes = [Solid.cyl(0.165, -0.1, 0.45, 10).move(-z, y, 0.0) for y, z in bolt_circle(10, L.ring_bolt_r, RING_PHASE)]
    gear.cut(*holes)
    return gear.rot("y", 90).move(L.diff_x + L.ring_back_x, 0.0, 0.0)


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
    gear.cut(Solid.cyl(L.cross_shaft_r + 0.005, -1.0, 3.0, 20))
    gear.join(Solid.tube(r_big - 0.08, L.cross_shaft_r + 0.02, -0.05, 0.0, 28))
    return gear


def gear_set(L):
    """The two side gears, the two differential pinion gears and their shaft, as they sit in the case."""
    gb, zb = L.side_gear_back, L.spider_z[1]
    solid = Solid.cyl(L.cross_shaft_r, -L.case_r + 0.02, L.case_r - 0.02, 24, chamfer=0.04)
    solid.join(
        side_gear(L).aim((-1.0, 0.0, 0.0), (gb - 0.05, 0.0, 0.0)),
        side_gear(L).rot("z", 11.25).aim((1.0, 0.0, 0.0), (-gb + 0.05, 0.0, 0.0)),
        spider_gear(L).aim((0.0, 0.0, -1.0), (0.0, 0.0, zb)),
        spider_gear(L).rot("z", 18.0).aim((0.0, 0.0, 1.0), (0.0, 0.0, -zb)),
    )
    return solid.move(L.diff_x, 0.0, 0.0)


def bearing_cap(L, outboard):
    """Side bearing cap drawn round the bearing centre, on the front of the carrier; ``outboard`` is +1 or -1."""
    cup_r = L.side_bearing["od"] / 2.0
    half = L.cap_w / 2.0
    ey, ez = L.cap_seat_y, 2.55
    outline = [(0.0, ez), (ey, ez), (ey, 1.5)] + arc(2.0, 133.0, 227.0, 14) + [(ey, -1.5), (ey, -ez), (0.0, -ez)]
    cap = xprism(outline, -half, half)
    cuts = [xcyl(cup_r, -half - 0.1, half + 0.1, segments=40)]
    for z in (-L.cap_bolt_z, L.cap_bolt_z):
        cuts.append(ycyl(0.27, ey - 0.1, 0.1, 0.0, z, 12))
    cap.cut(*cuts)
    cap.bevel(0.04, 60.0)
    # the cast mark on the crown that pairs a cap with its side of the carrier
    mark = [(-0.2 * outboard, -0.18), (0.24 * outboard, 0.0), (-0.2 * outboard, 0.18)]
    return cap.join(yprism(mark, -2.04, -1.98))


def drive_pinion(L):
    """Pinion head and shaft, drawn in place."""
    dx, pz = L.diff_x, L.pinion_z
    y_small, y_big = L.pinion_head
    r_small, r_big = L.pinion_head_r
    pin, pout = L.pinion_inner, L.pinion_outer
    head = gears.cone_gear(L.pinion_teeth, r_small, r_big, y_big - y_small, 0.30, spiral_deg=30.0).rot("x", -90).move(dx, y_small, pz)
    seat = L.pinion_joint_y - L.pinion_yoke_depth + L.pinion_yoke_base  # where the nut's washer sits
    spline_end = seat - L.pinion_yoke_base / 2.0 - 0.03  # the flange's splined bore stops half way through its base
    ri, ro = pin["bore"] / 2.0, pout["bore"] / 2.0
    y_in, y_out = pin["y"] + pin["w"] / 2.0, pout["y"] - pout["w"] / 2.0
    head.join(
        ycyl(ri, y_big - 0.02, y_in + 0.05, dx, pz, 32),
        yrevolve([(ri - 0.02, y_in), (ro + 0.06, y_in + 0.5), (ro + 0.06, y_out - 0.05)], dx, pz, 28),
        ycyl(ro, y_out - 0.1, L.yoke_hub_y, dx, pz, 28),
        gears.spline(L.pinion_spline_d, spline_end - L.yoke_hub_y, L.pinion_splines).rot("x", -90).move(dx, L.yoke_hub_y - 0.02, pz),
        ycyl(0.37, spline_end - 0.05, seat + 0.86, dx, pz, 16, chamfer=0.03),
    )
    return head


def pinion_bearings(L):
    """Inner and outer pinion bearings, the shims behind the pinion head and the oil seal, drawn in place."""
    dx, pz = L.diff_x, L.pinion_z
    pin, pout = L.pinion_inner, L.pinion_outer
    # the inner bearing's large end faces the pinion head; the outer bearing's faces the flange
    solid = bearings.tapered(pin["bore"], pin["od"], pin["w"], rollers=18).aim((0.0, 1.0, 0.0), (dx, pin["y"], pz))
    solid.join(
        bearings.tapered(pout["bore"], pout["od"], pout["w"], rollers=16).aim((0.0, -1.0, 0.0), (dx, pout["y"], pz)),
        bearings.ring(2.3, pin["bore"] + 0.01, pin["y"] - pin["w"] / 2.0 - L.pinion_head[1]).aim((0.0, 1.0, 0.0), (dx, L.pinion_head[1], pz)),
        bearings.seal(2.94, L.yoke_hub_d, 0.36).aim((0.0, -1.0, 0.0), (dx, L.pinion_seal_y, pz)),
    )
    return solid


def pinion_flange(L):
    """U-bolt (half-round) flange for the driveshaft joint, drawn in place: hub on the pinion splines, saddles to the rear."""
    depth = L.pinion_yoke_depth
    hub_len = L.yoke_hub_len - depth
    solid = joints.yoke(L.pinion_joint_span, L.pinion_cap_d, depth, L.yoke_hub_d / 2.0, hub_len, ear_w=2.1, saddle=True, base_t=L.pinion_yoke_base, bore=L.pinion_spline_d + 0.01)
    solid.cut(Solid.cyl(0.40, -depth - 0.1, -depth + L.pinion_yoke_base + 0.1, 16))
    return solid.rot("x", -90).move(L.diff_x, L.pinion_joint_y, L.pinion_z)


def stub_shaft(L):
    """Right stub shaft and its yoke, the centre joint, and the slip yoke the right axle shaft slides in. Drawn in place."""
    xc = L.centre_joint_x
    x_end = L.diff_x - L.stub_end_gap
    sb = L.stub_bearing
    wide = L.joint_cap_d * 1.5
    solid = joints.yoke(L.joint_span, L.joint_cap_d, L.yoke_depth, 0.86, 0.55, ear_w=wide).rot("y", -90).move(xc, 0.0, 0.0)
    hub_end = xc + L.yoke_depth + 0.55
    spline_len = 2.1
    solid.join(
        xcyl(sb["bore"] / 2.0, hub_end - 0.05, L.stub_tube_end + 1.25, segments=28),
        xcyl(L.inner_d / 2.0 - 0.01, L.stub_tube_end + 1.2, x_end - spline_len + 0.05, segments=24),
        gears.spline(L.inner_d, spline_len, L.inner_splines).rot("y", 90).move(x_end - spline_len, 0.0, 0.0),
        joints.cross(L.joint_span, L.joint_cap_d).rot("y", 90).move(xc, 0.0, 0.0),
        joints.yoke(L.joint_span, L.joint_cap_d, L.yoke_depth, 1.0, L.slip_yoke_len - L.yoke_depth, ear_w=wide, bore=L.slip_d + 0.02).rot("z", 90).rot("y", 90).move(xc, 0.0, 0.0),
    )
    return solid


def stub_bearing(L):
    """Needle bearing and oil seal at the outer end of the carrier's stub tube, drawn in place."""
    sb = L.stub_bearing
    x = L.stub_tube_end
    solid = bearings.needle(sb["od"], sb["bore"], sb["w"]).rot("y", 90).move(x + 0.42 + sb["w"] / 2.0, 0.0, 0.0)
    return solid.join(bearings.seal(sb["od"], sb["bore"], 0.34).rot("y", 90).move(x + 0.19, 0.0, 0.0))


BOOT_SMALL_R, BOOT_LARGE_R, BOOT_COLLAR = 0.75, 1.09, (0.45, 0.75)


def shaft_boot(L):
    """Bellows over the slip joint, from the slip yoke's barrel to the right axle shaft."""
    x0, x1 = L.boot_x
    a, c = x0 + BOOT_COLLAR[0], x1 - BOOT_COLLAR[1]
    folds = 5
    outer = [(BOOT_SMALL_R, x0), (BOOT_SMALL_R, a)]
    for k in range(folds):
        t0, t1 = a + (c - a) * (k + 0.25) / folds, a + (c - a) * (k + 0.75) / folds
        outer += [(1.38, t0), (1.02, t1)]
    outer += [(BOOT_LARGE_R, c), (BOOT_LARGE_R, x1)]
    inner = [(r - 0.08, x) for r, x in reversed(outer)]
    return Solid.revolve(outer + inner, 32, closed=True).rot("y", 90)


def boot_clamp(radius):
    """Crimped band clamp of the given inside radius, along Z, centred on z = 0."""
    band = Solid.tube(radius + 0.035, radius, -0.14, 0.14, 32)
    return band.join(Solid.block(-0.12, 0.12, radius, radius + 0.16, -0.12, 0.12))


def vent(L):
    """Vent fitting on top of the carrier and its hose up to the frame rail."""
    x, y = vent_xy(L)
    top = vent_seat_z(L)
    # the skin slopes here, so the fitting's body starts clear of its high side
    fitting = Solid.cyl(0.19, top + 0.28, top + 0.9, 12).move(x, y, 0.0)
    fitting.join(Solid.cyl(0.13, top - 0.3, top + 0.3, 10).move(x, y, 0.0))
    fitting.join(Solid.prism([(0.26 * math.cos(math.radians(60 * k)), 0.26 * math.sin(math.radians(60 * k))) for k in range(6)], top + 0.30, top + 0.47).move(x, y, 0.0))
    end = (L.frame_x - L.rail_w - 0.18, 4.4, L.frame_z + 1.6)
    path = [(x, y, top + 0.7), (x, y, top + 1.4), (x + 0.25, y + 0.5, top + 2.2), (end[0], end[1] - 0.4, end[2] - 1.0), end]
    return fitting.join(Solid.pipe([tuple(p) for p in fillet_path(path, 0.9, 5)], 0.2, 10))


def build(b, L):
    dx, pz, fy, ft = L.diff_x, L.pinion_z, L.face_y, L.flange_plate_t

    b.part("faxle.diff.carrier", carrier(L), origin=(dx, 0.0, 0.0))
    b.fasteners(
        "faxle.diff.carrier.bolt",
        "Carrier to axle arm bolt",
        fasteners.bolt_mesh(*DRAWN["carrier_bolt"]),
        [((x, fy + ft, z), (0.0, 1.0, 0.0)) for x, z in L.cover_bolt_points()],
    )
    seat, out = fill_plug_seat(L)
    b.part("faxle.diff.fill_plug", kit.plug_mesh_solid(FILL_PLUG_THREAD, 0.6, head_h=0.42, drive="square"), at=seat, aim=out)
    b.part("faxle.diff.vent", vent(L))

    # ---- differential ----------------------------------------------------------
    b.part("faxle.diff.case", case(L), origin=(dx, 0.0, 0.0))
    b.part("faxle.diff.ring_gear", ring_gear(L), origin=(dx + L.ring_back_x, 0.0, 0.0))
    head_x = dx + L.ring_back_x - L.case_flange_t
    b.fasteners(
        "faxle.diff.ring_gear.bolt",
        "Ring gear bolt",
        fasteners.bolt_mesh(*RING_GEAR_BOLT),
        [((head_x, y, z), (-1.0, 0.0, 0.0)) for y, z in bolt_circle(10, L.ring_bolt_r, RING_PHASE)],
    )
    b.part("faxle.diff.gear_set", gear_set(L), origin=(dx, 0.0, 0.0))

    sb = L.side_bearing
    bearing = bearings.tapered(sb["bore"], sb["od"], sb["w"], rollers=18)
    # shims between the bearing cone and the case
    bearing.join(Solid.tube(sb["bore"] / 2.0 + 0.3, sb["bore"] / 2.0 + 0.005, -sb["w"] / 2.0 - L.shim_t, -sb["w"] / 2.0, 32))
    bearing_mesh = bearing.mesh("faxle_diff_side_bearing")
    cap_bolt = fasteners.bolt_mesh(*CAP_BOLT)
    for name, sign in (("lh", 1.0), ("rh", -1.0)):
        x = dx + L.side_bearing_x[name]
        word = "Left" if name == "lh" else "Right"
        b.part(f"faxle.diff.bearing_cap_{name}", bearing_cap(L, sign), at=(x, 0.0, 0.0))
        b.fasteners(
            f"faxle.diff.bearing_cap_{name}.bolt",
            f"{word} differential bearing cap bolt",
            cap_bolt,
            [((x, L.cap_seat_y, z), (0.0, -1.0, 0.0)) for z in (L.cap_bolt_z, -L.cap_bolt_z)],
        )
        b.part(f"faxle.diff.side_bearing_{name}", bearing_mesh, at=(x, 0.0, 0.0), aim=(sign, 0.0, 0.0))

    # ---- drive pinion ------------------------------------------------------------
    b.part("faxle.diff.pinion", drive_pinion(L), origin=(dx, L.pinion_head[1], pz))
    b.part("faxle.diff.pinion_bearings", pinion_bearings(L))
    b.part("faxle.diff.yoke", pinion_flange(L), origin=(dx, L.pinion_joint_y, pz))
    seat_y = L.pinion_joint_y - L.pinion_yoke_depth + L.pinion_yoke_base
    b.fasteners("faxle.diff.yoke.nut", "Pinion nut", fasteners.nut_mesh(PINION_NUT, style="washer", washer_od_in=PINION_WASHER_OD), [((dx, seat_y, pz), (0.0, 1.0, 0.0))])

    # ---- right stub shaft and slip joint -------------------------------------------
    xc = L.centre_joint_x
    b.part("faxle.diff.stub_shaft", stub_shaft(L), origin=(xc, 0.0, 0.0))
    b.part("faxle.diff.stub_snap_ring", bearings.snap_ring(L.inner_d - 0.06, 0.07), at=(dx - L.stub_end_gap - 0.13, 0.0, 0.0), aim=(1.0, 0.0, 0.0))
    b.part("faxle.diff.stub_bearing", stub_bearing(L))
    b.part("faxle.diff.shaft_boot", shaft_boot(L))
    x0, x1 = L.boot_x
    b.part("faxle.diff.shaft_boot_clamp", boot_clamp(BOOT_SMALL_R), index=1, at=(x0 + BOOT_COLLAR[0] / 2.0, 0.0, 0.0), aim=(1.0, 0.0, 0.0))
    b.part("faxle.diff.shaft_boot_clamp", boot_clamp(BOOT_LARGE_R), index=2, at=(x1 - BOOT_COLLAR[1] / 2.0, 0.0, 0.0), aim=(1.0, 0.0, 0.0))
