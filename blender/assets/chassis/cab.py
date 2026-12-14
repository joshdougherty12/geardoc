"""Cab: the shell, both doors with their glass, the windshield and rear window, the bench seat, floor mat and instrument panel.

The cab is drawn on the stations in ``layout.py`` (dash panel, windshield,
door opening, back panel, floor, tunnel, belt, cowl and roof heights). Its body
side below the belt is the section shared with the fenders and the box (from
``sheetmetal``); above the belt the side glass leans in to the roof's drip
rail. Proportions not in the layout are drawing choices from Ford's 1982 side
view and the 1986 brochure's photos; the floor hump, the lever holes and the
dash's lower edges are shaped round the measured positions of the
transmission, transfer case, levers and steering column.
"""

import math

from f150 import fasteners
from f150.shapes import cyl_between, xcyl, xprism, ycyl, yprism, zprism
from f150.solid import Solid, fillet_polygon, rect, rrect

from ..common import kit
from . import electrical, frame
from .steering import column_axis
from .sheetmetal import CREASE_Z, interp, lerp, loft_y, mirrored, sheet2d, side_points, side_x, spread

WS_Z = (53.2, 71.0)  # windshield: heights of its lower and upper edges (stations from the layout)
TUMBLE_Z = 70.6  # where the side glass's plane meets the roof's side rail
ROOF_EDGE = 35.6  # half width over the side glass's plane at that height
DOOR_IN = 33.35  # door's inner panel (its trim panel stands on it)
SILL_IN = 34.4  # sill's inner face: the floor's edge
KICK_X = 34.885  # kick panel (cowl side, inside), where the fender's screw comes through
COWL_HALF = 29.0  # cowl vent panel; the hood hinges sit outboard of it
TOE = (29.6, 30.6)  # toe board: height where it meets the dash panel; station where it reaches the floor
HUMP_X = -1.6  # the hump's centre line (over the transmission, which sits 1.8 in to the right)
HINGE_AXIS = (38.35, 29.47)  # door hinge axis (x, y), vertical: at the skin line, just behind the fender's rear edge
HINGE_Z = (30.0, 45.0)  # door hinges
DOOR_Y = (29.65, 71.85)  # door's front and rear faces
DOOR_BOTTOM = 19.6
PILLAR_Y = (28.6, 29.2)  # hinge pillar: front and rear faces
JAMB_Y = 72.05  # the door opening's rear face (on the quarter panel)
SEAT_Y = (54.0, 71.0)  # cushion's front and rear edges
TRACK_X = 15.5
FEET_Y = (55.2, 70.8)

# Ford's figures: cab mount bolts 7/16-14, front 4-1/8 in, rear 6-1/2 in, both put in from above.
CAB_BOLT = {"front": ("7/16", 4.125), "rear": ("7/16", 6.5)}

# Sizes the reference does not publish: what is drawn, not what Ford fitted.
DRAWN = {
    "door_hinge_screw": ("5/16", 0.75),
    "seat_track_bolt": ("3/8", 1.0),
}


# --------------------------------------------------------------------------- lines


def rake(L):
    """(dy/dz along the windshield, unit vector up the glass (y, z), unit normal out of it (y, z))."""
    dy = L.windshield_y[1] - L.windshield_y[0]
    dz = WS_Z[1] - WS_Z[0]
    n = math.hypot(dy, dz)
    return dy / dz, (dy / n, dz / n), (-dz / n, dy / n)


def rake_y(L, z):
    k, _u, _n = rake(L)
    return L.windshield_y[0] + (z - WS_Z[0]) * k


def back_y(L, z):
    """The back panel leans forward above the belt: 1 in over its height."""
    return L.cab_back_y - max(z - L.belt_z, 0.0) / (L.roof_z - L.belt_z)


def gx(L, z):
    """Half width over the side glass's plane (and the door frames) at height ``z``."""
    x0 = side_x(L, L.belt_z)
    return x0 + (z - L.belt_z) * (ROOF_EDGE - x0) / (TUMBLE_Z - L.belt_z)


def front_edge_y(L, z):
    """The door window frame's front edge: parallel to the windshield, from the door's front at the belt."""
    k, _u, _n = rake(L)
    return L.door_y[0] + 0.04 + (z - L.belt_z) * k


def warp_x(solid, fn):
    for v in solid.bm.verts:
        v.co.x += fn(v.co.z)
    return solid


def warp_y(solid, fn):
    for v in solid.bm.verts:
        v.co.y += fn(v.co.z)
    return solid


def plane_point(L, x, s, n):
    """A point on the windshield's plane: ``s`` up the glass from its lower edge, ``n`` out of it."""
    _k, (uy, uz), (ny, nz) = rake(L)
    return (x, L.windshield_y[0] + s * uy + n * ny, WS_Z[0] + s * uz + n * nz)


def plane_ring(L, outline, n):
    return [plane_point(L, x, s, n) for x, s in outline]


def windshield_outline(L, grow=0.0):
    """The windshield opening in the glass's plane, (x, s)."""
    _k, (_uy, uz), _n = rake(L)
    zb, zt = 53.8, TUMBLE_Z - 0.3
    sb, st = (zb - WS_Z[0]) / uz, (zt - WS_Z[0]) / uz
    wb, wt = gx(L, zb) - 4.5, gx(L, zt) - 4.0
    points = [(-wb - grow, sb - grow), (wb + grow, sb - grow), (wt + grow, st + grow), (-wt - grow, st + grow)]
    return fillet_polygon(points, 2.2 + grow, 5)


def back_window_outline(grow=0.0):
    return rrect(54.0 + 2.0 * grow, 12.4 + 2.0 * grow, 2.4 + grow, 5, (0.0, 62.4))


# --------------------------------------------------------------------------- floor


def floor_base(L, y):
    return interp([(L.firewall_y + 0.08, TOE[0]), (TOE[1], L.floor_z)], y)


def floor_z(L, x, y):
    """Top of the floor pan: the toe board, the flat floor and the hump over the transmission and transfer case."""
    base = floor_base(L, y)
    top = interp([(26.0, L.tunnel_z + 0.1), (44.0, L.tunnel_z + 0.1), (62.0, L.floor_z)], y)
    wt = interp([(26.0, 6.0), (30.0, 6.0), (32.0, 5.0), (44.0, 5.0), (62.0, 3.0)], y)
    wb = interp([(26.0, 11.8), (30.0, 11.8), (32.0, 9.5), (44.0, 9.5), (62.0, 8.0)], y)
    d = abs(x - HUMP_X)
    s = min(max((d - wt) / (wb - wt), 0.0), 1.0)
    f = 1.0 - (3.0 * s * s - 2.0 * s ** 3)
    return max(base, base + (top - base) * f) if top > base else base


FLOOR_XS = [-34.4, -30.0, -25.0, -20.0, -16.0, -13.4, -12.0, -10.8, -9.6, -8.4, -7.2, -6.6, -6.0, -4.6, -3.1, -1.6,
            -0.1, 1.4, 2.8, 3.4, 4.6, 5.8, 7.0, 8.2, 9.4, 10.2, 12.0, 16.0, 20.0, 25.0, 30.0, 34.4]
FLOOR_YS = [26.08, 27.0, 28.0, 29.0, 30.0, 30.6, 31.3, 32.0, 34.0, 36.0, 38.0, 40.0, 42.0, 44.0, 47.0, 50.0, 53.0,
            56.0, 59.0, 62.0, 64.0, 68.0, 72.0, 76.75]


def floor_points(L, y, lift=0.0, half=SILL_IN):
    return [(max(-half, min(half, x)), floor_z(L, x, y) + lift) for x in FLOOR_XS]


def lever_holes(L, grow=0.0):
    """Openings for the gearshift (round its boot) and the transfer case lever (a slot for its travel)."""
    shift = zprism(rrect(5.2 + grow, 4.9 + grow, 1.2, 4, (-1.8, 34.85)), 20.0, 40.0)
    tcase = zprism(rrect(3.1 + grow, 5.0 + grow, 1.0, 4, (4.45, 40.3)), 20.0, 40.0)
    return [shift, tcase]


def floor_pan(L):
    pan = loft_y([(y, floor_points(L, y)) for y in FLOOR_YS], -0.06)
    return pan.cut(*lever_holes(L))


# --------------------------------------------------------------------------- shell


def gh_section(L, inset=0.0, bottom=None):
    """Greenhouse cross section (closed): side glass planes up to the drip rails, the crowned roof across."""
    zb = L.belt_z - 0.3 if bottom is None else bottom
    zr = L.roof_z - inset
    left = [(gx(L, z) - inset, z) for z in (zb, 60.0, TUMBLE_Z)]
    left += [(ROOF_EDGE + 0.15 - inset, TUMBLE_Z + 0.35), (ROOF_EDGE - 0.05 - inset, TUMBLE_Z + 0.95), (34.7 - inset, 72.6 - inset * 0.5), (33.0 - inset, zr - 0.28)]
    left += [(x, zr - 0.28 * (x / 33.0) ** 2) for x in (22.0, 11.0)]
    right = [(-x, z) for x, z in reversed(left)]
    return left + [(0.0, zr)] + right


def front_block(L, shift=0.0):
    return xprism([(rake_y(L, 44.0) + shift, 44.0), (rake_y(L, 80.0) + shift, 80.0), (10.0, 80.0), (10.0, 44.0)], -45.0, 45.0)


def back_block(L, shift=0.0):
    zb, zr = L.belt_z, 80.0
    return xprism([(L.cab_back_y + shift, 44.0), (90.0, 44.0), (90.0, zr), (back_y(L, zr) + shift, zr), (back_y(L, zb) + shift, zb)], -45.0, 45.0)


def door_window_cut(L, sx):
    zt = TUMBLE_Z - 0.28
    outline = [(front_edge_y(L, 51.0), 51.0), (JAMB_Y - 0.05, 51.0), (JAMB_Y - 0.05, zt), (front_edge_y(L, zt), zt)]
    x0, x1 = sorted((sx * 30.0, sx * 41.0))
    return xprism(outline, x0, x1)


def greenhouse(L):
    """Pillars, roof and back above the belt: one sheet with the windshield, door and back window openings."""
    shell = yprism(gh_section(L), 20.0, 85.0)
    cavity = yprism(gh_section(L, 0.06, bottom=46.0), 19.0, 86.0)
    cavity.cut(front_block(L, 0.082), back_block(L, -0.06))
    opening = Solid.loft([plane_ring(L, windshield_outline(L), -2.0), plane_ring(L, windshield_outline(L), 2.0)])
    rear = yprism(back_window_outline(), 72.0, 80.0)
    shell.cut(front_block(L), back_block(L), cavity, opening, rear, door_window_cut(L, 1.0), door_window_cut(L, -1.0))
    return shell


def quarter(L):
    """Left rear quarter, from the door opening's rear face round to the back."""
    zb = L.rocker_z
    section = [(side_x(L, zb) - 0.8, zb)] + side_points(L, zb, L.belt_z) + [(side_x(L, L.belt_z) - 0.6, L.belt_z)]
    skin = loft_y([(y, section) for y in (JAMB_Y, L.cab_back_y)], 0.06)
    zs = [24.75, 30.0, 40.0, CREASE_Z, 50.0, L.belt_z]
    jamb = yprism([(SILL_IN, 24.75)] + [(side_x(L, z) - 0.06, z) for z in zs] + [(SILL_IN, L.belt_z)], JAMB_Y, JAMB_Y + 0.06)
    upper = yprism([(gx(L, z) - 1.4, z) for z in (L.belt_z, TUMBLE_Z - 0.28)][::-1] + [(gx(L, z) - 0.06, z) for z in (L.belt_z, TUMBLE_Z - 0.28)], JAMB_Y - 0.06, JAMB_Y)
    striker = Solid.pipe([(35.8, JAMB_Y, 45.0), (35.8, 71.6, 45.0), (36.6, 71.6, 45.0), (36.6, JAMB_Y, 45.0)], 0.15, 8)
    return skin.join(jamb, upper).join(striker, material=2)


def sill(L):
    """Left sill under the door opening, and the strip of rocker below the door."""
    box = yprism([(SILL_IN, 24.75), (36.85, 24.75), (36.85, L.rocker_z), (SILL_IN, L.rocker_z)], L.firewall_y, L.cab_back_y - 0.06)
    rocker = yprism([(36.85, L.rocker_z), (side_x(L, L.rocker_z), L.rocker_z), (side_x(L, 19.5), 19.5), (36.85, 19.5)], PILLAR_Y[1] + 0.1, JAMB_Y)
    return box.join(rocker)


def hinge_pillar(L):
    """Left hinge pillar (the door hangs on its rear face) and the kick panel ahead of it, where the fender's screw comes through."""
    zs = [24.75, 30.0, 40.0, CREASE_Z, 50.0, L.belt_z]
    pillar = yprism([(KICK_X, 24.75)] + [(side_x(L, z) - 0.35, z) for z in zs] + [(KICK_X, L.belt_z)], PILLAR_Y[0], PILLAR_Y[1])
    kick = Solid.block(KICK_X, KICK_X + 0.08, L.firewall_y, PILLAR_Y[0], 24.75, L.cowl_z + 0.08)
    return pillar.join(kick)


def dash_panel(L):
    """Dash panel: flat where the brake booster, clutch master cylinder and steering column meet it, with their holes."""
    y0 = L.firewall_y
    bottom = floor_points(L, y0 + 0.08)
    outline = [(-KICK_X, bottom[0][1])] + bottom + [(KICK_X, bottom[-1][1]), (KICK_X, L.cowl_z + 0.08), (-KICK_X, L.cowl_z + 0.08)]
    panel = yprism(outline, y0, y0 + 0.08)
    holes = [
        cyl_between(L.column_dash - column_axis() * 2.0, L.column_dash + column_axis() * 2.0, 1.15, 24),  # steering column, along its axis
        ycyl(1.5, y0 - 1.0, y0 + 1.0, L.booster.x, L.booster.z, 24),
        ycyl(0.5, y0 - 1.0, y0 + 1.0, L.clutch_master.x, L.clutch_master.z, 16),
    ]
    holes += [ycyl(0.2, y0 - 1.0, y0 + 1.0, L.clutch_master.x + dx, L.clutch_master.z, 10) for dx in (-1.25, 1.25)]
    holes += [ycyl(0.84, y0 - 1.0, y0 + 1.0, t.x, t.z, 24) for t in L.heater_tubes]  # heater hoses, in their grommets
    holes.append(ycyl(electrical.GROMMET_CUT, y0 - 1.0, y0 + 1.0, electrical.GROMMET.x, electrical.GROMMET.z, 24))  # harness grommet
    return panel.cut(*holes)


def cowl_z(L, x, y):
    t = (y - 21.0) / (L.windshield_y[0] - 0.05 - 21.0)
    return lerp(50.55, WS_Z[0] - 0.1, t) - 0.9 * (x / COWL_HALF) ** 2


def cowl(L):
    """Cowl: the louvred vent panel between the hood and the windshield, the plenum under it, closed at the front and sides."""
    xs = spread(-COWL_HALF, COWL_HALF, 15)
    ys = [21.0, 22.0, 23.0, 24.0, 25.0, L.windshield_y[0] - 0.05]
    panel = loft_y([(y, [(x, cowl_z(L, x, y)) for x in xs]) for y in ys], -0.06)
    panel.cut(*[Solid.block(x - 0.14, x + 0.14, 22.4, 24.6, 45.0, 56.0) for x in spread(-26.0, 26.0, 40)])
    zc = L.cowl_z
    floor = Solid.block(-COWL_HALF, COWL_HALF, 21.0, L.firewall_y + 0.08, zc, zc + 0.08)
    front = yprism([(-COWL_HALF, zc)] + [(x, cowl_z(L, x, 21.0) - 0.06) for x in xs] + [(COWL_HALF, zc)], 21.0, 21.08)
    sides = [xprism([(21.0, zc), (L.windshield_y[0], zc), (L.windshield_y[0], cowl_z(L, COWL_HALF, 26.4)), (21.0, cowl_z(L, COWL_HALF, 21.0))], sx * COWL_HALF - 0.04, sx * COWL_HALF + 0.04) for sx in (-1.0, 1.0)]
    return panel.join(floor, front, *sides)


def back_panel(L):
    zs = spread(24.0, L.belt_z, 6)
    outline = [(side_x(L, z), z) for z in zs] + [(-side_x(L, z), z) for z in reversed(zs)]
    return yprism(outline, L.cab_back_y - 0.06, L.cab_back_y)


def front_mount(L, sx):
    """Front cab mount: a pressed bracket down from the toe board's corner, rubber above and below the frame's pad."""
    px, py, pz = frame.body_mount_points(L)["cab_front"]
    px *= sx
    top_a, top_b = floor_base(L, L.firewall_y + 0.08) + 0.2, floor_z(L, px, py + 1.1) - 0.07
    plate = pz + 0.75
    body = xprism([(py - 1.1, plate), (py + 1.1, plate), (py + 1.1, top_b), (py - 1.1, top_a)], px - 1.1, px + 1.1)
    body.cut(xprism([(py - 0.95, plate + 0.15), (py + 0.95, plate + 0.15), (py + 0.95, top_b - 0.15), (py - 0.95, top_a - 0.15)], px - 2.0, px + 2.0))
    body.cut(Solid.cyl(0.25, plate - 0.2, plate + 0.4, 14).move(px, py, 0.0))
    rubber = Solid.tube(1.0, 0.25, pz, plate, 24).join(Solid.tube(1.0, 0.25, pz - frame.SHEET - 0.6, pz - frame.SHEET, 24)).move(px, py, 0.0)
    washer = Solid.tube(1.05, 0.25, pz - frame.SHEET - 0.68, pz - frame.SHEET - 0.6, 24).move(px, py, 0.0)
    return body, rubber, washer, ((px, py, plate + 0.15), (plate + 0.15) - (pz - frame.SHEET - 0.68))


def rear_mount(L, sx):
    """Rear cab mount: a hat bracket under the floor, rubber on crossmember 2's foot and under the rail's top flange."""
    px, py, pz = frame.body_mount_points(L)["cab_rear"]
    px *= sx
    zt = L.rail(py)[3]
    under = L.floor_z - 0.06
    plate = pz + 0.6
    body = xprism([(py - 1.2, plate), (py + 1.2, plate), (py + 1.2, under), (py - 1.2, under)], px - 1.1, px + 1.1)
    body.cut(xprism([(py - 1.05, plate + 0.15), (py + 1.05, plate + 0.15), (py + 1.05, under + 0.5), (py - 1.05, under + 0.5)], px - 2.0, px + 2.0))
    body.cut(Solid.cyl(0.25, plate - 0.2, plate + 0.4, 14).move(px, py, 0.0))
    low = zt - L.rail_t
    rubber = Solid.tube(1.0, 0.25, pz, plate, 24).join(Solid.tube(0.85, 0.25, low - 0.5, low, 24)).move(px, py, 0.0)
    washer = Solid.tube(0.9, 0.25, low - 0.58, low - 0.5, 24).move(px, py, 0.0)
    return body, rubber, washer, ((px, py, plate + 0.15), (plate + 0.15) - (low - 0.58))


def cab_shell(L):
    shell = greenhouse(L)
    for sx in (1.0, -1.0):
        side = quarter(L).join(sill(L), hinge_pillar(L))
        shell.join(side if sx > 0 else mirrored(side))
    shell.join(floor_pan(L), dash_panel(L), cowl(L), back_panel(L))
    rubber, steel = [], []
    for sx in (1.0, -1.0):
        for mount in (front_mount, rear_mount):
            body, r, w, _seat = mount(L, sx)
            shell.join(body)
            rubber.append(r)
            steel.append(w)
    shell.join(*rubber, material=1)
    return shell.join(*steel, material=2)


def mount_seats(L):
    out = []
    for sx in (1.0, -1.0):
        for name, mount in (("front", front_mount), ("rear", rear_mount)):
            _b, _r, _w, (seat, grip) = mount(L, sx)
            out.append((name, seat, grip))
    return out


# --------------------------------------------------------------------------- doors


def door_section(L):
    zb, zt = DOOR_BOTTOM, L.belt_z
    outer = [(side_x(L, z), z) for z in spread(zb, CREASE_Z - 0.4, 6)]
    outer += [(side_x(L, CREASE_Z), CREASE_Z), (side_x(L, CREASE_Z + 0.4), CREASE_Z + 0.4), (side_x(L, 49.0), 49.0), (side_x(L, zt - 0.4), zt - 0.4), (side_x(L, zt) - 0.15, zt)]
    inner = [(DOOR_IN + 0.4, zt), (DOOR_IN, zt - 0.4), (DOOR_IN, 26.2), (37.0, 25.9), (37.0, zb)]
    return outer + inner


def door_frame(L):
    """The window frame above the belt, the vent window's division bar, and both panes; built flat and leaned to the side glass's plane."""
    zb, zt = L.belt_z, TUMBLE_Z - 0.4
    k, _u, _n = rake(L)
    y_out = lambda z: front_edge_y(L, z) + 0.12
    y_in = lambda z: front_edge_y(L, z) + 0.12 + 1.16
    ztop_in = zt - 0.85
    rear_out, rear_in = DOOR_Y[1], DOOR_Y[1] - 0.85
    x0 = gx(L, zb)
    strips = [
        [(y_out(zb), zb), (y_in(zb), zb), (y_in(ztop_in), ztop_in), (y_out(zt), zt)],
        [(y_in(ztop_in), ztop_in), (rear_in, ztop_in), (rear_out, zt), (y_out(zt), zt)],
        [(rear_in, zb), (rear_out, zb), (rear_out, zt), (rear_in, ztop_in)],
        [(47.5, zb), (48.1, zb), (48.1, ztop_in), (47.5, ztop_in)],
    ]
    frame = None
    for quad in strips:
        piece = xprism(quad, x0 - 0.9, x0)
        frame = piece if frame is None else frame.join(piece)
    main = xprism([(47.9, 50.9), (rear_in + 0.3, 50.9), (rear_in + 0.3, ztop_in + 0.3), (47.9, ztop_in + 0.3)], x0 - 0.54, x0 - 0.36)
    vent = xprism([(y_in(zb + 0.2) - 0.25, zb + 0.2), (47.7, zb + 0.2), (47.7, ztop_in + 0.2), (y_in(ztop_in + 0.2) - 0.25, ztop_in + 0.2)], x0 - 0.54, x0 - 0.36)
    lean = lambda z: gx(L, z) - x0
    return warp_x(frame, lean), warp_x(main.join(vent), lean)


def hinge(L, h):
    """A door hinge: the leaf screwed to the pillar, the pin on the door's axis, the leaf inside the door's front end."""
    ax, ay = HINGE_AXIS
    y0, y1 = PILLAR_Y[1], PILLAR_Y[1] + 0.12
    leaf = Solid.block(35.3, 36.9, y0, y1, h - 1.1, h + 1.1, chamfer=0.04)
    strap = Solid.block(36.9, ax, y1, y1 + 0.12, h - 0.9, h + 0.9)
    pin = Solid.cyl(0.14, h - 1.0, h + 1.0, 14).move(ax, ay, 0.0)
    door_leaf = Solid.block(ax - 0.3, ax - 0.1, ay, DOOR_Y[0] + 0.9, h - 0.9, h + 0.9)
    return leaf.join(strap, pin, door_leaf)


def hinge_screw_seats(L):
    y = PILLAR_Y[1] + 0.12
    return [(x, y, h + dz) for h in HINGE_Z for x, dz in ((36.1, 0.65), (35.75, -0.6), (36.45, -0.6))]


def door(L):
    """Left door, shut: outer panel with the crease, inner panel and trim, window frame with vent window and glass, hinges, handles, mirror."""
    body = yprism(door_section(L), DOOR_Y[0], DOOR_Y[1])
    xg = gx(L, L.belt_z)
    body.cut(
        Solid.block(xg - 0.75, xg - 0.25, DOOR_Y[0] + 0.6, DOOR_Y[1] - 0.6, 50.5, L.belt_z + 0.3),
        Solid.block(35.5, 36.9, 71.4, 72.2, 44.6, 45.4),
    )
    frame, glass = door_frame(L)
    body.join(frame, hinge(L, HINGE_Z[0]), hinge(L, HINGE_Z[1]))
    # trim panel with its long recess, armrest, crank and inside handle
    trim = Solid.block(DOOR_IN - 0.3, DOOR_IN + 0.05, DOOR_Y[0] + 0.65, DOOR_Y[1] - 0.55, 26.5, L.belt_z - 0.6)
    trim.cut(Solid.block(DOOR_IN - 0.5, DOOR_IN - 0.1, 33.5, 67.5, 28.0, 39.5))
    arm = Solid.block(DOOR_IN - 2.0, DOOR_IN - 0.25, 49.0, 64.0, 40.8, 42.4, chamfer=0.3)
    lock = Solid.cyl(0.22, L.belt_z - 0.1, L.belt_z + 0.75, 12, chamfer=0.08).move(DOOR_IN + 0.9, 70.2, 0.0)
    # lips on the inner panel that cover the gaps at the hinge pillar and at the rear face
    lips = [Solid.block(DOOR_IN - 0.4, DOOR_IN - 0.3, y0, y1, 25.2, L.belt_z - 0.4) for y0, y1 in ((DOOR_Y[0] - 0.6, DOOR_Y[0] + 0.7), (DOOR_Y[1] - 0.6, JAMB_Y + 0.5))]
    trim.join(arm, lock, *lips)
    bright = xcyl(0.45, DOOR_IN - 0.85, DOOR_IN - 0.25, 41.0, 46.2, 18)
    bright.join(Solid.block(DOOR_IN - 1.05, DOOR_IN - 0.8, 41.0, 44.6, 45.95, 46.45))
    bright.join(Solid.block(DOOR_IN - 0.75, DOOR_IN - 0.25, 34.6, 37.8, 47.55, 48.05, chamfer=0.08))
    knob = xcyl(0.32, DOOR_IN - 1.95, DOOR_IN - 1.0, 44.4, 46.2, 14)
    # outside handle at the rear edge under the belt
    xs = side_x(L, 49.2)
    bright.join(Solid.block(xs - 0.05, xs + 0.1, 68.7, 71.1, 48.5, 49.9, chamfer=0.04))
    bright.join(Solid.block(xs + 0.1, xs + 0.35, 68.9, 70.9, 49.0, 49.5, chamfer=0.06))
    # foldaway mirror on the door's front corner
    mirror = Solid.pipe([(xg - 0.1, 31.6, L.belt_z - 0.6), (40.0, 32.0, L.belt_z + 0.5), (41.3, 32.4, L.belt_z + 1.4)], 0.22, 10)
    mirror.join(Solid.block(41.1, 41.9, 30.4, 35.0, L.belt_z + 0.6, L.belt_z + 4.2, chamfer=0.25))
    mirror.join(Solid.block(xg - 0.15, xg + 0.25, 30.6, 32.6, L.belt_z - 1.4, L.belt_z - 0.2, chamfer=0.1))
    body.join(glass, material=1)
    body.join(trim, material=2)
    body.join(bright, material=3)
    return body.join(knob, mirror, material=4)


# --------------------------------------------------------------------------- glass


def windshield(L):
    outline = windshield_outline(L, 0.35)
    pane = Solid.loft([plane_ring(L, outline, -0.3), plane_ring(L, outline, -0.08)])
    outer, inner = windshield_outline(L, 0.45), windshield_outline(L, -0.15)
    reveal = Solid.loft([plane_ring(L, outer, 0.0), plane_ring(L, outer, 0.1), plane_ring(L, inner, 0.1), plane_ring(L, inner, 0.0)], cap_start=False, cap_end=False, closed=True)
    return pane.join(reveal, material=1)


def rear_window(L):
    lean = lambda z: back_y(L, z) - L.cab_back_y
    pane = warp_y(yprism(back_window_outline(0.35), L.cab_back_y - 0.32, L.cab_back_y - 0.1), lean)
    outer, inner = back_window_outline(0.85), back_window_outline(-0.25)
    ring = lambda outline, y: [(x, y, z) for x, z in outline]
    yb = L.cab_back_y
    gasket = Solid.loft([ring(outer, yb), ring(outer, yb + 0.14), ring(inner, yb + 0.14), ring(inner, yb)], cap_start=False, cap_end=False, closed=True)
    return pane.join(warp_y(gasket, lean), material=1)


# --------------------------------------------------------------------------- seat and mat


def cushion_top(y):
    return interp([(SEAT_Y[0], 35.5), (SEAT_Y[1] - 2.0, 34.7), (SEAT_Y[1], 34.3)], y)


def seat(L):
    """Bench seat: one-piece cushion and folding back, pleated across the middle, plain bolsters at the ends and a plain band across the top of the back; frame on two sliding tracks."""
    half = 29.5
    y0, y1 = SEAT_Y
    profile = [(y0, 30.3), (y1, 29.8), (y1, cushion_top(y1)), (y1 - 2.0, cushion_top(y1 - 2.0)), (y0 + 0.6, cushion_top(y0)), (y0, 34.8)]
    cushion = xprism(profile, -half, half).bevel(0.45, segments=2)
    for x in spread(-21.7, 21.7, 32):
        cushion.join(xprism([(y0 + 1.0, cushion_top(y0 + 1.0) - 0.1), (y1 - 2.4, cushion_top(y1 - 2.4) - 0.1), (y1 - 2.4, cushion_top(y1 - 2.4) + 0.16), (y0 + 1.0, cushion_top(y0 + 1.0) + 0.16)], x - 0.5, x + 0.5))
    # back: built upright from its front lower edge, then leaned back 9 degrees
    by, bz = 68.0, 35.0
    back = Solid.block(-half, half, by, by + 4.0, bz, bz + 21.0).bevel(0.45, segments=2)
    for x in spread(-21.7, 21.7, 32):
        back.join(Solid.block(x - 0.5, x + 0.5, by - 0.16, by + 0.1, bz + 2.0, bz + 17.5))
    back.join(Solid.block(-half + 0.5, half - 0.5, by - 0.08, by + 0.1, bz + 18.2, bz + 18.5))
    back.rot("x", -9.0, about=(0.0, by, bz))
    body = cushion.join(back)
    # frame, tracks and risers, release bar
    steel = Solid.block(-half + 1.0, half - 1.0, y0 + 0.8, y1 - 0.8, 29.55, 29.8)
    for sx in (-1.0, 1.0):
        x = sx * TRACK_X
        steel.join(Solid.block(x - 0.75, x + 0.75, FEET_Y[0] + 0.4, FEET_Y[1] - 0.4, L.floor_z + 0.34, L.floor_z + 1.2))
        steel.join(Solid.block(x - 0.55, x + 0.55, FEET_Y[0] + 1.2, FEET_Y[1] - 1.2, L.floor_z + 1.2, L.floor_z + 1.9))
        for y in FEET_Y:
            steel.join(Solid.block(x - 0.75, x + 0.75, y - 0.6, y + 0.6, L.floor_z + 0.0, L.floor_z + 0.12))
        for y in (FEET_Y[0] + 2.0, FEET_Y[1] - 2.0):
            steel.join(xprism([(y - 0.9, L.floor_z + 1.9), (y + 0.9, L.floor_z + 1.9), (y + 0.6, 29.55), (y - 0.6, 29.55)], x - 0.5, x + 0.5))
    bar = Solid.pipe([(-17.0, y0 + 1.2, 29.3), (-16.5, y0 - 0.3, 29.0), (-6.0, y0 - 0.3, 29.0)], 0.18, 8)
    body.join(steel, material=1)
    return body.join(bar, material=2)


def track_bolt_seats(L):
    return [(sx * TRACK_X, y, L.floor_z + 0.12) for sx in (1.0, -1.0) for y in FEET_Y]


def floor_mat(L):
    ys = [27.2] + [y for y in FLOOR_YS if 27.2 < y < 76.5] + [76.5]
    mat = loft_y([(y, floor_points(L, y, 0.32, 34.2)) for y in ys], -0.12)
    holes = lever_holes(L, 0.1)
    holes += [zprism(rect(1.7, 1.4, (sx * TRACK_X, y)), 20.0, 30.0) for sx in (-1.0, 1.0) for y in FEET_Y]
    return mat.cut(*holes)


# --------------------------------------------------------------------------- instrument panel


def register(x0, x1, z0, z1, y):
    """Vent register: a dark louvred face."""
    face = Solid.block(x0, x1, y - 0.12, y, z0, z1)
    for z in spread(z0 + 0.3, z1 - 0.3, 4):
        face.join(Solid.block(x0 + 0.1, x1 - 0.1, y - 0.1, y + 0.12, z - 0.05, z + 0.05))
    return face


def dash(L):
    """Instrument panel: padded top full width, a hood over the driver's cluster, a narrower pod over the centre stack, the passenger side's long recessed panel with the glove box door."""
    half = 32.6
    face = 38.0
    section = [(29.0, 51.0), (29.6, 52.3), (36.8, 52.7), (37.9, 52.3), (face, 51.3), (face, 45.6), (37.6, 45.3), (35.5, 45.8), (29.0, 51.0)]
    body = xprism(section[:-1], -half, half)
    driver = xprism([(31.0, 49.8), (face, 44.0), (face, 46.0), (31.0, 51.0)], 4.4, half)
    hood = xprism([(33.0, 52.3), (36.0, 54.2), (face - 0.4, 54.4), (face + 0.15, 53.6), (face + 0.15, 52.0), (33.0, 52.0)], 4.4, 24.6).bevel(0.3, segments=2)
    stack = xprism([(33.0, 42.0), (face, 42.0), (face, 51.5), (33.0, 51.5)], -3.4, 4.4)
    pod = xprism([(33.0, 52.4), (35.0, 53.3), (face - 0.3, 53.3), (face, 52.6), (face, 51.5), (33.0, 51.5)], -3.6, 4.6).bevel(0.2, segments=2)
    body.join(driver, stack)
    body.cut(
        Solid.block(5.0, 24.0, face - 1.0, face + 0.5, 44.4, 52.0),  # cluster
        Solid.block(-3.0, 4.0, face - 0.3, face + 0.5, 48.0, 50.6),  # heater control panel
        Solid.block(-2.8, -1.8, face - 1.6, face + 0.5, 48.5, 50.0),  # its right end: the tank selector switch's place
        Solid.block(-3.1, -1.5, 31.0, face - 1.6, 45.9, 50.3),  # the switch's body and its wires behind the panel
        Solid.block(-2.8, 3.8, face - 0.4, face + 0.5, 44.6, 47.2),  # radio
        Solid.block(-2.6, 3.6, face - 2.0, face + 0.5, 42.4, 44.1),  # lower opening
        Solid.block(-31.6, -5.0, face - 0.2, face + 0.5, 45.9, 51.0),  # passenger side recessed panel
        Solid.block(31.0, 40.0, 25.0, 30.4, 40.0, 56.0),  # the ends stop behind the hinge pillars
        Solid.block(-40.0, -31.0, 25.0, 30.4, 40.0, 56.0),
    )
    body.join(hood, pod)
    glove = Solid.block(-21.0, -9.0, face - 0.2, face - 0.05, 46.2, 50.4, chamfer=0.05)
    dark = register(5.3, 7.0, 45.0, 51.0, face - 1.0).join(register(22.0, 23.7, 45.0, 51.0, face - 1.0))
    dark.join(register(-30.8, -27.6, 46.4, 50.4, face - 0.2), register(-7.8, -5.6, 46.4, 50.4, face - 0.2))
    bright = Solid.block(-15.5, -14.5, face - 0.05, face + 0.12, 49.6, 50.0, chamfer=0.03)
    # cluster: large speedometer (driver's left), square centre position, 2 x 2 small gauges (right)
    cy = face - 1.0
    dark.join(ycyl(2.55, cy, cy + 0.12, 18.5, 47.7, 32), Solid.block(13.0, 16.0, cy, cy + 0.12, 46.2, 49.2))
    for gx_, gz in ((11.0, 48.6), (9.0, 48.6), (11.0, 46.6), (9.0, 46.6)):
        dark.join(ycyl(0.82, cy, cy + 0.12, gx_, gz, 20))
    bright.join(Solid.tube(2.75, 2.55, -0.05, 0.25, 32).rot("x", -90).move(18.5, cy, 47.7))
    # heater controls: three slide levers in slots; radio face with dial and two knobs
    hp = face - 0.3
    dark.join(Solid.block(-1.6, 4.0, hp, hp + 0.05, 48.0, 50.6))
    for x in (-0.8, 1.2, 3.2):
        dark.join(Solid.block(x - 0.08, x + 0.08, hp + 0.05, hp + 0.1, 48.3, 50.3))
        bright.join(Solid.block(x - 0.3, x + 0.3, hp + 0.05, hp + 0.35, 49.1, 49.5, chamfer=0.05))
    rp = face - 0.4
    dark.join(Solid.block(-2.8, 3.8, rp, rp + 0.12, 44.6, 47.2))
    bright.join(Solid.block(-1.2, 2.2, rp + 0.12, rp + 0.18, 45.6, 46.4))
    for x in (-2.0, 3.0):
        dark.join(ycyl(0.35, rp + 0.12, rp + 0.6, x, 45.9, 14))
    body.join(glove)
    body.join(dark, material=1)
    return body.join(bright, material=2)


# --------------------------------------------------------------------------- build


def build(b, L):
    b.assembly("body")
    b.part("body.cab", cab_shell(L), material=["paint_dark_spruce", "rubber_black", "zinc_plated"])
    placements = []
    for name, point, grip in mount_seats(L):
        nominal, length = CAB_BOLT[name]
        placements.append((point, (0.0, 0.0, 1.0), kit.bolt_nut_mesh(nominal, length, grip, head="washer")))
    b.fasteners("body.cab.mount_bolt", "Cab mount bolt and nut", placements[0][2], placements)

    mats = ["paint_dark_spruce", "glass", "interior_beige", "steel_machined", "plastic_black"]
    left = door(L)
    ax, ay = HINGE_AXIS
    zc = sum(HINGE_Z) / 2.0
    b.part("body.door_lh", left, origin=(ax, ay, zc), material=mats)
    b.part("body.door_rh", mirrored(left), origin=(-ax, ay, zc), material=mats)
    screw = fasteners.bolt_mesh(*DRAWN["door_hinge_screw"], head="washer", finish="zinc_plated")
    for name, sx, word in (("lh", 1.0, "Left"), ("rh", -1.0, "Right")):
        b.fasteners(f"body.door_{name}.hinge_screw", f"{word} door hinge to pillar screw", screw, [((sx * x, y, z), (0.0, 1.0, 0.0)) for x, y, z in hinge_screw_seats(L)])

    b.part("body.windshield", windshield(L), material=["glass", "steel_machined"])
    b.part("body.rear_window", rear_window(L), material=["glass", "rubber_black"])
    b.part("body.seat", seat(L), material=["interior_beige", "paint_chassis_black", "steel_machined"])
    b.fasteners("body.seat.track_bolt", "Seat track to floor bolt", fasteners.bolt_mesh(*DRAWN["seat_track_bolt"], head="washer"), [(p, (0.0, 0.0, 1.0)) for p in track_bolt_seats(L)])
    b.part("body.floor_mat", floor_mat(L), material=["rubber_black"])
    b.part("body.dash", dash(L), material=["interior_beige", "plastic_black", "steel_machined"])
