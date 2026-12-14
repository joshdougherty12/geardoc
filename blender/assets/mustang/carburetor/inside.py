"""What the carburetor hides: floats, inlet valve, jets, power valve, pump; and the screws that set it."""

import math

from mathutils import Vector

from assets.common import kit
from f150 import fasteners
from f150.shapes import cyl_between, hex_bar, xcyl, ycyl
from f150.solid import Solid, rrect

from .layout import build_part
from .shapes4 import coil, tub


def fuel_filter():
    """Screws into the inlet along -Z; the hose goes on its far end. z = 0 is the inlet's face."""
    body = Solid.revolve(
        [(0.17, -0.45), (0.19, -0.4), (0.19, 0.0), (0.3, 0.0), (0.3, 0.2), (0.5, 0.32), (0.55, 0.42), (0.55, 1.08), (0.5, 1.2), (0.2, 1.3), (0.16, 1.32), (0.16, 1.62), (0.19, 1.66), (0.19, 1.72), (0.15, 1.78), (0.15, 1.95), (0.0, 1.95)], 24
    )
    return body.join(hex_bar(0.66, 0.01, 0.21))


def needle_seat(L):
    x, y = -0.2, -2.72
    seat = hex_bar(0.5, L.horn_z - 0.14, L.horn_z).join(Solid.cyl(0.19, L.horn_z - 0.32, L.horn_z - 0.13, 16), Solid.cyl(0.17, L.horn_z, L.horn_z + 0.3, 12))
    seat.join(Solid.revolve([(0.0, L.horn_z - 0.5), (0.05, L.horn_z - 0.48), (0.07, L.horn_z - 0.3), (0.0, L.horn_z - 0.28)], 10))
    return seat.move(x, y, 0.0)


def aux_valve(L):
    x, y, z = -0.95, -2.6, L.horn_z
    seat = Solid.cyl(0.15, z - 0.24, z, 14).join(Solid.cyl(0.05, z - 0.42, z - 0.2, 8))
    return seat.move(x, y, 0.0)


def floats(L):
    """Two pontoons on a frame that hinges behind them; the pump stands between."""
    z0, z1 = 1.62, 2.16
    y0, y1 = L.float_y - L.float_len, L.float_y - 0.22
    solid = None
    for x0, x1 in ((-1.98, -0.45), (1.14, 2.0)):
        pontoon = tub((x1 - x0) / 2.0, y0, y1, 0.3, z0, z1 - 0.12, 0.16, 4).move((x0 + x1) / 2.0, 0.0, 0.0)
        lid = Solid.prism(rrect(x1 - x0 - 0.05, y1 - y0 - 0.05, 0.28, 4, centre=((x0 + x1) / 2.0, (y0 + y1) / 2.0)), z1 - 0.14, z1 - 0.05)
        solid = pontoon.join(lid) if solid is None else solid.join(pontoon, lid)
    zf = z1 - 0.03
    solid.join(Solid.block(-1.4, 1.75, y1 - 0.12, y1 + 0.05, zf - 0.04, zf))
    for x in (-0.7, 0.7):
        solid.join(Solid.block(x - 0.09, x + 0.09, y1 - 0.05, L.float_y + 0.08, zf - 0.04, zf), xcyl(0.07, x - 0.09, x + 0.09, L.float_y, L.float_z, 10))
    solid.join(Solid.block(-0.32, -0.08, -2.85, y1, zf - 0.04, zf))  # tang under the inlet needle
    return solid


def pump_piston(L):
    """Two materials: the cup's leather-like rubber, and its stem and spring."""
    x, y, r = L.pump[0], L.pump[1], L.pump[2] / 2.0
    cup = Solid.revolve([(0.0, 1.78), (0.1, 1.72), (r - 0.1, 1.72), (r - 0.015, 1.64), (r - 0.015, 1.9), (r - 0.09, 1.96), (0.0, 1.96)], 28)
    stem = Solid.cyl(0.065, 1.9, L.pump_pivot.z - 0.02, 10)
    spring = coil(0.22, 0.03, 0.38, 4).move(0.0, 0.0, 1.97)
    eye = xcyl(0.08, -0.06, 0.06, 0.0, L.pump_pivot.z, 10)
    cup.join(stem, spring, eye, material=1)
    return cup.move(x, y, 0.0)


def power_piston(L):
    x, y, _z = L.tower
    piston = Solid.revolve([(0.0, 1.46), (0.04, 1.5), (0.04, 2.6), (0.175, 2.6), (0.175, 2.84), (0.07, 2.84), (0.07, 3.1), (0.0, 3.1)], 18)
    return piston.move(x, y, 0.0)


def power_valve(L):
    x, y, _z = L.tower
    valve = hex_bar(0.375, 1.12, 1.3).join(Solid.cyl(0.11, 1.3, 1.42, 12), Solid.cyl(0.13, 0.98, 1.12, 12))
    return valve.move(x, y, 0.0)


def main_jet():
    jet = Solid.revolve([(0.04, 0.12), (0.04, -0.2), (0.11, -0.2), (0.11, 0.0), (0.16, 0.0), (0.16, 0.12)], 14, closed=True)
    return jet.cut(Solid.block(-0.3, 0.3, -0.02, 0.02, 0.06, 0.3))


def set_screw(d, length, head_r, head_h, spring_len=0.0):
    """Adjusting screw: head's underside at z = 0, its point toward -Z, a spring round it."""
    screw = Solid.revolve([(0.0, -length), (d * 0.18, -length + 0.05), (d / 2.0, -length + 0.25), (d / 2.0, 0.0), (head_r, 0.0), (head_r, head_h * 0.85), (head_r * 0.8, head_h), (0.0, head_h)], 14)
    screw.cut(Solid.block(-1.0, 1.0, -0.03, 0.03, head_h * 0.5, head_h + 0.1))
    if spring_len:
        screw.join(coil(d / 2.0 + 0.045, 0.026, spring_len, 5, 8).move(0.0, 0.0, -spring_len))
    return screw


def put_screw(b, L, node_id, solid, at, out):
    """``out`` is the way it unscrews, in the carburetor's frame."""
    return b.part(node_id, solid, at=tuple(L.p(*at)), aim=tuple(L.d(*out)))


def build(b, L):
    b.part("eng.carb.fuel_filter", fuel_filter(), at=tuple(L.p(L.inlet)), aim=tuple(L.d(L.inlet_dir)))
    build_part(b, L, "eng.carb.needle_seat", needle_seat(L))
    build_part(b, L, "eng.carb.aux_valve", aux_valve(L))
    build_part(b, L, "eng.carb.float", floats(L), origin=(0.0, L.float_y, L.float_z))
    build_part(b, L, "eng.carb.float_pin", xcyl(0.04, -0.98, 0.98, L.float_y, L.float_z, 10))
    build_part(b, L, "eng.carb.pump_piston", pump_piston(L), material=["rubber_black", "steel_machined"])
    build_part(b, L, "eng.carb.power_piston", power_piston(L))
    build_part(b, L, "eng.carb.power_valve", power_valve(L))
    for side, s in (("rh", -1.0), ("lh", 1.0)):
        put_screw(b, L, f"eng.carb.main_jet_{side}", main_jet(), (s * L.bore_x[0], -1.96, 1.3), (0.0, -0.5, 0.87))
    check = Solid.sphere(0.11, 12, 8).join(Solid.torus(0.17, 0.03, 16, 6)).move(L.pump[0], L.pump[1], 1.27)
    build_part(b, L, "eng.carb.pump_inlet_check", check)
    needle = Solid.revolve([(0.0, 1.82), (0.05, 1.95), (0.075, 1.98), (0.075, 2.3), (0.0, 2.34)], 12).move(0.0, -1.5, 0.0)
    build_part(b, L, "eng.carb.pump_discharge", needle)
    x, y, z = L.idle_air
    put_screw(b, L, "eng.carb.idle_air_screw", set_screw(0.16, 0.75, 0.16, 0.22, 0.34), (x, y - 0.22, z), (0.0, 1.0, 0.0))
    x, y, z = L.mixture
    for side, s in (("rh", -1.0), ("lh", 1.0)):
        # the plain brass screw under its limiter cap
        put_screw(b, L, f"eng.carb.mixture_screw_{side}", set_screw(0.15, 0.95, 0.15, 0.2, 0.3), (s * x, y - 0.46, z), (0.0, -1.0, 0.0))
