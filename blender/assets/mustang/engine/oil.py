"""Oil pan and its gaskets, pump and pickup, filter, dipstick."""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import cyl_between, hex_bar, xcyl, ycyl, yprism, ystack
from f150.solid import Solid, arc, fillet_path, fillet_polygon, lugs

from .block import pan_bolt_y
from .layout import DRAWN

SHEET = 0.07

# --------------------------------------------------------------------------- pan


def _section(top, wt, wm, wb, depth, rb):
    points = [(-wt, top), (-wm, -0.62 * depth), (-wb, -depth), (wb, -depth), (wm, -0.62 * depth), (wt, top)]
    return fillet_polygon(points, [0.0, 0.5, rb, rb, 0.5, 0.0], 5)


def _tub(L, t):
    """The pan's outside (t = 0), or its inside a sheet's thickness in."""
    top = 0.5 if t else -L.pan_gasket - L.pan_flange_t / 2.0
    deep, tray, bottom = L.sump_depth, L.tray_depth, L.sump_half
    rows = [
        (L.pan_y0 + t, 4.28, 4.24, 3.6, 2.85, 0.8),
        (L.sump_front - 0.42 + t, 4.28, 4.24, 3.6, 2.95, 0.8),
        (L.sump_front + t, 4.28, 4.24, bottom, deep - 0.75, 0.8),
        (L.sump_front + 0.42 + t, 4.28, 4.24, bottom, deep, 0.8),
        (L.sump_rear - t / 2.0, 4.28, 4.24, bottom, deep, 0.8),
        (L.ramp_end - t / 2.0, 4.28, 4.24, 3.6, tray, 0.8),
        (L.pan_y1 - t, 4.28, 4.24, 3.6, tray - 0.1, 0.8),
    ]
    return ystack([(y, _section(top, wt - t, wm - t, wb - t, depth - t, rb - t)) for y, wt, wm, wb, depth, rb in rows])


def _arch(r0, r1, y0, y1):
    """Half ring under the crank's line."""
    return yprism(arc(r1, 180.0, 360.0, 32) + arc(r0, 360.0, 180.0, 32), y0, y1)


DRAIN = (-15.2, -6.35)  # y, z of the drain plug on the sump's left wall


def _drain_x(L):
    # the wall leans in from z = -0.62 of the sump's depth to its bottom
    z0, z1 = -0.62 * L.sump_depth, -L.sump_depth
    return 4.24 + (L.sump_half - 4.24) * (DRAIN[1] - z0) / (z1 - z0) + 0.05


def pan(L):
    z1, z0 = L.rail_z - L.pan_gasket, L.rail_z - L.pan_gasket - L.pan_flange_t
    solid = _tub(L, 0.0)
    front_r, rear_r = L.lobe_r + L.pan_seal_t, L.rear_cap_r + L.pan_seal_t
    extras = [_arch(front_r - 0.02, front_r + 0.1, L.pan_y0, L.pan_y0 + 0.5), _arch(rear_r - 0.02, rear_r + 0.1, L.pan_y1 - 0.5, L.pan_y1)]
    for s in (-1.0, 1.0):
        x0, x1 = sorted((s * 4.15, s * L.rail_x))
        extras.append(Solid.block(x0, x1, L.pan_y0, L.pan_y1, z0, z1))
        x0, x1 = sorted((s * front_r, s * 4.4))
        extras.append(Solid.block(x0, x1, L.pan_y0, L.pan_y0 + 0.5, z0, z1))
        x0, x1 = sorted((s * rear_r, s * 4.4))
        extras.append(Solid.block(x0, x1, L.pan_y1 - 0.5, L.pan_y1, z0, z1))
    dx = _drain_x(L)
    extras.append(xcyl(0.55, dx - 0.3, dx, DRAIN[0], DRAIN[1], 20))
    solid.fuse(*extras)
    solid.cut(_hollow(L))
    cuts = [ycyl(front_r, L.pan_y0 - 0.5, L.pan_y0 + 0.6, segments=48), ycyl(rear_r, L.pan_y1 - 0.6, L.pan_y1 + 0.5, segments=48), xcyl(0.25, dx - 1.0, dx + 0.1, DRAIN[0], DRAIN[1], 12)]
    for s in (-1.0, 1.0):
        for y in pan_bolt_y(L):
            cuts.append(Solid.cyl(0.14, z0 - 0.3, 0.2, 8).move(s * L.pan_bolt_x, y, 0.0))
        cuts.append(Solid.cyl(0.17, z0 - 0.3, 0.2, 10).move(s * L.corner_x, L.corner_y, 0.0))
    cuts += [Solid.cyl(0.17, 0.0, 1.0, 10).aim(d, p - d * 0.5) for p, d in rear_corner(L)]
    return solid.cut(*cuts)


def _hollow(L):
    """Inside of the pan, stopping short of the rail's top so the corner plates stay whole."""
    tub = _tub(L, SHEET)
    keep = []
    for s in (-1.0, 1.0):
        for y0, y1, r in ((L.pan_y0, L.pan_y0 + 0.5, L.lobe_r), (L.pan_y1 - 0.5, L.pan_y1, L.rear_cap_r)):
            x0, x1 = sorted((s * (r + L.pan_seal_t), s * 4.4))
            keep.append(Solid.block(x0, x1, y0, y1, L.rail_z - L.pan_gasket - L.pan_flange_t, 1.0))
    keep += [_arch(L.lobe_r + L.pan_seal_t, L.lobe_r + L.pan_seal_t + 0.1, L.pan_y0, L.pan_y0 + 0.5), _arch(L.rear_cap_r + L.pan_seal_t, L.rear_cap_r + L.pan_seal_t + 0.1, L.pan_y1 - 0.5, L.pan_y1)]
    return tub.cut(*keep)


def rear_corner(L):
    """The two bolts up into the rear main cap, through the pan's rear lip: (point, way out)."""
    out = []
    r = L.rear_cap_r + L.pan_seal_t + 0.1
    for deg in (222.0, 318.0):
        d = Vector((math.cos(math.radians(deg)), 0.0, math.sin(math.radians(deg))))
        out.append((d * r + Vector((0.0, L.pan_y1 - 0.25, 0.0)), d))
    return out


def side_gasket(L, s):
    x0, x1 = sorted((s * 4.36, s * L.rail_x))
    strip = Solid.block(x0, x1, L.pan_y0, L.pan_y1, L.rail_z - L.pan_gasket, L.rail_z)
    holes = [Solid.cyl(0.14, -0.3, 0.2, 8).move(s * L.pan_bolt_x, y, 0.0) for y in pan_bolt_y(L)]
    return strip.cut(*holes, Solid.cyl(0.17, -0.3, 0.2, 10).move(s * L.corner_x, L.corner_y, 0.0))


def end_seal(L, r, y0, y1, holes=()):
    """Half ring with a flat ear each side that reaches the side gasket."""
    seal = _arch(r, r + L.pan_seal_t, y0, y1)
    for s in (-1.0, 1.0):
        x0, x1 = sorted((s * r, s * 4.36))
        seal.fuse(Solid.block(x0, x1, y0, y1, L.rail_z - L.pan_gasket, L.rail_z))
    return seal.cut(*holes) if holes else seal


# --------------------------------------------------------------------------- pump and pickup

FOOT = [(2.56, -19.1, 0.5), (3.6, -19.95, 0.4), (3.62, -19.02, 0.33)]
BODY_Z = (-1.55, -2.65)  # pump body, top and bottom, along its axis
INLET_Z = -2.2
INLET_Y = -18.1
SCREW_DZ = 0.6


def _foot(z0, z1):
    return Solid.prism(lugs(FOOT, 0.4, 8), z0, z1)


def _foot_holes(L):
    return [Solid.cyl(0.2, -2.0, 1.0, 10).move(x, y, 0.0) for x, y, _ in FOOT[1:]]


def pump(L):
    body = _foot(-0.42, -0.02)
    ix = L.pump_at(INLET_Z).x
    inlet = yprism(lugs([(ix, INLET_Z + SCREW_DZ, 0.28), (ix, INLET_Z - SCREW_DZ, 0.28), (ix, INLET_Z, 0.46)], 0.3, 8), INLET_Y - 0.3, INLET_Y)
    body.fuse(
        cyl_between(L.pump_at(-0.15), L.pump_at(BODY_Z[0] - 0.1), 0.38, 20),
        cyl_between(L.pump_at(BODY_Z[0]), L.pump_at(BODY_Z[1]), 0.72, 32, chamfer=0.05),
        ycyl(0.42, L.dist_y, INLET_Y - 0.1, ix, INLET_Z, 20),
        inlet,
    )
    body.cut(cyl_between(L.pump_at(1.0), L.pump_at(BODY_Z[0] - 0.3), 0.19, 12), ycyl(0.28, L.dist_y, INLET_Y + 0.5, ix, INLET_Z, 14), *_foot_holes(L))
    a = L.pump_axis
    bottom = L.pump_at(BODY_Z[1])
    body.join(cyl_between(bottom, bottom - a * 0.13, 0.75, 32))
    side = Vector((a.z, 0.0, -a.x))
    for k in range(4):
        t = math.radians(45.0 + 90.0 * k)
        p = bottom - a * 0.13 + (side * math.cos(t) + Vector((0.0, 1.0, 0.0)) * math.sin(t)) * 0.58
        body.join(cyl_between(p, p - a * 0.11, 0.13, 6))
    return body


def pickup(L):
    ix = L.pump_at(INLET_Z).x
    y0 = INLET_Y + 0.02
    flange = yprism(lugs([(ix, INLET_Z + SCREW_DZ, 0.28), (ix, INLET_Z - SCREW_DZ, 0.28), (ix, INLET_Z, 0.46)], 0.3, 8), y0, y0 + 0.12)
    flange.cut(*[ycyl(0.17, y0 - 0.5, y0 + 0.5, ix, INLET_Z + s * SCREW_DZ, 10) for s in (-1.0, 1.0)], ycyl(0.26, y0 - 0.5, y0 + 0.5, ix, INLET_Z, 12))
    floor = -L.sump_depth + SHEET
    z = floor + L.pickup_up
    sx, sy = 1.0, -15.6
    path = fillet_path([(ix, y0 + 0.05, INLET_Z), (ix, y0 + 1.3, INLET_Z), (2.2, -16.1, -5.6), (sx, sy, -6.1), (sx, sy, z + 0.25)], 0.6, 5)
    tube = Solid.pipe(path, 0.34, 14)
    screen = Solid.revolve([(0.0, 0.06), (1.3, 0.06), (1.35, 0.0), (1.48, 0.0), (1.48, 0.2), (1.2, 0.36), (0.45, 0.44), (0.0, 0.44)], 28).move(sx, sy, z)
    return flange.join(tube, screen)


# --------------------------------------------------------------------------- filter, dipstick


def oil_filter():
    """Gasket face at z = 0, the can along +Z."""
    r = 1.85
    can = Solid.revolve([(0.9, 0.06), (1.2, 0.0), (r - 0.1, 0.0), (r, 0.1), (r, 4.35), (r - 0.2, 4.8), (r - 0.65, 5.0), (0.0, 5.0)], 36)
    return can.cut(*[Solid.block(r - 0.06, r + 0.2, -0.2, 0.2, 3.9, 5.2).rot("z", 30.0 * k) for k in range(12)])


def tube_path(L):
    y = L.dipstick_y
    return fillet_path([(4.6, y, 0.28), (5.6, y, 0.8), (7.5, y, 1.8), (7.95, y + 0.2, 4.0), (7.5, y + 0.8, 7.2), (6.3, y + 0.9, 9.6), (6.1, y + 0.9, 13.0)], 1.2, 6)


def dipstick(L):
    """The handle on top of the tube, and the blade down through it into the sump."""
    path = tube_path(L)
    top = Vector(path[-1])
    blade = Solid.pipe([top + Vector((0.0, 0.0, 0.05))] + [Vector(p) for p in reversed(path)] + [Vector((3.6, L.dipstick_y + 1.0, -1.6)), Vector((3.2, L.dipstick_y + 2.4, -6.4))], 0.06, 6)
    cap = Solid.revolve([(0.0, 0.0), (0.24, 0.0), (0.24, 0.3), (0.12, 0.4), (0.07, 0.75), (0.0, 0.75)], 16).move(top.x, top.y, top.z)
    ring = Solid.torus(0.34, 0.06, 20, 8).rot("x", 90).move(top.x, top.y, top.z + 1.05)
    return blade.join(cap, ring)


# --------------------------------------------------------------------------- build


def build(b, L):
    down = (0.0, 0.0, -1.0)
    under = L.rail_z - L.pan_gasket - L.pan_flange_t
    b.part("eng.oil.pan", pan(L), origin=(0.0, -11.0, -3.0))
    rail_bolt = fasteners.bolt_mesh("1/4", DRAWN["pan_bolt"], finish="paint_ford_blue")
    b.fasteners("eng.oil.pan.bolt", "Oil pan bolt", rail_bolt, [((s * L.pan_bolt_x, y, under), down) for s in (-1.0, 1.0) for y in pan_bolt_y(L)])
    corner = fasteners.bolt_mesh("5/16", DRAWN["corner_bolt"], finish="paint_ford_blue")
    b.fasteners("eng.oil.pan.corner_bolt", "Oil pan end bolt", corner, [((s * L.corner_x, L.corner_y, under), down) for s in (-1.0, 1.0)] + rear_corner(L))
    for side, s in (("rh", -1.0), ("lh", 1.0)):
        b.part(f"eng.oil.pan_gasket_{side}", side_gasket(L, s))
    b.part("eng.oil.pan_seal_front", end_seal(L, L.lobe_r, L.pan_y0, L.pan_y0 + 0.5))
    b.part("eng.oil.pan_seal_rear", end_seal(L, L.rear_cap_r, L.pan_y1 - 0.5, L.pan_y1, [Solid.cyl(0.17, 0.0, 2.0, 10).aim(d, p - d * 1.0) for p, d in rear_corner(L)]))

    plug = fasteners._crowned_hex(0.75, 0.05, 0.36)
    plug.join(Solid.cyl(0.24, -0.5, 0.06, 14), Solid.tube(0.48, 0.24, 0.0, 0.06, 24))
    b.part("eng.oil.drain_plug", plug, at=(_drain_x(L), DRAIN[0], DRAIN[1]), aim=(1.0, 0.0, 0.0))

    # ---- pump ------------------------------------------------------------------
    b.part("eng.oil.pump", pump(L), origin=tuple(L.pump_at(-2.0)))
    b.fasteners("eng.oil.pump.bolt", "Oil pump bolt", fasteners.bolt_mesh("3/8", 1.25), [((x, y, -0.42), down) for x, y, _ in FOOT[1:]])
    b.part("eng.oil.pump_gasket", _foot(-0.02, 0.0).cut(*_foot_holes(L), Solid.cyl(0.3, -1.0, 1.0, 12).move(L.pump_at(0.0).x, L.dist_y, 0.0)))
    ix = L.pump_at(INLET_Z).x
    b.part("eng.oil.pickup", pickup(L), origin=(ix, INLET_Y, INLET_Z))
    b.fasteners("eng.oil.pickup.screw", "Pickup tube bolt", fasteners.bolt_mesh("5/16", 0.75), [((ix, INLET_Y + 0.14, INLET_Z + s * SCREW_DZ), (0.0, 1.0, 0.0)) for s in (1.0, -1.0)])
    sheet = yprism(lugs([(ix, INLET_Z + SCREW_DZ, 0.28), (ix, INLET_Z - SCREW_DZ, 0.28), (ix, INLET_Z, 0.46)], 0.3, 8), INLET_Y, INLET_Y + 0.02)
    sheet.cut(*[ycyl(0.17, INLET_Y - 0.5, INLET_Y + 0.5, ix, INLET_Z + s * SCREW_DZ, 10) for s in (-1.0, 1.0)], ycyl(0.28, INLET_Y - 0.5, INLET_Y + 0.5, ix, INLET_Z, 12))
    b.part("eng.oil.pickup_gasket", sheet)
    shaft = hex_bar(L.shaft_hex, 0.0, L.shaft_len)
    b.part("eng.oil.pump_shaft", shaft, at=tuple(L.pump_at(BODY_Z[0] - 0.2)), aim=tuple(L.pump_axis))

    # ---- filter, dipstick -----------------------------------------------------------
    b.part("eng.oil.filter", oil_filter(), at=tuple(L.filter_at), aim=tuple(L.filter_out))
    b.part("eng.oil.filter_insert", Solid.tube(0.375, 0.24, -0.7, 0.5, 16, chamfer=0.03), at=tuple(L.filter_at), aim=tuple(L.filter_out))
    b.part("eng.oil.dipstick_tube", Solid.pipe(tube_path(L), 0.17, 12))
    b.part("eng.oil.dipstick", dipstick(L))
