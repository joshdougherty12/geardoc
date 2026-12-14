"""Brake hydraulics and the pedals: booster, master cylinder, combination valve, the steel lines from the valve to
the front hoses and the rear hose, the booster's vacuum hose, and the pedal support with the pedals.

The booster's diameter and the master cylinder's bore are makers' figures for
the replacement parts; the layout (booster on the dash panel ahead of the
driver, master cylinder on its front, the combination valve on a bracket at
the left frame rail below it, five lines at the valve) follows the Ford
manual's text and figures. Every other size and every route is an estimate.
"""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import cyl_between, xcyl, xprism, ycyl, yprism, yrevolve, zprism
from f150.solid import Solid, fillet_path

from ..engine import ports
from . import frame, plumbing

DRAWN = {
    "booster_depth": 4.2,  # the two shells together, front to back
    "line_od": 0.1875,  # brake line; sizes were not found
    "vacuum_hose_od": 0.8,
    "mc_stud": "3/8",
    "pedal_shaft": "1/2",
}

LINE_R = DRAWN["line_od"] / 2.0
SHEET = 0.19  # frame sheet (as frame.py)

# pedal support: its rear plate (which the column's support bracket bolts to) and its top, under the instrument panel
SUPPORT_TAIL_Y = 35.0
SUPPORT_TOP = 45.8

# combination valve body: centre, and its length (fore-aft), width and height
VALVE = Vector((15.75, 15.0, 29.15))
VALVE_SIZE = (3.6, 1.15, 1.5)


def booster_axis(L):
    return L.booster.x, L.booster.z


def booster_front(L):
    return L.booster.y - 0.05 - DRAWN["booster_depth"]


def booster(L):
    """Single-diaphragm booster: two pressed shells crimped together, the rear one against the dash panel."""
    r = L.spec.dim("brakes.booster.diameter") / 2.0
    y1 = L.booster.y - 0.05
    y0 = booster_front(L)
    ym = y1 - DRAWN["booster_depth"] * 0.48
    profile = [
        (0.0, y1),
        (1.6, y1),
        (1.9, y1 - 0.3),
        (r - 0.9, y1 - 0.42),
        (r - 0.25, y1 - 0.8),
        (r, y1 - 1.3),
        (r, ym + 0.12),
        (r + 0.16, ym + 0.06),
        (r + 0.16, ym - 0.06),
        (r, ym - 0.12),
        (r, y0 + 1.1),
        (r - 0.3, y0 + 0.55),
        (r - 1.2, y0 + 0.2),
        (2.4, y0 + 0.05),
        (1.7, y0),
        (0.0, y0),
    ]
    x, z = booster_axis(L)
    shell = yrevolve(profile, x, z, 48)
    # the check valve's grommet boss on the front shell
    cv, _d = check_valve_point(L)
    shell.join(ycyl(0.55, y0 + 0.05, y0 + 0.55, cv.x, cv.z, 16))
    return shell


def check_valve_point(L):
    """Where the check valve sits in its grommet on the front shell, and the way its nipple points."""
    x, z = booster_axis(L)
    return Vector((x - 2.9, booster_front(L) + 0.25, z + 2.4)), Vector((-0.35, -0.6, 0.72)).normalized()


def check_valve(L):
    """Check valve: a body in the grommet, angled up and inboard, with the hose nipple on its end. Local +Z out."""
    body = Solid.cyl(0.42, -0.25, 0.55, 16, chamfer=0.05)
    body.join(Solid.cyl(0.5, 0.2, 0.32, 16), Solid.cyl(0.2, 0.55, 1.35, 10), Solid.cyl(0.25, 1.0, 1.1, 10))
    return body


def mc_front(L):
    return booster_front(L) - 8.0


def master_cylinder(L):
    """Cast-iron master cylinder with two reservoirs under one cover held by a wire bail (material 1: cover and bail)."""
    x, z = booster_axis(L)
    yb = booster_front(L)
    yf = mc_front(L)
    flange = yprism([(x - 2.3, z + 0.65), (x + 2.3, z + 0.65), (x + 2.55, z), (x + 2.3, z - 0.65), (x - 2.3, z - 0.65), (x - 2.55, z)], yb - 0.55, yb)
    flange.cut(*[ycyl(0.21, yb - 0.7, yb + 0.1, x + s * 1.6, z, 10) for s in (-1.0, 1.0)])
    body = Solid.rbox(2.2, yb - 0.55 - yf, 2.4, 0.5, rb=0.4, steps=3).move(x, (yb - 0.55 + yf) / 2.0, z - 1.25)
    nose = ycyl(1.0, yf - 0.3, yf + 0.5, x, z - 0.05, 20, chamfer=0.15)
    reservoir = Solid.rbox(3.0, 6.6, 2.4, 0.45, rt=0.1, steps=3).move(x, (yb - 1.0 + yf + 0.6) / 2.0, z + 0.9)
    reservoir.join(Solid.block(x - 0.4, x + 0.4, yf + 0.5, yb - 0.55, z + 0.6, z + 1.2))  # the web between the two wells
    # outlets on the outboard (left) side: the front one feeds the rear brakes, the rear one the fronts
    bosses = [xcyl(0.36, x + 0.9, x + 1.45, y, z - 0.45, 16) for y, _ in mc_outlets(L)]
    iron = flange.join(body, nose, reservoir, *bosses)
    iron.cut(*[xcyl(0.12, x + 1.0, x + 1.5, y, z - 0.45, 10) for y, _ in mc_outlets(L)])
    ry0, ry1 = yf + 0.6, yb - 1.0
    cover = Solid.block(x - 1.6, x + 1.6, ry0 - 0.1, ry1 + 0.1, z + 3.3, z + 3.5, chamfer=0.05)
    cover.join(Solid.block(x - 1.2, x + 1.2, ry0 + 0.4, ry1 - 0.4, z + 3.5, z + 3.68, chamfer=0.05))
    bail = Solid.pipe(
        [(x - 1.62, (ry0 + ry1) / 2.0 - 1.4, z + 0.9), (x - 1.62, (ry0 + ry1) / 2.0 - 1.4, z + 3.75), (x + 1.62, (ry0 + ry1) / 2.0 - 1.4, z + 3.75), (x + 1.62, (ry0 + ry1) / 2.0 - 1.4, z + 0.9)],
        0.06,
        6,
    )
    bail.join(
        Solid.pipe(
            [(x - 1.62, (ry0 + ry1) / 2.0 + 1.4, z + 0.9), (x - 1.62, (ry0 + ry1) / 2.0 + 1.4, z + 3.75), (x + 1.62, (ry0 + ry1) / 2.0 + 1.4, z + 3.75), (x + 1.62, (ry0 + ry1) / 2.0 + 1.4, z + 0.9)],
            0.06,
            6,
        )
    )
    return iron.join(cover, bail, material=1)


def mc_outlets(L):
    """(y, which) of the two outlets on the cylinder's outboard side."""
    yf = mc_front(L)
    return [(yf + 1.6, "rear"), (yf + 4.4, "front")]


def mc_nut_points(L):
    x, z = booster_axis(L)
    y = booster_front(L) - 0.55
    return [(Vector((x + s * 1.6, y, z)), Vector((0.0, -1.0, 0.0))) for s in (1.0, -1.0)]


def valve_ports(L):
    """The five ports of the combination valve: (name, point at the port face, way the tube leaves)."""
    v = VALVE
    ln, wd, ht = VALVE_SIZE
    top = v.z + ht / 2.0
    return [
        ("in_front", Vector((v.x, v.y + 0.75, top)), Vector((0.0, 0.0, 1.0))),  # from the master cylinder's rear outlet
        ("in_rear", Vector((v.x, v.y - 0.75, top)), Vector((0.0, 0.0, 1.0))),  # from its front outlet
        ("front_lh", Vector((v.x, v.y - ln / 2.0, v.z - 0.2)), Vector((0.0, -1.0, 0.0))),
        ("front_rh", Vector((v.x - wd / 2.0, v.y - 0.9, v.z - 0.2)), Vector((-1.0, 0.0, 0.0))),
        ("rear", Vector((v.x, v.y + ln / 2.0, v.z - 0.2)), Vector((0.0, 1.0, 0.0))),
    ]


def combination_valve(L):
    """Brass valve body with the warning switch on top (material 1)."""
    v = VALVE
    ln, wd, ht = VALVE_SIZE
    body = Solid.block(v.x - wd / 2.0, v.x + wd / 2.0, v.y - ln / 2.0, v.y + ln / 2.0, v.z - ht / 2.0, v.z + ht / 2.0, chamfer=0.08)
    body.join(*[cyl_between(p - d * 0.3, p, 0.27, 14) for _name, p, d in valve_ports(L)])
    body.join(Solid.block(v.x + wd / 2.0, v.x + wd / 2.0 + 0.25, v.y - 0.6, v.y + 0.6, v.z - 0.5, v.z + 0.5))  # mounting ear
    switch = Solid.cyl(0.4, v.z + ht / 2.0, v.z + ht / 2.0 + 0.55, 14).move(v.x + 0.1, v.y + 0.0, 0.0)
    switch.join(Solid.block(v.x - 0.35, v.x + 0.55, v.y - 0.3, v.y + 0.3, v.z + ht / 2.0 + 0.55, v.z + ht / 2.0 + 1.0, chamfer=0.05))
    # the switch sits between the two inlet ports: keep it narrow fore and aft
    return body.join(switch, material=1)


def valve_bracket(L):
    """Bracket on the left rail's top flange: a foot on the flange and an upright the valve's ear is screwed to."""
    v = VALVE
    ln, wd, ht = VALVE_SIZE
    _xo, _xi, _zb, zt = L.rail(v.y)
    x0 = v.x + wd / 2.0 + 0.25
    foot = Solid.block(x0 - 0.1, x0 + 1.4, v.y - 1.3, v.y + 1.3, zt, zt + 0.12)
    upright = Solid.block(x0, x0 + 0.12, v.y - 1.0, v.y + 1.0, zt, v.z + 0.6)
    gusset = Solid.block(x0, x0 + 1.0, v.y - 0.06, v.y + 0.06, zt + 0.12, zt + 1.0)
    return foot.join(upright, gusset)


# ---- lines --------------------------------------------------------------------------------------------------

def _line(points, bend=0.7):
    return plumbing.tube(points, LINE_R, bend, 8, 4)


def _nut_at(p, d, length=0.42):
    """A tube nut's hex drawn into a line's end (lines' own end fittings, not a counted group)."""
    p, d = Vector(p), Vector(d).normalized()
    return cyl_between(p, p + d * length, 0.2, 6)


def mc_lines(L):
    x, z = booster_axis(L)
    ports_by_name = {n: (p, d) for n, p, d in valve_ports(L)}
    out = []
    for (y, which), inlet in zip(mc_outlets(L), ("in_rear", "in_front")):
        p, d = ports_by_name[inlet]
        start = Vector((x + 1.45, y, z - 0.45))
        lane = 15.2 if which == "rear" else 14.7
        top = p + d * 0.42
        pts = [start, start + Vector((0.6, 0.0, 0.0)), (lane, y, z - 1.2), (lane, y, top.z + 1.8), (p.x, p.y, top.z + 1.0), top]
        tube = _line(pts, 0.6)
        tube.join(_nut_at(start, (1.0, 0.0, 0.0)).move(0.0, 0.0, 0.0))
        out.append(tube)
    return out


def front_line(L, side):
    """Valve to a front brake hose: the hose's end fitting passes through the rail's web at the hose bracket."""
    FA = L.FA
    e = Vector(L.faxle(FA.side(side).p(*FA.hose_end)))
    ports_by_name = {n: (p, d) for n, p, d in valve_ports(L)}
    web = abs(e.x) - SHEET  # inner face of the rail's web
    sx = 1.0 if side == "lh" else -1.0
    end = Vector((sx * (web - 0.05), e.y, e.z))
    xo, xi, zb, zt = L.rail(e.y)
    if side == "lh":
        p, d = ports_by_name["front_lh"]
        s = p + d * 0.42
        pts = [s, (p.x, 9.6, p.z), (xi - 0.3, 8.4, zt + 0.25), (xi - 0.3, e.y, zt - 0.5), (xi - 0.3, e.y, e.z + 0.9), (xi + 0.3, e.y, e.z), end]
        return _line(pts, 0.6)
    p, d = ports_by_name["front_rh"]
    s = p + d * 0.42
    yf = L.xm1_y[0] - 0.22  # just ahead of the front crossmember's front face
    zl = L.xm1_left[0] + 1.6  # across the face of its raised left half, above the differential
    zc = 19.0  # under the oil pan across the low centre
    zt1 = 27.32 + 0.5  # over the top of the crossmember's towers at the rails
    pts = [
        s,
        (12.9, p.y, p.z + 0.6),
        (13.0, 6.0, 28.2),
        (13.2, 2.6, zt1),
        (13.2, yf, zt1),
        (12.1, yf, zl + 1.0),
        (11.0, yf, zl),
        (4.8, yf, zl),
        (2.6, yf, zc),
        (-11.8, yf, zc),
        (-14.3, yf, 20.4),
        (-14.3, yf, zt1),
        (-14.3, 2.6, zt1),
        (-xi + 0.35, 5.0, 25.2),
        (-xi + 0.35, e.y, e.z + 0.9),
        (-xi - 0.3, e.y, e.z),
        end,
    ]
    return _line(pts, 0.7)


def rear_line(L):
    """Valve back along the left rail, inside its channel in the top corner, then under crossmember 3 to the rear hose."""
    ports_by_name = {n: (p, d) for n, p, d in valve_ports(L)}
    p, d = ports_by_name["rear"]
    s = p + d * 0.42
    inset = SHEET + LINE_R + 0.12

    def corner(y):
        xo, xi, zb, zt = L.rail(y)
        return Vector((xo - inset, y, zt - inset))

    # round the top flange's edge: inboard of its tip, down below it, then out into the channel's top corner
    xo, xi, zb, zt = L.rail(19.6)
    pts = [s, (p.x, 18.0, p.z - 0.1), (xi - 0.35, 19.2, zt + 0.25), (xi - 0.35, 20.2, zt - SHEET - 0.45)]
    # under the rear cab mount the mount's lower cushion and washer fill the corner: dip below them along the web
    _mx, my, _mz = frame.body_mount_points(L)["cab_rear"]
    dip = (my - 2.4, my + 2.4)
    y = 21.6
    while y < 106.0:
        c = corner(y)
        if dip[0] - 1.0 < y < dip[1] + 1.0:
            y += 2.0
            continue
        pts.append(tuple(c))
        if dip[0] - 3.0 < y <= dip[0] - 1.0:
            low = L.rail(my)[3] - SHEET - 0.58 - 0.4
            pts += [(c.x, dip[0], low), (c.x, dip[1], low)]
        y += 2.0
    xm3_hat_bottom = L.rail(sum(L.xm3_y) / 2.0)[3] + SHEET - 2.9
    h = Vector(L.rear_hose_end)
    top = h.z + 0.35  # the hose's end fitting stands up through the bracket's foot to here
    c = corner(106.4)
    zl = xm3_hat_bottom - 0.6
    pts += [(c.x, 106.4, c.z), (c.x, 107.2, zl), (c.x - 2.5, 107.6, zl), (h.x + 1.0, 107.8, zl), (h.x, h.y, top + 1.0), (h.x, h.y, top + 0.42)]
    line = _line(pts, 0.9)
    line.join(_nut_at((h.x, h.y, top), (0.0, 0.0, 1.0)))
    return line


def vacuum_hose(L):
    """From the fitting at the rear of the intake manifold up, back over the rear of the valve cover, to the check valve."""
    p, d = ports.booster_vacuum(L.E)
    p, d = L.eng(p), L.eng_dir(d)
    cv, cd = check_valve_point(L)
    tip = cv + cd * 1.35
    r = DRAWN["vacuum_hose_od"] / 2.0
    pts = [
        plumbing.onto(p, d, 0.17),
        plumbing.off(p, d, 0.6),
        (p.x, 22.4, p.z + 2.6),
        (p.x + 3.0, 22.7, 41.6),
        (2.5, 22.7, 41.6),
        tuple(tip + cd * 1.6),
        tuple(tip - cd * 0.55),
    ]
    return plumbing.hose(pts, r, 1.0, [(p, d, 0.32, 0.17), (tip, cd, 0.2, 0.55)], 12)


# ---- pedals -------------------------------------------------------------------------------------------------

PIVOT = (30.2, 43.2)  # y, z of the pedal shaft
PEDAL_X = {"brake": 11.0, "clutch": 19.0}


def pedal_support(L):
    """Box bracket behind the dash panel under the cowl: carries the pedal shaft, the booster's studs pass through its
    front plate, and the steering column's support bracket bolts to its rear."""
    y0, y1 = L.firewall_y + 0.09, SUPPORT_TAIL_Y
    x0, x1 = 8.4, 21.4
    top = SUPPORT_TOP
    front = Solid.block(x0, x1, y0, y0 + 0.12, 36.2, top)
    front.cut(ycyl(1.0, y0 - 0.1, y0 + 0.3, L.booster.x, L.booster.z, 16))  # booster push rod opening
    front.cut(ycyl(0.9, y0 - 0.1, y0 + 0.3, L.clutch_master.x, L.clutch_master.z, 16))  # clutch master push rod
    front.cut(*[ycyl(0.25, y0 - 0.1, y0 + 0.3, L.clutch_master.x + s * 1.25, L.clutch_master.z, 10) for s in (-1.0, 1.0)])  # its studs
    roof = Solid.block(x0, x1, y0, y1, top - 0.12, top)
    sides = []
    py, pz = PIVOT
    for x in (x0, 15.2, x1 - 0.12):
        plate = yprism([(x, top), (x + 0.12, top), (x + 0.12, pz - 1.2), (x, pz - 1.2)], y0, y1 - 1.2)
        plate.join(yprism([(x, pz + 1.0), (x + 0.12, pz + 1.0), (x + 0.12, pz - 1.2), (x, pz - 1.2)], py - 1.3, py + 1.3))
        plate.cut(xcyl(0.3, x - 0.1, x + 0.3, py, pz, 12))
        sides.append(plate)
    tail = Solid.block(12.2, 16.8, y1 - 0.12, y1, top - 3.2, top)  # where the column support bracket bolts on
    tail.cut(*[ycyl(0.18, y1 - 0.3, y1 + 0.1, x, 44.4, 10) for x in (13.0, 16.0)])  # the column support bracket's bolts (steering.SUPPORT_BOLT_Z)
    return front.join(roof, tail, *sides)


def pedal(L, which):
    """A pedal: hub on the shaft, a bent arm down to the pad (material 1 on the pad's rubber). Brake pedal carries the
    stoplamp switch beside its push-rod pin."""
    x = PEDAL_X[which]
    py, pz = PIVOT
    hub = xcyl(0.62, x - 0.75, x + 0.75, py, pz, 18)
    hub.cut(xcyl(0.27, x - 0.9, x + 0.9, py, pz, 12))
    rod_z = L.booster.z if which == "brake" else L.clutch_master.z
    arm_pts = [(x, py, pz - 0.5), (x, py + 0.35, rod_z), (x, py + 1.6, 33.5), (x, py + 5.2, 29.4), (x, py + 6.6, 28.6)]
    arm = Solid.sweep([(-0.12, -0.45), (0.12, -0.45), (0.12, 0.45), (-0.12, 0.45)], [Vector(p) for p in fillet_path(arm_pts, 2.0, 6)])
    py_pad, pz_pad = py + 6.9, 28.6
    pad_steel = Solid.block(x - 1.4, x + 1.4, py_pad - 0.15, py_pad + 0.05, pz_pad - 1.1, pz_pad + 1.1)
    pad_rubber = Solid.block(x - 1.5, x + 1.5, py_pad + 0.05, py_pad + 0.35, pz_pad - 1.2, pz_pad + 1.2, chamfer=0.12)
    for k in range(4):  # ribs
        pad_rubber.join(Solid.block(x - 1.2, x + 1.2, py_pad + 0.34, py_pad + 0.42, pz_pad - 0.83 + k * 0.5, pz_pad - 0.67 + k * 0.5))
    steel = hub.join(arm, pad_steel)
    if which == "brake":
        sw = Solid.block(x + 0.25, x + 1.35, py - 0.1, py + 0.9, rod_z - 0.55, rod_z + 0.55, chamfer=0.06)
        steel.join(sw)
    return steel.join(pad_rubber, material=1)


# accelerator: hung on its own bracket on the dash panel, right of the brake pedal, over the edge of the floor's hump
GAS_PIVOT = (6.8, 27.3, 37.5)  # x, y, z of its pivot
GAS_PAD = (34.0, 29.8)  # y, z of the pad's middle
GAS_LEAN = 32.0  # degrees the pad's top leans forward


def accelerator(L):
    """Accelerator pedal: a bent rod on a bracket on the dash panel, its pad (material 1) below, the cable's eye above the pivot."""
    x, py, pz = GAS_PIVOT
    y0 = L.firewall_y + 0.08
    steel = Solid.block(x - 1.1, x + 1.1, y0, y0 + 0.09, pz - 1.3, pz + 1.3, chamfer=0.03)
    for side in (-0.75, 0.66):  # ears the pivot runs in
        steel.join(xprism([(y0, pz - 0.9), (py, pz - 0.42), (py + 0.42, pz), (py, pz + 0.42), (y0, pz + 0.9)], x + side, x + side + 0.09))
    steel.join(xcyl(0.19, x - 0.95, x + 0.95, py, pz, 14), xcyl(0.36, x - 0.5, x + 0.5, py, pz, 16))
    my, mz = GAS_PAD
    lean = math.radians(GAS_LEAN)
    back = (0.0, -math.cos(lean) * 0.2, -math.sin(lean) * 0.2)  # the rod's end, against the back of the pad
    path = [(x, py - 0.5, pz + 2.1), (x, py, pz), (x, py + 0.6, 34.0), (x, 31.4, 30.6), (x, my + back[1], mz + back[2])]
    steel.join(Solid.pipe([Vector(p) for p in fillet_path(path, 1.2, 6)], 0.19, 10))
    steel.join(xcyl(0.32, x - 0.14, x + 0.14, py - 0.5, pz + 2.1, 14))  # cable eye
    pad = Solid.block(x - 1.05, x + 1.05, -0.02, 0.32, -2.1, 2.1, chamfer=0.1)
    for k in range(6):  # ribs
        pad.join(Solid.block(x - 0.8, x + 0.8, 0.31, 0.39, -1.63 + k * 0.6, -1.47 + k * 0.6))
    pad.rot("x", GAS_LEAN).move(0.0, my, mz)
    return steel.join(pad, material=1)


def push_rods(L):
    """The booster's push rod from the dash panel back to the brake pedal's pin (drawn with the booster)."""
    x, z = booster_axis(L)
    return ycyl(0.17, L.booster.y - 0.4, PIVOT[0] + 0.55, x, z, 10)


def shaft_nut_point(L):
    py, pz = PIVOT
    return [(Vector((8.4 - 0.02, py, pz)), Vector((-1.0, 0.0, 0.0)))]


def build(b, L):
    b.assembly("brakes")
    x, z = booster_axis(L)
    bst = booster(L).join(push_rods(L))
    b.part("brakes.booster", bst, origin=(x, L.booster.y, z))
    cv, cd = check_valve_point(L)
    b.part("brakes.check_valve", check_valve(L), at=tuple(cv), aim=tuple(cd))
    b.part("brakes.master_cylinder", master_cylinder(L), origin=(x, booster_front(L), z), material=["cast_iron", "plastic_black"])
    nut = fasteners.nut_mesh(DRAWN["mc_stud"], style="hex")
    b.fasteners("brakes.master_cylinder.nut", "Master cylinder nut", nut, mc_nut_points(L))
    b.part("brakes.vacuum_hose", vacuum_hose(L))
    b.part("brakes.valve_bracket", valve_bracket(L))
    b.part("brakes.combination_valve", combination_valve(L), origin=tuple(VALVE), material=["brass", "plastic_black"])
    tube_nut = plumbing.tube_nut_mesh(DRAWN["line_od"], 0.375)
    b.fasteners("brakes.combination_valve.tube_nut", "Brake tube nut at the valve", tube_nut, [(p, d) for _n, p, d in valve_ports(L)])
    for i, tube in enumerate(mc_lines(L), start=1):
        b.part(f"brakes.line_mc_{i}", tube)
    b.part("brakes.line_front_lh", front_line(L, "lh"))
    b.part("brakes.line_front_rh", front_line(L, "rh"))
    b.part("brakes.line_rear", rear_line(L))
    b.part("brakes.pedal_support", pedal_support(L))
    py, pz = PIVOT
    b.part("brakes.pedal", pedal(L, "brake"), origin=(PEDAL_X["brake"], py, pz), material=["steel_stamped", "rubber_black"])
    b.part("brakes.clutch_pedal", pedal(L, "clutch"), origin=(PEDAL_X["clutch"], py, pz), material=["steel_stamped", "rubber_black"])
    b.part("brakes.accelerator_pedal", accelerator(L), origin=GAS_PIVOT, material=["steel_stamped", "rubber_black"])
    shaft = xcyl(0.25, 8.4, 21.6, py, pz, 12)
    b.part("brakes.pedal_shaft", shaft)
    shaft_nut = fasteners.nut_mesh(DRAWN["pedal_shaft"], style="hex")
    b.fasteners("brakes.pedal.shaft_nut", "Pedal shaft nut", shaft_nut, shaft_nut_point(L))
