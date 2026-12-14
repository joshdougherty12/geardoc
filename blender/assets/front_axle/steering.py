"""Steering linkage: drag link, tie rod, their rod ends and the two adjusting sleeves."""

from mathutils import Vector

from f150 import fasteners
from f150.shapes import cyl_between
from f150.solid import Solid

from . import hardware

# Sizes the sources do not print, drawn at these sizes (see docs/VEHICLE_SPEC.md).
DRAWN = {
    "ball_stud_nut": "9/16",  # castellated
    "sleeve_clamp_nut": "5/16",
}

BOSS_T = 0.90  # thickness of the eye a ball stud passes through, where that eye is not a knuckle's
SLEEVE_LEN = 3.7
ROD_R = 0.5
Z = Vector((0.0, 0.0, 1.0))


def socket(centre, up, boot, grip):
    """Ball socket with its boot and stud. ``up`` is +1 for a stud that points up, -1 for one that points down.

    ``boot`` is the gap the boot fills between the socket and the eye; ``grip`` the eye's thickness.
    """
    taper = 0.45 + boot
    profile = [(0.0, -0.5), (0.5, -0.5), (0.74, -0.3), (0.74, 0.35), (0.6, 0.45), (0.5, 0.45 + boot), (0.33, taper), (0.285, taper + grip), (0.26, taper + grip + 0.72), (0.2, taper + grip + 0.78), (0.0, taper + grip + 0.78)]
    solid = Solid.revolve(profile, 24)
    solid.join(Solid.cyl(0.1, -0.68, -0.48, 8))  # grease fitting
    if up < 0:
        solid.rot("x", 180)
    return solid.move(*centre)


def nut_seat(centre, up, boot, grip):
    """Where the stud nut's bearing face is, and which way the nut comes off."""
    return (centre[0], centre[1], centre[2] + up * (0.45 + boot + grip)), (0.0, 0.0, up)


def rod_end(L, centre, toward, up, boot, grip):
    """Rod end: socket and stud at ``centre``, threaded shank pointing ``toward`` the adjusting sleeve."""
    c, w = Vector(centre), Vector(toward).normalized()
    solid = socket(centre, up, boot, grip)
    solid.join(cyl_between(c + w * 0.35, c + w * 1.7, 0.50, 16, top_radius=0.40), cyl_between(c + w * 1.6, c + w * L.rod_end_len, 0.40, 16, chamfer=0.03))
    return solid


def bar(start, end, length, thread=2.2):
    """Rod from a socket at ``start`` toward ``end``, ``length`` long from the stud's centre, with a threaded end."""
    a, b = Vector(start), Vector(end)
    w = (b - a).normalized()
    solid = cyl_between(a + w * 0.35, a + w * 1.6, 0.56, 16, top_radius=ROD_R)
    solid.join(cyl_between(a + w * 1.5, a + w * (length - thread + 0.05), ROD_R, 16), cyl_between(a + w * (length - thread), a + w * length, 0.40, 16, chamfer=0.03))
    return solid


class Along:
    """Frame of a part drawn along Z and aimed from one point at another."""

    def __init__(self, start, end):
        self.start = Vector(start)
        self.direction = (Vector(end) - self.start).normalized()
        self.quat = Z.rotation_difference(self.direction)

    def solid(self, shape):
        return shape.aim(self.direction, self.start)

    def p(self, x, y, z):
        return tuple(self.start + self.quat @ Vector((x, y, z)))

    def d(self, x, y, z):
        return tuple(self.quat @ Vector((x, y, z)))


def clamp_stations():
    return (0.45, SLEEVE_LEN - 0.45)


def sleeve():
    """Adjusting sleeve with its two clamps and their bolts, along Z from z = 0. The clamp ears point to +X, the nuts sit on the -Y side."""
    tube = Solid.tube(0.62, 0.40, 0.0, SLEEVE_LEN, 24)
    tube.cut(Solid.block(0.3, 0.8, -0.05, 0.05, 0.25, SLEEVE_LEN - 0.25))
    for z in clamp_stations():
        band = Solid.tube(0.70, 0.62, z - 0.25, z + 0.25, 24)
        band.cut(Solid.block(0.3, 0.9, -0.06, 0.06, z - 0.3, z + 0.3))
        tube.join(band)
        for y0, y1 in ((0.06, 0.20), (-0.20, -0.06)):
            tube.join(Solid.block(0.62, 1.18, y0, y1, z - 0.25, z + 0.25, chamfer=0.02))
        bolt = fasteners._crowned_hex(0.5, 0.0, 0.2).join(fasteners._shank(0.3125, 0.78))
        tube.join(bolt.aim((0.0, 1.0, 0.0), (0.93, 0.20, z)))
    return tube


def build(b, L):
    # ---- where the four ball studs are (asset frame) -----------------------------
    sx, sy = L.steer_stud
    z0, z1 = L.steer_boss_z
    knuckle_lh = (L.half + sx, sy, L.rod_z)
    knuckle_rh = (-(L.half + sx), sy, L.rod_z)
    pitman = L.pitman_stud
    knuckle_boot = L.rod_z - 0.45 - z1
    knuckle_grip = z1 - z0
    # the tie rod's inner stud comes up through an eye in the drag link
    t = (pitman[0] - L.tie_rod_stud_x) / (pitman[0] - knuckle_rh[0])
    eye = tuple(p + (k - p) * t for p, k in zip(pitman, knuckle_rh))
    inner = (eye[0], eye[1], eye[2] - BOSS_T / 2.0 - 0.10 - 0.45)

    # ---- drag link: Pitman arm to the right knuckle --------------------------------
    drag = socket(pitman, 1.0, 0.15, BOSS_T)
    drag.join(bar(pitman, knuckle_rh, L.drag_link_len))
    boss = Solid.cyl(0.78, -BOSS_T / 2.0, BOSS_T / 2.0, 24, chamfer=0.05).move(*eye)
    boss.cut(Solid.cyl(0.31, -1.0, 1.0, 14).move(*eye))
    drag.join(boss, rod_end(L, knuckle_rh, Vector(pitman) - Vector(knuckle_rh), -1.0, knuckle_boot, knuckle_grip))
    b.part("faxle.steering.drag_link", drag, origin=eye)
    stud_nut = hardware.castle_nut_mesh(DRAWN["ball_stud_nut"])
    b.fasteners(
        "faxle.steering.drag_link.stud_nut",
        "Drag link ball stud nut",
        stud_nut,
        [nut_seat(pitman, 1.0, 0.15, BOSS_T), nut_seat(knuckle_rh, -1.0, knuckle_boot, knuckle_grip)],
    )

    # ---- tie rod: drag link to the left knuckle --------------------------------------
    tie = socket(inner, 1.0, 0.10, BOSS_T)
    tie.join(bar(inner, knuckle_lh, L.tie_rod_len), rod_end(L, knuckle_lh, Vector(inner) - Vector(knuckle_lh), -1.0, knuckle_boot, knuckle_grip))
    b.part("faxle.steering.tie_rod", tie, origin=inner)
    b.fasteners(
        "faxle.steering.tie_rod.stud_nut",
        "Tie rod ball stud nut",
        stud_nut,
        [nut_seat(inner, 1.0, 0.10, BOSS_T), nut_seat(knuckle_lh, -1.0, knuckle_boot, knuckle_grip)],
    )

    # ---- adjusting sleeves, over the gap between each rod and its outer rod end --------
    clamp_nut = fasteners.nut_mesh(DRAWN["sleeve_clamp_nut"])
    for node, label, rod_start, rod_len, outer in (
        ("faxle.steering.sleeve_drag", "Drag link sleeve clamp nut", pitman, L.drag_link_len, knuckle_rh),
        ("faxle.steering.sleeve_tie", "Tie rod sleeve clamp nut", inner, L.tie_rod_len, knuckle_lh),
    ):
        a, k = Vector(rod_start), Vector(outer)
        w = (k - a).normalized()
        rod_tip = a + w * rod_len
        end_tip = k - w * L.rod_end_len
        middle = (rod_tip + end_tip) / 2.0
        # drawn from the end nearer the truck's right, so both sleeves hang their clamp ears down
        ends = sorted((middle - w * SLEEVE_LEN / 2.0, middle + w * SLEEVE_LEN / 2.0), key=lambda v: v.x)
        frame = Along(ends[0], ends[1])
        b.part(node, frame.solid(sleeve()), origin=tuple(middle))
        b.fasteners(f"{node}.clamp_nut", label, clamp_nut, [(frame.p(0.93, -0.20, z), frame.d(0.0, -1.0, 0.0)) for z in clamp_stations()])
