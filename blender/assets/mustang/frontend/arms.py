"""Lower and upper control arms, their ball joints and bushings, strut rods, sway bar and its links."""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import cyl_between, xcyl, ycyl, yprism, ytube, zprism
from f150.solid import Solid, circle, fillet_path, fillet_polygon, lugs, obround

from ...common import kit
from . import forms
from .layout import frame

# Sizes the sources do not print, drawn at these sizes.
DRAWN = {
    "shaft_nut": "1/2",
    "pivot_bolt": ("1/2", 3.75),
    "strut_bolt": ("1/2", 1.5),
    "strut_nut": "5/8",
    "bracket_bolt": ("3/8", 1.0),
    "link_bolt": "3/8",
}


# ---- lower arm ------------------------------------------------------------------------------


def _channel(rows, t=0.14, r=0.24):
    """Pressed channel, open below, through rows of (x, front y, rear y, top z, bottom z)."""
    rings = []
    for x, y0, y1, top, bot in rows:
        rings.append(
            [(x, y0, bot), (x, y1, bot), (x, y1, top - r), (x, y1 - r * 0.3, top - r * 0.3), (x, y1 - r, top), (x, y0 + r, top), (x, y0 + r * 0.3, top - r * 0.3), (x, y0, top - r)]
            + [(x, y0 + t, bot + 0.02), (x, y0 + t, top - t - 0.12), (x, y0 + t + 0.12, top - t), (x, y1 - t - 0.12, top - t), (x, y1 - t, top - t - 0.12), (x, y1 - t, bot + 0.02)]
        )
    # outside up one way, inside back the other: one closed section
    order = [0, 7, 6, 5, 4, 3, 2, 1, 13, 12, 11, 10, 9, 8]
    return Solid.loft([[ring[i] for i in order] for ring in rings])


def _lower_arm(L):
    px, pz = L.low_pivot
    arm = _channel(L.low_arm)
    bx, bz = L.ball_lo.x, L.low_arm[-1][3]
    nose = zprism(circle(1.32, 32, centre=(bx, 0.0)), bz - 0.14, bz)
    skirt = Solid.tube(1.32, 1.20, bz - 0.62, bz - 0.02, 32).move(bx, 0.0, 0.0)
    skirt.cut(Solid.block(bx - 2.0, bx - 0.45, -2.0, 2.0, bz - 1.0, bz + 0.1))
    arm.join(nose, skirt)
    # the wide front flange that carries the strut rod and the sway bar's link
    rows = [(18.2, -1.95), (18.75, -2.75), (20.4, -2.95), (22.1, -2.95), (22.9, -1.9)]
    rings = []
    for x, y in rows:
        z = L.arm_top(x)
        rings.append([(x, -1.3, z + 0.005), (x, y + 0.1, z + 0.005), (x, y, z - 0.1), (x, y, z - 0.45), (x, y + 0.13, z - 0.45), (x, y + 0.13, z - 0.135), (x, -1.3, z - 0.135)])
    arm.join(Solid.loft(rings))
    arm.cut(Solid.prism(obround(1.7, 0.62, 8, centre=(14.6, 0.0)), -3.6, -2.6))
    arm.join(ytube(1.0, 0.82, -1.15, 1.15, px, pz, 28))
    return arm


def _lower_bushing(L):
    px, pz = L.low_pivot
    rubber = ytube(0.82, 0.40, -1.08, 1.08, px, pz, 20)
    rubber.join(ytube(0.72, 0.40, -1.22, -1.07, px, pz, 18), ytube(0.72, 0.40, 1.07, 1.22, px, pz, 18))
    return rubber.join(ytube(0.40, 0.26, -1.42, 1.42, px, pz, 14), material=1)


def _cam_outline(L):
    return circle(L.cam_r, 28, centre=(0.0, 0.25))


def _pivot_bolt(L):
    """Bolt with the fixed cam under its head and the nut on its far end: it comes out as a unit."""
    nominal, length = DRAWN["pivot_bolt"]

    def build():
        af, h = fasteners.HEX_CAP_SCREW[nominal]
        cam = Solid.prism(_cam_outline(L), 0.0, 0.1)
        head = fasteners._crowned_hex(af, 0.1, 0.1 + h)
        nut_af, nut_t = fasteners.HEX_NUT[nominal]
        z = -(2.0 * L.low_bracket + 0.1)
        nut = fasteners._crowned_hex(nut_af, 0.0, nut_t).rot("x", 180).move(0.0, 0.0, z)
        return cam.join(head, nut, fasteners._shank(0.5, length))

    return kit.custom_mesh(("fe_pivot_bolt",), "fe_pivot_bolt", build, "zinc_plated")


def _lower_joint(L):
    """Ball joint riveted up into the arm's end, stud up. Drawn along the steering axis, ball at the origin. Slots: steel, rubber."""
    joint = Solid.revolve([(0.0, -0.62), (0.5, -0.58), (0.8, -0.36), (0.88, 0.0), (0.88, 0.22), (1.12, 0.22), (1.12, 0.34), (0.0, 0.34)], 22)
    joint.join(Solid.cyl(0.12, -0.8, -0.6, 8))
    joint.join(Solid.revolve([(0.0, 0.3), (0.60, 0.3), (0.60, 0.46), (0.36, 0.56), (0.36, 0.62), (0.31, 0.64), (0.26, 1.46), (0.24, 1.5), (0.24, 2.05), (0.0, 2.05)], 14))
    boot = Solid.revolve([(0.30, 0.44), (0.72, 0.44), (0.74, 0.52), (0.62, 0.58), (0.45, 0.66), (0.30, 0.66)], 18, closed=True)
    return joint.join(boot, material=1)


# ---- upper arm ------------------------------------------------------------------------------


def _upper_outline():
    """The A-shaped pressing from above, (x, y), counter-clockwise: nose, rear leg, opening, front leg."""
    outer = [(24.74, 0.50), (24.45, 1.05), (23.7, 1.42), (21.6, 2.15), (19.7, 2.75), (17.7, 3.30), (16.4, 3.93), (14.88, 3.93)]
    inner = [(14.88, 3.47), (16.1, 3.47), (17.3, 2.50), (18.5, 1.50), (20.5, 1.30), (21.15, 0.85), (21.3, 0.0)]
    rear = outer + inner
    front = [(x, -y) for x, y in reversed(rear) if y > 0.0]
    return rear + front


def _upper_arm(L):
    top, t = L.up_top, L.up_t
    outline = _upper_outline()
    arm = zprism(outline, top - 0.92, top)
    arm.bevel(0.07, 60.0)
    arm.cut(zprism(forms.inset(outline, 0.13), top - 1.5, top - t))
    # the skirt is cut back under the nose, clear of the spindle
    arm.cut(yprism([(20.6, top - 1.3), (25.5, top - 1.3), (25.5, top - 0.46), (22.9, top - 0.46)], -4.0, 4.0))
    for y0, y1 in ((-3.95, -3.46), (3.46, 3.95)):
        arm.join(cyl_between(L.up_shaft(y0), L.up_shaft(y1), 0.52, 24))
    return arm


def _upper_shaft(L):
    h = L.up_spread + 0.75
    shaft = cyl_between(L.up_shaft(-h), L.up_shaft(h), 0.30, 18)
    shaft.join(cyl_between(L.up_shaft(-2.9), L.up_shaft(2.9), 0.36, 18))
    for y in (-L.up_bolt_half, L.up_bolt_half):
        p = L.up_shaft(y)
        pad = Solid.block(L.wall_x, p.x + 0.42, p.y - 0.55, p.y + 0.55, p.z - 0.46, p.z + 0.46, chamfer=0.08)
        shaft.join(pad, xcyl(0.25, L.wall_x - 1.05, p.x, p.y, p.z, 14, chamfer=0.04))
        shaft.join(xcyl(0.36, p.x + 0.40, p.x + 0.62, p.y, p.z, 16, chamfer=0.05))
    return shaft


def _upper_bushing(L):
    """Threaded steel bushing: seat against the arm's leg at z = 0, its hex outward."""
    out = L.up_shaft_half - L.up_spread - 0.46
    body = fasteners._crowned_hex(0.98, 0.10, out).join(Solid.cyl(0.54, 0.0, 0.12, 20), Solid.cyl(0.42, -0.44, 0.0, 16))
    return body.join(Solid.cyl(0.10, out - 0.02, out + 0.2, 8, chamfer=0.02))  # grease fitting


def _upper_joint(L):
    """Ball joint under the arm's nose, stud down. Along the steering axis, ball at the origin. Slots: steel, rubber."""
    up = L.up_top - L.up_t - L.ball_up.z  # arm's underside, above the ball
    joint = Solid.revolve([(0.0, up), (1.18, up), (1.18, up - 0.12), (0.84, up - 0.12), (0.84, 0.0), (0.74, -0.28), (0.5, -0.42), (0.0, -0.42)], 22)
    joint.join(Solid.cyl(0.52, up, up + L.up_t + 0.06, 24, chamfer=0.04), Solid.cyl(0.10, up, up + L.up_t + 0.28, 8, chamfer=0.02))
    joint.join(Solid.revolve([(0.0, -2.1), (0.24, -2.1), (0.24, -1.56), (0.26, -1.5), (0.31, -0.72), (0.31, -0.3), (0.0, -0.3)], 14))
    boot = Solid.revolve([(0.30, -0.36), (0.66, -0.36), (0.70, -0.46), (0.60, -0.56), (0.44, -0.70), (0.30, -0.70)], 18, closed=True)
    return joint.join(boot, material=1)


def _arms(b, L):
    castle = forms.castle_nut("9/16", 0.80)
    rivet = forms.rivet()
    lower_joint = _lower_joint(L).mesh("fe_lower_ball_joint")
    upper_joint = _upper_joint(L).mesh("fe_upper_ball_joint")
    bushing = _upper_bushing(L).mesh("fe_upper_arm_bushing")
    ring = Solid.torus(0.40, 0.06, 16, 6).mesh("fe_upper_arm_o_ring")
    along = (L.up_shaft(1.0) - L.up_shaft(0.0)).normalized()
    for name, word in L.sides:
        sd, pre = L.side(name), f"faxle.{name}"
        px, pz = L.low_pivot
        b.part(f"{pre}.lower_arm.arm", sd.solid(_lower_arm(L)), origin=sd.p(px, 0.0, pz))
        b.part(f"{pre}.lower_arm.bushing", sd.solid(_lower_bushing(L)), origin=sd.p(px, 0.0, pz), material=["rubber_black", "steel_machined"])
        b.part(f"{pre}.lower_ball_joint", lower_joint, at=sd.p(*L.ball_lo), aim=sd.d(*L.kingpin), material=["steel_machined", "rubber_black"])
        b.fasteners(f"{pre}.lower_arm.pivot_bolt", f"{word} lower arm pivot bolt", _pivot_bolt(L), [(sd.p(px, -L.low_bracket, pz), (0.0, -1.0, 0.0))])
        cam = Solid.prism(_cam_outline(L), 0.0, 0.1).cut(Solid.cyl(0.26, -0.1, 0.2, 16))
        b.part(f"{pre}.camber_cam", cam.rot("x", 90).move(sd.sign * px, L.low_bracket + 0.1, pz), origin=sd.p(px, L.low_bracket, pz))

        b.part(f"{pre}.upper_arm.arm", sd.solid(_upper_arm(L)), origin=sd.p(*L.up_shaft(0.0)))
        b.part(f"{pre}.upper_arm.shaft", sd.solid(_upper_shaft(L)), origin=sd.p(*L.up_shaft(0.0)))
        for k, (part, s) in enumerate((("front", -1.0), ("rear", 1.0)), start=1):
            b.part(f"{pre}.upper_arm.bushing_{part}", bushing, at=sd.p(*L.up_shaft(s * (L.up_spread + 0.47))), aim=tuple(along * s))
            b.part(f"{pre}.upper_arm.bushing_seal", ring, index=k, at=sd.p(*L.up_shaft(s * (L.up_spread - 0.08))), aim=tuple(along))
        b.part(f"{pre}.upper_ball_joint", upper_joint, at=sd.p(*L.ball_up), aim=sd.d(*L.kingpin), material=["steel_machined", "rubber_black"])
        b.fasteners(
            f"{pre}.upper_ball_joint.rivet",
            f"{word} upper ball joint rivet",
            rivet,
            [(sd.p(L.ball_up.x + 0.93 * math.cos(a), 0.93 * math.sin(a), L.up_top), (0.0, 0.0, 1.0)) for a in (math.radians(v) for v in (60.0, 180.0, 300.0))],
        )
        seats = []
        for y in (-L.up_bolt_half, L.up_bolt_half):
            p = L.up_shaft(y)
            seats.append((sd.p(L.wall_x - L.wall_t, p.y, p.z), sd.d(-1.0)))
        b.fasteners(f"{pre}.upper_arm.shaft_nut", f"{word} upper arm shaft nut", fasteners.nut_mesh(DRAWN["shaft_nut"], "washer"), seats)
    return castle


# ---- strut rod ------------------------------------------------------------------------------


def _strut(b, L):
    u = L.strut_dir
    f = frame(L.strut_f, u)  # its Z runs to the rear along the rod, its X is up
    total = (L.strut_bolts[1] - L.strut_f).length
    first = (L.strut_bolts[0] - L.strut_f).length
    p, (rr, rt) = L.strut_plate, L.strut_rubber
    washer = 0.10
    nut = DRAWN["strut_nut"]
    nut_t = fasteners.HEX_NUT[nut][1]
    s_front = -(p + rt + washer)  # the adjusting nut's bearing face
    s_slot = s_front - nut_t
    s_rear = p + rt + washer
    tip = s_slot - 0.95
    r = L.strut_r

    def rod():
        body = Solid.revolve([(0.0, tip), (0.24, tip), (0.30, tip + 0.08), (0.30, s_rear + 0.75), (r, s_rear + 0.85), (r, first - 1.2), (0.0, first - 1.2)], 18)
        flat = fillet_polygon([(-0.72, first - 0.75), (-0.36, first - 1.5), (0.36, first - 1.5), (0.72, first - 0.75), (0.72, total + 0.7), (-0.72, total + 0.7)], [0.3, 0.2, 0.2, 0.3, 0.45, 0.45], 4)
        # the flat lies across X (up) in the rod's frame
        plate = Solid.prism([(x, z) for x, z in flat], -L.strut_flat_t / 2.0, L.strut_flat_t / 2.0)
        plate.rot("x", 90).rot("z", 90)
        return body.join(plate).transform(f)

    def rubber(s):
        """Doorknob bushing with its cupped washer (slot 1) and sleeve, on the side ``s`` of the bracket."""
        z0, z1 = s * p, s * (p + rt)
        knob = Solid.revolve([(0.34, z0), (0.70, z0), (rr, z0 + s * 0.30), (rr, z0 + s * 0.62), (rr - 0.18, z1), (0.34, z1)], 20, closed=True)
        cup = Solid.revolve([(0.31, z1), (rr - 0.15, z1), (rr + 0.02, z1 - s * 0.16), (rr + 0.08, z1 - s * 0.13), (rr - 0.10, z1 + s * washer), (0.31, z1 + s * washer)], 20, closed=True)
        cup.join(Solid.tube(0.36, 0.31, min(0.0, z1), max(0.0, z1), 12))
        return knob.join(cup, material=1).transform(f)

    back = (-u).normalized()
    arm_bolt = kit.bolt_nut_mesh(*DRAWN["strut_bolt"], L.strut_flat_t + 0.16)
    for name, word in L.sides:
        sd, pre = L.side(name), f"faxle.{name}"
        at = lambda s: sd.p(*(L.strut_f + u * s))
        b.part(f"{pre}.strut", sd.solid(rod()), origin=at(0.0))
        b.part(f"{pre}.strut_bushing_front", sd.solid(rubber(-1.0)), origin=at(0.0), material=["rubber_black", "steel_stamped"])
        b.part(f"{pre}.strut_bushing_rear", sd.solid(rubber(1.0)), origin=at(0.0), material=["rubber_black", "steel_stamped"])
        b.part(f"{pre}.strut_rear_nut", fasteners.nut_mesh(nut).copy(), at=at(s_rear), aim=sd.d(*u))
        b.fasteners(f"{pre}.strut.adjusting_nut", f"{word} strut rod adjusting nut", fasteners.nut_mesh(nut), [(at(s_front), sd.d(*back))])
        slotted = kit.custom_mesh(("fe_slotted_nut", nut), "fe_slotted_nut", lambda: _slotted(nut), "zinc_plated")
        b.fasteners(f"{pre}.strut.slotted_nut", f"{word} strut rod slotted nut", slotted, [(at(s_slot), sd.d(*back))])
        pin = Solid.cyl(0.05, -0.55, 0.55, 8).join(Solid.torus(0.09, 0.045, 10, 6).rot("x", 90).move(0.0, 0.0, 0.58))
        b.part(f"{pre}.strut_cotter", pin, at=at(s_slot - 0.52), aim=(0.0, 0.0, 1.0))
        z = L.strut_bolts[0].z + L.strut_flat_t / 2.0
        b.fasteners(f"{pre}.strut.arm_bolt", f"{word} strut rod bolt", arm_bolt, [(sd.p(v.x, v.y, z), (0.0, 0.0, 1.0)) for v in L.strut_bolts])


def _slotted(nominal):
    flats, t = fasteners.HEX_NUT[nominal]
    d = fasteners.nominal_inches(nominal)
    nut = fasteners._crowned_hex(flats, 0.0, t * 0.75)
    for k in range(6):
        nut.join(Solid.block(d / 2.0 * 0.95, flats / 2.0 * 0.9, -d * 0.2, d * 0.2, t * 0.7, t * 1.15).rot("z", 60.0 * k))
    return nut


# ---- sway bar -------------------------------------------------------------------------------


def _sway_bar(L):
    y, z = L.bar_yz
    e = L.bar_eye
    half = [(L.bar_bend_x, y, z), (e.x - 0.15, e.y - 0.55, e.z)]
    path = [(-px, py, pz) for px, py, pz in reversed(half)] + half
    bar = Solid.pipe(fillet_path(path, 1.6, 7), L.bar_r, 14)
    for s in (-1.0, 1.0):
        eye = Solid.prism(lugs([(0.0, 0.0, 0.72), (-0.15, -0.85, 0.50)], 0.6, 8), -0.21, 0.21)
        if s < 0.0:
            eye.mirror("x")
        eye.move(s * e.x, e.y, e.z)
        eye.cut(Solid.cyl(0.26, -0.5, 0.5, 14).move(s * e.x, e.y, e.z))
        bar.join(eye)
    return bar


def _sway(b, L):
    y, z = L.bar_yz
    rail_z = 0.10  # the rail's underside at the brackets
    b.part("faxle.sway_bar", _sway_bar(L), origin=(0.0, y, z))
    bolt = fasteners.bolt_mesh(*DRAWN["bracket_bolt"])
    for name, word in L.sides:
        sd = L.side(name)
        x = sd.sign * L.bar_bracket_x
        outline = [(y - 0.86, rail_z - 0.06), (y - 0.86, z), (y - 0.60, z - 0.62), (y, z - 0.86), (y + 0.60, z - 0.62), (y + 0.86, z), (y + 0.86, rail_z - 0.06)]
        rubber = _along_x(outline, x - 0.62, x + 0.62)
        rubber.cut(xcyl(L.bar_r, x - 1.0, x + 1.0, y, z, 20))
        b.part(f"faxle.sway_bar_bushing_{name}", rubber, origin=(x, y, z))
        outer = [(y - 1.75, rail_z), (y - 1.75, rail_z - 0.1), (y - 0.96, rail_z - 0.1)]
        grow = [(y + (py - y) * 1.12, z + (pz - z) * 1.12) for py, pz in outline[1:-1]]
        outer += grow + [(y + 0.96, rail_z - 0.1), (y + 1.75, rail_z - 0.1), (y + 1.75, rail_z), (y + 0.86, rail_z)]
        inner = list(reversed(outline[1:-1]))
        strap = _along_x(outer + inner + [(y - 0.86, rail_z)], x - 0.5, x + 0.5)
        bracket = f"faxle.sway_bar_bracket_{name}"
        b.part(bracket, strap, origin=(x, y, z))
        b.fasteners(f"{bracket}.bolt", f"{word} sway bar bracket bolt", bolt, [((x, y + dy, rail_z - 0.1), (0.0, 0.0, -1.0)) for dy in (-1.36, 1.36)])

    # the links: one long bolt down through the bar's eye, a spacer and the lower arm
    e = L.bar_eye
    arm = L.arm_top(e.x) + 0.005
    wt, rt = 0.08, 0.34
    z_eye = 0.21
    head = e.z + z_eye + rt + wt
    under = e.z - z_eye
    bush = [e.z + z_eye + rt / 2.0, under - rt / 2.0, arm + rt / 2.0, arm - 0.14 - rt / 2.0]
    wash = [e.z + z_eye + rt, under - rt - wt, arm + rt, arm - 0.14 - rt - wt]
    nominal = DRAWN["link_bolt"]
    rubber = Solid.revolve([(0.2, -rt / 2.0), (0.44, -rt / 2.0), (0.56, -rt * 0.15), (0.56, rt * 0.15), (0.44, rt / 2.0), (0.2, rt / 2.0)], 14, closed=True).mesh("fe_link_bushing")
    washer = Solid.tube(0.60, 0.2, 0.0, wt, 14).mesh("fe_link_washer")
    spacer = Solid.tube(0.28, 0.2, arm + rt + wt, under - rt - wt, 18)
    rod = fasteners.bolt_mesh(nominal, L.link_len).copy()
    rod.materials.clear()
    for name, word in L.sides:
        sd, pre = L.side(name), f"faxle.{name}"
        b.part(f"{pre}.sway_link", rod, at=sd.p(e.x, e.y, head))
        b.fasteners(f"{pre}.sway_link.nut", f"{word} sway bar link nut", fasteners.nut_mesh(nominal), [(sd.p(e.x, e.y, wash[3]), (0.0, 0.0, -1.0))])
        b.part(f"{pre}.sway_link_spacer", spacer.copy().move(sd.sign * e.x, e.y, 0.0))
        for k in range(4):
            b.part(f"{pre}.sway_link_bushing", rubber, index=k + 1, at=sd.p(e.x, e.y, bush[k]))
            b.part(f"{pre}.sway_link_washer", washer, index=k + 1, at=sd.p(e.x, e.y, wash[k]))


def _along_x(outline_yz, x0, x1):
    from f150.shapes import xprism

    return xprism(outline_yz, x0, x1)


def build(b, L):
    _arms(b, L)
    _strut(b, L)
    _sway(b, L)
