"""Clutch cover with its springs and levers, pressure plate and disc."""

import math

from f150 import fasteners
from f150.shapes import ycyl, yprism, yrevolve, ytube
from f150.solid import Solid, fillet_polygon

from . import hardware
from .shapes import polar, polar_ring, toothed

TAU = math.tau
COUNT = 48


def _at(radius, degrees):
    a = math.radians(degrees)
    return radius * math.cos(a), radius * math.sin(a)


def bolt_points(L):
    """Six holes as the flywheel has them, none at the very top; clockwise seen from behind, from just right of the top."""
    return [_at(L.cover_bolt_r, 120.0 + 60.0 * i) for i in range(6)]


def spring_points(L):
    return [_at(3.75, a + s * 38.0) for a in L.finger_angles for s in (-1.0, 1.0)]


def cover(L):
    """Pressed dish, roughly six-sided: bolting flange, steep wall, flat crown with a round hole and three slots for the levers."""
    f, rear, t = L.fw_face, L.cover_rear, 0.10
    flange = fillet_polygon([_at(7.0, 60.0 * i) for i in range(6)], 1.4, 4)
    hexagon = fillet_polygon([_at(6.35, 30.0 + 60.0 * i) for i in range(6)], 3.2, 5)
    crown = fillet_polygon([_at(6.1, 30.0 + 60.0 * i) for i in range(6)], 3.2, 5)
    o = (0.0, 0.0)
    wall, top = polar(hexagon, o, COUNT), polar(crown, o, COUNT)

    def ring(radii, y, inset=0.0):
        return polar_ring(radii, o, y, inset)

    dish = Solid.loft([ring(wall, f), ring(wall, f + 0.2), ring(top, rear - 0.42), ring(top, rear - 0.16, 0.12), ring(top, rear, 0.42)])
    dish.fuse(ycyl(6.32, f, f + t, segments=60))
    dish.common(yprism(flange, f - 0.1, rear + 0.1))
    dish.cut(Solid.loft([ring(wall, f - 0.1, t), ring(wall, f + 0.2, t), ring(top, rear - 0.44, t), ring(top, rear - 0.2, 0.2), ring(top, rear - t, 0.5)]))
    cuts = [ycyl(2.1, 0.0, 6.0, segments=40)]
    for a in L.finger_angles:
        cuts.append(Solid.block(1.5, 4.75, 2.2, 5.0, -0.52, 0.52, chamfer=0.1).rot("y", -a))
    cuts += [ycyl(0.17, 0.0, 2.4, x, z, 12) for x, z in bolt_points(L)]
    dish.cut(*cuts)
    parts = []
    for x, z in spring_points(L):  # spring cups pressed up in the crown
        parts.append(yrevolve([(0.52, rear - 0.03), (0.50, rear + 0.10), (0.38, rear + 0.15), (0.0, rear + 0.15)], x, z, 16))
        coil = Solid.helix(0.32, 0.07, 0.28, 3.0, 8, 4).rot("x", -90)
        low = L.ring_y[1] + 0.07  # room for the ring to come back
        coil.scale(1.0, (rear - 0.1 - low) / coil.bounds()[1][1], 1.0)
        parts.append(coil.move(x, low, z))
    for a in L.finger_angles:  # the lever's eye bolt and pivot pin
        r, y = L.finger_pivot
        eye = Solid.cyl(0.13, -0.42, 0.42, 12).move(r, y, 0.0)
        post = ycyl(0.15, y - 0.1, rear + 0.16, r, 0.0, 12)
        nut = fasteners._crowned_hex(0.5, 0.0, 0.2).rot("x", -90).move(r, rear - 0.01, 0.0)
        for piece in (eye, post, nut):
            piece.rot("y", -a)
        strap = Solid.block(r - 0.28, r + 0.28, rear - 0.10, rear, -0.62, 0.62).rot("y", -a)
        parts += [eye, post, nut, strap]
    return dish.join(*parts)


def finger(L):
    """One release lever, drawn pointing out along +X; the tip is at the middle."""
    r_tip, y_nose = L.finger_tip
    y_tip = y_nose - 0.10  # the curved nose stands this far behind the lever's line
    r_piv, y_piv = L.finger_pivot
    plan = [(r_tip - 0.12, 0.16), (r_tip + 0.25, 0.27), (2.6, 0.30), (3.3, 0.30), (4.75, 0.26), (4.85, 0.12), (4.85, -0.12), (4.75, -0.26), (3.3, -0.30), (2.6, -0.30), (r_tip + 0.25, -0.27), (r_tip - 0.12, -0.16)]
    # section seen from the side, (radius, y): curved nose to the rear, a hook on the pressure plate's lug outside
    outline = [(r_tip - 0.10, y_tip - 0.20), (2.4, 2.72), (3.5, 2.50), (4.0, 2.44), (4.5, 2.36), (4.82, 2.36), (4.82, 2.62), (4.45, 2.72), (4.1, 3.02), (3.6, 3.04), (2.6, 3.03), (r_tip + 0.35, y_tip + 0.02), (r_tip + 0.15, y_tip + 0.10), (r_tip, y_tip + 0.10), (r_tip - 0.12, y_tip + 0.02)]
    body = Solid.prism(outline, -0.30, 0.30)
    trim = yprism(plan, 0.0, 6.0)
    return body.common(trim)


def pressure_ring(L):
    y0, y1 = L.ring_y
    ring = yrevolve([(3.30, y0), (5.0, y0), (5.0, y1 - 0.12), (4.88, y1), (3.45, y1), (3.30, y1 - 0.12)], segments=56, closed=True)
    for a in L.finger_angles:  # three pairs of lugs that the levers lift it by
        for s in (-1.0, 1.0):
            ring.join(Solid.block(4.42, 4.72, y1 - 0.05, y1 + 0.42, s * 0.46 - 0.12, s * 0.46 + 0.12, chamfer=0.03).rot("y", -a))
        ring.join(Solid.cyl(0.10, -0.5, 0.5, 10).move(4.68, y1 + 0.17 - 0.16, 0.0).rot("y", -a))
    for x, z in spring_points(L):
        ring.join(ytube(0.50, 0.42, y1 - 0.02, y1 + 0.10, x, z, 16))
    return ring


def disc(L):
    y0, y1 = L.disc_y
    mid = (y0 + y1) / 2.0
    facing = ytube(L.disc_r, L.disc_in_r, y0, mid - 0.03, segments=56).join(ytube(L.disc_r, L.disc_in_r, mid + 0.03, y1, segments=56))
    h0, h1 = L.hub_y
    plate = ytube(L.disc_r - 0.05, 0.8, mid - 0.03, mid + 0.03, segments=48)
    hub = ycyl(0.92, h0, h1, segments=32, chamfer=0.05)
    hub.cut(toothed(L.input_splines, L.spline_r + 0.006, L.spline_r - 0.094, h0 - 0.2, h1 + 0.2))
    steel = plate.join(hub, ytube(2.62, 0.9, mid - 0.12, mid - 0.05, segments=40), ytube(2.62, 0.9, mid + 0.05, mid + 0.12, segments=40))
    for i in range(6):  # damper springs, lying round the hub
        a = 360.0 * i / 6.0
        steel.join(Solid.cyl(0.25, -0.46, 0.46, 12).move(1.92, mid, 0.0).rot("y", -a))
    return facing.join(steel, material=1)


def build(b, L):
    axis = (0.0, L.fw_face, 0.0)
    b.part("trans.clutch.disc", disc(L), origin=axis, material=["friction_lining", "steel_machined"])
    b.part("trans.clutch.pressure_ring", pressure_ring(L), origin=axis)
    b.part("trans.clutch.pressure_plate", cover(L), origin=axis)
    mesh = finger(L).mesh("release_finger", origin=(L.finger_pivot[0], L.finger_pivot[1], 0.0))
    for n, a in enumerate(L.finger_angles, 1):
        x, z = _at(L.finger_pivot[0], a)
        b.part(f"trans.clutch.release_finger_{n}", mesh, at=(x, L.finger_pivot[1], z), rot=(0.0, -a, 0.0))
    bolt = hardware.bolt("5/16", 0.8125)
    b.fasteners("trans.clutch.pressure_plate.bolt", "Clutch cover bolt", bolt, [((x, L.fw_face + 0.10, z), (0.0, 1.0, 0.0)) for x, z in bolt_points(L)])
