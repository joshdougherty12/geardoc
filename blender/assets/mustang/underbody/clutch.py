"""Clutch linkage: a rod from the pedal through the firewall to the equalizer bar, and the release rod from the bar to the fork.

Everything that moves has its origin where the animation holds it: the bar on its axis, each rod at its front end.
"""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import cyl_between, xcyl, xprism, xtube
from f150.solid import Solid, lugs, rrect

from ...common import kit
from . import forms

RAIL_TOP = 16.85  # the left rail's top under the bar; it falls 0.127 in per inch rearward
RAIL_FALL = math.atan(0.127)


class Linkage:
    def __init__(self, L):
        self.pin = L.point("cabin.layout.clutch_pin")
        self.top = L.point("clutch.layout.arm_top")
        self.y, self.z = L.row("clutch.layout.bar_axis")
        self.x0, self.x1 = L.row("clutch.layout.bar_inner")[0], L.row("clutch.layout.bar_outer")[0]
        self.r = L.spec.dim("clutch.layout.bar_diameter") / 2.0
        self.hole = L.point("clutch.layout.trunnion")
        self.fork = L.point("clutch.layout.fork_end")
        self.firewall = L.firewall
        self.axis = Vector(((self.x0 + self.x1) / 2.0, self.y, self.z))
        # the release rod passes through the swivel on the arm's inner side (the steering gear is outboard)
        self.swivel = self.hole + Vector((-0.35, 0.0, 0.0))
        self.rod_dir = (self.fork - self.swivel).normalized()


def bar(K):
    s = xtube(K.r, K.r - 0.13, K.x0, K.x1, K.y, K.z, 28)
    # short arm: a plate welded across the bar's inner end, hanging nearly straight down between block and steering gear
    h = K.hole
    arm = xprism(lugs([(K.y, K.z, K.r + 0.12), (h.y, h.z, 0.32)], 0.34, 12), h.x - 0.08, h.x + 0.08)
    arm.cut(xcyl(0.31, h.x - 1.0, h.x + 1.0, K.y, K.z, 20), xcyl(0.2, h.x - 1.0, h.x + 1.0, h.y, h.z, 16))
    s.join(arm)
    # long arm: from the bar up, back and outward over the rail; flat side on at the top, where the rod goes through
    t = K.top
    path = [(11.9, K.y - 0.1, K.z + 0.2), (12.3, K.y + 0.08, K.z + 0.9), (13.2, K.y + 0.55, K.z + 1.7), (14.8, K.y + 1.35, K.z + 2.6), (15.9, K.y + 1.95, K.z + 3.15), (16.36, t.y - 0.27, t.z - 0.39), (t.x, t.y, t.z), (t.x, t.y + 0.3, t.z + 0.42)]
    line = forms.smooth(path, 1.2, 20.0)
    long_arm = forms.strap([tuple(p) for p in line], (-0.15, 0.82, -0.55), 1.0, 0.24)
    long_arm.cut(xcyl(0.3, t.x - 1.0, t.x + 1.0, t.y, t.z, 16))
    s.join(long_arm)
    s.join(xtube(0.42, 0.3, t.x - 0.12, t.x + 0.12, t.y, t.z, 20))
    # ears the two springs hook to
    s.join(xprism(lugs([(t.y - 0.2, t.z - 0.5, 0.2), (t.y + 0.25, t.z - 0.75, 0.2)], 0.2, 8), t.x - 0.05, t.x + 0.05))
    s.join(xprism(lugs([(h.y, h.z - 0.1, 0.2), (h.y + 0.15, h.z - 0.85, 0.16)], 0.16, 8), h.x + 0.02, h.x + 0.1))
    return s


def bracket(K):
    """Foot on top of the rail, an upright, and the pivot the bar's outer end turns on."""
    y, z = K.y, K.z
    foot = Solid.prism(rrect(3.0, 2.7, 0.3, 3, (15.1, y)), RAIL_TOP, RAIL_TOP + 0.2)
    for dy in (-0.8, 0.8):
        foot.cut(Solid.prism([(15.2 + a, y + dy + c) for a, c in rrect(0.95, 0.42, 0.2, 3)], RAIL_TOP - 1.0, RAIL_TOP + 1.0))
    # laid on the rail's sloping top
    foot.move(0.0, -y, -RAIL_TOP).rot("x", -math.degrees(RAIL_FALL)).move(0.0, y, RAIL_TOP)
    fall = math.tan(RAIL_FALL)
    upright = xprism(lugs([(y, z, 0.62), (y - 0.75, RAIL_TOP + 0.4 + 0.75 * fall, 0.3), (y + 0.75, RAIL_TOP + 0.4 - 0.75 * fall, 0.3)], 0.3, 8), 13.72, 13.9)
    s = foot.join(upright)
    for dy in (-1.0, 1.0):
        g = y + dy * 0.98
        zb = RAIL_TOP + 0.12 - dy * 0.98 * fall
        s.join(Solid.loft([[(13.85, g - 0.05, zb), (13.85, g + 0.05, zb), (13.85, g + 0.05, z - 0.6), (13.85, g - 0.05, z - 0.6)], [(15.6, g - 0.05, zb), (15.6, g + 0.05, zb), (15.6, g + 0.05, zb + 0.06), (15.6, g - 0.05, zb + 0.06)]]))
    s.join(xcyl(0.3, K.x1 - 0.75, 13.75, y, z, 20, chamfer=0.04), xcyl(0.5, K.x1 + 0.14, 13.75, y, z, 20))
    return s


def build(b, L):
    K = Linkage(L)
    b.assembly("clutch")
    t, p, h = K.top, K.pin, K.hole
    axis = (K.axis.x, K.y, K.z)
    b.part("clutch.equalizer", bar(K), origin=axis)
    b.part("clutch.frame_bracket", bracket(K))
    b.fasteners("clutch.frame_bracket.bolt", "Equalizer bracket bolt", fasteners.bolt_mesh("3/8", 0.9, "washer"), [((15.2, K.y + dy, RAIL_TOP + 0.2 - dy * math.tan(RAIL_FALL)), (0, math.sin(RAIL_FALL), math.cos(RAIL_FALL))) for dy in (-0.8, 0.8)])

    # pivot stud: threads into the side of the block's deck, a shoulder against it, a pin the bar turns on
    seat = 8.83
    stud = Solid.revolve([(0.0, -0.6), (0.19, -0.6), (0.21, 0.0), (0.0, 0.0)], 16)
    stud.join(Solid.cyl(0.34, 0.0, 0.07, 6), Solid.revolve([(0.0, 0.07), (0.3, 0.07), (0.3, 1.05), (0.24, 1.12), (0.0, 1.12)], 20))
    b.part("clutch.pivot_stud", stud, at=(seat, K.y, K.z), aim=(1, 0, 0))
    inner = K.r - 0.13
    for name, x, way in (("inner", K.x0, 1.0), ("outer", K.x1, -1.0)):
        lo, hi = sorted((x + way * 0.08, x + way * 0.62))
        bush = xtube(inner, 0.3, lo, hi, K.y, K.z, 24)
        lo, hi = sorted((x + way * 0.0, x + way * 0.08))
        bush.join(xtube(inner, 0.3, lo, hi, K.y, K.z, 24))
        b.part(f"clutch.bar_bushing_{name}", bush, origin=(x, K.y, K.z))
        lo, hi = sorted((x - way * 0.0, x - way * 0.06))
        b.part(f"clutch.bar_felt_{name}", xtube(K.r - 0.02, 0.3, lo, hi, K.y, K.z, 24), origin=(x, K.y, K.z))
        ring = xtube(K.r + 0.07, K.r, x + way * 0.28 - 0.035, x + way * 0.28 + 0.035, K.y, K.z, 24)
        ring.join(Solid.block(x + way * 0.28 - 0.035, x + way * 0.28 + 0.035, K.y - 0.08, K.y + 0.08, K.z + K.r, K.z + K.r + 0.22))
        b.part(f"clutch.bar_clip_{name}", ring, origin=(x, K.y, K.z))

    # ---- upper rod: both ends bent square, the front one into the long arm, the rear one round the pedal's pin
    run_x, eye_x = t.x + 0.34, p.x + 0.16
    rod = Solid.pipe(forms.smooth([(t.x - 0.34, t.y, t.z), (run_x, t.y, t.z), (run_x + 0.02, t.y + 1.0, t.z + 0.12), (eye_x, p.y - 0.3, p.z - 0.03)], 0.4, 25.0), 0.1875, 10)
    rod.join(xtube(0.38, 0.26, eye_x - 0.12, eye_x + 0.12, p.y, p.z, 20))
    b.part("clutch.upper_rod", rod, origin=tuple(t))
    b.fasteners("clutch.upper_rod.clip", "Upper rod hairpin clip", forms.hairpin(1.2, "y"), [((p.x + 0.36, p.y, p.z), (0, 0, 1)), ((t.x - 0.24, t.y, t.z), (0, 0, 1))])
    b.part("clutch.rod_bushing_upper", xtube(0.26, 0.19, eye_x - 0.14, eye_x + 0.14, p.y, p.z, 18), origin=tuple(t))
    b.part("clutch.rod_bushing_lower", xtube(0.3, 0.19, t.x - 0.16, t.x + 0.16, t.y, t.z, 18), origin=tuple(t))

    # boot where it goes through the firewall
    a, c = Vector((run_x + 0.02, t.y + 1.0, t.z + 0.12)), Vector((eye_x, p.y - 0.3, p.z - 0.03))
    way = (c - a).normalized()
    at = a + way * ((K.firewall - a.y) / way.y)
    boot = Solid.revolve([(0.2, 1.15), (0.28, 1.15), (0.34, 0.95), (0.5, 0.75), (0.42, 0.6), (0.68, 0.4), (0.6, 0.24), (1.0, 0.06), (1.0, 0.0), (0.6, 0.0), (0.2, 1.0)], 24, closed=True)
    b.part("clutch.rod_seal", boot, at=tuple(at), aim=(0, -1, 0))

    # ---- release rod
    v, s0 = K.rod_dir, K.swivel
    tip = K.fork
    end = tip - v * 0.55
    front = tip - v * L.spec.dim("clutch.lower_rod_length")
    b.part("clutch.lower_rod", cyl_between(front, end, 0.1875, 12), origin=tuple(s0))
    nut = fasteners.nut_mesh("3/8", "jam")
    # the arm pushes the rod rearward through these: adjusting nut against the swivel's rear face, lock nut behind it
    b.fasteners("clutch.lower_rod.nut", "Release rod nut", nut, [(tuple(s0 + v * 0.46), tuple(v)), (tuple(s0 + v * 0.67), tuple(v))])
    # the swivel's body, bored for the rod, and its pin through the arm (the bore is cut before the pin goes on)
    swivel = xcyl(0.34, s0.x - 0.15, h.x - 0.1, h.y, h.z, 20, chamfer=0.03)
    swivel.cut(cyl_between(s0 - K.rod_dir * 1.0, s0 + K.rod_dir * 1.0, 0.2, 12))
    swivel.join(xcyl(0.19, s0.x + 0.31, h.x + 0.2, h.y, h.z, 16))
    b.part("clutch.trunnion", swivel, origin=tuple(h))
    b.fasteners("clutch.trunnion.clip", "Trunnion clip", forms.hairpin(1.0, "y"), [((h.x + 0.14, h.y, h.z), (0, 0, 1))])
    adapter = Solid.revolve([(0.0, 0.0), (0.3, 0.0), (0.32, 0.3), (0.32, 0.8), (0.28, 0.98), (0.16, 1.08), (0.0, 1.1)], 18).aim(v, tip - v * 1.05)
    b.part("clutch.adapter", adapter, origin=tuple(tip))

    # ---- springs: drawn along their own Z from the end that stays still, so they can be stretched
    fixed, moving = Vector((15.9, K.firewall - 0.1, 22.3)), Vector((t.x, t.y + 0.25, t.z - 0.75))
    length = (moving - fixed).length
    b.part("clutch.bar_spring", kit.extension_spring((0, 0, 0), (0, 0, length), 0.26, 0.045, 16, 0.6, 8), at=tuple(fixed), aim=moving - fixed)
    near, far = Vector((h.x + 0.06, h.y + 0.15, h.z - 0.85)), tip + Vector((-0.35, -0.2, -0.35))
    length = (far - near).length
    b.part("clutch.fork_spring", kit.extension_spring((0, 0, 0), (0, 0, length), 0.22, 0.04, 14, 0.6, 8), at=tuple(near), aim=far - near)
