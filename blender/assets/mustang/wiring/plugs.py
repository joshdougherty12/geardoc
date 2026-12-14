"""The connectors, C1 to C29."""

import math

from mathutils import Vector

from f150.shapes import ycyl
from f150.solid import Solid, rrect

from . import forms


def stood(q, shape):
    """A shape drawn with +Z the way the wires leave and +Y up, at the plug's middle."""
    return forms.oriented(shape, q.at, q.out, q.up)


def firewall_half(q, flange, stud):
    """Half of the firewall plug: a deep grid of cavities, a flange toward the firewall, the bolt's boss in the middle."""
    w, h, l = q.wide, q.tall, q.length
    s = Solid.prism(rrect(w, h, 0.2, 3), -l / 2.0, l / 2.0)
    s.join(Solid.prism(rrect(w + 0.5, h + 0.5, 0.3, 3), -l / 2.0, -l / 2.0 + flange))
    # ridges between the rows of cavities
    for k in range(6):
        z = (k - 2.5) * 0.72
        s.join(Solid.block(-w / 2.0 + 0.12, w / 2.0 - 0.12, z - 0.05, z + 0.05, l / 2.0 - 0.05, l / 2.0 + 0.07))
    if stud:
        s.join(Solid.cyl(0.3, l / 2.0 - 0.1, l / 2.0 + 0.1, 16))
    return stood(q, s)


def round_plug(q, radius):
    s = Solid.revolve([(0.0, -q.length / 2.0), (radius, -q.length / 2.0), (radius, q.length / 2.0 - 0.1), (radius - 0.12, q.length / 2.0), (0.0, q.length / 2.0)], 24)
    s.join(Solid.block(-0.16, 0.16, radius - 0.05, radius + 0.1, -q.length / 2.0, q.length / 2.0 - 0.2))
    return stood(q, s)


def bullet(q):
    """A single round connector in line."""
    s = Solid.revolve([(0.0, -q.length / 2.0), (0.12, -q.length / 2.0), (0.17, -q.length / 2.0 + 0.1), (0.17, -0.02), (0.2, 0.0), (0.2, 0.1), (0.15, 0.14), (0.15, q.length / 2.0 - 0.1), (0.1, q.length / 2.0), (0.0, q.length / 2.0)], 14)
    return stood(q, s)


def column_plug(q):
    """The turn signal plug: two columns of cavities on a block curved to lie on the column."""
    w, h, l = q.wide, q.tall, q.length
    ring = []
    for k in range(9):
        a = math.radians(90.0 + 34.0 - 68.0 * k / 8.0)
        ring.append((1.25 * math.cos(a), 1.25 * math.sin(a) - 1.25 - h * 0.42))
    for k in range(9):
        a = math.radians(90.0 - 34.0 + 68.0 * k / 8.0)
        ring.append(((1.25 + h) * math.cos(a) * 0.62, (1.25 + h) * math.sin(a) - 1.25 - h * 0.42))
    s = Solid.prism(ring[::-1], -l / 2.0, l / 2.0)
    s.join(Solid.block(-0.14, 0.14, h * 0.5, h * 0.72, -l * 0.3, l * 0.2))
    return stood(q, s)


def headlamp_plug(q):
    """The cap on a sealed beam's prongs."""
    s = Solid.stack([(-q.length / 2.0, rrect(q.wide, q.tall, 0.2, 2)), (0.1, rrect(q.wide, q.tall, 0.2, 2)), (q.length / 2.0, rrect(q.wide * 0.8, q.tall * 0.7, 0.18, 2))])
    for k in (-0.4, 0.0, 0.4):
        s.join(Solid.block(k - 0.13, k + 0.13, -0.02, 0.02, -q.length / 2.0 - 0.3, -q.length / 2.0 + 0.05), material=1)
    return stood(q, s)


def build(B, L):
    q = L.plug
    B.part("elec.c1", firewall_half(q["c1"], 0.2, True))
    B.part("elec.c1_dash", firewall_half(q["c1_dash"], 0.2, False))
    B.part("elec.c7", round_plug(q["c7"], 0.78))
    B.part("elec.c10", column_plug(q["c10"]))
    for name in ("c18", "c19"):
        B.part(f"elec.{name}", bullet(q[name]))
    for name in ("c24", "c25", "c26", "c27"):
        B.part(f"elec.{name}", headlamp_plug(q[name]), material=["plastic_black", "brass"])
    # the tail harness's plug: two halves with a flange each, held together by a bolt's boss on the side
    c = q["c23"]
    s = Solid.prism(rrect(c.wide, c.tall, 0.12, 2), -c.length / 2.0, c.length / 2.0)
    s.join(Solid.prism(rrect(c.wide + 0.2, c.tall + 0.2, 0.15, 2), -0.12, -0.02), Solid.prism(rrect(c.wide + 0.2, c.tall + 0.2, 0.15, 2), 0.02, 0.12))
    B.part("elec.c23", stood(c, s))
    for name in ("c2", "c3", "c4", "c5", "c6", "c8", "c9", "c11", "c12", "c13", "c14", "c15", "c16", "c17", "c20", "c21", "c22", "c28", "c29"):
        B.part(f"elec.{name}", forms.plug_solid(q[name], collar=0.5 if name in ("c2", "c4", "c11", "c13", "c14", "c15", "c20", "c22") else 0.3))
