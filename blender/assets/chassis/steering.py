"""Steering: the integral power steering gear on the inside of the left frame rail, its Pitman arm, the flex
coupling and the intermediate shaft up to the column, the column through the dash panel to the wheel, and the
pressure and return hoses from the pump.

Published: the Pitman arm's length (5.75 in centre to centre), the input shaft
(0.75 in) and the sector shaft (1.31 in) of the replacement gears, and three
bolts holding the gear to the frame. The gear's place follows the front axle
model (the Pitman arm's eye sits on the drag link's stud) and the frame's three
bolt sleeves. Every other size, the column's angle and the wheel are estimates
(``DRAWN``).

Origins for animation: the gear, the Pitman arm and the nut on the sector
shaft's axis; the flex coupling and the intermediate shaft's lower joint on the
input shaft's axis; the column and the wheel on the column's axis, the wheel
with its own +Z along it.
"""

import math

from mathutils import Matrix, Vector

from f150 import fasteners
from f150.shapes import cyl_between, xcyl, xprism, ycyl, zprism
from f150.solid import Solid, lugs, rrect

from ..engine import ports
from . import brakes, plumbing

DRAWN = {
    "column_angle": 32.0,  # degrees above level
    "wheel_diameter": 16.0,
    "wheel_reach": 27.5,  # from the dash panel to the wheel's rim, along the column
    "column_od": 2.0,
    "intermediate_shaft_od": 0.8,
    "piston_housing_od": 3.6,
    "pressure_hose_od": 0.75,
    "return_hose_od": 0.66,
    "gear_bolt": "7/16",
    "pitman_nut": "3/4",
    "coupling_bolt": "3/8",
    "column_bolt": "7/16",
    "support_bolt": "5/16",
    "wheel_nut": "1/2",
}

SECTOR_R = 1.31 / 2.0  # published (spec dim steering.gear.sector_diameter)
INPUT_R = 0.75 / 2.0  # published (steering.gear.input_diameter)
RACK_OFFSET = 2.0  # piston bore axis inboard of the sector axis
EYE_Z = (17.79, 18.69)  # the Pitman arm's eye: its top carries the drag link stud's nut (front axle model)
HUB_Z = (18.3, 19.9)  # the Pitman arm's hub on the sector shaft
COUPLING_Y = (-6.25, -4.8)
SUPPORT_BOLT_Z = 44.4  # the column support bracket's two bolts in the pedal support's rear plate


# ---- the gear and where it sits ---------------------------------------------------------------------------------

def sector(L):
    return L.sector.x, L.sector.y


def bore_axis(L):
    """Piston bore and input shaft axis (x, z): parallel to the truck, inboard of the sector."""
    sx, _sy = sector(L)
    return sx - RACK_OFFSET, 24.6


def gear(L):
    """Gear housing with its sector shaft and input shaft, drawn in place."""
    sx, sy = sector(L)
    bx, bz = bore_axis(L)
    _xo, xi, _zb, _zt = L.rail(sy)
    face = xi - 0.01
    r = DRAWN["piston_housing_od"] / 2.0
    y_front, y_valve, y_end = sy - 4.55, sy + 4.05, sy + 6.25
    body = ycyl(r, y_front, y_valve, bx, bz, 32)
    body = body.fuse(
        Solid.cyl(2.0, 22.0, 26.9, 32).move(sx, sy, 0.0),  # sector housing
        ycyl(r - 0.15, y_valve - 0.05, y_end, bx, bz, 32),  # valve housing
        xprism(lugs([(y, z, 0.72) for y, z in L.gear_bolts] + [(sy, 24.3, 1.9)], 0.45, 8), sx, face),  # mounting pad
    )
    body = body.common(Solid.block(bx - r - 1.0, face, y_front - 1.0, y_end + 1.0, 15.0, 30.0))
    body.join(
        ycyl(r - 0.25, y_front - 0.3, y_front, bx, bz, 32, chamfer=0.06),  # end plug
        Solid.cyl(2.25, 26.9, 27.3, 32, chamfer=0.05).move(sx, sy, 0.0),  # sector cover
        Solid.cyl(0.25, 27.3, 27.85, 10).move(sx, sy, 0.0),  # lash adjuster screw
        fasteners._crowned_hex(0.5625, 27.3, 27.6).move(sx, sy, 0.0),  # its lock nut
        Solid.cyl(1.25, 20.3, 22.05, 28).move(sx, sy, 0.0),  # sector shaft seal bore
        ycyl(0.75, y_end, y_end + 0.3, bx, bz, 20),  # input seal
    )
    for px in pressure_ports(L):
        body.join(Solid.cyl(0.4, bz, bz + r + 0.25, 16).move(px[0], px[1], 0.0))
    body.cut(*[Solid.cyl(0.19, bz + r - 0.2, bz + r + 0.4, 10).move(px[0], px[1], 0.0) for px in pressure_ports(L)])
    body.cut(*[xcyl(0.235, face - 1.2, face + 0.1, y, z, 10) for y, z in L.gear_bolts])  # tapped holes
    shafts = Solid.cyl(SECTOR_R, HUB_Z[1], 20.35, 24).move(sx, sy, 0.0)  # sector shaft, below the housing
    shafts.join(
        Solid.cyl(SECTOR_R - 0.05, HUB_Z[0], HUB_Z[1], 24).move(sx, sy, 0.0),  # its splines, in the arm's hub
        Solid.cyl(0.36, HUB_Z[0] - 0.9, HUB_Z[0], 16).move(sx, sy, 0.0),  # threaded end for the nut
        ycyl(INPUT_R, y_end + 0.3, COUPLING_Y[0] - 0.05, bx, bz, 20),  # input shaft
    )
    return body.join(shafts, material=1)


def gear_top(L):
    return bore_axis(L)[1] + DRAWN["piston_housing_od"] / 2.0 + 0.25


def pressure_ports(L):
    """(x, y) of the two ports on top of the valve housing: pressure outboard, return inboard."""
    bx, _bz = bore_axis(L)
    _sx, sy = sector(L)
    y = sy + 5.15
    return [(bx + 0.6, y), (bx - 0.6, y)]


def gear_bolt_points(L):
    """Bolts from outside the rail through its sleeves into the gear: heads on the web's outer face."""
    out = []
    for y, z in L.gear_bolts:
        xo, _xi, _zb, _zt = L.rail(y)
        out.append(((xo + 0.06, y, z), (1.0, 0.0, 0.0)))
    return out


def gear_bolt_length(L):
    sy = sector(L)[1]
    xo, xi, _zb, _zt = L.rail(sy)
    return round((xo + 0.06) - (xi - 0.9), 2)


def pitman_arm(L):
    """Forged arm from the sector shaft's splines back to the eye on the drag link's stud."""
    sx, sy = sector(L)
    length = L.pitman_stud.y - sy
    hub_c = (HUB_Z[0] + HUB_Z[1]) / 2.0
    eye_c = (EYE_Z[0] + EYE_Z[1]) / 2.0
    drop = math.atan2(hub_c - eye_c, length)
    outline = [(-0.8, 0.6), (0.8, 0.6), (0.6, length - 0.3), (-0.6, length - 0.3)]
    arm = zprism(outline, -0.42, 0.42).rot("x", -math.degrees(drop)).move(sx, sy, hub_c)
    hub = Solid.cyl(1.15, HUB_Z[0], HUB_Z[1], 28, chamfer=0.08).move(sx, sy, 0.0)
    eye = Solid.cyl(0.8, EYE_Z[0], EYE_Z[1], 24, chamfer=0.06).move(sx, sy + length, 0.0)
    solid = hub.fuse(arm, eye)
    solid.cut(
        Solid.cyl(SECTOR_R - 0.05, HUB_Z[0] - 0.1, HUB_Z[1] + 0.1, 24).move(sx, sy, 0.0),
        Solid.cyl(0.42, EYE_Z[0] - 0.1, EYE_Z[1] + 0.1, 16, top_radius=0.34).move(sx, sy + length, 0.0),  # tapered stud bore
    )
    return solid


# ---- flex coupling and intermediate shaft -------------------------------------------------------------------------

def flex_coupling(L):
    """Rag joint: a clamp yoke on the gear's input shaft, a rubber disc between two flanges."""
    bx, bz = bore_axis(L)
    y0, y1 = COUPLING_Y
    rubber = ycyl(1.6, y0 + 0.5, y0 + 1.05, bx, bz, 28, chamfer=0.08)
    steel = ycyl(0.72, y0 - 0.75, y0, bx, bz, 20)  # clamp collar on the input shaft
    steel.join(Solid.block(bx - 0.72, bx + 0.72, y0 - 0.72, y0 - 0.08, bz + 0.3, bz + 1.0, chamfer=0.04))  # pinch lug
    steel = steel.cut(
        ycyl(INPUT_R + 0.01, y0 - 0.9, y0 + 0.1, bx, bz, 20),
        Solid.block(bx - 0.05, bx + 0.05, y0 - 0.8, y0 + 0.05, bz, bz + 1.1),  # the clamp's slit
        xcyl(0.2, bx - 0.9, bx + 0.9, y0 - 0.4, bz + 0.68, 10),  # bolt hole
    )
    flange_outline = lugs([(1.1, 0.0, 0.45), (-1.1, 0.0, 0.45), (0.0, 0.0, 0.9)], 0.3, 8)
    flange = Solid.prism(flange_outline, 0.0, 0.16).rot("x", -90)
    lower = flange.copy().move(bx, y0 + 0.34, bz)
    upper = flange.copy().rot("y", 90.0).move(bx, y0 + 1.21, bz)
    steel.join(ycyl(0.7, y0, y0 + 0.5, bx, bz, 20), lower, upper, ycyl(0.62, y0 + 1.05, y1, bx, bz, 20))
    return rubber.join(steel, material=1)


def coupling_bolt_point(L):
    bx, bz = bore_axis(L)
    y0 = COUPLING_Y[0]
    return [((bx + 0.72, y0 - 0.4, bz + 0.68), (1.0, 0.0, 0.0))]


def column_axis():
    a = math.radians(DRAWN["column_angle"])
    return Vector((0.0, math.cos(a), math.sin(a)))


def joint_centre(L):
    """The column's lower universal joint, ahead of the dash panel."""
    return L.column_dash - column_axis() * 3.0


def intermediate_shaft(L):
    """Pot joint behind the flex coupling, the shaft, and the universal joint whose yoke clamps the column's shaft."""
    bx, bz = bore_axis(L)
    y1 = COUPLING_Y[1]
    pot_c = Vector((bx, y1 + 0.85, bz))
    j = joint_centre(L)
    a = column_axis()
    r = DRAWN["intermediate_shaft_od"] / 2.0
    pot = ycyl(0.95, y1, y1 + 1.5, bx, bz, 28, chamfer=0.1)
    pot.join(ycyl(0.55, y1, y1 + 0.1, bx, bz, 20))
    d = (j - pot_c).normalized()
    boot = Solid.revolve([(0.0, 0.0), (0.9, 0.0), (0.8, 0.5), (0.55, 0.8), (0.6, 1.1), (0.45, 1.4), (r + 0.05, 1.8), (0.0, 1.8)], 24)
    boot.aim(d, pot_c + d * 0.6)
    shaft = cyl_between(pot_c + d * 2.0, j - d * 0.9, r, 16)
    # universal joint: lower yoke on the shaft, the cross, and the upper yoke with its clamp on the column's shaft
    lower = cyl_between(j - d * 1.25, j - d * 0.75, 0.55, 18)
    lower.join(*[cyl_between(j - d * 0.8 + side, j + side * 1.0, 0.16, 8) for side in (Vector((0.5, 0.0, 0.0)), Vector((-0.5, 0.0, 0.0)))])
    cross = Solid.sphere(0.3, 12, 6).move(*j)
    side_up = a.cross(Vector((1.0, 0.0, 0.0))).normalized()
    upper = cyl_between(j + a * 0.75, j + a * 1.75, 0.62, 18)
    upper.join(*[cyl_between(j + a * 0.8 + side_up * s * 0.5, j + side_up * s * 0.5, 0.16, 8) for s in (1.0, -1.0)])
    # pinch lug on the clamp's under side (local +Y), the bolt across it
    lug = Solid.block(-0.7, 0.7, 0.4, 1.05, -0.32, 0.32, chamfer=0.04)
    m = _column_matrix(L, j)
    upper.join(lug.transform(m @ Matrix.Translation((0.0, 0.0, 1.25))))
    upper.cut(
        cyl_between(j + a * 0.7, j + a * 1.9, 0.41, 16),
        Solid.block(-0.05, 0.05, 0.2, 1.2, -0.6, 0.6).transform(m @ Matrix.Translation((0.0, 0.0, 1.25))),  # the clamp's slit
        xcyl(0.2, -0.9, 0.9, 0.0, 0.0, 10).transform(m @ Matrix.Translation((0.0, 0.72, 1.25))),  # bolt hole
    )
    return pot.join(boot, shaft, lower, cross, upper, material=0)


def column_bolt_point(L):
    j = joint_centre(L)
    m = _column_matrix(L, j)
    p = m @ Vector((0.7, 0.72, 1.25))
    return [(tuple(p), (1.0, 0.0, 0.0))]


# ---- column and wheel -----------------------------------------------------------------------------------------------

def _column_matrix(L, origin):
    """Local frame on the column: +Z up the column toward the driver, +X the truck's left, -Y the top of the wheel."""
    a = column_axis()
    x = Vector((1.0, 0.0, 0.0))
    y = a.cross(x)
    m = Matrix((x, y, a)).transposed().to_4x4()
    m.translation = Vector(origin)
    return m


def column(L):
    """Jacket from the dash panel up to the wheel, with the shroud, the turn signal lever, the ignition lock and
    the support bracket that bolts to the pedal support. Drawn on the column's own axis (local frame)."""
    r = DRAWN["column_od"] / 2.0
    reach = DRAWN["wheel_reach"]
    jacket = Solid.cyl(r, 0.0, reach - 3.6, 28)
    jacket.join(Solid.cyl(1.35, 0.95, 1.2, 28, chamfer=0.05))  # collar behind the dash panel opening
    shaft = Solid.cyl(0.4, -3.0, 0.0, 16)  # lower shaft, out to the universal joint
    shaft.join(Solid.cyl(0.4, reach - 3.6, reach - 1.95, 16), Solid.cyl(0.25, reach - 1.95, reach - 0.45, 12))
    shroud = Solid.rbox(3.3, 3.2, 5.6, 1.2, rt=0.6, rb=0.3, steps=3).move(0.0, 0.0, reach - 8.6)
    shroud.join(Solid.cyl(1.35, reach - 3.0, reach - 2.4, 28, chamfer=0.1))
    lever = cyl_between((1.5, -0.2, reach - 4.2), (7.2, -1.0, reach - 4.9), 0.17, 10, top_radius=0.12)
    lever.join(cyl_between((7.0, -0.97, reach - 4.88), (8.4, -1.15, reach - 5.05), 0.24, 12, chamfer=0.08))
    lock = cyl_between((-1.5, 0.3, reach - 6.5), (-2.15, 0.3, reach - 6.5), 0.5, 16, chamfer=0.06)
    shroud.join(lever, lock)
    solid = jacket.join(shaft, material=1)
    solid.join(shroud, material=2)
    return solid


def support_bracket(L):
    """Bracket from the column to the pedal support's rear plate, in the truck's frame."""
    d = L.column_dash
    a = column_axis()
    y_plate = brakes.SUPPORT_TAIL_Y + 0.12
    s = (y_plate - d.y) / a.y
    top = d.z + s * a.z + DRAWN["column_od"] / 2.0 / a.y
    zb = SUPPORT_BOLT_Z
    plate = Solid.block(12.4, 16.6, y_plate, y_plate + 0.12, top - 0.6, brakes.SUPPORT_TOP - 0.2, chamfer=0.03)
    plate.cut(*[ycyl(0.18, y_plate - 0.1, y_plate + 0.3, x, zb, 10) for x in (13.0, 16.0)])
    band = Solid.tube(DRAWN["column_od"] / 2.0 + 0.12, DRAWN["column_od"] / 2.0, s - 0.9, s + 0.3, 28).transform(_column_matrix(L, d))
    return plate.join(band)


def support_bolt_points():
    y = brakes.SUPPORT_TAIL_Y + 0.24
    return [((x, y, SUPPORT_BOLT_Z), (0.0, 1.0, 0.0)) for x in (13.0, 16.0)]


def wheel():
    """Two-spoke wheel round its own origin: the rim in z = 0, the hub recessed toward the column (-Z)."""
    rim_r = DRAWN["wheel_diameter"] / 2.0 - 0.45
    rim = Solid.torus(rim_r, 0.45, 48, 10)
    hub = Solid.cyl(1.25, -1.9, -0.95, 24, chamfer=0.1)
    hub.cut(Solid.cyl(0.26, -2.0, -0.85, 12))
    spokes = []
    for sx in (1.0, -1.0):
        ang = math.radians(20.0)
        end = Vector((sx * rim_r * math.cos(ang), rim_r * math.sin(ang), 0.0))
        start = Vector((sx * 1.0, 0.25, -1.3))
        spokes.append(Solid.sweep(rrect(1.5, 0.32, 0.14, 3), [tuple(start), tuple(start + (end - start) * 0.5 + Vector((0.0, 0.0, 0.15))), tuple(end)]))
    return rim.join(hub, *spokes)


def horn_pad():
    pad = Solid.rbox(4.4, 3.0, 0.75, 1.0, rt=0.3, rb=0.1, steps=3).move(0.0, 0.2, -0.85)
    return pad


def wheel_centre(L):
    return L.column_dash + column_axis() * DRAWN["wheel_reach"]


# ---- hoses --------------------------------------------------------------------------------------------------------

def _hose_with_ends(points, radius, bend, steel_ends, sockets=(), segments=14):
    """Rubber hose along ``points`` with crimped steel tube ends: ``steel_ends`` gives how far from each end
    (start, end) the steel runs (0 for a plain rubber end)."""
    path = [Vector(p) for p in plumbing.run(points, bend, 5)]
    lengths = [0.0]
    for p0, p1 in zip(path, path[1:]):
        lengths.append(lengths[-1] + (p1 - p0).length)
    total = lengths[-1]

    def cut_at(dist):
        for i in range(1, len(path)):
            if lengths[i] >= dist:
                t = (dist - lengths[i - 1]) / max(lengths[i] - lengths[i - 1], 1e-9)
                return i, path[i - 1].lerp(path[i], t)
        return len(path) - 1, path[-1]

    a, b = steel_ends
    ia, pa = cut_at(a)
    ib, pb = cut_at(total - b)
    rubber_path = [pa] + path[ia:ib] + [pb]
    rubber = Solid.pipe([tuple(p) for p in rubber_path], radius, segments)
    if sockets:
        rubber = plumbing.hose([tuple(p) for p in rubber_path], radius, 0.0001, sockets, segments, steps=1)
    steel = []
    for lo, hi, ferrule_at in ((0.0, a, pa), (total - b, total, pb)):
        if hi - lo <= 0.0:
            continue
        i0, q0 = cut_at(lo)
        i1, q1 = cut_at(hi)
        seg = [q0] + path[i0:i1] + [q1]
        steel.append(Solid.pipe([tuple(p) for p in seg], 0.19, 10))
        i, _q = cut_at(min(max(lo, hi - 0.01) if lo > 0 else hi, total))
        tangent = (path[min(i, len(path) - 1)] - path[max(i - 1, 0)]).normalized()
        steel.append(cyl_between(ferrule_at - tangent * 0.45, ferrule_at + tangent * 0.45, radius + 0.06, segments))
    return rubber.join(*steel, material=1)


def pressure_hose(L):
    E = L.E
    p, d = ports.ps_pressure(E)
    p, d = L.eng(p), L.eng_dir(d)
    gx, gy = pressure_ports(L)[0]
    top = gear_top(L)
    # rearward off the outlet, up and out behind the pump, then forward along the outside of the pump and down to
    # the gear (the fuel line comes up to the engine's fuel pump below and behind this)
    pts = [
        p,
        p + d * 0.9,
        (6.3, p.y + 1.4, p.z + 0.4),
        (8.8, -0.6, 32.2),
        (10.8, -3.0, 30.4),
        (gx, -5.5, 29.0),
        (gx, gy + 0.4, 28.6),
        (gx, gy, top),
    ]
    return _hose_with_ends(pts, DRAWN["pressure_hose_od"] / 2.0, 0.8, (1.7, 1.6))


def return_hose(L):
    E = L.E
    q, d = ports.ps_return(E)
    q, d = L.eng(q), L.eng_dir(d)
    gx, gy = pressure_ports(L)[1]
    top = gear_top(L)
    r = DRAWN["return_hose_od"] / 2.0
    pts = [
        plumbing.onto(q, d, 0.55),
        q,
        plumbing.off(q, d, 0.8),
        (9.4, -5.4, 29.4),
        (gx, -7.0, 28.9),
        (gx, gy, 28.9),
        (gx, gy, top),
    ]
    return _hose_with_ends(pts, r, 0.7, (0.0, 1.6), sockets=[(q, d, 0.26, 0.55)])


def hose_fastener_points(L):
    E = L.E
    p, d = ports.ps_pressure(E)
    q, qd = ports.ps_return(E)
    q, qd = L.eng(q), L.eng_dir(qd)
    top = gear_top(L)
    (px, py), (rx, ry) = pressure_ports(L)
    return {
        "pressure_gear": [((px, py, top), (0.0, 0.0, 1.0))],
        "pressure_pump": [(tuple(L.eng(p)), tuple(L.eng_dir(d)))],
        "return_gear": [((rx, ry, top), (0.0, 0.0, 1.0))],
        "return_clamp": [(tuple(q - qd * 0.3), tuple(qd))],
    }


# ---- build --------------------------------------------------------------------------------------------------------

def build(b, L):
    b.assembly("steering")
    sx, sy = sector(L)
    bx, bz = bore_axis(L)
    b.part("steering.gear", gear(L), origin=(sx, sy, bz), material=["cast_iron", "steel_machined"])
    bolt = fasteners.bolt_mesh(DRAWN["gear_bolt"], gear_bolt_length(L), head="hex")
    b.fasteners("steering.gear.bolt", "Steering gear bolt", bolt, gear_bolt_points(L))

    b.part("steering.pitman_arm", pitman_arm(L), origin=(sx, sy, (HUB_Z[0] + HUB_Z[1]) / 2.0))
    nut = fasteners.nut_mesh(DRAWN["pitman_nut"], style="lock")
    b.fasteners("steering.pitman_arm.nut", "Pitman arm nut", nut, [((sx, sy, HUB_Z[0]), (0.0, 0.0, -1.0))])

    b.part("steering.flex_coupling", flex_coupling(L), origin=(bx, COUPLING_Y[0], bz), material=["rubber_black", "steel_machined"])
    cbolt = fasteners.bolt_mesh(DRAWN["coupling_bolt"], 1.75, head="hex")
    b.fasteners("steering.flex_coupling.bolt", "Flex coupling clamp bolt", cbolt, coupling_bolt_point(L))

    b.part("steering.intermediate_shaft", intermediate_shaft(L), origin=(bx, COUPLING_Y[1] + 0.85, bz), material=["steel_machined", "rubber_black"])
    jbolt = fasteners.bolt_mesh(DRAWN["column_bolt"], 1.9, head="hex")
    b.fasteners("steering.intermediate_shaft.column_bolt", "Intermediate shaft to column bolt", jbolt, column_bolt_point(L))

    d = L.column_dash
    a = column_axis()
    col = column(L)
    m = _column_matrix(L, d)
    col.join(support_bracket(L).transform(m.inverted()), material=1)
    b.part("steering.column", col, at=tuple(d), aim=tuple(a), material=["paint_chassis_black", "steel_machined", "plastic_black"])
    sbolt = fasteners.bolt_mesh(DRAWN["support_bolt"], 1.0, head="flange")
    b.fasteners("steering.column.support_bolt", "Column support bracket bolt", sbolt, support_bolt_points())

    w = wheel_centre(L)
    b.part("steering.wheel", wheel(), at=tuple(w), aim=tuple(a))
    wnut = fasteners.nut_mesh(DRAWN["wheel_nut"], style="hex")
    hub_top = w + a * (-0.95)
    b.fasteners("steering.wheel.nut", "Steering wheel nut", wnut, [(tuple(hub_top), tuple(a))])
    b.part("steering.horn_pad", horn_pad().move(0.0, 0.0, 0.62), at=tuple(w), aim=tuple(a))

    b.part("steering.pressure_hose", pressure_hose(L), material=["rubber_black", "steel_machined"])
    b.part("steering.return_hose", return_hose(L), material=["rubber_black", "steel_machined"])
    pts = hose_fastener_points(L)
    big = plumbing.tube_nut_mesh(0.375, 0.6875)
    small = plumbing.tube_nut_mesh(0.3125, 0.625)
    b.fasteners("steering.pressure_hose.gear_nut", "Pressure hose nut at the gear", big, pts["pressure_gear"])
    b.fasteners("steering.pressure_hose.pump_nut", "Pressure hose nut at the pump", big, pts["pressure_pump"])
    b.fasteners("steering.return_hose.gear_nut", "Return hose nut at the gear", small, pts["return_gear"])
    clamp = plumbing.clamp_mesh(DRAWN["return_hose_od"])
    b.fasteners("steering.return_hose.clamp", "Return hose clamp at the pump", clamp, pts["return_clamp"])
