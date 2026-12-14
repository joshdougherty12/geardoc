"""Inside the car: fuse panel, flashers, the switches behind the dash, the wiper motor, and the gauge feed's grommet and strap."""

import math

from mathutils import Vector

from f150.shapes import xcyl, ycyl
from f150.solid import Solid, rrect

from . import forms
from .layout import X, Y, Z

FUSES = {"1": (0.0, 0.0, True), "6": (-1.1, 1.35, False), "7": (1.1, 1.35, False), "5": (-1.1, 0.45, False), "4": (1.1, 0.0, False), "3": (-1.1, -1.35, False), "2": (1.1, -1.35, False)}


def blades(s, spots, out, up, at, length=0.35, size=(0.22, 0.04), material=1):
    """Spade terminals standing on a face, placed by (right, up) from its middle."""
    for u, v in spots:
        s.join(forms.oriented(Solid.block(u - size[0] / 2.0, u + size[0] / 2.0, v - size[1] / 2.0, v + size[1] / 2.0, -0.05, length), at, out, up), material=material)
    return s


def fuse_panel(B, L):
    c = L.p["fuse_panel"]
    w, h, depth = L.fuse_panel_size
    y0 = L.firewall + 0.1
    face = c.y + 0.18  # the block's rear face, toward the driver

    def put(shape):
        return forms.oriented(shape, (c.x, 0.0, c.z), Y, Z)

    s = put(Solid.prism(rrect(w, h, 0.25, 3), face - 0.5, face))
    s.join(put(Solid.prism(rrect(w - 0.5, h - 0.5, 0.2, 2), y0, face - 0.45)))
    for x in (-w / 2.0 - 0.15, w / 2.0 + 0.15):
        s.join(put(Solid.block(x - 0.25, x + 0.25, -0.35, 0.35, face - 0.5, face - 0.35)))
    for name, (u, v, upright) in FUSES.items():
        box = Solid.block(-0.78, 0.78, -0.24, 0.24, face - 0.02, face + 0.1)
        box.join(Solid.block(-0.74, -0.6, -0.17, 0.17, face + 0.08, face + 0.34), Solid.block(0.6, 0.74, -0.17, 0.17, face + 0.08, face + 0.34), material=1)
        if upright:
            box.rot("z", 90.0)
        s.join(put(box.move(u, v, 0.0)))
    # spades along the top and bottom edges, where the wires push on
    q = L.plug["fuses"]
    for key in q.pins:
        for side in (1.0, -1.0):
            s.join(forms.oriented(Solid.block(-0.11, 0.11, -0.03, 0.03, -0.1, 0.0), q.pin(key, 0.0, side), q.out * side, q.up), material=1)
    B.part("elec.fuse_panel", s, material=["plastic_black", "brass"])
    for name, (u, v, upright) in FUSES.items():
        if name == "4":  # the spare place is empty
            continue
        tube = xcyl(0.125, -0.5, 0.5, 0.0, 0.0, 14)
        for k in (1, -1):
            tube.join(xcyl(0.14, min(k * 0.36, k * 0.64), max(k * 0.36, k * 0.64), 0.0, 0.0, 14, chamfer=0.02), material=1)
        tube.join(xcyl(0.02, -0.4, 0.4, 0.0, 0.0, 4), material=1)
        if upright:
            tube.rot("z", 90.0)
        B.part(f"elec.fuse_panel.fuse_{name}", put(tube.move(u, v, face + 0.26)), material=["glass", "steel_machined"])


def flasher(L, which):
    c = L.p[f"flasher_{which}"]
    s = Solid.revolve([(0.0, -0.5), (0.62, -0.5), (0.65, -0.46), (0.65, -0.28), (0.6, -0.24), (0.6, 0.62), (0.54, 0.72), (0.0, 0.72)], 24)
    for x in (-0.22, 0.22):
        s.join(Solid.block(x - 0.11, x + 0.11, -0.03, 0.03, -0.8, -0.48), material=1)
    s.join(Solid.tube(0.7, 0.59, 0.05, 0.4, 24), Solid.block(-0.45, 0.45, -(c.y - L.firewall - 0.1), -0.5, 0.05, 0.4), material=2)
    return s.move(c.x, c.y, c.z), ["aluminum_machined", "brass", "zinc_plated"]


def ignition_switch(L):
    c = L.p["ignition_switch"]
    s = ycyl(0.82, c.y - 0.65, c.y + 0.45, c.x, c.z, 28, chamfer=0.06)
    s.join(ycyl(0.55, c.y + 0.4, c.y + 1.15, c.x, c.z, 24))
    s.join(ycyl(0.74, c.y - 1.0, c.y - 0.6, c.x, c.z, 28), material=1)
    return s, ["zinc_plated", "phenolic"]


def knob_switch(L, name, wide, tall):
    """A pull or rotary switch: a block behind the dash and its threaded neck up to the knob."""
    c = L.p[name]
    s = Solid.block(c.x - wide / 2.0, c.x + wide / 2.0, c.y - 0.95, c.y + 0.75, c.z - tall / 2.0, c.z + tall / 2.0, chamfer=0.06)
    s.join(Solid.block(c.x - wide / 2.0 - 0.03, c.x + wide / 2.0 + 0.03, c.y + 0.5, c.y + 0.82, c.z - tall / 2.0 - 0.03, c.z + tall / 2.0 + 0.03), material=1)
    s.join(ycyl(0.32, c.y + 0.8, c.y + 1.6, c.x, c.z, 16), material=1)
    if name == "light_switch":  # the dimmer's coil on the side of the block
        s.join(ycyl(0.42, c.y - 0.7, c.y - 0.3, c.x - wide / 2.0 - 0.1, c.z, 18), material=1)
    return s, ["phenolic", "zinc_plated"]


def dimmer(L):
    c = L.p["dimmer"]
    s = Solid.cyl(0.62, -0.2, 0.75, 24, chamfer=0.08)
    s.join(Solid.cyl(0.28, 0.7, 1.15, 16, chamfer=0.06))
    s.join(Solid.block(-0.7, 0.7, -0.6, 1.1, -0.45, -0.15, chamfer=0.05))
    s.join(Solid.prism(rrect(2.6, 1.2, 0.35, 3), -0.75, -0.62), Solid.block(-0.5, 0.5, -0.5, 0.5, -0.65, -0.4))
    return forms.oriented(s, c, L.toe, (0.0, -0.763, 0.647))


def wiper_motor(L):
    c = L.p["wiper_motor"]
    s = ycyl(1.35, c.y - 1.9, c.y + 1.2, c.x, c.z, 28, chamfer=0.15)
    s.join(ycyl(1.42, c.y - 0.6, c.y - 0.3, c.x, c.z, 28))
    # gearbox on the rear end and the arm's shaft up through the cowl
    s.join(Solid.rbox(3.0, 2.6, 1.5, 0.6, rt=0.15, steps=4).rot("x", -90).move(c.x, c.y + 1.1, c.z + 0.1))
    s.join(Solid.cyl(0.3, c.z + 0.8, 30.28, 14).move(c.x - 0.6, c.y + 1.9, 0.0))
    # bracket up to the cowl's floor
    s.join(Solid.block(c.x - 1.6, c.x + 1.6, c.y - 0.2, c.y + 1.4, 30.2, 30.3))
    for x in (-1.45, 1.45):
        s.join(Solid.block(c.x + x - 0.06, c.x + x + 0.06, c.y + 0.1, c.y + 1.3, c.z, 30.25))
    return s


def brake_switch(L):
    c = L.p["brake_switch"]
    s = Solid.block(c.x - 0.22, c.x + 0.3, c.y - 0.55, c.y + 0.55, c.z - 0.42, c.z + 0.42, chamfer=0.06)
    s.join(xcyl(0.36, c.x - 0.28, c.x + 0.34, c.y - 0.1, c.z, 16))
    return s


def backup_switch(L):
    """Screwed through the lip of the shifter's bracket (y is the lip's rear face), its plunger forward to the reverse lever."""
    c = L.p["backup_switch"]
    s = ycyl(0.15, c.y - 0.75, c.y + 0.1, c.x, c.z, 12)
    s.join(ycyl(0.1, c.y - 1.0, c.y - 0.7, c.x, c.z, 10), material=1)
    for y0, y1 in ((c.y, c.y + 0.3), (c.y - 0.31, c.y - 0.1)):
        s.join(Solid.prism([(0.33 * math.cos(math.radians(60 * k)), 0.33 * math.sin(math.radians(60 * k))) for k in range(6)], 0.0, y1 - y0).rot("x", -90).move(c.x, y0, c.z))
    s.join(ycyl(0.3, c.y + 0.28, c.y + 1.0, c.x, c.z, 16, chamfer=0.04))
    for x in (-0.14, 0.14):
        s.join(Solid.block(c.x + x - 0.03, c.x + x + 0.03, c.y + 0.95, c.y + 1.35, c.z - 0.1, c.z + 0.1), material=1)
    return s, ["zinc_plated", "brass"]


def canister(at, out, up, wide, tall, deep, spades, foot=0.35):
    """A small plated box on a foot, its spades up: the limiter, the breaker, the relays."""
    s = Solid.rbox(wide, tall, deep, 0.1, rt=0.08, steps=2)
    s.join(Solid.block(-wide / 2.0 - foot, wide / 2.0 + foot, -0.22, 0.22, 0.0, 0.06))
    s = forms.oriented(s, at, out, up)
    for u in spades:
        tip = forms.oriented(Solid.block(u - 0.11, u + 0.11, tall / 2.0 - 0.05, tall / 2.0 + 0.3, deep * 0.45, deep * 0.45 + 0.05), at, out, up)
        s.join(tip, material=1)
    return s, ["zinc_plated", "brass"]


def build(B, L):
    p = L.p
    fuse_panel(B, L)
    for which, node in (("turn", "turn_flasher"), ("hazard", "hazard_flasher")):
        s, mats = flasher(L, which)
        B.part(f"elec.{node}", s, material=mats)
    s, mats = ignition_switch(L)
    B.part("elec.ignition_switch", s, material=mats)
    s, mats = knob_switch(L, "light_switch", 1.5, 1.0)
    B.part("elec.light_switch", s, material=mats)
    s, mats = knob_switch(L, "wiper_switch", 1.35, 1.0)
    B.part("elec.wiper_switch", s, material=mats)
    B.part("elec.dimmer_switch", dimmer(L))
    B.part("elec.wiper_motor", wiper_motor(L))
    B.part("elec.brake_switch", brake_switch(L))
    s, mats = backup_switch(L)
    B.part("elec.backup_switch", s, material=mats)

    s, mats = canister(p["gauge_limiter"] - L.cluster_out * 0.25, L.cluster_out, L.cluster_up, 1.0, 0.8, 0.5, (-0.25, 0.25), 0.2)
    B.part("elec.gauge_limiter", s, material=mats)
    s, mats = canister(p["ac_breaker"] - Vector((0.4, 0.0, 0.0)), X, Z, 1.1, 0.6, 0.55, (-0.3, 0.3))
    B.part("elec.ac_breaker", s, material=mats)
    d = p["deice_switch"]
    s, mats = canister(d - Vector((0.0, 0.4, 0.0)), Y, Z, 1.2, 0.8, 0.8, (-0.35, 0.35))
    s.join(Solid.pipe([(d.x - 0.4, d.y + 0.1, d.z - 0.3), (d.x - 0.5, d.y + 0.1, d.z - 0.9), (d.x - 0.6, d.y - 0.5, d.z - 1.3)], 0.05, 6), material=1)  # its sensing tube, into the case
    B.part("elec.deice_switch", s, material=mats)
    s, mats = canister(p["speed_release_relay"] + Vector((0.6, 0.0, 0.0)), -X, Z, 1.2, 1.1, 1.0, (-0.35, 0.0, 0.35))
    B.part("elec.speed_relay", s, material=mats)

    c = p["blower_switch"]
    s = Solid.block(c.x - 0.8, c.x + 0.8, c.y - 0.5, c.y + 0.25, c.z - 0.38, c.z + 0.38, chamfer=0.05)
    B.part("elec.blower_switch", s)
    c = p["ac_mode_switch"]
    s = Solid.block(c.x - 0.55, c.x + 0.55, c.y - 0.5, c.y + 0.25, c.z - 0.32, c.z + 0.32, chamfer=0.05)
    blades(s, [(-0.25, 0.0), (0.25, 0.0)], -Y, Z, (c.x, c.y - 0.5, c.z))
    B.part("elec.ac_mode_switch", s, material=["plastic_black", "brass"])

    # the speed control switch: a pod hung under the dash's lower edge, its top following the trim's underside, its pull knob toward the seats
    c = p["speed_dash_switch"]
    y0, y1, z0 = c.y - 0.9, c.y + 0.9, c.z - 0.3
    under = L.dash_under
    top = [(y, under(y) - 0.006) for y in [y1] + [q for q, _ in reversed(L.dash_underside) if y0 < q < y1] + [y0]]
    s = forms.oriented(Solid.prism([(y0, z0), (y1, z0)] + top, c.x - 0.65, c.x + 0.65), (0.0, 0.0, 0.0), X, Z)
    face = (z0 + under(y1)) / 2.0
    s.join(Solid.block(c.x - 0.56, c.x + 0.56, y1, y1 + 0.05, z0 + 0.06, under(y1) - 0.1, chamfer=0.02))
    s.join(ycyl(0.07, y1 + 0.05, y1 + 0.22, c.x, face, 12), ycyl(0.19, y1 + 0.2, y1 + 0.48, c.x, face, 16, chamfer=0.04))
    blades(s, [(-0.2, 0.0), (0.2, 0.0)], -Y, Z, (c.x, y0, c.z))
    B.part("elec.speed_switch", s, material=["plastic_black", "brass"])

    c = p["gauge_feed_hole"]
    s = Solid.revolve([(0.28, -0.2), (0.42, -0.2), (0.62, -0.1), (0.62, 0.0), (0.46, 0.02), (0.46, 0.1), (0.62, 0.12), (0.62, 0.22), (0.42, 0.32), (0.28, 0.32)], 24, closed=True)
    B.part("elec.gauge_feed_grommet", s.rot("x", -90).move(c.x, c.y, c.z))

    # the strap that holds the jumper to the firewall, round the bundle a little past its plug
    t = L.trunk["E"]
    at = t.at(0.5)
    r = t.radius(0.5)
    s = Solid.tube(r + 0.06, r - 0.01, -0.2, 0.2, 18).aim((1.0, 0.0, 0.0), at)
    s.join(Solid.block(at.x - 0.2, at.x + 0.2, at.y, L.firewall + 0.01, at.z + r - 0.02, at.z + r + 0.05), Solid.block(at.x - 0.2, at.x + 0.2, L.firewall - 0.06, L.firewall + 0.01, at.z + r - 0.02, at.z + r + 0.55))
    B.part("elec.gauge_feed_strap", s)
