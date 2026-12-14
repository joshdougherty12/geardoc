"""Engine mounts, their brackets on the body, and the lifting hooks."""

from mathutils import Vector

from assets.common import kit
from f150 import fasteners
from f150.shapes import xcyl, ycyl, yprism, ytube
from f150.solid import Solid, circle, hull2d, lugs

from .layout import DRAWN, SIDES

EAR = 1.62  # half the insulator's length along the through bolt
PIN_Z = 1.0
WALL_X = 13.28  # where the bracket's foot stands: the inner face of the body's front rail
WALL_BOLT_Z = 0.6


def insulator(L):
    """Left-hand one: steel plate on the block's boss, rubber, and the sleeve the through bolt runs in."""
    x, y, z = L.mount
    px = L.mount_pin_x
    plate = Solid.block(x, x + 0.16, y - 1.7, y + 1.7, z - 0.9, z + 0.9, chamfer=0.04)
    for dy in (-1.15, 1.15):
        plate.cut(xcyl(0.23, x - 0.5, x + 0.5, y + dy, z, 12))
    rubber = yprism(hull2d([(x + 0.16, z - 0.8), (x + 0.16, z + 0.8), (px - 0.5, PIN_Z + 0.62), (px - 0.5, PIN_Z - 0.62)] + circle(0.62, 24, centre=(px, PIN_Z))), y - 0.72, y + 0.72).bevel(0.08, 40.0)
    cheeks = yprism(hull2d(circle(0.75, 24, centre=(px, PIN_Z)) + [(px - 1.2, PIN_Z + 0.7), (px - 1.2, PIN_Z - 0.5)]), y - 0.8, y + 0.8)
    cheeks.cut(yprism(hull2d(circle(0.6, 24, centre=(px, PIN_Z)) + [(px - 2.0, PIN_Z + 0.55), (px - 2.0, PIN_Z - 0.4)]), y - 0.7, y + 0.7), ycyl(0.4, y - 2.0, y + 2.0, px, PIN_Z, 20))
    sleeve = ytube(0.42, 0.26, y - EAR, y + EAR, px, PIN_Z, 24)
    shell = plate.join(cheeks, sleeve)
    rubber.cut(ycyl(0.42, y - 2.0, y + 2.0, px, PIN_Z, 24))
    return rubber.join(shell, material=1)


def bracket(L):
    """Left-hand one: a pressed box from its foot on the body to two ears at the through bolt."""
    y = L.mount[1]
    px = L.mount_pin_x
    t = 0.11
    out = None
    side = hull2d(circle(0.62, 24, centre=(px, PIN_Z)) + [(WALL_X, -1.5), (WALL_X, 1.5), (px + 2.0, 1.55), (px + 1.6, 0.0)])
    for s in (-1.0, 1.0):
        y0, y1 = sorted((y + s * (EAR + 0.02), y + s * (EAR + 0.02 + t)))
        web = yprism(side, y0, y1).cut(ycyl(0.27, y0 - 1.0, y1 + 1.0, px, PIN_Z, 14), ycyl(0.55, y0 - 1.0, y1 + 1.0, 11.6, 0.55, 20))
        out = web if out is None else out.fuse(web)
    floor = Solid.loft([[(x, y - EAR - 0.1, z - 0.11), (x, y + EAR + 0.1, z - 0.11), (x, y + EAR + 0.1, z), (x, y - EAR - 0.1, z)] for x, z in ((px + 1.4, 0.2), (WALL_X, -1.4))])
    foot = Solid.block(WALL_X - 0.13, WALL_X, y - 2.6, y + 2.6, -1.9, 1.6, chamfer=0.04)
    out.fuse(floor, foot)
    return out.cut(*[xcyl(0.23, WALL_X - 1.0, WALL_X + 1.0, y + dy, WALL_BOLT_Z, 12) for dy in (-1.0, 1.0)])


HOOK_BOLTS = [(1.7, 11.9), (3.3, 11.9)]  # v, u on the end of a head


def _hook(L, side, end):
    """A lifting eye on one end of a head, and its two bolts' (point, way out)."""
    s = L.sign(side)
    y0 = L.head_y[side] + end * L.head_half
    plate = Solid.prism(hull2d(circle(0.42, 24, centre=(1.7, 0.0)) + circle(0.42, 24, centre=(3.3, 0.0)) + circle(0.6, 28, centre=(2.5, 2.5))), 0.0, 0.16)
    plate.cut(Solid.cyl(0.33, -1.0, 1.0, 20).move(2.5, 2.5, 0.0), *[Solid.cyl(0.2, -1.0, 1.0, 12).move(v, 0.0, 0.0) for v in (1.7, 3.3)])
    # (x, y, z) as drawn becomes (v, u, out from the head's end)
    plate.rot("x", 90.0)  # y -> z (u), z -> -y (toward the front)
    local_end = end if side == "rh" else -end
    if local_end > 0.0:
        plate.mirror("y")
    plate.move(0.0, local_end * L.head_half, HOOK_BOLTS[0][1]).rot("y", -45.0)
    if side == "lh":
        plate.rot("z", 180.0)
    plate.move(0.0, L.head_y[side], 0.0)
    out = Vector((0.0, end, 0.0))
    return plate, [(L.p(side, u, v, y0) + out * 0.16, out) for v, u in HOOK_BOLTS]


def build(b, L):
    x, y, z = L.mount
    px = L.mount_pin_x
    size, length = DRAWN["mount_bolt"]
    block_bolt = fasteners.bolt_mesh(size, length, head="lock")
    size, length, grip = DRAWN["through_bolt"]
    through = kit.bolt_nut_mesh(size, length, grip, washer=True)
    size, length = DRAWN["bracket_bolt"]
    body_bolt = fasteners.bolt_mesh(size, length, head="washer")
    for side in SIDES:
        s = L.sign(side)
        mount, arm = insulator(L), bracket(L)
        if s < 0.0:
            mount.mirror("x")
            arm.mirror("x")
        b.part(f"eng.mount.insulator_{side}", mount, origin=(s * px, y, PIN_Z), material=["rubber_black", "steel_stamped"])
        b.fasteners(f"eng.mount.insulator_{side}.bolt", "Engine mount bolt", block_bolt, [((s * (x + 0.16), y + dy, z), (s, 0.0, 0.0)) for dy in (-1.15, 1.15)])
        b.fasteners(f"eng.mount.insulator_{side}.through_bolt", "Engine mount through bolt", through, [((s * px, y - grip / 2.0, PIN_Z), (0.0, -1.0, 0.0))])
        b.part(f"eng.mount.bracket_{side}", arm, origin=(s * 11.0, y, 0.5))
        b.fasteners(f"eng.mount.bracket_{side}.bolt", "Engine bracket bolt", body_bolt, [((s * (WALL_X - 0.13), y + dy, WALL_BOLT_Z), (-s, 0.0, 0.0)) for dy in (-1.0, 1.0)])

    front, front_bolts = _hook(L, "rh", -1.0)
    rear, rear_bolts = _hook(L, "lh", 1.0)
    b.part("eng.mount.lift_hooks", front.join(rear), origin=(0.0, L.head_y["rh"], 10.0))
    size, length = DRAWN["hook_bolt"]
    b.fasteners("eng.mount.lift_hooks.bolt", "Lifting hook bolt", fasteners.bolt_mesh(size, length, head="lock"), front_bolts + rear_bolts)
