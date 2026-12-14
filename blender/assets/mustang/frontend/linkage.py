"""Steering linkage: Pitman arm, idler arm and bracket, center link, tie rods."""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import cyl_between, tube_between, xcyl, ycyl
from f150.solid import Solid, rrect

from ...common import kit
from . import forms
from .gear import neck
from .layout import frame

# Sizes the sources do not print, drawn at these sizes.
DRAWN = {
    "pitman_nut": "3/4",
    "idler_bolt": ("3/8", 1.0),
    "link_nut": "9/16",
    "tie_nut": "1/2",
    "clamp_bolt": ("5/16", 1.1),
}

EYE = 0.28  # half the thickness of the arms' forward eyes


def hub(L):
    """The Pitman arm's hub, along the sector shaft."""
    return (neck(L) - 0.88, neck(L) - 0.07)


IDLER_DROP = 1.0  # the idler arm lies under the link, this far below the link's plane


def idler_c(L):
    """Middle of the idler arm, along its axis."""
    return L.ball_c - IDLER_DROP


def _arm(L, hub_r, bore, c=None, HUB=None):
    """Forged arm from its hub on the sector shaft's line to its eye, in the gear's own frame."""
    n = L.arm_len
    c = L.arm_c if c is None else c
    HUB = hub(L) if HUB is None else HUB
    rows = [(0.0, 1.45, 0.62), (-1.0, 1.15, 0.56), (-2.4, 0.95, 0.48), (-n, 0.85, 0.44)]
    arm = Solid.loft([[(x, y, c + z) for x, z in rrect(w, t, 0.2, 3)] for y, w, t in rows])
    arm.fuse(Solid.cyl(hub_r, HUB[0], HUB[1], 30, chamfer=0.07), Solid.cyl(0.66, c - EYE, c + EYE, 26, chamfer=0.06).move(0.0, -n, 0.0))
    return arm.cut(Solid.cyl(bore, HUB[0] - 0.5, HUB[1] + 0.5, 24), Solid.cyl(0.30, c - 1.0, c + 1.0, 16).move(0.0, -n, 0.0))


def _center_link(L):
    y, z = L.link_yz
    x0, x1 = L.idler_x, L.valve_x[0] + 1.2
    link = xcyl(L.link_r, x0, x1 - 1.35, y, z, 24)
    parts = [xcyl(0.42, x1 - 1.4, x1, y, z, 20, chamfer=0.04)]
    for s in (-1.0, 1.0):
        parts.append(ycyl(0.62, y - 0.52, y + 0.52, s * L.tie_in.x, (z + L.tie_in.z) / 2.0, 26, chamfer=0.06))
    # the cylinder's boss hangs below the bar on a web, round about the stud's hole
    parts.append(ycyl(0.60, y - 0.52, y + 0.50, L.cyl_ball.x, L.cyl_ball.z, 26, chamfer=0.06))
    parts.append(Solid.block(L.cyl_ball.x - 0.42, L.cyl_ball.x + 0.42, y - 0.40, y + 0.38, L.cyl_ball.z, z, chamfer=0.04))
    ball = L.idler @ Vector((0.0, -L.arm_len, L.ball_c))
    parts.append(Solid.cyl(0.62, -0.42, 0.48, 26, chamfer=0.06).aim(L.up_sec, ball))
    link.fuse(*parts)
    cuts = [ycyl(0.27, y - 2.0, y + 2.0, s * L.tie_in.x, L.tie_in.z, 16) for s in (-1.0, 1.0)]
    cuts.append(ycyl(0.27, y - 2.0, y + 2.0, L.cyl_ball.x, L.cyl_ball.z, 16))
    link.cut(*cuts)
    # the stud that points down through the idler arm
    rise = IDLER_DROP
    link.join(Solid.revolve([(0.0, 0.3), (0.31, 0.3), (0.29, rise + EYE), (0.24, rise + EYE + 0.02), (0.24, rise + EYE + 0.66), (0.0, rise + EYE + 0.66)], 16).aim(-L.up_sec, ball))
    return link


def _ball_end(reach, thread):
    """Ball joint housing, boot (slot 1) and tapered stud along +Z, the ball at the origin."""
    joint = Solid.revolve([(0.0, -0.58), (0.42, -0.56), (0.64, -0.36), (0.68, -0.1), (0.66, 0.30), (0.50, 0.44), (0.0, 0.44)], 26)
    joint.join(Solid.cyl(0.10, -0.74, -0.54, 8))
    joint.join(Solid.revolve([(0.0, 0.40), (0.30, 0.40), (0.30, reach[0]), (0.26, reach[1]), (0.23, reach[1] + 0.01), (0.23, reach[1] + thread), (0.0, reach[1] + thread)], 16))
    boot = Solid.revolve([(0.28, 0.36), (0.60, 0.36), (0.62, 0.46), (0.50, reach[0] - 0.12), (0.40, reach[0]), (0.28, reach[0])], 22, closed=True)
    return joint.join(boot, material=1)


ARM_EYE = (0.59, 1.31)  # the spindle's steering arm eye, above the tie rod's ball


def _tie_rods(b, L):
    nut = forms.castle_nut(DRAWN["tie_nut"])
    link_y = L.link_yz[0]
    reach_in = (link_y - 0.52 - L.tie_in.y, link_y + 0.52 - L.tie_in.y)
    u = (L.tie_out - L.tie_in).normalized()
    total = (L.tie_out - L.tie_in).length
    s0 = (total - L.sleeve_len) / 2.0
    s1 = s0 + L.sleeve_len
    p = lambda s: L.tie_in + u * s
    bolt = kit.bolt_nut_mesh(*DRAWN["clamp_bolt"], 0.46)
    for name, word in L.sides:
        sd = L.side(name)
        pre = f"steering.tie_rod_{name}"
        b.assembly(pre, at=sd.p(*L.tie_in))
        mats = ["steel_machined", "rubber_black"]
        inner = _ball_end(reach_in, 0.6).rot("x", -90).move(*L.tie_in)
        inner.join(cyl_between(p(0.35), p(1.5), 0.46, 16, top_radius=0.34), cyl_between(p(1.4), p(s0 + 1.1), 0.33, 16))
        b.part(f"{pre}.inner", sd.solid(inner), origin=sd.p(*L.tie_in), material=mats)
        outer = _ball_end(ARM_EYE, 0.6).move(*L.tie_out)
        outer.join(cyl_between(p(total - 0.35), p(total - 1.5), 0.46, 16, top_radius=0.34), cyl_between(p(total - 1.4), p(s1 - 1.1), 0.33, 16))
        b.part(f"{pre}.end", sd.solid(outer), origin=sd.p(*L.tie_out), material=mats)
        sleeve = tube_between(p(s0), p(s1), L.sleeve_r, 0.335, 22)
        seats = []
        for s in (s0 + 0.5, s1 - 0.5):
            m = frame(p(s), u, (0.0, -1.0, 0.0))  # local X is forward: both clamps' ears face the front
            ring = Solid.tube(L.sleeve_r + 0.10, L.sleeve_r - 0.02, -0.24, 0.24, 22)
            ring.join(Solid.block(L.sleeve_r, L.sleeve_r + 0.62, -0.23, -0.07, -0.24, 0.24, chamfer=0.03), Solid.block(L.sleeve_r, L.sleeve_r + 0.62, 0.07, 0.23, -0.24, 0.24, chamfer=0.03))
            sleeve.join(ring.transform(m))
            y_dir = m.to_3x3() @ Vector((0.0, 1.0, 0.0))
            way = 1.0 if y_dir.z > 0.0 else -1.0
            seats.append((sd.p(*(m @ Vector((L.sleeve_r + 0.36, way * 0.23, 0.0)))), sd.d(*(y_dir * way))))
        b.part(f"{pre}.sleeve", sd.solid(sleeve), origin=sd.p(*p(total / 2.0)))
        b.fasteners(f"{pre}.sleeve.clamp_bolt", f"{word} tie rod clamp bolt", bolt, seats)
        b.fasteners(f"{pre}.inner_nut", f"{word} tie rod inner nut", nut, [(sd.p(L.tie_in.x, link_y + 0.52, L.tie_in.z), (0.0, 1.0, 0.0))])
        b.fasteners(f"{pre}.outer_nut", f"{word} tie rod outer nut", nut, [(sd.p(L.tie_out.x, L.tie_out.y, L.tie_out.z + ARM_EYE[1]), (0.0, 0.0, 1.0))])


def _idler_bracket(L):
    """Casting on the right rail with the socket the idler arm's pin turns in."""
    face = -(abs(L.gear_face))
    c = idler_c(L)
    top = (-1.15 - L.sector_at.z) / L.up_sec.z  # up the axis to just under the rail
    pivot = L.idler @ Vector((0.0, 0.0, top - 0.35))
    bracket = Solid.cyl(0.66, c + 0.46, top, 28, chamfer=0.06).transform(L.idler)
    plate = Solid.block(face, face + 0.24, 10.55, 13.35, -0.62, 1.15, chamfer=0.08)
    web = Solid.loft([[(face + 0.1, 11.9 + y, 0.10 + z) for y, z in rrect(1.9, 1.0, 0.25, 3)], [(pivot.x - 0.3, pivot.y + y, pivot.z + z) for y, z in rrect(0.95, 0.8, 0.25, 3)]])
    bracket.fuse(plate, web)
    return bracket


def build(b, L):
    up, down = tuple(L.up_sec), tuple(-L.up_sec)
    on = lambda m, c: tuple(m @ Vector((0.0, 0.0, c)))
    n, c = L.arm_len, L.arm_c
    HUB = hub(L)
    b.part("steering.pitman_arm", _arm(L, 0.86, L.sector_shaft_r).transform(L.gear), origin=on(L.gear, c))
    b.fasteners("steering.pitman_arm.nut", "Pitman arm nut", fasteners.nut_mesh(DRAWN["pitman_nut"], "lock", thickness_in=0.5), [(on(L.gear, HUB[0]), down)])
    b.part("steering.center_link", _center_link(L), origin=(0.0, *L.link_yz))
    ci = idler_c(L)
    b.assembly("steering.idler", at=on(L.idler, ci))
    h0, h1 = ci - 0.40, ci + 0.40
    pin = Solid.revolve([(0.0, h0 - 0.05), (0.62, h0 - 0.05), (0.62, h0 + 0.05), (0.50, h1), (0.44, h1), (0.44, h1 + 1.2), (0.0, h1 + 1.2)], 22)
    b.part("steering.idler.arm", _arm(L, 0.80, 0.45, ci, (h0, h1)).join(pin).transform(L.idler), origin=on(L.idler, ci))
    b.part("steering.idler.bracket", _idler_bracket(L), origin=on(L.idler, h1 + 0.5))
    face = -(abs(L.gear_face)) + 0.24
    b.fasteners("steering.idler.bolt", "Idler bracket bolt", fasteners.bolt_mesh(*DRAWN["idler_bolt"], head="washer"), [((face, y, 0.62 if y < 12.0 else -0.1), (1.0, 0.0, 0.0)) for y in (10.95, 12.95)])
    eye = L.idler @ Vector((0.0, -n, ci - EYE))
    b.fasteners("steering.idler.link_nut", "Idler arm to center link nut", forms.castle_nut(DRAWN["link_nut"], 0.80), [(tuple(eye), down)])
    _tie_rods(b, L)
