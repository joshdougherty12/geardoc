"""The drive pinion: gear, its three bearings, the retainer it runs in, seal, and the flange for the driveshaft."""

import math

from f150 import fasteners
from f150.shapes import bolt_circle, ycyl, ytube, yrevolve
from f150.solid import Solid

from ...common import bearings, gears, joints
from .shapes9 import cone_and_rollers

TAU = math.tau

U_LEG_R = 0.156  # radius of a U-bolt leg, as the driveshaft's builder draws it


def pinion_gear(L):
    """Hypoid pinion with its shaft, cut by the ring gear it meshes with."""
    _ys, _rho, rings = L.hypoid.pinion_rings()
    px, pz = L.px, L.pz
    y_small, y_big = L.head

    def circle(radius, y, like):
        """The points of a toothed ring pulled in to a plain circle."""
        out = []
        for x, _y, z in like:
            a = math.atan2(z - pz, x - px)
            out.append((px + radius * math.cos(a), y, pz + radius * math.sin(a)))
        return out

    hub = L.rear_brg["y"] + L.rear_brg["w"] / 2.0
    head = Solid.loft([circle(0.85, y_small, rings[0])] + rings + [circle(1.50, y_big - 0.02, rings[-1]), circle(1.18, hub + 0.005, rings[-1])])
    rb, fb = L.rear_brg, L.front_brg
    r_back = rb["y"] - rb["w"] / 2.0
    f_back = fb["y"] + fb["w"] / 2.0
    f_front = fb["y"] - fb["w"] / 2.0
    thread_y = L.nut_y - 0.12
    spline_front = L.nut_y + 0.62
    parts = [
        ycyl(L.pilot["bore"] / 2.0 - 0.005, y_small - 0.05, L.pilot["y"] + L.pilot["w"] / 2.0 + 0.02, px, pz, 20, chamfer=0.04),
        ycyl(rb["bore"] / 2.0, r_back - 0.05, hub + 0.02, px, pz, 24),
        ycyl(0.76, f_back - 0.05, r_back, px, pz, 24, chamfer=0.03),
        ycyl(fb["bore"] / 2.0, f_front - 0.1, f_back, px, pz, 24),
        ycyl(0.42, thread_y, spline_front + 0.02, px, pz, 14, chamfer=0.04),
        gears.spline(1.24, (f_front - 0.08) - spline_front, 28).rot("x", -90).move(px, spline_front, pz),
    ]
    return head.join(*parts)


def retainer(L):
    """Five-eared cast retainer with both bearing cups pressed in (slot 1: the cups)."""
    px, pz = L.px, L.pz
    y1 = L.nose_y - L.shim_t  # flange's rear face
    y0 = y1 - L.ret_t
    rb, fb = L.rear_brg, L.front_brg
    r_rear, r_front = rb["od"] / 2.0, fb["od"] / 2.0
    rear_end = rb["y"] + rb["w"] / 2.0 - 0.02
    r_back, f_back = rb["y"] - rb["w"] / 2.0, fb["y"] + fb["w"] / 2.0
    f_front = fb["y"] - fb["w"] / 2.0
    br, nr = L.ret_barrel_r - 0.008, L.ret_nose_r
    s_r = L.seal_od / 2.0
    ny = L.ret_nose_y
    groove = y1 + 0.42
    outer = [(br, rear_end), (br, groove + 0.08), (br - 0.10, groove + 0.08), (br - 0.10, groove - 0.08), (br, groove - 0.08), (br, y1), (2.50, y1), (2.50, y0 + 0.04), (2.42, y0), (2.05, y0 - 0.06), (1.82, y0 - 0.55), (nr + 0.02, ny + 0.5), (nr, ny)]
    inner = [(s_r, ny), (s_r, f_front - 0.12), (r_front, f_front - 0.12), (r_front, f_back), (1.10, f_back + 0.06), (1.10, r_back - 0.1), (r_rear - 0.35, r_back), (r_rear, r_back), (r_rear, rear_end)]
    body = yrevolve(outer + inner, px, pz, 36, closed=True)
    ears = []
    for x, z in bolt_circle(5, L.ret_bolt_r, -90.0, (px, pz)):
        ears.append(ycyl(0.48, y0, y1, x, z, 16, chamfer=0.03))
    # ribs from the nose out to the ears
    for k in range(5):
        rib = Solid.prism([(1.55, y0 - 1.0), (1.72, y0 - 1.0), (2.45, y0 - 0.02), (2.45, y0 + 0.1), (1.55, y0 + 0.1)], -0.12, 0.12)
        ears.append(rib.rot("y", -(-90.0 + 72.0 * k)).move(px, 0.0, pz))
    body.fuse(*ears)
    body.cut(*[ycyl(0.2, y0 - 1.0, y1 + 0.5, x, z, 10) for x, z in bolt_circle(5, L.ret_bolt_r, -90.0, (px, pz))])

    def race(brg, sign):
        ri, ro, h = brg["bore"] / 2.0, brg["od"] / 2.0 - 0.002, brg["w"] / 2.0
        w = ro - ri
        pts = [(ro, -h * 0.78), (ro, h), (ri + w * 0.54, h), (ri + w * 0.79, -h * 0.78)]
        return yrevolve([(r, brg["y"] + sign * z) for r, z in pts], px, pz, 28, closed=True)

    # each cone's big end: the rear one's is toward the gear (+Y), the front one's toward the flange (-Y)
    return body.join(race(rb, -1.0), race(fb, 1.0), material=1)


def pinion_flange(L):
    """Splined hub, dust deflector, and two half-round saddles for the universal joint's caps, which lie along X."""
    depth = 1.62
    hub_len = (L.hub_y - L.joint_y) - depth
    # the ears stand a little past the caps' ends, round the U-bolts' legs
    solid = joints.yoke(L.joint_span + 0.24, L.joint_cap_d + 0.01, depth, L.hub_r, hub_len, ear_w=2.3, ear_t=0.84, saddle=True, base_t=0.50, bore=1.22)
    seat = depth - (L.nut_seat - L.joint_y)  # the nut's seat, above the base's underside
    solid.cut(Solid.cyl(0.80, -depth + seat, 1.0, 20))
    # holes for the joint's two U-bolts, whose legs hug the caps' outer ends; their nuts bear on the back of the base
    holes = []
    u = L.joint_u
    x = L.joint_span / 2.0 - U_LEG_R
    for sx in (-x, x):
        for sy in (-u, u):
            holes.append(Solid.cyl(U_LEG_R + 0.015, -depth - 0.2, 0.5, 10).move(sx, sy, 0.0))
    solid.cut(*holes)
    solid.rot("x", 90).move(L.px, L.joint_y, L.pz)
    ny = L.ret_nose_y
    deflector = yrevolve([(L.hub_r - 0.02, ny - 0.20), (1.60, ny - 0.16), (L.ret_nose_r + 0.16, ny - 0.05), (L.ret_nose_r + 0.16, ny + 0.28), (L.ret_nose_r + 0.10, ny + 0.28), (L.ret_nose_r + 0.10, ny - 0.02), (1.56, ny - 0.11), (L.hub_r - 0.02, ny - 0.15)], L.px, L.pz, 32, closed=True)
    return solid.join(deflector)


def build(b, L):
    px, pz = L.px, L.pz
    rb, fb, pb = L.rear_brg, L.front_brg, L.pilot
    axis = (px, L.joint_y, pz)

    def on_axis(y):
        return (px, y, pz)

    b.part("raxle.pinion.gear", pinion_gear(L), origin=on_axis(L.head[0]))
    b.part("raxle.pinion.rear_bearing", cone_and_rollers(rb["bore"], rb["od"], rb["w"], 16), at=on_axis(rb["y"]), aim=(0.0, -1.0, 0.0))
    b.part("raxle.pinion.front_bearing", cone_and_rollers(fb["bore"], fb["od"], fb["w"], 14), at=on_axis(fb["y"]), aim=(0.0, 1.0, 0.0))
    y0, y1 = fb["y"] + fb["w"] / 2.0 + 0.02, rb["y"] - rb["w"] / 2.0 - 0.02
    mid = (y0 + y1) / 2.0
    b.part("raxle.pinion.spacer", yrevolve([(0.78, y0), (0.90, y0), (0.90, mid - 0.35), (1.04, mid), (0.90, mid + 0.35), (0.90, y1), (0.78, y1), (0.78, mid + 0.3), (0.94, mid), (0.78, mid - 0.3)], px, pz, 24, closed=True), origin=on_axis(mid))
    b.part("raxle.pinion.retainer", retainer(L), material=["cast_iron_machined", "steel_machined"], origin=on_axis(L.nose_y))
    b.part("raxle.pinion.retainer_oring", Solid.torus(L.ret_barrel_r - 0.06, 0.07, 32, 6), at=on_axis(L.nose_y - L.shim_t + 0.42), aim=(0.0, 1.0, 0.0))

    shim = ycyl(2.5, L.nose_y - L.shim_t, L.nose_y, px, pz, 24)
    holes = []
    for x, z in bolt_circle(5, L.ret_bolt_r, -90.0, (px, pz)):
        shim.fuse(ycyl(0.44, L.nose_y - L.shim_t, L.nose_y, x, z, 10))
        holes.append(ycyl(0.22, L.nose_y - 1.0, L.nose_y + 1.0, x, z, 6))
    b.part("raxle.pinion.shim", shim.cut(ycyl(L.ret_barrel_r + 0.01, L.nose_y - 1.0, L.nose_y + 1.0, px, pz, 24), *holes))
    seat = L.nose_y - L.shim_t - L.ret_t
    b.fasteners("raxle.pinion.retainer.bolt", "Pinion retainer bolt", fasteners.hex_bolt_mesh("3/8", 1.25), [((x, seat, z), (0.0, -1.0, 0.0)) for x, z in bolt_circle(5, L.ret_bolt_r, -90.0, (px, pz))])

    b.part("raxle.pinion.pilot_bearing", bearings.needle(pb["od"], pb["bore"], pb["w"]), at=on_axis(pb["y"]), aim=(0.0, 1.0, 0.0))
    y = pb["y"] + pb["w"] / 2.0
    b.part("raxle.pinion.pilot_retainer", yrevolve([(0.62, y + 0.01), (1.02, y + 0.01), (1.02, y + 0.09), (0.94, y + 0.09), (0.90, y + 0.045), (0.62, y + 0.045)], px, pz, 24, closed=True))

    y = fb["y"] - fb["w"] / 2.0 - 0.07
    b.part("raxle.pinion.slinger", yrevolve([(0.66, y + 0.05), (1.02, y + 0.05), (1.22, y - 0.02), (1.22, y - 0.05), (1.02, y + 0.01), (0.66, y + 0.01)], px, pz, 24, closed=True), origin=on_axis(y))
    b.part("raxle.pinion.seal", bearings.seal(L.seal_od - 0.01, 2.0 * L.hub_r, 0.42), at=on_axis(L.seal_y), aim=(0.0, 1.0, 0.0))
    b.part("raxle.pinion.flange", pinion_flange(L), origin=axis)
    nut = fasteners._crowned_hex(1.25, 0.06, L.nut_seat - L.nut_y).join(Solid.cyl(0.70, 0.0, 0.07, 18))
    mesh = fasteners._store(("raxle9_pinion_nut",), "raxle9_pinion_nut", nut, "steel_black_oxide")
    b.fasteners("raxle.pinion.flange.nut", "Pinion nut", mesh, [(on_axis(L.nut_seat), (0.0, -1.0, 0.0))])
