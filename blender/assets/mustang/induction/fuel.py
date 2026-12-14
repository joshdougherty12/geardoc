"""Fuel pump, its arm, the steel line and the hose up to the carburetor's filter."""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import cyl_between, hex_bar, xprism, ycyl
from f150.solid import Solid, fillet_path, lugs, rrect

GASKET = 0.05
FACE = 0.42  # flange's outer face, out from the cover's pad
OUT = Vector((0.80, -0.50, -0.33)).normalized()  # the way the pump's round body points
BODY = Vector((5.35, -22.5, 3.75))  # middle of its seam
LINE_AT = Vector((4.75, -22.35, 5.15))  # where the line screws in, pointing up
UP = Vector((0.0, 0.1, 1.0)).normalized()


def eccentric(L, cam_deg=0.0):
    """Centre of the camshaft's eccentric, x and z. It stands 160 degrees past straight up at rest."""
    a = math.radians(160.0 + cam_deg)
    return L.ecc_throw * math.sin(a), L.cam_z + L.ecc_throw * math.cos(a)


ARM_HALF = 0.1


def arm_rise(L, radius=0.95):
    """Angle of the arm (degrees, up toward its inboard end) with its top edge against the eccentric."""
    ex, ez = eccentric(L)
    dx, dz = L.arm_pivot.x - ex, ez - L.arm_pivot.z
    reach = math.hypot(dx, dz)
    return math.degrees(math.atan2(dz, dx) - math.asin((radius + ARM_HALF) / reach))


def flange_outline(L, grow=0.0):
    y, z = L.pump_y, L.pump_z - L.pump_drop
    return lugs([(y - L.pump_bolt, z, 0.34 + grow), (y + L.pump_bolt, z, 0.34 + grow), (y, z + 0.1, 0.62 + grow)], 0.3, 6)


def pump(L):
    """Flange and arm housing, the round body, and its crimped lower cover."""
    x0 = L.pump_x + GASKET
    x1 = L.pump_x + FACE
    flange = xprism(flange_outline(L), x0, x1)
    y, z = L.pump_y, L.pump_z - L.pump_drop
    ringed = lambda x, cy, cz, w, h: [(x, cy + a, cz + c) for a, c in rrect(w, h, 0.22, 3)]
    neck = Solid.loft([ringed(x1 - 0.1, y, z + 0.08, 0.74, 1.1), ringed(x1 + 0.45, y - 0.1, z + 0.06, 0.8, 1.0), ringed(BODY.x - 0.35, BODY.y + 0.2, BODY.z + 0.05, 1.5, 1.3)])
    r = L.pump_r
    # upper casting, the crimped seam where the diaphragm is held, then a shallow stamped cover with a flat face
    seam = [(0.0, -0.75), (0.75, -0.72), (1.1, -0.45), (r - 0.14, -0.3), (r, -0.26), (r + 0.04, -0.2), (r + 0.04, 0.12), (r - 0.06, 0.18), (r - 0.1, 0.4), (r - 0.24, 0.55), (r - 0.42, 0.6), (r - 0.46, 0.66), (0.0, 0.66)]
    body = Solid.revolve(seam, 32).aim(OUT, BODY)
    for k in range(6):
        rib = Solid.block(0.55, r - 0.2, -0.05, 0.05, -0.62, -0.25).rot("z", 60.0 * k + 30.0)
        body.fuse(rib.aim(OUT, BODY))
    boss = cyl_between(tuple(LINE_AT - UP * 1.2), tuple(LINE_AT), 0.36, 16)
    flange.fuse(neck, body, boss)
    # rocker-arm pin through the housing
    flange.fuse(ycyl(0.2, y - 0.62, y + 0.42, x1 + 0.25, z + 0.2, 14))
    holes = [cyl_between((x0 - 0.2, y + s * L.pump_bolt, z), (x1 + 0.2, y + s * L.pump_bolt, z), 0.2, 12) for s in (-1.0, 1.0)]
    holes.append(Solid.block(x0 - 0.2, x1 + 0.1, y - 0.2, y + 0.2, z - 0.35, z + 0.5))
    flange.cut(*holes)
    # screws round the seam
    for k in range(8):
        a = math.radians(45.0 * k + 20.0)
        dot = Solid.cyl(0.11, -0.34, -0.2, 8).move((r - 0.15) * math.cos(a), (r - 0.15) * math.sin(a), 0.0).aim(OUT, BODY)
        flange.join(dot, material=1)
    # inlet nipple, out of the lower cover
    tip = L.inlet
    start = BODY + OUT * 0.45 + Vector((0.1, 0.2, -0.35))
    pipe = Solid.pipe(fillet_path([tuple(start), tuple(tip + Vector((-0.22, 0.0, 0.75))), tuple(tip)], 0.3, 4), 0.19, 12)
    lip = cyl_between(tuple(tip + Vector((-0.06, 0.0, 0.2))), tuple(tip + Vector((-0.02, 0.0, 0.08))), 0.22, 12)
    flange.join(pipe, lip, material=1)
    return flange


def arm(L):
    """Lever from its pin, in under the eccentric on the front of the camshaft. The node's origin is the pin."""
    p = L.arm_pivot
    length = p.x - L.arm_tip[0] + 0.45
    half = 0.13
    bar = Solid.block(-length, 0.0, -half, half, -ARM_HALF, ARM_HALF)
    bar.cut(*[Solid.block(-length - 0.1, -0.9, s * half - (0.06 if s > 0 else -0.0) if s > 0 else -half - 0.1, half + 0.1 if s > 0 else -half + 0.06, -0.3, -0.02) for s in (-1.0, 1.0)])
    bar.fuse(ycyl(0.24, -half, half, segments=18), Solid.block(0.0, 0.45, -half, half, -0.18, 0.18))
    bar.rot("y", arm_rise(L))
    return bar.move(p.x, p.y, p.z)


LINE = [(4.72, -22.1, 6.2), (4.45, -21.2, 7.9), (4.3, -20.95, 9.4), (4.1, -20.5, 11.6), (3.95, -19.2, 13.0), (3.7, -17.4, 13.3)]
LINE_END = Vector((3.1, -16.0, 13.35))


def build(b, L):
    b.part("eng.fuel_pump.gasket", xprism(flange_outline(L, -0.01), L.pump_x, L.pump_x + GASKET).cut(Solid.block(3.0, 4.0, L.pump_y - 0.25, L.pump_y + 0.25, L.pump_z - 0.55, L.pump_z + 0.45)))
    b.part("eng.fuel_pump.pump", pump(L), material=["aluminum_cast", "zinc_plated"])
    b.part("eng.fuel_pump.arm", arm(L), origin=tuple(L.arm_pivot))
    z = L.pump_z - L.pump_drop
    out = (1.0, 0.0, 0.0)
    b.fasteners("eng.fuel_pump.pump.bolt", "Fuel pump bolt", fasteners.bolt_mesh("3/8", 1.5, head="lock"), [((L.pump_x + FACE, L.pump_y + s * L.pump_bolt, z), out) for s in (-1.0, 1.0)])
    path = fillet_path([tuple(LINE_AT - UP * 0.05), tuple(LINE_AT + UP * 0.55)] + LINE + [tuple(LINE_END)], 0.7, 4)
    b.part("eng.fuel_pump.line", Solid.pipe(path, L.line_r, 8))
    nut = fasteners.nut_mesh("5/16", "hex", across_flats_in=0.56, thickness_in=0.5, finish="brass")
    b.fasteners("eng.fuel_pump.line.nut", "Fuel line nut", nut, [(tuple(LINE_AT), tuple(UP))])
    c = L.carb
    d = c.d(c.inlet_dir)
    tip = c.p(c.inlet) + d * 1.95
    back = (LINE_END - Vector(LINE[-1])).normalized()
    hose = [tuple(tip - d * 0.55), tuple(tip + d * 0.35), tuple(LINE_END + back * 0.45), tuple(LINE_END - back * 0.5)]
    b.part("eng.fuel_pump.filter_hose", Solid.pipe(fillet_path(hose, 0.5, 5), 0.29, 12))
