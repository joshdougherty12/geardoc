"""The Autolite alternator on the right: case, fan, pulley, its bracket on the head and its adjusting arm."""

import math

from f150 import fasteners
from f150.shapes import bolt_circle, ycyl, yprism, yrevolve, ytube, zprism
from f150.solid import Solid, lugs, obround, rotate2d

from . import drive

EAR_HOLE = 0.2


def alternator(L):
    """Case round its own axis: two cast end frames, the steel stator between them, ears, lugs and terminals."""
    f, e = L.alt_front, L.alt_rear
    r = L.alt_case_r
    shell = r - 0.12
    s0, s1 = f + 1.35, f + 2.15  # the stator's band
    front = yrevolve([(0.0, f), (0.72, f), (0.95, f + 0.12), (1.95, f + 0.16), (shell - 0.2, f + 0.5), (shell, f + 0.85), (shell, s0), (0.0, s0)], segments=40)
    rear = yrevolve([(0.0, s1), (shell, s1), (shell, e - 0.95), (shell - 0.25, e - 0.45), (shell - 0.75, e - 0.12), (1.0, e - 0.06), (0.8, e), (0.0, e)], segments=40)
    cuts_front, cuts_rear = [], []
    for k in range(10):
        a = 36.0 * k
        cuts_front.append(Solid.block(1.15, 2.1, f - 0.2, f + 0.75, -0.21, 0.21).rot("y", a))
        cuts_rear.append(Solid.block(1.25, 2.15, e - 0.7, e + 0.3, -0.17, 0.17).rot("y", a))
        cuts_rear.append(Solid.block(shell - 0.45, shell + 0.4, e - 1.0, e - 0.62, -0.3, 0.3).rot("y", a + 18.0))
    front.cut(*cuts_front)
    rear.cut(*cuts_rear)
    # cooling ribs over the shoulders of both frames, between the windows
    for k in range(20):
        a = 18.0 * k + 9.0
        front.join(Solid.block(1.9, shell + 0.02, f + 0.14, f + 0.95, -0.05, 0.05).cut(Solid.block(0.0, 1.2, -1.2, 1.2, -1.0, 1.0).rot("z", 42.0).move(shell + 0.42, f + 0.12, 0.0)).rot("y", a))
        rear.join(Solid.block(shell - 0.1, shell + 0.05, s1 + 0.05, e - 1.02, -0.06, 0.06).rot("y", a))
    # four through-bolt lugs on the outside, front frame to rear frame
    for k in range(4):
        x, z = bolt_circle(4, shell + 0.06, 20.0)[k]
        for body, y0, y1 in ((front, f + 0.55, s0), (rear, s1, e - 0.6)):
            body.join(ycyl(0.27, y0, y1, x, z, 12))
        front.join(ycyl(0.14, f + 0.42, f + 0.56, x, z, 6))
    # ears: the pivot's on top, the adjusting arm's below, both on the front frame
    px, pz = L.alt_pivot[0] - L.alt[0], L.alt_pivot[1] - L.alt[1]
    ex, ez = L.alt_ear[0] - L.alt[0], L.alt_ear[1] - L.alt[1]
    py0, py1 = pivot_span(L)
    top = yprism(lugs([(px, pz, 0.42), (px * 0.6 - 0.45, pz * 0.62, 0.35), (px * 0.6 + 0.45, pz * 0.62, 0.35)], 0.4, 6), py0, py1)
    top.cut(ycyl(EAR_HOLE, py0 - 0.2, py1 + 0.2, px, pz, 12))
    ay0, ay1 = L.arm_y, L.arm_y + 0.5
    low = yprism(lugs([(ex, ez, 0.4), (ex * 0.6 - 0.4, ez * 0.7, 0.35), (ex * 0.6 + 0.4, ez * 0.7, 0.35)], 0.4, 6), ay0, ay1)
    low.cut(ycyl(EAR_HOLE, ay0 - 0.2, ay1 + 0.2, ex, ez, 12))
    body = front.join(rear, top, low)
    stator = ytube(r, r - 0.5, s0 - 0.02, s1 + 0.02, segments=44)
    stator.join(*[ytube(r + 0.015, r - 0.1, s0 + 0.1 + 0.2 * k, s0 + 0.2 + 0.2 * k, segments=44) for k in range(4)])
    # rear terminals, low on the outboard side: the battery post, the field and stator blades in their insulator
    studs = None
    for x, z, h in ((-1.75, -0.55, 0.45), (-1.35, -1.35, 0.35)):
        post = ycyl(0.2, e - 0.3, e + 0.1, x, z, 10)
        post.join(ycyl(0.1, e + 0.1, e + h, x, z, 8))
        studs = post if studs is None else studs.join(post)
    plate = Solid.block(-0.95, 0.1, e - 0.2, e + 0.14, -1.95, -1.3, chamfer=0.05)
    body.join(stator, material=1)
    body.join(studs, material=2)
    return body.join(plate, material=3)


def pivot_span(L):
    """Front and rear faces of the pivot ear."""
    return L.alt_front + 0.5, L.alt_front + 1.2


def fan(L):
    y = L.line_alt + 0.4
    disc = ytube(2.5, 0.3, y, y + 0.08, segments=40)
    for k in range(10):
        blade = Solid.block(1.35, 2.48, y + 0.07, y + 0.42, -0.04, 0.04).rot("y", 14.0, about=(1.35, 0.0, 0.0))
        disc.join(blade.rot("y", 36.0 * k))
    disc.cut(*[Solid.block(1.4, 2.2, y - 0.2, y + 0.07, 0.12, 0.55).rot("y", 36.0 * k) for k in range(10)])
    return disc.join(ytube(0.55, 0.3, y + 0.08, L.alt_front + 0.02, segments=20))


def pulley(L):
    r, y = L.alt_pulley_r, L.line_alt
    profile = [(0.0, y + 0.38), (r - 0.06, y + 0.38), (r, y + 0.33)] + drive.groove(L, r, y) + [(r, y - 0.31), (r - 0.06, y - 0.35), (0.62, y - 0.35), (0.6, y - 0.42), (0.25, y - 0.42), (0.25, y - 0.98), (0.2, y - 1.03), (0.0, y - 1.03)]
    return yrevolve(profile, segments=36)


def bracket(L):
    """Cast adapter on the front of the right head, with the pivot boss standing forward from it."""
    x, z = L.alt_pivot
    y0 = L.head_front_rh  # the head's front face
    _ear0, ear1 = pivot_span(L)
    plate = yprism(lugs([(x, z, 0.5), (-8.3, 9.3, 0.45), (-7.1, 8.0, 0.45)], 0.45, 7), y0 - 0.4, y0)
    boss = ycyl(0.42, ear1, y0, x, z, 20)
    web = zprism([(x + 0.2, ear1 + 0.3), (x + 0.2, y0 - 0.1), (-7.2, y0 - 0.1), (-7.2, y0 - 0.4)], 8.24, 8.56)  # gusset from the boss down to the plate
    plate.fuse(boss, web)
    ends = [ycyl(0.42, y0 - 0.55, y0, bx, bz, 16) for bx, bz in ((-8.3, 9.3), (-7.1, 8.0))]
    plate.fuse(*ends)
    return plate.cut(ycyl(EAR_HOLE, ear1 - 0.2, ear1 + 1.6, x, z, 12))


def arm(L):
    """Slotted steel arm from the water pump's boss to the alternator's lower ear."""
    x0, z0 = L.arm_boss
    x1, z1 = L.alt_ear
    angle = math.degrees(math.atan2(z1 - z0, x1 - x0))
    length = math.hypot(x1 - x0, z1 - z0)
    y1 = L.arm_y
    y0 = y1 - L.arm_t
    outline = rotate2d(lugs([(0.0, 0.0, 0.42), (length - 1.2, -0.06, 0.4), (length + 0.75, 0.0, 0.42)], 0.4, 6), angle, (x0, z0))
    bar = yprism(outline, y0, y1)
    slot = obround(2.0, 0.19, 5)
    slot = rotate2d([(x + length - 0.25, z) for x, z in slot], angle, (x0, z0))
    return bar.cut(yprism(slot, y0 - 0.2, y1 + 0.2), ycyl(0.18, y0 - 0.2, y1 + 0.2, x0, z0, 12))


def build(b, L):
    ax, az = L.alt
    ahead = (0.0, -1.0, 0.0)
    b.part("eng.acc.alternator_bracket", bracket(L))
    b.part("eng.acc.alternator", alternator(L).move(ax, 0.0, az), origin=(ax, (L.alt_front + L.alt_rear) / 2.0, az), material=["aluminum_cast", "steel_stamped", "steel_machined", "plastic_black"])
    px, pz = L.alt_pivot
    ear0, _ear1 = pivot_span(L)
    b.fasteners("eng.acc.alternator.pivot_bolt", "Alternator pivot bolt", fasteners.bolt_mesh("3/8", 2.25, head="washer"), [((px, ear0, pz), ahead)])
    b.part("eng.acc.alternator_fan", fan(L).move(ax, 0.0, az), origin=(ax, L.line_alt + 0.4, az))
    b.part("eng.acc.alternator_pulley", pulley(L).move(ax, 0.0, az), origin=(ax, L.line_alt, az))
    b.fasteners("eng.acc.alternator_pulley.nut", "Alternator pulley nut", fasteners.nut_mesh("1/2", style="washer"), [((ax, L.line_alt - 0.42, az), ahead)])
    b.part("eng.acc.alternator_arm", arm(L))
    bolt = fasteners.bolt_mesh("3/8", 1.0, head="washer")
    face = L.arm_y - L.arm_t
    b.fasteners("eng.acc.alternator_arm.pump_bolt", "Adjusting arm bolt, at the pump", fasteners.bolt_mesh("3/8", 0.5, head="washer"), [((L.arm_boss[0], face, L.arm_boss[1]), ahead)])
    b.fasteners("eng.acc.alternator_arm.alternator_bolt", "Adjusting arm bolt, at the alternator", bolt, [((L.alt_ear[0], face, L.alt_ear[1]), ahead)])
