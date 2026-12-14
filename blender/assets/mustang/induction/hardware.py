"""Light hardware: the engine's many bolts drawn with few facets."""

import math

from assets.common import kit
from f150.solid import Solid, circle


def bolt(af, head_h, d, length, finish="steel_machined", stud=None, washer=0.0):
    """Hex bolt in the fastener frame (seat at z = 0, shank down -Z); ``stud`` = (diameter, length) on its head."""

    def build():
        base = 0.05 if washer else 0.0
        head = Solid.prism(circle(af / math.sqrt(3.0), 6, phase=math.pi / 6.0), base, base + head_h)
        if washer:
            head.join(Solid.cyl(washer / 2.0, 0.0, base, 12))
        head.join(Solid.cyl(d / 2.0, -length, base + 0.01, 8))
        if stud:
            head.join(Solid.cyl(stud[0] / 2.0, base + head_h - 0.01, base + head_h + stud[1], 8))
        return head

    key = ("induction_bolt", af, head_h, d, length, finish, stud, washer)
    return kit.custom_mesh(key, f"ind_bolt_{d:g}x{length:g}_{finish}" + ("_stud" if stud else ""), build, finish)


def nut(af, t, d, finish="zinc_plated"):
    def build():
        body = Solid.prism(circle(af / math.sqrt(3.0), 6, phase=math.pi / 6.0), 0.0, t)
        return body.cut(Solid.cyl(d / 2.0 * 0.9, -0.1, t + 0.1, 8))

    return kit.custom_mesh(("induction_nut", af, t, d, finish), f"ind_nut_{d:g}_{finish}", build, finish)


def screw(d, length, finish="zinc_plated"):
    """Slotted pan-head screw."""

    def build():
        r, h = d * 0.95, d * 0.55
        head = Solid.revolve([(r, 0.0), (r, h * 0.6), (r * 0.75, h), (0.0, h * 1.05)], 12)
        head.cut(Solid.block(-r * 2.0, r * 2.0, -d * 0.1, d * 0.1, h * 0.5, h * 2.0))
        return head.join(Solid.cyl(d / 2.0, -length, 0.01, 8))

    return kit.custom_mesh(("induction_screw", d, length, finish), f"ind_screw_{d:g}x{length:g}_{finish}", build, finish)
