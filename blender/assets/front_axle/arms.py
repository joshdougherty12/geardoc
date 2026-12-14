"""The two axle arms, the right arm's pivot bracket and the pivot bolts."""

import math

from f150 import fasteners
from f150.shapes import cyl_between, xcyl, xtube, ycyl, yprism, ytube, zprism
from f150.solid import Solid

from ..common import kit

# Sizes the sources do not print, drawn at these sizes (see docs/VEHICLE_SPEC.md).
DRAWN = {
    "pivot_bolt": ("5/8", 3.9),
    "pivot_bracket_bolt": ("1/2", 1.25),
}

MATERIALS = ["paint_chassis_black", "rubber_black", "steel_machined"]
HORN_Y = 1.2  # half thickness of the yoke's horns
TUBE_BORE = 1.10


def yoke_end(L, inner_x):
    """Knuckle yoke, tube and radius arm seats of an axle arm, in the wheel-end frame. The tube runs inboard to ``inner_x``."""
    j = -L.j
    tube_end = j - 2.1
    arm = xtube(L.tube_r, TUBE_BORE, inner_x, tube_end, segments=40)
    upper = yprism([(j - 3.1, 1.3), (j - 2.5, 4.2), (j - 1.2, 4.55), (j - 1.2, 3.6), (j - 2.1, 3.3), (j - 2.1, 1.3)], -HORN_Y, HORN_Y)
    lower = yprism([(j - 3.8, -1.3), (j - 2.1, -1.3), (j - 1.5, -2.0), (j + 0.2, -3.45), (j + 0.3, -4.6), (j - 0.8, -4.2), (j - 2.8, -2.9)], -HORN_Y, HORN_Y)
    a0, a1 = L.arm_upper
    upper_ear = cyl_between(L.kp_point(a0), L.kp_point(a1), 1.15, 32)
    b0, b1 = L.arm_lower
    lower_ear = cyl_between(L.kp_point(b0), L.kp_point(b1), 1.05, 32)
    # the lower ear is cut back on the wheel side, where the knuckle's web passes
    lower_ear.cut(Solid.block(0.68, 3.0, -3.0, 3.0, -0.3, 1.5).aim(L.kp_dir, L.kp_point(b0)))
    # seats for the radius arm, above and below the tube
    sx = L.spring_x - L.half
    pads = [Solid.block(sx - 1.4, sx + 1.4, -1.15, 1.15, s * 1.1, s * L.pad_z) for s in (1.0, -1.0)]
    arm.fuse(upper, lower, upper_ear, lower_ear, *pads)
    arm.cut(
        xcyl(TUBE_BORE, inner_x - 0.2, tube_end + 0.2, segments=32),
        cyl_between(L.kp_point(a0 - 0.3), L.kp_point(a1 + 0.3), 0.56, 24),
        cyl_between(L.kp_point(b0 - 0.3), L.kp_point(b1 + 0.3), 0.41, 20),
        # threaded holes for the radius arm's stud and lower bolt
        Solid.cyl(0.36, 0.9, L.pad_z + 0.1, 12).move(sx, 0.0, 0.0),
        Solid.cyl(0.36, -L.pad_z - 0.1, -0.9, 12).move(sx, 0.0, 0.0),
    )
    return arm


def pivot_eye(L, pivot):
    """The eye at an arm's inboard end, and the cutter for its bore: the pivot bolt runs front to rear."""
    px, py, pz = pivot
    h = L.eye_half
    return ycyl(L.eye_r, py - h, py + h, px, pz, 40, chamfer=0.06), ycyl(L.pivot_bushing_r, py - h - 0.3, py + h + 0.3, px, pz, 32)


def bushing(L, pivot):
    """Pivot bushing: rubber in a steel sleeve (material slots 1 and 2)."""
    px, py, pz = pivot
    h = L.eye_half
    rubber = ytube(L.pivot_bushing_r - 0.004, 0.46, py - h - 0.07, py + h + 0.07, px, pz, 32).set_material(1)
    return rubber.join(ytube(0.46, 0.33, py - h - 0.02, py + h + 0.02, px, pz, 24), material=2)


def arm_lh(L):
    """Left axle arm: yoke and tube, the pocket the carrier bolts to, and the beam on to the pivot on the truck's right."""
    sd = L.side("lh")
    dx, fy, ft = L.diff_x, L.face_y, L.flange_plate_t
    arm = sd.solid(yoke_end(L, L.left_neck_x + 0.10 - L.half))
    front = fy - ft
    plate = yprism(L.cover_outline(), front, fy)
    pocket = Solid.revolve([(r * 0.95, x) for r, x in L.body_profile], 48).rot("y", 90).move(dx, 0.0, 0.0)
    pocket.cut(Solid.block(-40.0, 40.0, front - 0.01, 20.0, -12.0, 12.0))
    # filler plug boss on the pocket's closed front face
    seat, out = fill_plug_seat(L)
    boss = cyl_between([s - o * 0.8 for s, o in zip(seat, out)], seat, 0.80, 24)
    # a neck from the tube to the pocket, and the beam from the pocket to the pivot
    edge = L.cover_centre[0] + L.cover_size[0] / 2.0
    neck = zprism([(edge + 0.12, -1.3), (edge + 3.4, -1.3), (edge + 1.0, front), (edge - 0.6, front), (edge - 0.6, fy), (edge + 0.12, fy)], -1.2, 1.2)
    px, py, pz = L.pivot_lh
    y0, y1 = L.beam_y
    x0 = L.cover_centre[0] - L.cover_size[0] / 2.0 + 0.4
    x1 = px + 0.5
    beam = Solid.loft(
        [
            [(x0, y0 - 0.3, -1.9), (x0, y1, -1.9), (x0, y1, 1.9), (x0, y0 - 0.3, 1.9)],
            [(x0 - 1.6, y0, -1.5), (x0 - 1.6, y1, -1.5), (x0 - 1.6, y1, 1.5), (x0 - 1.6, y0, 1.5)],
            [(x1, y0, -1.1), (x1, y1 - 0.2, -1.1), (x1, y1 - 0.2, 1.1), (x1, y0, 1.1)],
        ]
    )
    eye, bore = pivot_eye(L, L.pivot_lh)
    arm.fuse(plate, pocket, boss, neck, beam, eye)
    cuts = [
        Solid.revolve(L.cavity_profile, 40).rot("y", 90).move(dx, 0.0, 0.0),
        bore,
        cyl_between([s - o * 2.0 for s, o in zip(seat, out)], [s + o * 0.1 for s, o in zip(seat, out)], 0.53, 16),
    ]
    for x, z in L.cover_bolt_points():
        cuts.append(ycyl(0.16, front + 0.08, fy + 0.1, x, z, 10))
    arm.cut(*cuts)
    return arm.join(bushing(L, L.pivot_lh))


def fill_plug_seat(L):
    """Where the filler plug's bearing face sits on the left arm's pocket, and which way it comes out."""
    x, z = L.fill_plug
    profile = L.body_profile
    rel = x - L.diff_x
    r = profile[-1][0]
    for (r0, x0), (r1, x1) in zip(profile, profile[1:]):
        if x0 <= rel <= x1:
            r = r0 + (r1 - r0) * (rel - x0) / (x1 - x0)
            break
    r = r * 0.95 + 0.10
    y = -math.sqrt(r * r - z * z)
    return (x, y, z), (0.0, y / r, z / r)


def arm_rh(L):
    """Right axle arm: yoke and tube, then an arm swept back to the pivot behind the centre joint."""
    sd = L.side("rh")
    xe = L.right_tube_end
    arm = sd.solid(yoke_end(L, -(L.half + xe)))
    px, py, pz = L.pivot_rh
    web = zprism([(xe - 5.0, 0.8), (xe, 0.8), (xe, 2.2), (px - 0.9, py - 0.9), (px - 0.9, py + 0.9), (xe - 0.6, 4.0)], -1.0, 1.0)
    eye, bore = pivot_eye(L, L.pivot_rh)
    arm.fuse(web, eye)
    arm.cut(bore, xcyl(TUBE_BORE, xe - 6.0, xe + 0.2, segments=32))
    return arm.join(bushing(L, L.pivot_rh))


REAR_TAB = 1.3  # the pivot bracket's top plate runs this far behind its rear wall, as far as the oil pan allows
REAR_BOLT = 0.7  # the two vertical bolts, behind the rear wall
PIVOT_BRACKET_TOP = 3.3  # top of the bracket's top plate, above the axle centreline
TONGUE_T = 0.25  # the frame crossmember's tongue lies on that plate; the two vertical bolts go down through both


def bracket_walls(L, pivot):
    """Y of the front face of the front wall and of the rear face of the rear wall of a pivot bracket."""
    half = L.eye_half + 0.10 + L.bracket_wall
    return pivot[1] - half, pivot[1] + half


def pivot_bracket_rh(L):
    """Right axle pivot bracket: it straddles the right arm's eye and bolts to the crossmember, two bolts forward and two from above at the rear."""
    px, py, pz = L.pivot_rh
    t = L.bracket_wall
    y0, y1 = bracket_walls(L, L.pivot_rh)
    w = 1.6
    top = PIVOT_BRACKET_TOP
    bracket = Solid.block(px - w, px + w, y0, y0 + t, -1.0, top + 1.5, chamfer=0.04)
    bracket.fuse(
        Solid.block(px - w, px + w, y1 - t, y1, -1.0, top, chamfer=0.04),
        Solid.block(px - w, px + w, y0, y1 + REAR_TAB, top - t, top),
        # gussets
        Solid.block(px - w, px - w + 0.2, y0, y1, 1.6, top),
        Solid.block(px + w - 0.2, px + w, y0, y1, 1.6, top),
    )
    cuts = [ycyl(0.33, y0 - 0.2, y1 + 0.2, px, pz, 16)]
    for x in bolt_x(L):
        cuts.append(ycyl(0.27, y0 - 0.2, y0 + t + 0.2, x, top + 0.8, 12))
        cuts.append(Solid.cyl(0.27, top - t - 0.2, top + 0.2, 12).move(x, y1 + REAR_BOLT, 0.0))
    bracket.cut(*cuts)
    return bracket


def bolt_x(L):
    return (L.pivot_rh[0] + 1.0, L.pivot_rh[0] - 1.0)


def build(b, L):
    b.part("faxle.arm_lh", arm_lh(L), origin=(L.diff_x, L.face_y, 0.0), material=MATERIALS)
    b.part("faxle.arm_rh", arm_rh(L), origin=(-L.spring_x, 0.0, 0.0), material=MATERIALS)
    b.part("faxle.pivot_bracket_rh", pivot_bracket_rh(L))

    nominal, length = DRAWN["pivot_bolt"]
    for name, pivot in (("lh", L.pivot_lh), ("rh", L.pivot_rh)):
        y0, y1 = bracket_walls(L, pivot)
        bolt = kit.bolt_nut_mesh(nominal, length, y1 - y0)
        b.fasteners(f"faxle.arm_{name}.pivot_bolt", f"{'Left' if name == 'lh' else 'Right'} axle arm pivot bolt", bolt, [((pivot[0], y0, pivot[2]), (0.0, -1.0, 0.0))])

    y0, y1 = bracket_walls(L, L.pivot_rh)
    top = PIVOT_BRACKET_TOP
    # 1 and 2: the forward bolts, through the bracket's front wall into the crossmember's rear face
    placements = [((x, y0 + L.bracket_wall, top + 0.8), (0.0, 1.0, 0.0)) for x in bolt_x(L)]
    # 3 and 4: the rear bolts, down through the crossmember's tongue and the bracket's top plate
    placements += [((x, y1 + REAR_BOLT, top + TONGUE_T), (0.0, 0.0, 1.0)) for x in bolt_x(L)]
    b.fasteners("faxle.pivot_bracket_rh.bolt", "Right pivot bracket bolt", fasteners.bolt_mesh(*DRAWN["pivot_bracket_bolt"]), placements)
