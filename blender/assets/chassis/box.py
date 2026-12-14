"""Pickup box, Styleside, with its tailgate, handle and latches.

The box is drawn on the stations in ``layout.py``: front panel, inside length
and width, wheelhouses, load floor and side height. The sides are double
walled (an outer panel and an inner panel joined at the top rail); the outer
panel carries the body side's section from ``sheetmetal`` so the crease runs on
from the cab. Proportions that are not in the layout (the wheelhouses' height,
the pressings, stake pockets, lamps, tailgate details) are drawing choices
taken from the 1986 brochure's photos and the parts catalog's descriptions.
"""

import math

from f150 import fasteners
from f150.shapes import xcyl, xprism, yprism
from f150.solid import Solid, rect

from ..common import kit
from .sheetmetal import CREASE_Z, SKIN, loft_y, mirrored, opening_lip, sheet2d, side_points, side_x

WH_A = 19.6  # wheelhouse arch: half length (along Y), round the axle
WH_B = 27.5  # wheelhouse arch: height above the axle centre (its top stands about 9 in above the floor)
TG_GAP = 0.25  # between each end of the tailgate and the box side
TG_Z = (33.0, 52.13)  # tailgate: bottom edge, top
STAKE_Y = (84.5, 151.0)  # stake pockets in each side's top rail

# Sizes the reference does not publish: what is drawn, not what Ford fitted.
DRAWN = {
    "tailgate_latch_screw": ("1/4", 0.6),
    "tailgate_handle_screw": ("10", 0.5),
    "tailgate_latch_bracket_screw": ("1/4", 0.5),
}


# --------------------------------------------------------------------------- stations


def axle_y(L):
    return L.truck.wheelbase


def bottom_z(L, y):
    """The box side's lower edge: level with the cab's rocker ahead of the wheel, rising toward the tail behind it."""
    if y <= 135.5:
        return L.rocker_z
    t = (y - 135.5) / (L.box_y[1] - 135.5)
    return L.rocker_z + 4.0 * t ** 1.3


def ellipse(L, a0, a1, steps, grow=0.0):
    """Points on the wheelhouse arch, (y, z), from angle ``a0`` to ``a1`` (degrees from rearward)."""
    yc, zc = axle_y(L), L.truck.spindle_z
    out = []
    for i in range(steps + 1):
        a = math.radians(a0 + (a1 - a0) * i / steps)
        out.append((yc + (WH_A + grow) * math.cos(a), zc + (WH_B + grow) * math.sin(a)))
    return out


def sill_bottom(L, y):
    """Underside of a cross sill: on the rails' crossmember feet (a sheet above the rail tops)."""
    return L.rail(y)[3] + 0.19


# --------------------------------------------------------------------------- box side


def side_section(L, y):
    """Left box side at station ``y``: hem, outer panel up over the crease, top rail, inner panel down to the floor."""
    zb = bottom_z(L, y)
    zt, zf = L.belt_z, L.load_floor_z
    xi = L.box_inside_half
    xs = side_x(L, zt)
    points = [(side_x(L, zb) - 0.8, zb)] + side_points(L, zb, CREASE_Z + 0.4)
    points += [(side_x(L, 49.0), 49.0), (side_x(L, zt - 0.6), zt - 0.6), (xs - 0.2, zt - 0.1), (xs - 0.6, zt), (xi + 0.35, zt), (xi, zt - 0.35), (xi, zf - 0.06)]
    return points


def stake_pocket(L, y):
    zt = L.belt_z
    xi = L.box_inside_half
    outer = Solid.block(xi + 0.25, xi + 2.4, y - 1.0, y + 1.0, zt - 4.8, zt - 0.06)
    return outer.cut(Solid.block(xi + 0.4, xi + 2.25, y - 0.85, y + 0.85, zt - 5.0, zt + 0.2))


def box_side(L, fillers):
    """Left box side, with its wheel opening, wheelhouse, stake pockets, tail lamp and (``fillers``) the filler doors' openings."""
    y0, y1 = L.box_y
    zf, zt = L.load_floor_z, L.belt_z
    xi, xw = L.box_inside_half, L.wheelhouse_half
    yc, zc = axle_y(L), L.truck.spindle_z
    stations = [y0, y0 + 0.5] + [y for y in range(82, 162, 4)] + [y1 - 0.5, y1]
    skin = loft_y([(y, side_section(L, y)) for y in stations], SKIN)
    arch = ellipse(L, 0.0, 180.0, 40)
    lamp = Solid.block(xi + 0.3, 39.4, 160.3, y1 + 0.3, 37.4, 49.6)
    cuts = [
        xcyl(L.wheel_opening_r, xi + 1.0, 40.0, yc, zc, 72),
        xprism(arch, xi - 0.1, xi + 0.2),
        lamp,
    ]
    cuts += [Solid.block(xi + 0.4, xi + 2.25, y - 0.85, y + 0.85, zt - 0.5, zt + 0.3) for y in STAKE_Y]
    if fillers:
        w, h = L.filler_door_size
        for y, z in L.filler_door.values():
            cuts.append(Solid.block(xi + 1.2, 40.0, y - w / 2.0, y + w / 2.0, z - h / 2.0, z + h / 2.0))
    skin.cut(*cuts)
    r = L.wheel_opening_r
    a0 = math.degrees(math.asin((L.rocker_z - zc) / r))
    skin.join(opening_lip(L, yc, a0, 180.0 - a0, lambda y: 0.0))
    # the ends: closing the double wall at the front, and the corner post at the back with the lamp's pocket
    outline = side_section(L, y0)
    skin.join(yprism(outline, y0, y0 + 0.06))
    rear = yprism(side_section(L, y1), y1 - 0.06, y1).cut(lamp.copy())
    skin.join(rear)
    for y in STAKE_Y:
        skin.join(stake_pocket(L, y))
    # wheelhouse: the inner panel's flat side, and the arch from it out to the outer panel
    flat = ellipse(L, 38.6, 141.4, 24)
    skin.join(xprism(flat, xw, xw + 0.06))
    rings = []
    a_lo = math.degrees(math.asin((21.0 - zc) / WH_B))
    for y, z in [p for p in ellipse(L, a_lo, 180.0 - a_lo, 40)]:
        a = math.atan2((z - zc) / WH_B, (y - yc) / WH_A)
        ny, nz = math.cos(a) / WH_A, math.sin(a) / WH_B
        n = math.hypot(ny, nz)
        ny, nz = 0.08 * ny / n, 0.08 * nz / n
        x1 = side_x(L, z) - SKIN - 0.03
        rings.append([(xw, y, z), (x1, y, z), (x1, y + ny, z + nz), (xw, y + ny, z + nz)])
    skin.join(Solid.loft(rings))
    # tail lamp: red above, clear back-up lens at the bottom, wrapping the corner
    red = Solid.block(xi + 0.45, 38.25, 160.4, y1 + 0.06, 40.55, 49.5, chamfer=0.15)
    clear = Solid.block(xi + 0.45, 38.25, 160.4, y1 + 0.06, 37.5, 40.45, chamfer=0.15)
    bezel = Solid.block(xi + 0.4, 38.2, 160.35, y1 + 0.02, 40.45, 40.55)
    skin.join(red, material=1)
    skin.join(clear, material=2)
    skin.join(bezel)
    # tailgate pivot stud and latch striker on the corner post's inner face
    hy, hz = tailgate_axis(L)
    skin.join(xcyl(0.3, xi - TG_GAP - 0.45, xi + 0.06, hy, hz, 14), material=4)
    skin.join(xcyl(0.22, xi - 0.12, xi + 0.06, hy + 0.35, latch_z(L), 12, chamfer=0.05), material=4)
    return skin


# --------------------------------------------------------------------------- floor, front panel, sills


def floor(L):
    """Load floor: one sheet, notched for the wheelhouses, with raised ribs running fore and aft."""
    zf = L.load_floor_z
    xi, xw = L.box_inside_half, L.wheelhouse_half
    y0, y1 = L.box_inside_y
    plate = Solid.block(-xi, xi, y0 - 0.06, y1, zf - 0.06, zf)
    arch = ellipse(L, 0.0, 180.0, 40)
    plate.cut(xprism(arch, xw + 0.02, xi + 0.2), xprism(arch, -xi - 0.2, -xw - 0.02))
    ribs = []
    for x in (-21.0, -15.0, -9.0, -3.0, 3.0, 9.0, 15.0, 21.0):
        ribs.append(yprism([(x - 0.75, zf), (x + 0.75, zf), (x + 0.45, zf + 0.25), (x - 0.45, zf + 0.25)], y0 + 1.0, y1 - 1.0))
    return plate.join(*ribs)


def front_panel(L):
    """Front panel: a sheet with one long shallow pressing, the top rail across it."""
    zf, zt = L.load_floor_z, L.belt_z
    xi = L.box_inside_half
    y0, yi = L.box_y[0], L.box_inside_y[0]
    sheet = Solid.block(-xi, xi, yi - 0.06, yi, zf - 0.06, zt - 1.25)
    sheet.cut(Solid.block(-30.0, 30.0, yi - 0.3, yi + 0.3, 37.0, 49.0))
    pan = Solid.block(-30.4, 30.4, yi - 0.46, yi, 36.6, 49.4)
    pan.cut(Solid.block(-30.0, 30.0, yi - 0.4, yi + 0.2, 37.0, 49.0))
    rail = Solid.block(-xi, xi, y0 + 0.06, yi, zt - 1.3, zt, chamfer=0.12)
    return sheet.join(pan, rail)


def hat_sill(L, y, half=1.6, bottom=None):
    """A cross sill under the floor: a hat section across the box, its crown down on the frame."""
    zu = L.load_floor_z - 0.06
    zb = sill_bottom(L, y) if bottom is None else bottom
    zb += 0.08
    points = [(y - half, zu), (y - half + 0.6, zu), (y - half + 0.85, zb), (y + half - 0.85, zb), (y + half - 0.6, zu), (y + half, zu)]
    outline = sheet2d(points, -0.08)
    xi = L.box_inside_half - 0.3
    return xprism(outline, -xi, xi)


def front_riser(L, sx):
    """Under the front sill at each rail: a pressed riser down to the rail's top flange, a shelf in it for the bolt."""
    y = L.box_bolt_y[0]
    xo, xi, _zb, zt = L.rail(y)
    x0, x1 = sorted((sx * (xi - 0.3), sx * (xo + 0.3)))
    ya, yb = y - 1.3, y + 1.3
    top_a, top_b = L.rail(ya)[3] + 0.08, L.rail(yb)[3] + 0.08  # the rail's top eases round the kick-up: stand just clear
    zs = sill_bottom(L, 123.75)  # the sill above it is as deep as the others
    body = xprism([(ya, top_a), (yb, top_b), (yb, zs), (ya, zs)], x0, x1)
    body.cut(xprism([(ya + 0.12, top_a + 0.15), (yb - 0.12, top_b + 0.15), (yb - 0.12, zs - 0.12), (ya + 0.12, zs - 0.12)], x0 - 0.5, x1 + 0.5))
    xb = sx * (xo + xi) / 2.0
    shelf = riser_shelf(L)
    body.join(Solid.block(x0 + 0.1, x1 - 0.1, ya + 0.1, yb - 0.1, shelf - 0.12, shelf))
    body.join(Solid.tube(0.42, 0.28, L.rail(y + 0.45)[3] + 0.2, shelf - 0.1, 16).move(xb, y, 0.0))
    body.cut(Solid.cyl(0.28, zt - 0.5, shelf + 0.3, 16).move(xb, y, 0.0))
    return body


def riser_shelf(L):
    return L.rail(L.box_bolt_y[0])[3] + 3.0


def rear_sill(L):
    """Rear cross sill: a closed section under the floor's back edge and the tailgate's bottom."""
    zu = L.load_floor_z - 0.06
    y1 = L.box_y[1]
    yi = L.box_inside_y[1]
    xi = L.box_inside_half
    outline = [(158.8, zu), (yi, zu), (yi, 32.3), (y1 - 0.1, 32.3), (y1 - 0.1, 30.9), (158.8, 31.4)]
    return xprism(outline, -xi, xi)


def box(L):
    left = box_side(L, fillers=True)
    right = mirrored(box_side(L, fillers=False))
    body = left.join(right)
    body.join(floor(L), front_panel(L), rear_sill(L))
    body.join(hat_sill(L, L.box_bolt_y[0], half=1.55, bottom=sill_bottom(L, L.box_bolt_y[1])))
    for y in L.box_bolt_y[1:]:
        body.join(hat_sill(L, y))
    for sx in (1.0, -1.0):
        body.join(front_riser(L, sx))
    # rubber pads between the middle sill and the rails
    y = L.box_bolt_y[1]
    xo, xi, _zb, zt = L.rail(y)
    pads = [Solid.tube(0.6, 0.27, zt, zt + 0.19, 20).move(sx * (xo + xi) / 2.0, y, 0.0) for sx in (1.0, -1.0)]
    body.join(*pads, material=3)
    return body


def box_bolt_seats(L):
    """(bearing face, grip) of each step bolt: on the floor, or on the front risers' shelf; nut under the rail's top flange."""
    seats = []
    for sx in (1.0, -1.0):
        for i, y in enumerate(L.box_bolt_y):
            xo, xi, _zb, zt = L.rail(y)
            top = riser_shelf(L) if i == 0 else L.load_floor_z
            seats.append(((sx * (xo + xi) / 2.0, y, top), top - (zt - L.rail_t)))
    return seats


def step_bolt_mesh(grip):
    """Box step bolt 1/2-13 x 3-3/4 with its lock nut: a round head with a square neck."""

    def build():
        head = Solid.revolve([(0.0, 0.0), (0.66, 0.0), (0.64, 0.08), (0.45, 0.2), (0.0, 0.25)], 24)
        neck = Solid.block(-0.25, 0.25, -0.25, 0.25, -0.3, 0.0)
        head.join(neck, fasteners._shank(0.5, 3.75))
        af, thick = fasteners.HEX_NUT["1/2"]
        nut = fasteners._crowned_hex(af, 0.0, thick).rot("x", 180).move(0.0, 0.0, -grip)
        ring = Solid.tube(af * 0.47, 0.25, -grip - thick - 0.12, -grip - thick + 0.01, 20)
        return head.join(nut, ring)

    return kit.custom_mesh(("box_step_bolt", round(grip, 3)), f"box_step_bolt_g{grip:.2f}", build, "zinc_plated")


# --------------------------------------------------------------------------- tailgate


def tailgate_axis(L):
    """(y, z) of the tailgate's lower hinge line."""
    return ((L.box_inside_y[1] + L.box_y[1]) / 2.0, TG_Z[0] + 0.6)


def latch_z(L):
    return TG_Z[1] - 1.7


def tg_half(L):
    return L.box_inside_half - TG_GAP


def tg_section(L, inset=0.0):
    y0, y1 = L.box_inside_y[1] + inset, L.box_y[1] - inset
    z0, z1 = TG_Z[0] + inset, TG_Z[1] - inset
    return [(y0, z0), (y1, z0), (y1, z1 - 0.55), (y1 - 0.25, z1 - 0.15), (y1 - 0.65, z1), (y0 + 0.5, z1), (y0 + 0.15, z1 - 0.2), (y0, z1 - 0.55)]


def letter(ch, xc, zc, h=5.0, w=3.6, s=0.85):
    """Block letter as stroke outlines in (x, z), read from behind the truck (the reader's right is -X)."""

    def bar(u0, u1, v0, v1):
        return [(xc - u0, zc + v0), (xc - u1, zc + v0), (xc - u1, zc + v1), (xc - u0, zc + v1)]

    u, v = -w / 2.0, -h / 2.0
    if ch == "F":
        return [bar(u, u + s, v, -v), bar(u, -u, -v - s, -v), bar(u, u + 0.78 * w, -s / 2.0, s / 2.0)]
    if ch == "O":
        return [bar(u, u + s, v, -v), bar(-u - s, -u, v, -v), bar(u, -u, v, v + s), bar(u, -u, -v - s, -v)]
    if ch == "R":
        leg = [(xc - 0.0, zc), (xc - s * 1.1, zc), (xc - (-u), zc + v), (xc - (-u - s * 1.15), zc + v)]
        return [bar(u, u + s, v, -v), bar(u, -u - 0.3, -v - s, -v), bar(u, -u - 0.3, -s / 2.0, s / 2.0), bar(-u - s, -u, 0.0, -v - 0.3), leg]
    if ch == "D":
        return [bar(u, u + s, v, -v), bar(u, -u - 0.9, v, v + s), bar(u, -u - 0.9, -v - s, -v), bar(-u - s, -u, v + 0.9, -v - 0.9),
                [(xc - (-u - 0.9), zc - v), (xc - (-u - 0.9), zc - v - s), (xc - (-u - s), zc - v - 0.9), (xc - (-u), zc - v - 0.9)],
                [(xc - (-u - 0.9), zc + v + s), (xc - (-u - 0.9), zc + v), (xc - (-u), zc + v + 0.9), (xc - (-u - s), zc + v + 0.9)]]
    raise ValueError(ch)


def tailgate(L):
    """Tailgate: a hollow pressed shell. Outside, a stamped rectangle with a raised panel inside it and F O R D across it, the handle's opening at the top; inside, two ribs and a small access hole at the latch bracket."""
    half = tg_half(L)
    yi, yo = L.box_inside_y[1], L.box_y[1]
    hy, hz = tailgate_axis(L)
    body = xprism(tg_section(L), -half, half)
    cavity = xprism([(y, z) for y, z in tg_section(L, 0.06)], -half + 0.08, half - 0.08)
    # the cavity stops short of the outer skin so the recess has a floor
    cavity = cavity.common(Solid.block(-half, half, yi, yo - 0.24, TG_Z[0], TG_Z[1]))
    cuts = [
        cavity,
        Solid.block(-31.5, 31.5, yo - 0.18, yo + 0.2, 35.2, 49.6),
        Solid.block(-3.35, 3.35, yo - 0.5, yo + 0.2, 49.7, 51.5),
        Solid.block(-1.6, 1.6, yi - 0.2, yi + 0.15, 46.4, 48.4),
    ]
    cuts += [xcyl(0.34, sx * half - 0.6, sx * half + 0.6, hy, hz, 14) for sx in (-1.0, 1.0)]
    cuts += [Solid.block(sx * half - 0.3, sx * half + 0.3, hy + 0.1, hy + 0.65, latch_z(L) - 0.4, latch_z(L) + 0.4) for sx in (-1.0, 1.0)]
    body.cut(*cuts)
    raised = Solid.block(-29.6, 29.6, yo - 0.2, yo - 0.08, 36.6, 48.2, chamfer=0.05)
    letters = []
    for ch, x in zip("FORD", (16.5, 5.5, -5.5, -16.5)):
        for outline in letter(ch, x, 42.4):
            letters.append(yprism(outline, yo - 0.1, yo - 0.02))
    ribs = [Solid.block(-31.0, 31.0, yi - 0.1, yi + 0.02, z - 0.35, z + 0.35, chamfer=0.04) for z in (38.0, 43.0)]
    # a socket round each pivot
    sockets = [xcyl(0.55, *sorted((sx * (half - 0.5), sx * half)), hy, hz, 16).cut(xcyl(0.34, -half - 1.0, half + 1.0, hy, hz, 14)) for sx in (-1.0, 1.0)]
    return body.join(raised, *letters, *ribs, *sockets)


def tailgate_handle(L):
    """Pull handle at the top centre of the outer panel: a cup with a flange, the lever inside it."""
    yo = L.box_y[1]
    cup = Solid.block(-3.3, 3.3, yo - 0.74, yo - 0.02, 49.75, 51.45)
    cup.cut(Solid.block(-2.9, 2.9, yo - 0.66, yo + 0.2, 50.05, 51.15))
    flange = Solid.block(-3.6, 3.6, yo, yo + 0.08, 49.55, 51.6, chamfer=0.03)
    flange.cut(Solid.block(-2.9, 2.9, yo - 0.2, yo + 0.2, 50.05, 51.15))
    lever = Solid.block(-2.45, 2.45, yo - 0.5, yo - 0.38, 50.2, 51.0, chamfer=0.03)
    lip = Solid.block(-2.45, 2.45, yo - 0.5, yo - 0.1, 50.2, 50.32)
    pivot = xcyl(0.09, -2.7, 2.7, yo - 0.44, 50.95, 10)
    return cup.join(flange, lever, lip, pivot)


def handle_screw_seats(L):
    yo = L.box_y[1] + 0.08
    return [(-3.25, yo, 50.6), (3.25, yo, 50.6), (0.0, yo, 49.8)]


def tailgate_latch_bracket(L):
    """The handle's bell crank on a bracket inside the tailgate, behind the access hole; a rod out to each latch."""
    yi = L.box_inside_y[1] + 0.06
    plate = Solid.block(-3.0, 3.0, yi, yi + 0.1, 46.0, 48.8)
    crank = yprism([(-1.3, 47.0), (1.3, 47.0), (1.1, 48.0), (-1.1, 48.0)], yi + 0.1, yi + 0.22)
    pin = Solid.cyl(0.12, 0.0, 1.0, 10).rot("x", -90).move(0.0, yi + 0.05, 47.4)
    half = tg_half(L)
    zl = latch_z(L)
    rods = [Solid.pipe([(sx * 1.1, yi + 0.3, 47.6), (sx * 4.0, yi + 0.5, zl - 0.6), (sx * (half - 1.8), yi + 0.9, zl)], 0.09, 8) for sx in (-1.0, 1.0)]
    link = Solid.pipe([(0.0, yi + 0.3, 48.0), (0.0, yi + 0.9, 50.2), (0.0, L.box_y[1] - 0.5, 50.25)], 0.08, 8)
    return plate.join(crank, pin, link, *rods)


def bracket_screw_seats(L):
    yi = L.box_inside_y[1]
    return [(-2.4, yi, 47.4), (2.4, yi, 47.4)]


def tailgate_latch(L):
    """Left latch: a plate inside the tailgate's end, its hook out through the end's slot toward the striker."""
    half = tg_half(L)
    hy, _hz = tailgate_axis(L)
    zl = latch_z(L)
    plate = Solid.block(half - 0.22, half - 0.1, hy - 0.6, hy + 0.7, zl - 1.1, zl + 0.9)
    hook = xprism([(hy + 0.12, zl - 0.35), (hy + 0.62, zl - 0.35), (hy + 0.62, zl + 0.35), (hy + 0.12, zl + 0.35)], half - 0.12, half + 0.12)
    hook.cut(xcyl(0.24, half - 0.3, half + 0.3, hy + 0.35, zl, 12))
    rod_end = Solid.block(half - 1.7, half - 0.22, hy - 0.12, hy - 0.02, zl - 0.15, zl + 0.15)
    return plate.join(hook, rod_end)


def latch_screw_seats(L):
    half = tg_half(L)
    hy, _hz = tailgate_axis(L)
    zl = latch_z(L)
    return [(half, hy - 0.35, zl - 0.7), (half, hy - 0.35, zl + 0.55)]


# --------------------------------------------------------------------------- build


def build(b, L):
    b.assembly("body")
    b.part("body.box", box(L), material=["paint_dark_spruce", "lens_red", "glass", "rubber_black", "zinc_plated"])
    b.fasteners(
        "body.box.bolt",
        "Box to frame step bolt and lock nut",
        step_bolt_mesh(2.0),
        [(seat, (0.0, 0.0, 1.0), step_bolt_mesh(grip)) for seat, grip in box_bolt_seats(L)],
    )
    hy, hz = tailgate_axis(L)
    b.part("body.tailgate", tailgate(L), origin=(0.0, hy, hz))
    b.part("body.tailgate_handle", tailgate_handle(L))
    b.fasteners(
        "body.tailgate_handle.screw",
        "Tailgate handle screw",
        fasteners.machine_screw_mesh(*DRAWN["tailgate_handle_screw"], head="pan"),
        [(seat, (0.0, 1.0, 0.0)) for seat in handle_screw_seats(L)],
    )
    b.part("body.tailgate_latch_bracket", tailgate_latch_bracket(L))
    b.fasteners(
        "body.tailgate_latch_bracket.screw",
        "Tailgate latch bracket screw",
        fasteners.bolt_mesh(*DRAWN["tailgate_latch_bracket_screw"], head="washer", finish="zinc_plated"),
        [(seat, (0.0, -1.0, 0.0)) for seat in bracket_screw_seats(L)],
    )
    left = tailgate_latch(L)
    b.part("body.tailgate_latch_lh", left)
    b.part("body.tailgate_latch_rh", mirrored(left))
    screw = fasteners.machine_screw_mesh(*DRAWN["tailgate_latch_screw"], head="pan")
    for name, sx, word in (("lh", 1.0, "Left"), ("rh", -1.0, "Right")):
        seats = [((sx * x, y, z), (sx, 0.0, 0.0)) for x, y, z in latch_screw_seats(L)]
        b.fasteners(f"body.tailgate_latch_{name}.screw", f"{word} tailgate latch screw", screw, seats)
