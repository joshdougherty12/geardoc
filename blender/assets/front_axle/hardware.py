"""Hardware the front axle needs that the fastener library does not hold, and how wheel-end meshes are placed."""

import math

from f150 import fasteners
from f150.shapes import hex_outline
from f150.solid import Solid

from ..common import kit

MM = 1.0 / 25.4
TAU = math.tau


def outboard(sd):
    """Placement of a mesh drawn along Z in the wheel-end frame: +Z outboard, mesh +Y up."""
    return {"aim": sd.d(1.0), "spin": 90.0 * sd.sign}


def castle_nut_mesh(nominal, finish="zinc_plated"):
    """Slotted (castellated) hex nut with its cotter pin. Bearing face z = 0."""
    key = ("castle_nut", nominal, finish)

    def build():
        af, t = fasteners.HEX_NUT[nominal]
        d = fasteners.nominal_inches(nominal)
        height = t * 1.25
        nut = fasteners._crowned_hex(af, 0.0, height)
        cuts = [Solid.cyl(d / 2.0 * 0.9, -0.05, height + 0.05, 16)]
        for k in range(3):
            cuts.append(Solid.block(-af, af, -d * 0.11, d * 0.11, height * 0.66, height + 0.1).rot("z", 60.0 * k + 30.0))
        nut.cut(*cuts)
        pin = Solid.cyl(d * 0.07, -af * 0.68, af * 0.68, 6).rot("x", 90).rot("z", 30.0).move(0.0, 0.0, height * 0.84)
        return nut.join(pin)

    return kit.custom_mesh(key, f"castle_nut_{nominal.replace('/', '-')}_{finish}", build, finish)


def socket_screw_mesh(nominal, length, finish="steel_black_oxide"):
    """Socket head cap screw. Bearing face (under the head) at z = 0."""
    key = ("socket_screw", nominal, round(length, 4), finish)

    def build():
        d = fasteners.diameter_inches(nominal)
        head_r, head_h = d * 0.82, d
        head = Solid.cyl(head_r, 0.0, head_h, 16, chamfer=d * 0.08)
        head.cut(Solid.prism(hex_outline(d * 0.82), head_h * 0.45, head_h + 0.05))
        return head.join(fasteners._shank(d, length))

    return kit.custom_mesh(key, f"socket_screw_{nominal.replace('/', '-')}x{length:g}_{finish}", build, finish)


def metric_bolt_nut_mesh(d_mm, length_mm, grip, af_mm, head_mm, nut_mm, finish=fasteners.DEFAULT_FINISH):
    """Metric hex bolt with its nut on it. Bearing face of the head at z = 0; the nut's is ``grip`` inches down the shank."""
    key = ("metric_bolt_nut", d_mm, length_mm, round(grip, 4), finish)

    def build():
        af = af_mm * MM
        solid = fasteners._crowned_hex(af, 0.0, head_mm * MM)
        solid.join(Solid.cyl(af / 2.0 * 0.9, 0.0, 0.012, 20), fasteners._shank(d_mm * MM, length_mm * MM))
        nut = fasteners._crowned_hex(af, 0.0, nut_mm * MM).rot("x", 180).move(0.0, 0.0, -grip)
        return solid.join(nut)

    return kit.custom_mesh(key, f"bolt_nut_m{d_mm:g}x{length_mm:g}_g{grip:g}_{finish}", build, finish)


def big_nut_mesh(key, name, across_flats, height, bore_d, finish="steel_machined"):
    """Plain hex nut of any size (a wheel bearing adjusting nut). Bearing face z = 0."""

    def build():
        nut = fasteners._crowned_hex(across_flats, 0.0, height)
        return nut.cut(Solid.cyl(bore_d / 2.0, -0.05, height + 0.05, 32))

    return kit.custom_mesh((key, across_flats, height, bore_d, finish), name, build, finish)


def pin_mesh(length, radius, finish="zinc_plated"):
    """Driven caliper pin: a split spring pin with a retaining tab at each end. Along -Z from z = 0."""
    key = ("caliper_pin", length, radius, finish)

    def build():
        pin = Solid.revolve([(radius * 0.8, -length), (radius, -length + 0.06), (radius, -0.06), (radius * 0.8, 0.0)], 12)
        pin.cut(Solid.block(radius * 0.55, radius * 2.0, -radius * 0.22, radius * 0.22, -length - 0.1, 0.1))
        for z in (-length + 0.10, -0.22):
            pin.join(Solid.block(-radius * 1.45, -radius * 0.6, -radius * 0.5, radius * 0.5, z, z + 0.12))
        return pin

    return kit.custom_mesh(key, f"caliper_pin_{length:g}", build, finish)


def stud_points(count, radius, first_deg):
    """(y, z) of studs on a circle about the spindle axis, the first ``first_deg`` clockwise from the top seen from outboard on the left side."""
    return [(radius * math.sin(math.radians(first_deg) + TAU * i / count), radius * math.cos(math.radians(first_deg) + TAU * i / count)) for i in range(count)]
