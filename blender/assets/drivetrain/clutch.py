"""Clutch: housing, disc, pressure plate, release bearing and lever, and the hydraulic control."""

import math

from mathutils import Matrix, Vector

from f150 import fasteners
from f150.shapes import xcyl, ycyl, yprism, yrevolve, ytube
from f150.solid import Solid, fillet_path

from ..common import gears, kit

TAU = math.tau

# Sizes the sources do not print, drawn like this (see docs/VEHICLE_SPEC.md).
DRAWN = {
    "master_nut": "5/16",
}

BELL_R = 7.75  # outside radius round the flywheel
BELL_INNER_R = 7.40
WINDOW = (0.75, 0.85)  # half-size of the release lever's window, along Y and Z
STARTER_R = 2.0  # pocket for the starter's nose
SLAVE_R = 0.62
SLAVE_LEN = 2.7
FINGERS = 18


def _bell_profile(y):
    """Outside radius of the housing at station y."""
    if y <= 2.6:
        return BELL_R
    return BELL_R + (6.25 - BELL_R) * min((y - 2.6) / 2.9, 1.0)


def slave_axis(L):
    """(x, z) of the slave cylinder, and the stations of its body."""
    y1 = L.lever_y - 1.05
    return L.slave_x, 0.0, y1 - SLAVE_LEN, y1


def housing(L):
    d = L.bell_depth
    wall = L.bell_wall
    sx, sz = L.starter_xz
    body = yrevolve(
        [(7.95, 0.0), (7.95, 0.45), (BELL_R, 0.45), (BELL_R, 2.6), (6.25, 5.5), (6.25, d), (L.index_r + 0.004, d), (L.index_r + 0.004, d - wall), (5.85, d - wall), (5.85, 5.4), (BELL_INNER_R, 2.5), (BELL_INNER_R, 0.0)],
        segments=64,
        closed=True,
    )
    ax, az, ay0, ay1 = slave_axis(L)
    lugs_ = [Solid.block(7.3, ax + 0.75, y - 0.16, y + 0.16, az - 0.85, az + 0.85, chamfer=0.05) for y in (ay0 + 0.45, ay1 - 0.45)]
    body.fuse(ycyl(STARTER_R + 0.35, 0.0, 2.45, sx, sz, 32, chamfer=0.15), *lugs_)
    cuts = [
        # inside the round part, so that the starter pocket and the lugs do not reach in
        yrevolve([(BELL_INNER_R, -0.1), (BELL_INNER_R, 2.5), (6.6, 3.9)], segments=64),
        ycyl(STARTER_R, -0.1, 2.1, sx, sz, 32),
        # the release lever's window in the left side
        Solid.block(5.2, 9.0, L.lever_y - WINDOW[0], L.lever_y + WINDOW[0], -WINDOW[1], WINDOW[1]),
        ycyl(SLAVE_R + 0.04, ay0 - 0.5, ay1 + 0.5, ax, az, 24),
        Solid.block(ax, ax + 2.0, ay0 - 0.5, ay1 + 0.5, az - SLAVE_R - 0.04, az + SLAVE_R + 0.04),
        ycyl(0.20, d - wall - 0.1, d - 0.1, L.pivot_x, 0.0, 12),
    ]
    return body.cut(*cuts)


def dust_shield(L):
    """Ford's "clutch housing dust shield": the rubber boot that closes the release lever's window."""
    y0, y1 = L.lever_y - WINDOW[0] - 0.3, L.lever_y + WINDOW[0] + 0.3
    t = 0.09
    shell = yrevolve([(_bell_profile(y0), y0), (_bell_profile(y1), y1), (_bell_profile(y1) + t, y1), (_bell_profile(y0) + t, y0)], segments=64, closed=True)
    patch = shell.common(Solid.block(3.0, 9.0, y0 - 0.1, y1 + 0.1, -WINDOW[1] - 0.3, WINDOW[1] + 0.3))
    x = _bell_profile(L.lever_y)
    lip = Solid.block(x - 0.25, x + 0.55, L.lever_y - 0.22, L.lever_y + 0.22, -0.80, 0.80, chamfer=0.06)
    patch.fuse(lip)
    return patch.cut(Solid.block(x - 2.0, x + 1.0, L.lever_y - 0.085, L.lever_y + 0.085, -0.66, 0.66))


def pressure_plate(L):
    """Pressure plate, its stamped cover and the diaphragm spring."""
    f = L.fw_face
    y0, y1 = L.pp_ring_y
    back = L.pp_cover_y
    ring = yrevolve([(3.05, y0), (5.05, y0), (5.05, y1), (4.7, y1 + 0.12), (4.3, y1 + 0.12), (4.3, y1), (3.05, y1)], segments=48, closed=True)
    t = 0.10
    cover = yrevolve(
        [(6.55, f), (6.55, f + t), (5.65, f + t), (5.45, back - 0.25), (5.15, back), (2.95, back), (2.95, back - t), (5.10, back - t), (5.33, back - 0.30), (5.52, f)],
        segments=48,
        closed=True,
    )
    spring = yrevolve([(4.75, y1 + 0.14), (4.75, y1 + 0.22), (1.05, L.finger_y - 0.01), (1.05, L.finger_y - 0.09)], segments=48, closed=True)
    slots = []
    for i in range(FINGERS):
        a = math.degrees(TAU * (i + 0.5) / FINGERS)
        slots.append(Solid.block(0.9, 3.7, 0.0, 6.0, -0.045, 0.045).rot("y", a))
    spring.cut(*slots)
    return ring.join(cover, material=1).join(spring, material=1)


def disc(L):
    y0, y1 = L.disc_y
    mid = (y0 + y1) / 2.0
    facing = ytube(L.disc_r, L.disc_inner_r, y0, y0 + L.facing_t, segments=48).join(ytube(L.disc_r, L.disc_inner_r, y1 - L.facing_t, y1, segments=48))
    plate = ytube(L.disc_r - 0.05, 1.0, mid - 0.03, mid + 0.03, segments=48)
    h0, h1 = L.hub_y
    hub = ytube(1.02, 0.3, h0, h1, segments=32)
    hub.cut(gears.spline(2.0 * L.spline_r + 0.012, h1 - h0 + 0.4, L.input_splines, depth=0.10).rot("x", -90).move(0.0, h0 - 0.2, 0.0))
    steel = plate.join(hub, ytube(2.75, 1.55, mid - 0.09, mid + 0.09, segments=40))
    for i in range(6):
        a = TAU * i / 6
        spring = Solid.cyl(0.26, -0.42, 0.42, 10).rot("x", 90).rot("y", math.degrees(a)).move(2.1 * math.sin(a), mid, 2.1 * math.cos(a))
        steel.join(spring)
    return facing.join(steel, material=1)


def release_bearing(L):
    y = L.finger_y
    bore = L.release_bore / 2.0
    hub = yrevolve([(bore, y + 0.05), (1.0, y + 0.05), (1.0, L.lever_y - 0.17), (1.38, L.lever_y - 0.17), (1.38, L.lever_y - 0.07), (1.0, L.lever_y - 0.07), (1.0, L.lever_y + 0.30), (bore, L.lever_y + 0.30)], segments=36, closed=True)
    bearing = yrevolve([(1.02, y + 0.03), (1.25, y), (1.50, y), (1.62, y + 0.10), (1.62, y + 0.62), (1.02, y + 0.62)], segments=36, closed=True)
    return hub.join(bearing)


def release_lever(L):
    """Stamped lever: a fork round the bearing hub, a socket on the pivot stud, and the end the slave cylinder pushes."""
    y = L.lever_y
    t = 0.12
    px = L.pivot_x
    ex = L.lever_end[0]
    outline = [(-1.25, 1.15), (0.6, 1.25), (px, 0.95), (ex - 0.3, 0.42), (ex + 0.25, 0.42), (ex + 0.25, -0.42), (ex - 0.3, -0.42), (px, -0.95), (0.6, -1.25), (-1.25, -1.15)]
    plate = yprism(outline, y - t / 2.0, y + t / 2.0)
    plate.cut(
        ycyl(1.04, y - 1.0, y + 1.0, 0.0, 0.0, 28),
        Solid.block(-2.0, 0.0, y - 1.0, y + 1.0, -1.04, 1.04),
    )
    rib = yprism([(px - 0.6, 0.0), (px, 0.42), (ex - 0.6, 0.2), (ex - 0.6, -0.2), (px, -0.42)], y + t / 2.0 - 0.01, y + t / 2.0 + 0.10)
    return plate.join(rib)


def pivot_stud(L):
    y = L.lever_y + 0.06 + 0.10
    d = L.bell_depth - L.bell_wall
    ball = Solid.sphere(0.30, 16, 10).scale(1.0, 0.6, 1.0).move(L.pivot_x, y + 0.18, 0.0)
    stem = ycyl(0.20, y + 0.2, d + 0.35, L.pivot_x, 0.0, 14)
    hexn = fasteners._crowned_hex(0.625, 0.0, 0.28).rot("x", 90).move(L.pivot_x, d, 0.0)
    return ball.join(stem, hexn)


def slave(L):
    ax, az, y0, y1 = slave_axis(L)
    body = ycyl(SLAVE_R, y0, y1, ax, az, 24, chamfer=0.06)
    body.join(
        ycyl(0.30, y1, y1 + 0.45, ax, az, 16, top_radius=0.16),  # dust boot
        Solid.cyl(0.17, az + SLAVE_R - 0.05, az + SLAVE_R + 0.32, 12).move(ax, y0 + 1.15, 0.0),  # port for the tube
        Solid.cyl(0.11, az + SLAVE_R - 0.05, az + SLAVE_R + 0.40, 8).move(ax, y0 + 1.65, 0.0),  # bleed screw
    )
    rod = ycyl(0.11, y1 + 0.3, L.lever_y - 0.06, ax, az, 10)
    return body.join(rod, material=1)


def master_origin(L):
    return (L.master_xz[0], L.dash_y, L.master_xz[1])


def square_to_dash(L):
    """Matrix that turns a shape drawn square to this unit about the master's mounting point so it sits square on the dash."""
    o = Vector(master_origin(L))
    return Matrix.Translation(o) @ Matrix.Rotation(L.dash_tilt, 4, "X") @ Matrix.Translation(-o)


def master_stud_points(L):
    x, y, z = master_origin(L)
    return [(x + 1.25, z), (x - 1.25, z)]


def master(L):
    """Clutch master cylinder on the dash panel, with its reservoir and the pushrod to the pedal."""
    x, y, z = master_origin(L)
    ft = 0.25
    flange = yprism([(x - 1.75, z), (x - 1.25, z + 0.55), (x + 1.25, z + 0.55), (x + 1.75, z), (x + 1.25, z - 0.55), (x - 1.25, z - 0.55)], y - ft, y)
    body = ycyl(0.72, y - 4.4, y - ft + 0.02, x, z, 24, chamfer=0.08)
    neck = Solid.cyl(0.45, z + 0.6, z + 1.2, 16).move(x, y - 2.6, 0.0)
    tank = Solid.rbox(2.1, 2.4, 2.3, 0.4, rt=0.2).move(x, y - 2.6, z + 1.2)
    lid = Solid.cyl(0.85, z + 3.5, z + 3.85, 24, chamfer=0.06).move(x, y - 2.6, 0.0)
    plastic = flange.join(body, neck, tank, lid)
    rod = ycyl(0.13, y - 0.1, y + 4.4, x, z, 10)  # to the clutch pedal's arm
    studs = [ycyl(0.156, y - ft - 0.45, y + 0.2, sx, sz, 10) for sx, sz in master_stud_points(L)]
    return plastic.join(rod, *studs, material=1)


def tube(L):
    x, y, z = master_origin(L)
    ax, az, y0, _ = slave_axis(L)
    sq = square_to_dash(L)
    start = sq @ Vector((x, y - 4.0, z - 0.71))
    drop = sq @ Vector((x, y - 4.0, z - 1.6))
    path = fillet_path(
        [tuple(start), tuple(drop), (drop.x, drop.y, 6.0), (ax + 0.6, y0 + 1.15, 3.2), (ax, y0 + 1.15, 2.2), (ax, y0 + 1.15, az + SLAVE_R + 0.33)],
        1.0,
        6,
    )
    return Solid.pipe(path, 0.10, 8)


def build(b, L):
    b.part("trans.clutch.housing", housing(L), origin=(0.0, L.bell_depth / 2.0, 0.0))
    # The reference lists this part as stamped steel; Ford's figure shows it is the rubber boot.
    b.part("trans.clutch.dust_shield", dust_shield(L), origin=(_bell_profile(L.lever_y), L.lever_y, 0.0), material="rubber_black")
    b.part("trans.clutch.disc", disc(L), origin=(0.0, L.disc_y[0], 0.0), material=["friction_lining", "steel_machined"])
    b.part("trans.clutch.pressure_plate", pressure_plate(L), origin=(0.0, L.fw_face, 0.0), material=["cast_iron_machined", "steel_stamped"])
    b.part("trans.clutch.release_bearing", release_bearing(L), origin=(0.0, L.finger_y, 0.0))
    b.part("trans.clutch.release_lever", release_lever(L), origin=(L.pivot_x, L.lever_y, 0.0))
    b.part("trans.clutch.pivot_stud", pivot_stud(L), origin=(L.pivot_x, L.bell_depth - L.bell_wall, 0.0))
    ax, az, y0, y1 = slave_axis(L)
    b.part("trans.clutch.slave", slave(L), origin=(ax, (y0 + y1) / 2.0, az), material=["plastic_black", "steel_machined"])
    x, y, z = master_origin(L)
    sq = square_to_dash(L)
    b.part("trans.clutch.master", master(L).transform(sq), origin=(x, y, z), material=["plastic_black", "steel_machined"])
    nut = fasteners.nut_mesh(DRAWN["master_nut"], style="hex")
    out = sq.to_3x3() @ Vector((0.0, -1.0, 0.0))
    b.fasteners("trans.clutch.master.nut", "Master cylinder nut", nut, [(tuple(sq @ Vector((sx, y - 0.25, sz))), tuple(out)) for sx, sz in master_stud_points(L)])
    b.part("trans.clutch.tube", tube(L))
