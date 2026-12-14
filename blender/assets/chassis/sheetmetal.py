"""Front sheet metal: hood with its hinges, links and latch, grille and lamps, front bumper, fenders, aprons, radiator support.

No Ford drawing of these panels carries dimensions. The stations they are
hung on are in ``layout.py``; the shapes follow Ford's 1982 side view, the 1986
brochure's photos of the Standard truck and the 1985 shop manual's figures,
and every size not read from the reference is a drawing proportion.

This module also holds what the cab and the box share with the front end:
the body side's section (so the crease runs unbroken from fender to tail
lamp), the wheel opening's lip, and the sheet helpers.
"""

import math

from f150 import fasteners
from f150.shapes import xcyl, xprism, ycyl, yprism, zprism
from f150.solid import Solid, rect, rrect

from ..common import kit
from . import cooling, frame

SKIN = 0.06  # body sheet, drawn a little heavy so its edges read
CREASE_Z = 45.7  # the crease along the body side: the truck is widest here
FLARE = 19.6  # the wheelhouses' arch, round the axle centre

# Sizes the reference does not publish: what is drawn, not what Ford fitted.
DRAWN = {
    "radiator_support_mount_bolt": ("1/2", 3.94),  # Ford: M12 x 1.75 x 100 mm from below; drawn with the nearest inch thread
    "grille_screw": ("1/4", 0.6),
    "moulding_screw": ("1/4", 0.5),
    "hood_latch_screw": ("1/4", 0.5),
    "hood_link_bolt": ("5/16", 0.6),
    "fender_cab_bolt": ("3/8", 0.9),
    "fender_cowl_screw": ("5/16", 0.9),
    "bumper_bolt": ("7/16", 3.4),  # round-headed bumper bolt with its nut behind the frame's front plate
}


# --------------------------------------------------------------------------- sheet helpers


def lerp(a, b, t):
    return a + (b - a) * t


def interp(table, v):
    """Piecewise-linear lookup in ``[(v0, r0), (v1, r1), ...]`` (clamped at the ends)."""
    if v <= table[0][0]:
        return table[0][1]
    for (v0, r0), (v1, r1) in zip(table, table[1:]):
        if v <= v1:
            return r0 + (r1 - r0) * (v - v0) / (v1 - v0)
    return table[-1][1]


def offset2d(points, d):
    """A 2D polyline moved ``d`` to the left of its direction of travel (mitred corners)."""
    out = []
    count = len(points)
    for i, (x, y) in enumerate(points):
        ax, ay = points[max(i - 1, 0)]
        bx, by = points[min(i + 1, count - 1)]
        d0 = (x - ax, y - ay) if i > 0 else (bx - x, by - y)
        d1 = (bx - x, by - y) if i < count - 1 else d0
        l0 = math.hypot(*d0) or 1e-9
        l1 = math.hypot(*d1) or 1e-9
        n0 = (-d0[1] / l0, d0[0] / l0)
        n1 = (-d1[1] / l1, d1[0] / l1)
        mx, my = n0[0] + n1[0], n0[1] + n1[1]
        m = math.hypot(mx, my) or 1e-9
        mx, my = mx / m, my / m
        k = d / max(mx * n0[0] + my * n0[1], 0.35)
        out.append((x + mx * k, y + my * k))
    return out


def sheet2d(points, t):
    """Closed outline of a sheet ``t`` thick with one face on the polyline (``t`` > 0: the other face to its left)."""
    return list(points) + offset2d(points, t)[::-1]


def loft_y(stations, t):
    """Sheet through (x, z) polylines placed at Y stations: ``[(y, points), ...]``."""
    return Solid.loft([[(u, y, v) for u, v in sheet2d(points, t)] for y, points in stations])


def loft_x(stations, t):
    """Sheet through (y, z) polylines placed at X stations."""
    return Solid.loft([[(x, u, v) for u, v in sheet2d(points, t)] for x, points in stations])


def spread(a, b, count):
    return [a + (b - a) * i / (count - 1) for i in range(count)]


def mirrored(solid):
    return solid.copy().mirror("x")


# --------------------------------------------------------------------------- the body side


def side_x(L, z):
    """Half width over the body side's outer surface at height ``z``, up to the belt line."""
    table = [
        (L.rocker_z, 0.83),
        (L.rocker_z + 2.0, 0.53),
        (33.0, 0.26),
        (CREASE_Z - 0.4, 0.13),
        (CREASE_Z, 0.0),
        (CREASE_Z + 0.4, 0.16),
        (L.belt_z, 0.53),
    ]
    return L.body_half - interp(table, z)


def side_points(L, z0, z1, inset=0.0, lower=6):
    """The body side's outer surface from ``z0`` up to ``z1`` (at or above the crease), as (x, z)."""
    points = [(side_x(L, z) - inset, z) for z in spread(z0, CREASE_Z - 0.4, lower)]
    points += [(side_x(L, CREASE_Z) - inset, CREASE_Z), (side_x(L, CREASE_Z + 0.4) - inset, CREASE_Z + 0.4)]
    if z1 > CREASE_Z + 0.4:
        points.append((side_x(L, z1) - inset, z1))
    return points


def opening_lip(L, yc, a0, a1, inset_at, steps=28):
    """The turned-in lip of a wheel opening and the raised bead round it, from angle ``a0`` to ``a1``.

    Angles are measured at the axle centre from the rearward horizontal, in
    degrees. ``inset_at(y)`` is how far the panel stands in from the body
    side's section at station ``y``.
    """
    r = L.wheel_opening_r
    zc = L.truck.spindle_z
    lip, bead = [], []
    for i in range(steps + 1):
        a = math.radians(a0 + (a1 - a0) * i / steps)
        c, s = math.cos(a), math.sin(a)

        def at(x, radius):
            return (x, yc + radius * c, zc + radius * s)

        xf = side_x(L, zc + r * s) - inset_at(yc + r * c)
        lip.append([at(xf, r), at(xf - 0.9, r), at(xf - 0.9, r + SKIN), at(xf, r + SKIN)])
        bead.append([at(xf - 0.02, r + 0.02), at(xf + 0.2, r + 0.3), at(xf + 0.2, r + 0.75), at(xf - 0.02, r + 1.15)])
    return Solid.loft(lip).join(Solid.loft(bead))


# --------------------------------------------------------------------------- the front end's lines


FENDER_FRONT = 0.62  # the fenders' front edges stand this far behind the grille's face, just behind the headlamp doors
NOSE_TAPER = 1.0  # the fenders draw in this much, each side, from the door to the nose


def fender_y(L):
    return (L.grille_y + FENDER_FRONT, L.door_y[0] - 0.2)


def taper(L, y):
    y0, y1 = fender_y(L)
    return NOSE_TAPER * (max(y1 - y, 0.0) / (y1 - y0)) ** 2


def hood_half(L):
    return L.apron_ledge_x - 0.15


def hood_top(L, y):
    """Height of the hood's centre line at station ``y``."""
    (y0, y1), (z0, z1) = L.hood_y, L.hood_z
    return z0 + (z1 - z0) * (y - y0) / (y1 - y0)


def hood_surface(L, x, y):
    """The hood's outer surface: crowned across, with a raised centre running back from the grille."""
    z = hood_top(L, y) - 0.35 * (x / hood_half(L)) ** 2
    a = abs(x)
    if a < 9.5:
        z += 0.4
    elif a < 11.5:
        z += 0.4 * (11.5 - a) / 2.0
    return z


def fender_line(L, y):
    """Height of a fender's top inner edge: level with the hood's edge, then up to the belt line at the door."""
    y1 = L.hood_y[1]
    edge = hood_top(L, min(y, y1)) - 0.35
    if y <= y1:
        return edge
    return lerp(edge, L.belt_z - 0.3, (y - y1) / (fender_y(L)[1] - y1))


def nose_half(L):
    """Half width over the fenders at their front edges, at the crease."""
    return L.body_half - NOSE_TAPER


def lamp_centre(L):
    """(x, z of the headlamp, z of the park lamp below it), left side."""
    return (nose_half(L) - 6.45, 41.9, 34.9)


GRILLE_Z = (30.8, 46.0)
DOOR_W = 9.7  # headlamp door


def door_x(L):
    x1 = nose_half(L) - 1.6
    return (x1 - DOOR_W, x1)


# --------------------------------------------------------------------------- fenders and aprons


def fender_section(L, y, upto_edge=False):
    """A fender's outer surface at station ``y``: (x, z) from its lower edge, over the shoulder, to the flange on the apron."""
    zb = 23.5 if y < 0.0 else L.rocker_z
    inset = taper(L, y)
    ze = fender_line(L, y)
    points = side_points(L, zb, CREASE_Z + 0.4, inset)
    xs = side_x(L, CREASE_Z + 0.4) - inset - 0.1
    edge = L.apron_ledge_x + 0.1
    points += [(xs, ze - 1.75), (xs - 0.3, ze - 0.9), (xs - 1.0, ze - 0.32), (xs - 2.3, ze - 0.06), (edge + 1.4, ze), (edge, ze)]
    if not upto_edge:
        points += [(edge, L.apron_top_z + SKIN + 0.01), (edge - 1.1, L.apron_top_z + SKIN + 0.01)]
    return points


def fender(L):
    """Left front fender (the right is its mirror image)."""
    y0, y1 = fender_y(L)
    stations = [y0, -21.0, -17.0, -13.0, -9.0, -5.0, -1.0, 1.0, 5.0, 9.0, 13.0, 17.0, L.hood_y[1], 23.0, 26.0, y1]
    skin = loft_y([(y, fender_section(L, y)) for y in stations], SKIN)
    zc = L.truck.spindle_z
    skin.cut(xcyl(L.wheel_opening_r, 33.5, 45.0, 0.0, zc, 72))
    r = L.wheel_opening_r
    a0 = math.degrees(math.asin((L.rocker_z - zc) / r))
    a1 = 180.0 - math.degrees(math.asin((23.5 - zc) / r))
    skin.join(opening_lip(L, 0.0, a0, a1, lambda y: taper(L, y)))
    # front flange round the headlamp door, and the rear edge's return behind the door gap
    front = fender_section(L, y0, upto_edge=True)
    skin.join(yprism(sheet2d(front, 1.4), y0, y0 + SKIN))
    rear = fender_section(L, y1, upto_edge=True)
    skin.join(yprism(sheet2d(rear[:-2], 0.8), y1 - SKIN, y1))
    # lower rear end: a tab under the cab's front corner, and the bracket the screw from inside the cab meets
    xb = side_x(L, L.rocker_z)
    skin.join(Solid.block(xb - 2.3, xb - 0.05, y1 - 2.2, y1 - 0.1, L.rocker_z - SKIN, L.rocker_z))
    px = hinge_pillar_x(L)[0]
    skin.join(
        Solid.block(px + 0.08, px + 0.16, y1 - 2.4, y1 - 0.8, 29.0, 31.0),
        Solid.block(px + 0.08, side_x(L, 30.0) - 0.05, y1 - 1.9, y1 - 1.3, 29.9, 30.0),
    )
    # side marker lamp on the crease, behind the front corner
    xm = side_x(L, CREASE_Z) - taper(L, y0 + 4.0)
    marker = Solid.block(xm - 0.25, xm + 0.22, y0 + 2.4, y0 + 5.6, CREASE_Z - 0.75, CREASE_Z + 0.75, chamfer=0.12)
    return skin.join(marker, material=1)


def hinge_pillar_x(L):
    """(inner wall, outer face) of the cab's hinge pillar, which the fender's rear end covers."""
    return (L.body_half - 3.7, L.body_half - 1.3)


def cab_bolt_seat(L):
    """Left fender's lower rear bolt: up into the cab's front corner."""
    return (side_x(L, L.rocker_z) - 1.3, fender_y(L)[1] - 1.1, L.rocker_z - SKIN)


def cowl_screw_seat(L):
    """Left fender's screw from inside the cab: on the hinge pillar's inner wall."""
    return (hinge_pillar_x(L)[0], fender_y(L)[1] - 1.6, 30.0)


def apron(L):
    """Left inner fender apron: the engine compartment's side wall, its top ledge, and the arch over the tire."""
    x = L.apron_x
    y0, y1 = L.support_y[1], L.firewall_y
    zt = L.apron_top_z
    t = 0.08
    body = yprism(sheet2d([(x, 28.6), (x, zt), (L.apron_ledge_x, zt)], -t), y0, y1)
    zc = L.truck.spindle_z
    a0 = math.degrees(math.asin((21.5 - zc) / FLARE))
    rings = []
    for i in range(33):
        a = math.radians(a0 + (180.0 - 2.0 * a0) * i / 32)
        y, z = FLARE * math.cos(a), zc + FLARE * math.sin(a)
        x1 = side_x(L, z) - taper(L, y) - SKIN - 0.12
        c, s = math.cos(a), math.sin(a)
        rings.append([(x + t, y, z), (x1, y, z), (x1, y + t * c, z + t * s), (x + t, y + t * c, z + t * s)])
    return body.join(Solid.loft(rings))


# --------------------------------------------------------------------------- radiator support


def support_mount(L, sx):
    """A radiator support mount's pad on the frame: (x, y, top of the pad)."""
    x, y, z = frame.body_mount_points(L)["support"]
    return (sx * x, y, z)


def radiator_support(L):
    """Radiator support: one wide pressed panel across the front.

    The radiator's opening in the middle (the radiator stands behind it, in cups
    on the uprights' inner faces, drawn with the radiator); a top rail with a
    forward flange and its row of holes; a headlamp bay at each end, pressed in
    from the engine side, with lightening holes behind the lamps; the bottom rail
    dips below the opening to sit on the two frame mounts.
    """
    y0, y1 = L.support_y
    z0, z1 = L.support_z
    half = nose_half(L) - 1.2
    step = L.apron_ledge_x - 1.4  # outboard of this the top stays under the fenders' flanges
    low = L.apron_top_z - 0.1
    bay = 30.6  # the headlamp bays' bottom edge
    outline = [
        (-half, bay), (-24.5, bay), (-22.5, z0), (22.5, z0), (24.5, bay), (half, bay),
        (half, low - 1.2), (half - 1.0, low), (step, low), (step, z1), (-step, z1), (-step, low), (-half + 1.0, low), (-half, low - 1.2),
    ]
    body = yprism(outline, y0, y1)
    w, zb, zt = L.radiator_opening
    xl, zl, zp = lamp_centre(L)
    cuts = [Solid.block(-w, w, y0 - 0.2, y1 + 0.2, zb, zt)]
    for sx in (-1.0, 1.0):
        # pressed in from the engine side each side of the radiator: a front skin with flanges round it
        xa, xb = sorted((sx * (w + 0.9), sx * (half - 0.7)))
        cuts.append(Solid.block(xa, xb, y0 + 0.1, y1 + 0.2, bay + 0.9, low - 0.9))
        xa, xb = sorted((sx * (w + 0.9), sx * 22.3))
        cuts.append(Solid.block(xa, xb, y0 + 0.1, y1 + 0.2, z0 + 0.15, bay + 1.0))
        mx, my, _mz = support_mount(L, sx)
        cuts.append(Solid.cyl(0.3, z0 - 0.2, z0 + 0.4, 14).move(mx, my, 0.0))
        # lightening holes behind the headlamp and the park lamp
        cuts.append(Solid.block(sx * xl - 2.7, sx * xl + 2.7, y0 - 0.2, y0 + 0.3, zl - 1.7, zl + 1.7))
        cuts.append(Solid.block(sx * xl - 2.0, sx * xl + 2.0, y0 - 0.2, y0 + 0.3, zp - 0.9, zp + 0.9))
    # the radiator's two upper bolts go forward through the support into clip nuts (cooling.bolt_points)
    cuts += [ycyl(0.2, y0 - 0.5, y1 + 0.5, p.x, p.z, 12) for p, _d in cooling.bolt_points(L)]
    body.cut(*cuts)
    # the top rail's forward flange with its row of holes, notched for the hood's striker
    flange = None
    for sx in (-1.0, 1.0):
        xa, xb = sorted((sx * 1.6, sx * (step - 0.4)))
        piece = Solid.block(xa, xb, y0 - 1.5, y0 + 0.01, z1 - 0.15, z1)
        piece.cut(*[Solid.cyl(0.19, z1 - 0.5, z1 + 0.5, 10).move(sx * x, y0 - 0.75, 0.0) for x in (4.0, 8.0, 12.0, 16.0, 24.0)])
        flange = piece if flange is None else flange.join(piece)
    body.join(flange)
    # the mounts: a rubber absorber above and below each frame bracket, and a retainer under the lower one;
    # a hood bumper on the flange each side
    rubber, steel = None, None
    for sx in (-1.0, 1.0):
        mx, my, mz = support_mount(L, sx)
        upper = Solid.tube(1.05, 0.3, mz, z0, 24)
        lower = Solid.tube(1.05, 0.3, mz - frame.SHEET - 0.62, mz - frame.SHEET, 24)
        bumper = Solid.cyl(0.4, z1, z1 + 0.7, 14, chamfer=0.12).move(sx * 20.0 - mx, y0 - 0.75 - my, 0.0)
        pair = upper.join(lower, bumper).move(mx, my, 0.0)
        rubber = pair if rubber is None else rubber.join(pair)
        washer = Solid.tube(1.1, 0.3, mz - frame.SHEET - 0.7, mz - frame.SHEET - 0.62, 24).move(mx, my, 0.0)
        steel = washer if steel is None else steel.join(washer)
    body.join(steel)
    return body.join(rubber, material=1)


def support_bolt_seat(L, sx):
    mx, my, mz = support_mount(L, sx)
    return (mx, my, mz - frame.SHEET - 0.7)


# --------------------------------------------------------------------------- hood


def hood_xs(L):
    half = hood_half(L)
    return [-half, -half + 1.6, -20.0, -11.5, -9.5, 0.0, 9.5, 11.5, 20.0, half - 1.6, half]


def hood_origin(L):
    """On the hinge line, at the hood's rear corners."""
    y1 = L.hood_y[1]
    return (0.0, y1 + 0.5, hood_top(L, y1) - 1.4)


FRAME_D = 0.55  # depth of the hood's inner frame under its skin


def hood_under(L, x, y):
    return hood_surface(L, x, y) - SKIN


def hood(L):
    half = hood_half(L)
    y0, y1 = L.hood_y
    xs = hood_xs(L)

    def section(y, drop):
        ys = max(y, y0 + 1.0)
        edge = hood_surface(L, half, ys) - drop
        return [(-half, edge - 0.7)] + [(x, hood_surface(L, x, ys) - drop) for x in xs] + [(half, edge - 0.7)]

    nose = [(y0, 1.75), (y0 + 0.06, 0.95), (y0 + 0.35, 0.32), (y0 + 1.0, 0.0)]
    stations = [(y, section(y, drop)) for y, drop in nose] + [(y, section(y, 0.0)) for y in spread(y0 + 3.0, y1, 8)]
    skin = loft_y(stations, -SKIN)

    def along_y(xa, xb, ya, yb):
        rings = []
        for y in spread(ya, yb, 8):
            za, zb = hood_under(L, xa, y), hood_under(L, xb, y)
            rings.append([(xa, y, za - FRAME_D), (xb, y, zb - FRAME_D), (xb, y, zb), (xa, y, za)])
        return Solid.loft(rings)

    def along_x(ya, yb):
        rings = []
        for x in [v for v in xs if abs(v) < half - 0.3] :
            za, zb = hood_under(L, x, ya), hood_under(L, x, yb)
            rings.append([(x, ya, za - FRAME_D), (x, yb, zb - FRAME_D), (x, yb, zb), (x, ya, za)])
        return Solid.loft(rings)

    # inner frame: a rail down each side, one across the front and one across the rear, two braces to the latch
    skin.join(
        along_y(half - 2.5, half - 0.4, y0 + 1.3, y1 - 0.3),
        along_y(-half + 0.4, -half + 2.5, y0 + 1.3, y1 - 0.3),
        along_x(y0 + 1.3, y0 + 3.3),
        along_x(y1 - 2.6, y1 - 0.5),
        along_y(-1.2, 1.2, y0 + 3.3, y1 - 2.6),
    )
    # the striker that drops into the latch
    zs = hood_under(L, 0.0, y0 + 2.2) - FRAME_D
    yl, zl = latch_face(L)
    ys, zbot = yl - 0.5, zl + 0.45
    skin.join(Solid.pipe([(-0.7, ys, zs + 0.2), (-0.7, ys, zbot), (0.7, ys, zbot), (0.7, ys, zs + 0.2)], 0.16, 8))
    return skin


def hinge_pivot(L):
    """Left hood hinge's pin: (x, y, z)."""
    ox, oy, oz = hood_origin(L)
    return (hood_half(L) - 0.75, oy, oz)


def hood_hinge(L):
    """Left hood hinge: a cranked strap. Its foot stands on the fender's inner wall beside the cowl, its arm runs forward under the hood."""
    px, py, pz = hinge_pivot(L)
    half = hood_half(L)
    arm_y = py - 7.0
    za = hood_under(L, half - 0.5, arm_y) - FRAME_D - 0.03
    zb = hood_under(L, half - 0.5, py - 1.2) - FRAME_D - 0.03
    arm = xprism([(arm_y, za - 0.14), (py - 1.2, zb - 0.14), (py - 1.2, zb), (arm_y, za)], half - 2.0, half - 1.0)
    crank = xprism([(py - 1.6, zb - 0.14), (py - 0.2, pz - 0.35), (py + 0.35, pz - 0.1), (py - 1.2, zb)], half - 1.3, half - 0.55)
    wall = L.apron_ledge_x + 0.1 - SKIN
    foot = Solid.block(wall - 0.16, wall - 0.02, py - 0.6, py + 2.9, L.apron_top_z + 0.5, pz + 0.3)
    ear = xprism([(py - 0.45, pz - 0.5), (py + 0.45, pz - 0.5), (py + 0.45, pz + 0.3), (py - 0.45, pz + 0.3)], half - 0.55, wall - 0.02)
    pin = xcyl(0.19, half - 1.45, wall + 0.0, py, pz, 12)
    return arm.join(crank, foot, ear, pin)


def link_points(L):
    """Left hood link, hood shut: (lower pivot on the fender's inner wall, knee, upper pivot under the hood)."""
    half = hood_half(L)
    wall = L.apron_ledge_x + 0.1 - SKIN
    upper_y = 2.5
    top = hood_under(L, half - 1.45, upper_y) - FRAME_D
    return ((wall - 0.3, 9.0, L.apron_top_z + 1.0), (wall - 0.55, 16.4, L.apron_top_z + 1.55), (half - 1.45, upper_y, top - 0.55))


def link_foot(L):
    """The left link's foot under the hood: (x, y, underside), where its one bolt seats."""
    _lower, _knee, upper = link_points(L)
    x, y = upper[0], upper[1] - 1.3
    return (x, y, min(hood_under(L, x + 0.5, y + d) for d in (-0.7, 1.8)) - FRAME_D - 0.14)


def hood_link(L):
    """Left hood link: two flat bars folded at a knee that carries a coil spring; a foot bolted under the hood."""
    lower, knee, upper = link_points(L)
    bar = rect(0.14, 0.7)
    body = Solid.sweep(bar, [lower, knee]).join(Solid.sweep(bar, [(knee[0] - 0.2, knee[1], knee[2]), (upper[0] + 0.25, upper[1], upper[2])]))
    spring = Solid.helix(0.42, 0.06, 0.13, 6, 14, 6).rot("y", 90.0).move(knee[0] - 0.75, knee[1], knee[2])
    pins = [xcyl(0.16, p[0] - 0.45, p[0] + 0.3, p[1], p[2], 10) for p in (lower, knee, upper)]
    fx, fy, fz = link_foot(L)
    foot = Solid.block(fx - 0.5, fx + 0.5, fy - 0.7, upper[1] + 0.5, fz, fz + 0.12)
    ear = Solid.block(fx + 0.3, fx + 0.42, upper[1] - 0.45, upper[1] + 0.45, upper[2] - 0.4, fz + 0.06)
    boss = Solid.block(lower[0] + 0.1, lower[0] + 0.3, lower[1] - 0.5, lower[1] + 0.5, lower[2] - 0.5, lower[2] + 0.5)
    return body.join(spring, foot, ear, boss, *pins)


def latch_face(L):
    """(y of the brace's front face, z of the latch's middle)."""
    return (L.support_y[0] - 0.42, L.support_z[1] - 1.6)


def hood_latch_brace(L):
    """Hood latch support and brace: a pressed strap on the centre line from the support's top bar to its lower bar, behind the grille."""
    y0 = L.support_y[0]
    z0, z1 = L.support_z
    yf, _zl = latch_face(L)
    strap = Solid.block(-1.25, 1.25, yf, yf + 0.1, z0 + 0.9, z1 - 0.2)
    rib = Solid.block(-0.4, 0.4, yf - 0.12, yf, z0 + 2.0, z1 - 5.0)
    top = Solid.block(-3.0, 3.0, y0 - 0.1, y0, z1 - 0.95, z1 - 0.17)
    top_web = Solid.block(-1.25, 1.25, yf, y0, z1 - 0.3, z1 - 0.2)
    foot = Solid.block(-2.4, 2.4, y0 - 0.1, y0, z0 + 0.05, z0 + 0.75)
    foot_web = Solid.block(-1.25, 1.25, yf, y0, z0 + 0.9, z0 + 1.0)
    return strap.join(rib, top, top_web, foot, foot_web)


def hood_latch(L):
    """Hood latch on the brace: a plate with the striker's notch, the hook that holds it, the release lever and its spring."""
    yf, zl = latch_face(L)
    plate = xprism_plate([(-2.0, zl - 1.5), (2.0, zl - 1.5), (2.0, zl + 1.3), (0.9, zl + 1.3), (0.35, zl + 0.2), (-0.35, zl + 0.2), (-0.9, zl + 1.3), (-2.0, zl + 1.3)], yf - 0.12, yf)
    plate.cut(*[ycyl(0.15, yf - 0.3, yf + 0.2, sx * 1.45, zl - 0.9, 10) for sx in (-1.0, 1.0)])
    hook = xprism_plate([(-0.2, zl - 0.6), (1.2, zl - 0.2), (1.35, zl + 0.75), (0.75, zl + 0.95), (0.6, zl + 0.3), (-0.2, zl - 0.1)], yf - 0.3, yf - 0.14)
    lever = Solid.block(-3.6, -0.4, yf - 0.3, yf - 0.18, zl - 0.45, zl - 0.15)
    tip = Solid.block(-3.6, -3.3, yf - 0.9, yf - 0.18, zl - 0.55, zl - 0.05)
    pivot = ycyl(0.2, yf - 0.36, yf, 0.0, zl - 0.35, 12)
    spring = Solid.helix(0.16, 0.035, 0.09, 8, 10, 5).rot("y", 90.0).move(0.3, yf - 0.24, zl - 1.05)
    return plate.join(hook, lever, tip, pivot, spring)


def xprism_plate(outline_xz, y0, y1):
    return yprism(outline_xz, y0, y1)


# --------------------------------------------------------------------------- grille, lamps, bumper


def grille(L):
    """Grille insert: an egg-crate of thin bars, four rows by ten, in its own frame; the oval at its centre."""
    yf = L.grille_y
    xd, _ = door_x(L)
    half = xd - 0.2
    z0, z1 = GRILLE_Z
    frame_w = 0.9
    body = yprism(rect(2.0 * half, z1 - z0, (0.0, (z0 + z1) / 2.0)), yf, yf + 0.5)
    body.cut(Solid.block(-half + frame_w, half - frame_w, yf - 0.2, yf + 0.7, z0 + frame_w, z1 - frame_w))
    bars = []
    for x in spread(-half + frame_w, half - frame_w, 11)[1:-1]:
        bars.append(Solid.block(x - 0.09, x + 0.09, yf + 0.12, yf + 1.0, z0 + frame_w - 0.05, z1 - frame_w + 0.05))
    for z in spread(z0 + frame_w, z1 - frame_w, 5)[1:-1]:
        bars.append(Solid.block(-half + frame_w - 0.05, half - frame_w + 0.05, yf + 0.12, yf + 1.0, z - 0.09, z + 0.09))
    body.join(*bars)
    zm = (z0 + z1) / 2.0
    oval = [(2.7 * math.cos(math.radians(a)), zm + 1.1 * math.sin(math.radians(a))) for a in range(0, 360, 15)]
    body.join(yprism(oval, yf - 0.02, yf + 0.3), material=1)
    return body


def grille_screw_seats(L):
    """Eight: lower centre (at the latch brace), two each side, three along the top."""
    yf = L.grille_y
    xd, _ = door_x(L)
    xs = xd - 0.2 - 0.45
    z0, z1 = GRILLE_Z
    seats = [(0.0, yf, z0 + 0.45)]
    seats += [(sx * xs, yf, z) for sx in (-1.0, 1.0) for z in (z0 + 4.4, z1 - 4.4)]
    seats += [(x, yf, z1 - 0.4) for x in (-15.0, 0.0, 15.0)]
    return seats


def grille_moulding_upper(L):
    """Bright moulding across the top of the grille and both headlamp doors, with the flange its screws go through."""
    yf = L.grille_y
    _, x1 = door_x(L)
    z1 = GRILLE_Z[1]
    face = yprism([(-x1 - 0.15, z1), (x1 + 0.15, z1), (x1 + 0.15, z1 + 0.5), (-x1 - 0.15, z1 + 0.5)], yf - 0.15, yf + 0.55)
    flange = Solid.block(-x1, x1, yf + 0.5, yf + 0.55, z1 - 1.3, z1)
    return face.join(flange)


def moulding_screw_seats(L):
    yf = L.grille_y
    xa, xb = door_x(L)
    z1 = GRILLE_Z[1]
    xm = (xa + xb) / 2.0
    return [(-xm, yf + 0.5, z1 - 0.55), (0.0, yf + 0.5, z1 - 1.0), (xm, yf + 0.5, z1 - 0.55)]


def grille_moulding_lower(L):
    yf = L.grille_y
    _, x1 = door_x(L)
    z0 = GRILLE_Z[0]
    return yprism([(-x1 - 0.15, z0 - 0.5), (x1 + 0.15, z0 - 0.5), (x1 + 0.15, z0), (-x1 - 0.15, z0)], yf - 0.15, yf + 0.5)


def headlamp_door(L):
    """Left headlamp door: one panel round the headlamp and the park lamp under it, with its bright edge and the park lamp's lens."""
    yf = L.grille_y
    x0, x1 = door_x(L)
    z0, z1 = GRILLE_Z
    xl, zl, zp = lamp_centre(L)
    w = L.spec.dim("body.headlamp.width")
    h = L.spec.dim("body.headlamp.height")
    body = Solid.block(x0, x1, yf, yf + 0.55, z0, z1, chamfer=0.05)
    body.cut(
        yprism(rrect(w + 0.14, h + 0.14, 0.5, 3, (xl, zl)), yf - 0.2, yf + 1.2),
        yprism(rrect(w + 0.1, 3.3, 0.35, 3, (xl, zp)), yf - 0.2, yf + 1.2),
    )
    edge = Solid.block(x0, x1, yf - 0.06, yf, z0, z1)
    edge.cut(Solid.block(x0 + 0.3, x1 - 0.3, yf - 0.2, yf + 0.2, z0 + 0.3, z1 - 0.3))
    lens = yprism(rrect(w + 0.06, 3.26, 0.33, 3, (xl, zp)), yf + 0.2, yf + 0.75)
    ribs = [Solid.block(xl - w / 2.0 + 0.2, xl + w / 2.0 - 0.2, yf + 0.14, yf + 0.2, zp + dz - 0.05, zp + dz + 0.05) for dz in (-0.9, 0.0, 0.9)]
    lens.join(*ribs)
    # the support behind it: two standoffs back to the radiator support
    posts = [Solid.block(x - 0.35, x + 0.35, yf + 0.55, L.support_y[0], zl + 3.2, zl + 3.6) for x in (x0 + 1.2, x1 - 1.2)]
    posts += [Solid.block(x - 0.35, x + 0.35, yf + 0.55, L.support_y[0], zp - 2.3, zp - 1.9) for x in (x0 + 1.2, x1 - 1.2)]
    body.join(*posts)
    body.join(lens, material=1)
    return body.join(edge, material=2)


def headlamp(L):
    """Left headlamp: a rectangular sealed beam (trade number H6054), lens to the front, reflector shell and terminals behind."""
    yf = L.grille_y + 0.14
    xl, zl, _zp = lamp_centre(L)
    w = L.spec.dim("body.headlamp.width")
    h = L.spec.dim("body.headlamp.height")
    lens = Solid.loft(
        [
            [(x, yf + 0.5, z) for x, z in rrect(w, h, 0.45, 3, (xl, zl))],
            [(x, yf + 0.06, z) for x, z in rrect(w, h, 0.45, 3, (xl, zl))],
            [(x, yf, z) for x, z in rrect(w - 0.6, h - 0.6, 0.4, 3, (xl, zl))],
        ]
    )
    shell = Solid.loft(
        [
            [(x, yf + 0.5, z) for x, z in rrect(w, h, 0.45, 3, (xl, zl))],
            [(x, yf + 1.6, z) for x, z in rrect(w - 1.2, h - 0.8, 0.8, 3, (xl, zl))],
            [(x, yf + 2.6, z) for x, z in rrect(w - 3.6, h - 2.4, 0.9, 3, (xl, zl))],
            [(x, yf + 3.1, z) for x, z in rrect(2.2, 1.6, 0.5, 3, (xl, zl))],
        ]
    )
    prongs = [Solid.block(xl + dx - 0.15, xl + dx + 0.15, yf + 3.1, yf + 3.45, zl + dz - 0.02, zl + dz + 0.02) for dx, dz in ((-0.5, 0.0), (0.5, 0.0), (0.0, 0.4))]
    shell.join(*prongs)
    return lens.join(shell, material=1)


BUMPER_END = 2.4  # the bar's ends turn back this far


def bumper_front(L):
    """Front bumper: a one-piece chrome bar, its ends turned back, with a pad inside it at each frame horn."""
    y0 = L.bumper_y
    z0, z1 = L.bumper_z
    half = L.body_half + 0.05
    section = [(y0 + 2.4, z1), (y0 + 0.4, z1), (y0, z1 - 0.45), (y0, z0 + 0.45), (y0 + 0.4, z0), (y0 + 2.4, z0)]
    stations = []
    for x in [-half] + spread(-half + 0.8, -half + 5.6, 7) + [half - 5.6 + 4.8 * i / 6 for i in range(7)] + [half]:
        back = BUMPER_END * (max(abs(x) - (half - 5.6), 0.0) / 5.6) ** 2
        stations.append((x, [(y + back, z) for y, z in section]))
    bar = loft_x(stations, -0.12)
    # end caps
    for sx in (-1.0, 1.0):
        bar.join(xprism([(y + BUMPER_END, z) for y, z in section], sx * half - 0.06, sx * half + 0.06))
    for sx in (-1.0, 1.0):
        xo, xi, zb, zt = L.rail(L.frame_y[0])
        xc = sx * (xo + xi) / 2.0
        zc = (zb + zt) / 2.0
        plate_y = L.frame_y[0] - 0.18
        bar.join(Solid.block(xc - 1.3, xc + 1.3, y0 + 0.12, plate_y, zc - 3.0, zc + 3.0))
    return bar


def bumper_bolt_seats(L):
    xo, xi, zb, zt = L.rail(L.frame_y[0])
    zc = (zb + zt) / 2.0
    return [(sx * (xo + xi) / 2.0, L.bumper_y, zc + dz) for sx in (1.0, -1.0) for dz in L.bumper_bolt_dz]


def bumper_bolt_mesh(L):
    nominal, length = DRAWN["bumper_bolt"]
    grip = (L.frame_y[0] + 0.02) - L.bumper_y

    def build():
        d = fasteners.nominal_inches(nominal)
        head = Solid.revolve([(0.0, 0.0), (0.62, 0.0), (0.6, 0.1), (0.42, 0.2), (0.0, 0.24)], 20)
        head.join(fasteners._shank(d, length))
        af, thick = fasteners.HEX_NUT[nominal]
        return head.join(fasteners._crowned_hex(af, 0.0, thick).rot("x", 180).move(0.0, 0.0, -grip))

    return kit.custom_mesh(("bumper_bolt", nominal, length, round(grip, 3)), "bumper_bolt", build, "zinc_plated")


# --------------------------------------------------------------------------- build


def build(b, L):
    b.assembly("body")
    support = radiator_support(L).join(cooling.support_cups(L))  # the radiator's lower cups are spot-welded on
    b.part("body.radiator_support", support, material=["paint_chassis_black", "rubber_black"])
    nominal, length = DRAWN["radiator_support_mount_bolt"]
    grip = (L.support_z[0] + 0.15) - support_bolt_seat(L, 1.0)[2]
    b.fasteners(
        "body.radiator_support.mount_bolt",
        "Radiator support mount bolt and nut",
        kit.bolt_nut_mesh(nominal, length, grip),
        [(support_bolt_seat(L, sx), (0.0, 0.0, -1.0)) for sx in (1.0, -1.0)],
    )
    left = apron(L)
    b.part("body.apron_lh", left)
    b.part("body.apron_rh", mirrored(left))

    left = fender(L)
    b.part("body.fender_lh", left, material=["paint_dark_spruce", "lens_amber"])
    b.part("body.fender_rh", mirrored(left), material=["paint_dark_spruce", "lens_amber"])
    for name, sx, word in (("lh", 1.0, "Left"), ("rh", -1.0, "Right")):
        x, y, z = cab_bolt_seat(L)
        b.fasteners(f"body.fender_{name}.cab_bolt", f"{word} fender rear lower bolt", fasteners.bolt_mesh(*DRAWN["fender_cab_bolt"], head="washer"), [((sx * x, y, z), (0.0, 0.0, -1.0))])
        x, y, z = cowl_screw_seat(L)
        b.fasteners(f"body.fender_{name}.cowl_screw", f"{word} fender screw from inside the cab", fasteners.bolt_mesh(*DRAWN["fender_cowl_screw"], head="washer"), [((sx * x, y, z), (-sx, 0.0, 0.0))])

    b.part("body.hood_latch_brace", hood_latch_brace(L))
    b.part("body.hood_latch", hood_latch(L))
    yf, zl = latch_face(L)
    b.fasteners("body.hood_latch.screw", "Hood latch screw", fasteners.bolt_mesh(*DRAWN["hood_latch_screw"], head="washer"), [((sx * 1.45, yf - 0.12, zl - 0.9), (0.0, -1.0, 0.0)) for sx in (1.0, -1.0)])

    b.part("body.hood", hood(L), origin=hood_origin(L))
    left = hood_hinge(L)
    px, py, pz = hinge_pivot(L)
    b.part("body.hood_hinge_lh", left, origin=(px, py, pz))
    b.part("body.hood_hinge_rh", mirrored(left), origin=(-px, py, pz))
    left = hood_link(L)
    lower = link_points(L)[0]
    b.part("body.hood_link_lh", left, origin=lower)
    b.part("body.hood_link_rh", mirrored(left), origin=(-lower[0], lower[1], lower[2]))
    fx, fy, fz = link_foot(L)
    b.fasteners("body.hood.link_bolt", "Hood link to hood bolt", fasteners.bolt_mesh(*DRAWN["hood_link_bolt"], head="washer"), [((sx * fx, fy, fz), (0.0, 0.0, -1.0)) for sx in (1.0, -1.0)])

    b.part("body.grille", grille(L), material=["paint_argent", "plastic_black"])
    b.fasteners("body.grille.screw", "Grille screw", fasteners.bolt_mesh(*DRAWN["grille_screw"], head="washer", finish="zinc_plated"), [(seat, (0.0, -1.0, 0.0)) for seat in grille_screw_seats(L)])
    b.part("body.grille_moulding_upper", grille_moulding_upper(L))
    b.fasteners(
        "body.grille_moulding_upper.screw",
        "Upper grille moulding screw",
        fasteners.bolt_mesh(*DRAWN["moulding_screw"], head="washer", finish="zinc_plated"),
        [(seat, (0.0, -1.0, 0.0)) for seat in moulding_screw_seats(L)],
    )
    b.part("body.grille_moulding_lower", grille_moulding_lower(L))
    left = headlamp_door(L)
    mats = ["paint_argent", "lens_amber", "steel_machined"]
    b.part("body.headlamp_door_lh", left, material=mats)
    b.part("body.headlamp_door_rh", mirrored(left), material=mats)
    left = headlamp(L)
    b.part("body.headlamp_lh", left, material=["glass", "zinc_plated"])
    b.part("body.headlamp_rh", mirrored(left), material=["glass", "zinc_plated"])

    b.part("body.bumper_front", bumper_front(L))
    b.fasteners("body.bumper_front.bolt", "Front bumper bolt", bumper_bolt_mesh(L), [(seat, (0.0, -1.0, 0.0)) for seat in bumper_bolt_seats(L)])
