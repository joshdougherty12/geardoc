"""Coil springs and their seats and retainers, spring towers, jounce bumpers, shocks, radius arms and their brackets."""

import math

from f150 import fasteners
from f150.shapes import ycyl
from f150.solid import Solid, arc, rrect

from ..common import kit, springs
from . import hardware

# Printed in Ford's parts catalog (see docs/VEHICLE_SPEC.md): M12-1.75 x 30 with a nut.
FRAME_BRACKET_BOLT = (12.0, 30.0)

# Sizes the sources do not print, drawn at these sizes (see docs/VEHICLE_SPEC.md).
DRAWN = {
    "radius_arm_stud": ("3/4", "1/2"),  # thread into the axle arm, thread for the spring's lower retainer nut
    "radius_arm_lower_bolt": ("3/4", 1.25),
    "radius_arm_rear_nut": "3/4",
    "axle_bracket_screw": ("5/16", 0.75),
    "spring_lower_nut": "1/2",
    "spring_upper_screw": ("5/16", 1.25),
    "shock_upper_nut": "3/8",
    "shock_lower_bolt": ("1/2", 2.4),
    "jounce_bumper_screw": ("5/16", 0.75),
    "frame_bracket_bolt_hex_mm": 19.0,
    "coil_turns": 7.5,
}

SHOCK_MATERIALS = ["paint_chassis_black", "rubber_black", "steel_machined"]
RUBBER_STEEL = ["rubber_black", "steel_stamped"]
JAW_X = 1.25  # half width of the radius arm's jaws
STUD_COLLAR = (1.125, 0.47)  # hex and height of the collar on the radius arm stud
RETAINER_Z = 0.86  # top of the lower retainer's cup, above the seat
BRACKET_T = 0.25  # the frame bracket's plate, which the radius arm's insulators clamp
ARM_SECTIONS = [(0.0, 2.3, 4.9), (1.0, 1.9, 3.0), (2.5, 1.7, 2.5), (9.0, 1.4, 2.2), (18.0, 1.3, 1.7)]  # distance along the arm, width, height
ROD_R = 0.62
UPPER_CLIP_DEG = 150.0


def _on_arm(L, shape):
    """Move a shape drawn along Z (z = distance along the radius arm) into the spring frame."""
    return shape.aim(L.arm_axis, L.arm_p0)


def radius_arm(L):
    """Radius arm in the spring frame: jaws over and under the axle arm, a beam to the rear, a threaded end through the frame bracket."""
    length = L.arm_length
    y0, y1 = L.jaw_y
    z0, z1 = L.pad_z, L.pad_z + L.jaw_t
    arm = Solid.block(-JAW_X, JAW_X, y0, y1, z0, z1, chamfer=0.06)
    arm.fuse(
        Solid.block(-JAW_X, JAW_X, y0, y1, -z1, -z0, chamfer=0.06),
        Solid.block(-JAW_X, JAW_X, L.tube_r + 0.05, L.arm_p0[1] + 0.15, -z1, z1, chamfer=0.06),
    )
    rod_start = length - 3.4
    rings = [(s, rrect(w, h, min(w, h) * 0.3, 4)) for s, w, h in ARM_SECTIONS]
    rings.append((rod_start, rrect(2.0 * ROD_R, 2.0 * ROD_R, ROD_R - 1e-4, 4)))
    beam = Solid.stack(rings)
    shoulder = length - BRACKET_T / 2.0 - 1.18
    rod = Solid.revolve([(ROD_R, rod_start - 0.1), (ROD_R, shoulder - 0.25), (0.9, shoulder - 0.12), (0.9, shoulder), (0.37, shoulder), (0.37, length + 2.2), (0.3, length + 2.3)], 20)
    arm.fuse(_on_arm(L, beam.join(rod)))
    arm.cut(
        Solid.cyl(0.39, z0 - 0.1, z1 + 0.1, 14),
        Solid.cyl(0.39, -z1 - 0.1, -z0 + 0.1, 14),
        ycyl(0.14, y0 - 0.1, y0 + 0.6, 0.0, (z0 + z1) / 2.0, 10),
        ycyl(0.14, y0 - 0.1, y0 + 0.6, 0.0, -(z0 + z1) / 2.0, 10),
    )
    return arm


def insulators(L):
    """Radius arm insulators either side of the frame bracket (slot 0), with the retainer, spacer and washer (slot 1)."""
    length = L.arm_length
    h = BRACKET_T / 2.0
    front = Solid.revolve([(0.5, length - h - 1.02), (1.25, length - h - 1.02), (1.4, length - h - 0.6), (1.4, length - h - 0.14), (0.78, length - h), (0.5, length - h)], 24, closed=True)
    rear = Solid.revolve([(0.5, length + h), (0.78, length + h), (1.4, length + h + 0.14), (1.4, length + h + 0.5), (1.25, length + h + 0.84), (0.5, length + h + 0.84)], 24, closed=True)
    steel = Solid.revolve([(0.4, length - h - 1.18), (1.5, length - h - 1.18), (1.5, length - h - 0.9), (1.42, length - h - 0.9), (1.42, length - h - 1.04), (0.4, length - h - 1.04)], 24, closed=True)
    steel.join(Solid.tube(0.5, 0.385, length - h - 1.04, length + h + 0.84, 16), Solid.tube(1.5, 0.385, length + h + 0.84, length + h + 0.96, 24))
    return _on_arm(L, front.join(rear).join(steel, material=1))


def rear_nut_s(L):
    """Where the rear nut's bearing face is, along the arm."""
    return L.arm_length + BRACKET_T / 2.0 + 0.96


def frame_bracket(L):
    """Radius arm frame bracket: a plate across the arm's end, hung under the frame rail and carried up its outer face. Two rivet heads and one bolt hole."""
    length = L.arm_length
    h = BRACKET_T / 2.0
    # Drawn in the arm's own frame, where +Y is roughly down: a channel open to the front.
    web = Solid.block(-1.7, 1.7, -3.6, 1.7, length - h, length + h, chamfer=0.03)
    web.cut(Solid.cyl(0.8, length - 1.0, length + 1.0, 20))
    sides = [Solid.block(sx * 1.7 - 0.09, sx * 1.7 + 0.09, -3.6, 1.7, length - 2.2, length + h) for sx in (-1.0, 1.0)]
    bracket = _on_arm(L, web.fuse(*sides))
    rx, fz = L.arm_rail_x, L.arm_frame_z
    py = L.arm_p1[1]
    bracket.cut(Solid.block(-12.0, 4.0, py - 6.0, py + 6.0, fz, fz + 8.0))  # nothing stands above the rail's underside ...
    bracket.fuse(
        Solid.block(rx - L.rail_w, rx + 0.15, py - 2.6, py + 1.3, fz - 0.16, fz),  # ... but the plate under it
        Solid.block(rx, rx + 0.15, py - 2.6, py + 1.3, fz - 0.16, fz + 3.2, chamfer=0.03),  # and the plate up its outer face
    )
    bx, by, bz = frame_bolt_seat(L)
    bracket.cut(Solid.cyl(0.26, -1.0, 1.0, 12).rot("y", 90).move(bx, by, bz))
    for y in (py - 1.9, py + 0.6):
        bracket.join(Solid.revolve([(0.34, 0.0), (0.3, 0.1), (0.17, 0.18), (0.0, 0.2)], 12).rot("y", 90).move(rx + 0.15, y, fz + 1.2))
    return bracket


def frame_bolt_seat(L):
    return (L.arm_rail_x + 0.15, L.arm_p1[1] - 0.65, L.arm_frame_z + 2.3)


def spring_seat(L):
    z0, z1 = L.seat_plate_z, L.seat_top
    r = L.spring_ro + 0.15
    return Solid.revolve([(0.80, z0), (r, z0), (r + 0.08, z0 + 0.5), (r, z0 + 0.5), (r - 0.07, z1), (0.80, z1)], 40, closed=True)


def coil_spring(L):
    """Coil spring standing on the seat, wound to the installed height with closed ends."""
    wire = L.spring_wire_r
    turns = DRAWN["coil_turns"]
    per_turn = 24

    def height(pitch):
        z = wire
        for i in range(1, int(turns * per_turn) + 1):
            t = i / per_turn
            edge = min(t, turns - t)
            z += max(pitch * min(1.0, max(edge, 0.0) / 0.75), 2.0 * wire) / per_turn
        return z + wire

    lo, hi = 2.0 * wire, 6.0
    for _ in range(40):
        mid = (lo + hi) / 2.0
        if height(mid) < L.spring_h:
            lo = mid
        else:
            hi = mid
    return Solid.helix(L.spring_ro - wire, wire, (lo + hi) / 2.0, turns, per_turn, 10).move(0.0, 0.0, L.seat_top)


def lower_retainer(L):
    """Lower retainer: a cup over the radius arm stud with a finger that holds down the end of the coil."""
    z0 = L.seat_top
    top = z0 + RETAINER_Z
    cup = Solid.revolve([(0.92, z0), (1.0, z0), (1.0, top + 0.08), (0.27, top + 0.08), (0.27, top), (0.92, top)], 28, closed=True)
    finger = Solid.prism(arc(L.spring_ro - 0.15, 6.0, 58.0, 8) + arc(0.96, 58.0, 6.0, 4), top, top + 0.08)
    return cup.join(finger)


def upper_retainer(L):
    """Upper retainer: a clip under the last coil, drawn up to the tower by its screw."""
    z = L.spring_top - 2.0 * L.spring_wire_r - 0.10
    clip = Solid.block(1.25, L.spring_ro + 0.35, -0.55, 0.55, z - 0.07, z, chamfer=0.02)
    clip.join(Solid.tube(0.28, 0.165, z, L.spring_top, 12).move(1.6, 0.0, 0.0))
    return clip.rot("z", UPPER_CLIP_DEG)


def upper_screw_seat(L):
    a = math.radians(UPPER_CLIP_DEG)
    return (1.6 * math.cos(a), 1.6 * math.sin(a), L.spring_top - 2.0 * L.spring_wire_r - 0.17)


def tower(L):
    """Spring and shock bracket on the frame rail: upper spring seat, shock mount and the shelf the jounce bumper hangs from."""
    rx, t = L.rail_x_local, L.tower_t
    top = L.spring_top
    y0, y1 = -3.25, 5.95
    shelf = L.frame_z - 0.15
    solid = Solid.block(rx, rx + 0.15, y0, y1, shelf, top + t, chamfer=0.03)
    plate = Solid.block(rx, L.spring_ro + 0.45, y0, y1, top, top + t)
    rim = Solid.tube(L.spring_ro + 0.22, L.spring_ro + 0.12, top - 0.45, top + 0.02, 40)
    bx, by = L.bumper_xy
    under = Solid.block(rx - L.rail_w + 0.2, rx + 0.15, by - 1.3, by + 1.95, shelf, L.frame_z)
    solid.fuse(plate, rim, under)
    for y in (y0, y1 - 0.12):
        gusset = Solid.prism([(rx + 0.1, top - 3.6), (rx + 0.1, top + t), (rx + 3.4, top + t), (rx + 3.4, top - 0.2)], -y - 0.12, -y).rot("x", 90)
        solid.join(gusset)
    sx, sy = L.shock_xy
    ux, uy, _ = upper_screw_seat(L)
    solid.cut(Solid.cyl(0.26, top - 0.2, top + t + 0.2, 14).move(sx, sy, 0.0), Solid.cyl(0.14, top - 0.2, top + t + 0.2, 10).move(ux, uy, 0.0), Solid.cyl(0.14, shelf - 0.2, L.frame_z + 0.2, 10).move(bx, by + 1.45, 0.0))
    return solid


def jounce_bumper(L):
    """Jounce bumper: rubber (slot 0) on a steel base (slot 1), hung under the tower's shelf over the axle arm."""
    bx, by = L.bumper_xy
    z1 = L.frame_z - 0.15
    rubber = Solid.revolve([(0.0, z1 - 1.85), (0.45, z1 - 1.85), (0.72, z1 - 1.6), (0.95, z1 - 0.7), (0.95, z1 - 0.12)], 24).move(bx, by, 0.0)
    base = Solid.block(bx - 0.95, bx + 0.95, by - 1.05, by + 1.9, z1 - 0.12, z1, chamfer=0.02)
    return rubber.join(base, material=1)


def shock_bracket(L):
    """Shock lower bracket: a clevis that sits astride the radius arm."""
    sx, sy = L.shock_xy
    s = (sy - L.arm_p0[1]) / L.arm_axis[1]
    cx, _, cz = L.arm_point(s)
    w, h = _section(s)
    # the arm's crown is highest at the bracket's front edge
    s_front = (sy - 0.7 - L.arm_p0[1]) / L.arm_axis[1]
    top = L.arm_point(s_front)[2] + _section(s_front)[1] / 2.0 + 0.03
    eye_z = L.shock_lower_z
    bracket = Solid.block(cx - w / 2.0, cx + w / 2.0 + 0.2, sy - 0.7, sy + 0.7, top, top + 0.16, chamfer=0.02)
    for x0, x1 in ((sx - 0.87, sx - 0.72), (sx + 0.72, sx + 0.87)):
        bracket.join(Solid.block(x0, x1, sy - 0.65, sy + 0.65, top + 0.1, eye_z + 0.75, chamfer=0.03))
    return bracket


def _section(s):
    """Width and height of the radius arm's beam ``s`` along it."""
    for (s0, w0, h0), (s1, w1, h1) in zip(ARM_SECTIONS, ARM_SECTIONS[1:]):
        if s0 <= s <= s1:
            t = (s - s0) / (s1 - s0)
            return w0 + (w1 - w0) * t, h0 + (h1 - h0) * t
    return ARM_SECTIONS[-1][1:]


def axle_bracket(L):
    """Bracket across the front of the radius arm's jaws, round the front of the axle arm's tube."""
    y0 = L.jaw_y[0]
    z1 = L.pad_z + L.jaw_t
    strap = Solid.block(-0.85, 0.85, y0 - 0.14, y0 - 0.02, -z1, z1, chamfer=0.02)
    mid = (L.pad_z + z1) / 2.0
    strap.cut(ycyl(0.17, y0 - 0.3, y0 + 0.1, 0.0, mid, 10), ycyl(0.17, y0 - 0.3, y0 + 0.1, 0.0, -mid, 10))
    return strap


def stud_mesh():
    """Radius arm stud: a hex collar with a thread below it into the axle arm and a thread above it for the spring's lower retainer nut."""
    lower, upper = DRAWN["radius_arm_stud"]
    af, collar = STUD_COLLAR

    def build():
        solid = fasteners._crowned_hex(af, 0.0, collar)
        r = fasteners.nominal_inches(upper) / 2.0
        solid.join(fasteners._shank(fasteners.nominal_inches(lower), 1.25), Solid.revolve([(r * 0.9, collar - 0.02), (r * 0.9, collar + 1.05), (r * 0.7, collar + 1.1)], 12))
        return solid

    return kit.custom_mesh(("radius_arm_stud", lower, upper), "radius_arm_stud", build, fasteners.DEFAULT_FINISH)


def build(b, L):
    shock_mesh = springs.shock(L.shock_len, body_d=2.0, lower="eye", upper="stud").mesh("faxle_shock")
    stud = stud_mesh()
    d_mm, len_mm = FRAME_BRACKET_BOLT
    frame_bolt = hardware.metric_bolt_nut_mesh(d_mm, len_mm, 0.37, DRAWN["frame_bracket_bolt_hex_mm"], 7.5, 10.0)
    z_jaw = L.pad_z + L.jaw_t
    mid = L.pad_z + L.jaw_t / 2.0
    for name in ("lh", "rh"):
        sp = L.spring_side(name)
        word = "Left" if name == "lh" else "Right"
        pre = f"faxle.{name}"
        up, down = sp.d(0.0, 0.0, 1.0), sp.d(0.0, 0.0, -1.0)
        axis = sp.d(*L.arm_axis)

        b.part(f"{pre}.radius_arm", sp.solid(radius_arm(L)), origin=sp.p(*L.arm_p0))
        b.fasteners(f"{pre}.radius_arm.upper_stud", f"{word} radius arm stud", stud, [(sp.p(0.0, 0.0, z_jaw), up)])
        b.fasteners(f"{pre}.radius_arm.lower_bolt", f"{word} radius arm lower bolt", fasteners.bolt_mesh(*DRAWN["radius_arm_lower_bolt"]), [(sp.p(0.0, 0.0, -z_jaw), down)])
        b.fasteners(f"{pre}.radius_arm.rear_nut", f"{word} radius arm rear nut", fasteners.nut_mesh(DRAWN["radius_arm_rear_nut"]), [(sp.p(*L.arm_point(rear_nut_s(L))), axis)])
        b.part(f"{pre}.radius_arm_insulators", sp.solid(insulators(L)), material=RUBBER_STEEL)
        b.part(f"{pre}.radius_arm_bracket", sp.solid(frame_bracket(L)))
        b.fasteners(f"{pre}.radius_arm_bracket.bolt", f"{word} radius arm frame bracket bolt", frame_bolt, [(sp.p(*frame_bolt_seat(L)), sp.d(1.0))])
        b.part(f"{pre}.radius_arm_axle_bracket", sp.solid(axle_bracket(L)))
        b.fasteners(
            f"{pre}.radius_arm_axle_bracket.screw",
            f"{word} radius arm bracket screw",
            fasteners.bolt_mesh(*DRAWN["axle_bracket_screw"], head="flange"),
            [(sp.p(0.0, L.jaw_y[0] - 0.14, z), sp.d(0.0, -1.0, 0.0)) for z in (mid, -mid)],
        )

        b.part(f"{pre}.spring_seat", sp.solid(spring_seat(L)))
        b.part(f"{pre}.coil_spring", sp.solid(coil_spring(L)), origin=sp.p(0.0, 0.0, L.seat_top))
        b.part(f"{pre}.spring_retainer_lower", sp.solid(lower_retainer(L)))
        b.fasteners(f"{pre}.spring_retainer_lower.nut", f"{word} spring lower retainer nut", fasteners.nut_mesh(DRAWN["spring_lower_nut"]), [(sp.p(0.0, 0.0, L.seat_top + RETAINER_Z + 0.08), up)])
        b.part(f"{pre}.spring_tower", sp.solid(tower(L)))
        b.part(f"{pre}.spring_retainer_upper", sp.solid(upper_retainer(L)))
        b.fasteners(f"{pre}.spring_retainer_upper.screw", f"{word} spring upper retainer screw", fasteners.bolt_mesh(*DRAWN["spring_upper_screw"], head="flange"), [(sp.p(*upper_screw_seat(L)), down)])
        b.part(f"{pre}.jounce_bumper", sp.solid(jounce_bumper(L)), material=RUBBER_STEEL)
        bx, by = L.bumper_xy
        b.fasteners(f"{pre}.jounce_bumper.screw", f"{word} jounce bumper screw", fasteners.bolt_mesh(*DRAWN["jounce_bumper_screw"], head="flange"), [(sp.p(bx, by + 1.45, L.frame_z - 0.27), down)])

        sx, sy = L.shock_xy
        b.part(f"{pre}.shock", shock_mesh, at=sp.p(sx, sy, L.shock_lower_z), material=SHOCK_MATERIALS)
        b.part(f"{pre}.shock_bracket", sp.solid(shock_bracket(L)))
        nominal, length = DRAWN["shock_lower_bolt"]
        # head toward the tire
        b.fasteners(f"{pre}.shock.lower_bolt", f"{word} shock lower bolt", kit.bolt_nut_mesh(nominal, length, 1.74), [(sp.p(sx + 0.87, sy, L.shock_lower_z), sp.d(1.0))])
        b.fasteners(f"{pre}.shock.upper_nut", f"{word} shock upper nut", fasteners.nut_mesh(DRAWN["shock_upper_nut"], style="washer", washer_od_in=1.1), [(sp.p(sx, sy, L.shock_upper_z + 0.43), up)])
