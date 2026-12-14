"""Bolts and nuts drawn with fewer sides than the shared library's: this assembly has sixty of them on a phone's screen.

Same frame as the library's: bearing face at z = 0, the fastener comes out along +Z, shank along -Z.
"""

import math

from f150 import fasteners
from f150.solid import Solid, circle

from ...common import kit


def _hex(af, z0, z1):
    prism = Solid.prism(circle(af / math.sqrt(3.0), 6, math.pi / 6.0), z0, z1)
    r = af / math.sqrt(3.0)
    return prism.common(Solid.revolve([(r * 1.05, z0 - 0.02), (r * 1.05, z1 - (r - af / 2.0) * 0.6 - 0.015), (af / 2.0 * 0.97, z1 + 0.0005)], 12))


def bolt(nominal, length, head="lock", finish="steel_black_oxide", washer_od=None):
    """Hex bolt: ``head`` is ``lock`` (split washer), ``flange`` or ``plain``."""
    key = ("toploader_bolt", nominal, round(length, 3), head, finish, washer_od)

    def build():
        d = fasteners.nominal_inches(nominal)
        af, head_h = fasteners.HEX_CAP_SCREW[nominal]
        t = {"lock": max(0.05, d * 0.2), "flange": max(0.05, d * 0.18), "plain": 0.0}[head]
        solid = _hex(af, t, t + head_h)
        if head == "lock":
            r = washer_od / 2.0 if washer_od else d * 0.86
            solid.join(Solid.cyl(r, 0.0, t, 12))
        elif head == "flange":
            r = washer_od / 2.0 if washer_od else af * 0.70
            solid.join(Solid.revolve([(r, 0.0), (r, t * 0.6), (af * 0.5, t)], 14))
        tip = d * 0.06
        solid.join(Solid.revolve([(d / 2.0 - tip, -length), (d / 2.0, -length + tip), (d / 2.0, t + 0.01)], 10))
        return solid

    return kit.custom_mesh(key, f"toploader_bolt_{nominal.replace('/', '-')}x{length:g}_{head}", build, finish)


def nut(nominal, washer=None, finish="steel_black_oxide"):
    """Hex nut, open through the middle; ``washer`` is the diameter of one under it."""
    key = ("toploader_nut", nominal, washer, finish)

    def build():
        d = fasteners.nominal_inches(nominal)
        af, t = fasteners.HEX_NUT[nominal]
        base = 0.07 if washer else 0.0
        solid = _hex(af, base, base + t)
        if washer:
            solid.join(Solid.cyl(washer / 2.0, 0.0, base, 18))
        return solid.cut(Solid.cyl(d / 2.0 * 0.92, -0.05, base + t + 0.05, 12))

    return kit.custom_mesh(key, f"toploader_nut_{nominal.replace('/', '-')}_{washer or 0:g}_{finish}", build, finish)


def through_bolt(nominal, grip, washer=None, finish="steel_black_oxide"):
    """Long bolt with its nut on: one fastener that comes out as a unit. ``washer``: one under the head, its diameter."""
    key = ("toploader_through", nominal, round(grip, 3), washer, finish)

    def build():
        d = fasteners.nominal_inches(nominal)
        af, head_h = fasteners.HEX_CAP_SCREW[nominal]
        naf, nt = fasteners.HEX_NUT[nominal]
        base = 0.10 if washer else 0.0
        solid = Solid.revolve([(af * 0.72, base), (af * 0.72, base + 0.06), (af * 0.5, base + 0.1)], 18)
        solid.join(_hex(af, base + 0.08, base + 0.08 + head_h), Solid.cyl(d / 2.0, -grip - nt - 0.25, 0.02 + base, 12), _hex(naf, 0.0, nt).rot("x", 180).move(0.0, 0.0, -grip))
        if washer:
            solid.join(Solid.cyl(washer / 2.0, 0.0, base, 20))
        return solid

    return kit.custom_mesh(key, f"toploader_through_{nominal.replace('/', '-')}_{washer or 0:g}", build, finish)
