"""Fuel system: the midship tank, the aft-of-axle tank, their fillers in the left box side, the selector
valve and the supply lines to the engine's fuel pump.

Ford's parts drawings (research R15, section D) give the arrangement, the shapes and the fastener
counts; replacement-tank makers give the tanks' outside sizes (spec rows ``fuel.*``). Where each piece
sits, and every size without a spec row, is an estimate set at the top of this file.

* Midship tank: inboard of the left rail, between the rail and the rear driveshaft. The published
  42.375 x 14.375 x 11 in are outside sizes over a stepped shape: a 5.5 in deep body that passes
  under crossmember 2, with a raised step along its outboard half behind the crossmember (and behind
  the cab's back panel). Two 2 in straps wrap it from brackets on the rail's top flange: the hanger
  end is bolted under the bracket's outboard end, the threaded free end comes up through the
  bracket's inboard end with a nut.
* Aft tank: under the rails behind the rear axle, between crossmembers 4 and 5: two pressed halves
  with a seam flange round the middle, resting in two skid plates that hang from the crossmembers,
  held down by two 4 in straps that run fore and aft over its top.
* Fillers: head, rigid pipe, hose and cap. The head is screwed to a housing pressed into the box
  side behind the filler door; the pipe drops inside the box side, the hose runs to the tank's stub.
* Selector valve inside the left rail's channel, ahead of the midship tank; the three nylon tubes and
  the engine tube's hose stay in the lower part of the channel (the brake tube owns its top corner).
"""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import cyl_between, xcyl, xprism, xtube, yprism, zprism
from f150.solid import Solid, fillet_path, fillet_polygon, lugs, rrect

from ..common import kit
from ..drivetrain.parts import band2d
from . import plumbing

# Thread sizes the sources do not publish, drawn like this (see docs/VEHICLE_SPEC.md).
DRAWN = {
    "mid_strap_bolt": ("5/16", 1.0),  # hanger bolt N802253-S with nut N620481-S, at each strap's bracket
    "mid_strap_nut": "5/16",  # nut N620482-S on each strap's threaded free end
}

WALL = 0.06  # tank shells (the replacement tanks are 0.029 in steel)
STRAP_T = 0.09  # tank straps
SHEET = 0.15  # skid plates, shields and strap brackets
PAD_T = 0.12  # insulator pads under the tanks
TUBE_R = 0.3125 / 2.0  # 5/16 in nylon supply tubes
PUMP_HOSE_R = 0.29  # flexible hose at the fuel pump, outside
PUMP_HOSE_ON = 0.13  # over the pump's inlet nipple: only 0.15 of it stands clear of the pump's neck block
PIPE_R = 0.9375  # filler pipes and the tanks' filler stubs, 1-7/8 in
FILLER_HOSE_R = 1.15  # filler hoses, outside

# ---- midship tank (all estimates; sizes from the spec) -------------------------------------------
MID_X_IN = 1.15  # inboard face: the rear driveshaft's tube reaches x 0.37
MID_Y0 = 61.0  # front face: the transfer case's cover ends at y 56.5
MID_Z0 = 13.7  # underside
MID_BODY_H = 5.45  # body top 19.15: under crossmember 2 (underside 19.92)
MID_STEP_W = 7.0  # the raised step runs along the outboard side ...
MID_STEP_Y0 = 77.9  # ... from behind the cab's back panel (y 76.81) ...
MID_STEP_REAR = 2.2  # ... to this far ahead of the tank's rear face
MID_R_END = 1.4  # rounding of the tank's ends
MID_R_EDGE = 0.9  # rounding of its long edges
MID_SENDER = (12.0, 82.5)  # sender on top of the step, near the middle of the tank
MID_VENT = (13.4, 93.6)
MID_STUB = (13.55, 89.3, 20.0)  # filler stub on the step's top at its outboard edge: x, y, lean outboard (deg)
MID_STRAP_Y = {"front": 66.0, "rear": 96.5}
MID_STRAP_RISE = 1.1  # strap ends stand this far above the tank's top, under the bracket arm

# ---- aft tank -------------------------------------------------------------------------------------
AFT_Y0 = 129.7  # front flange tip: crossmember 4's rear wall is at y 129.0
AFT_TOP = 22.575  # top of the shell; the ribs, sender and lock ring stand above it
AFT_SEAM_FLANGE = 0.55
AFT_H_LOWER = 3.4  # bottom to the seam
AFT_DRAFT = (1.6, 1.8)  # walls of the lower and upper halves step in this much over their depth
AFT_STUB_X = 15.525  # half width of the body at the seam (the stub carries the overall size out to 17.375)
AFT_R_PLAN = 3.0
AFT_R_EDGE = 1.0
AFT_SENDER = (2.0, 143.2)
AFT_VENT = (2.0, 136.8)
AFT_STUB = (151.3, 20.4, 15.0)  # filler stub on the left end: y, z, lean up (deg)
AFT_STRAP_X = (6.0, 10.0)  # each strap spans this |x| range
AFT_RIB_X = (-11.5, -3.0, 11.5)

# ---- fillers, valve, lines ------------------------------------------------------------------------
MID_TUBE_X_BOLT = 16.2  # the mid tube's x where it passes the rear cab mount bolt
DOOR_FACE_X = 38.44  # filler doors' outer face: the box side's skin there runs x 38.36..38.47 (box.side_x), not body_half
RIM_BACK = 0.24  # the housing's flange, this far in from the door face (behind the skin's inner face, 38.27 at its top)
HOUSING_FLOOR = 1.0  # the filler housing's floor stands this far in from the box side's outer face
FILLER_RUN_Z = {"mid": 31.1}  # the midship filler pipe and hose cross over the rail at this height
VALVE_Y = (65.2, 67.8)  # selector valve, in the left rail's channel against the web
VALVE_Z = (16.4, 18.2)
ENGINE_TUBE_DZ = 3.15  # the engine tube runs this far above the rail's underside, ...
ENGINE_TUBE_DX = 0.9  # ... this far in from the web
AFT_TUBE_DZ = 1.0
AFT_TUBE_DX = 0.45


# =============================================================================== helpers


def _rail_point(L, y, dx, dz):
    """A point inside the left rail's channel: ``dx`` in from the web's inner face, ``dz`` above the underside."""
    xo, _xi, zb, _zt = L.rail(y)
    return (xo - L.rail_t - dx, y, zb + dz)


def _round(points, radius, steps=4):
    return [tuple(p) for p in fillet_path([tuple(p) for p in points], radius, steps)]


def _band_y(points_xz, thickness, y0, y1, radius=0.0):
    """A strip of ``thickness`` along a polyline drawn in (x, z), ``y0``..``y1`` wide."""
    if radius > 0.0:
        points_xz = [(p[0], p[2]) for p in _round([(x, 0.0, z) for x, z in points_xz], radius)]
    return yprism(band2d(points_xz, thickness), y0, y1)


def _band_x(points_yz, thickness, x0, x1, radius=0.0):
    """A strip of ``thickness`` along a polyline drawn in (y, z), ``x0``..``x1`` wide."""
    if radius > 0.0:
        points_yz = [(p[1], p[2]) for p in _round([(0.0, y, z) for y, z in points_yz], radius)]
    return xprism(band2d(points_yz, thickness), x0, x1)


def _socket(mouth, facing, outer, bore, depth, length):
    """A connector sleeve on a tube's end: open at ``mouth`` (facing ``facing``), bored ``depth`` deep."""
    p, d = Vector(mouth), Vector(facing).normalized()
    sleeve = cyl_between(p - d * length, p, outer, 14)
    return sleeve.cut(cyl_between(p - d * depth, p + d * 0.05, bore, 14))


def _nylon(points, ends=(), clips=(), bend=0.5):
    """A nylon tube along ``points`` with a connector sleeve on each end in ``ends`` and plastic clips.

    ``ends``: (mouth, the way the mouth faces, depth of the bore) for each connector sleeve.
    ``clips``: (point on the tube, point on the rail the clip reaches) pairs.
    """
    body = plumbing.tube(points, TUBE_R, bend, 8, 4)
    extra = [_socket(p, d, TUBE_R + 0.11, TUBE_R + 0.012, depth, depth + 0.3) for p, d, depth in ends]
    for on_tube, on_rail in clips:
        a, c = Vector(on_tube), Vector(on_rail)
        reach = (c - a).length
        block = Solid.block(-0.27, 0.27, -0.3, 0.3, 0.0, reach)
        block.cut(Solid.cyl(TUBE_R + 0.01, -0.5, 0.5, 10).rot("x", 90.0))
        extra.append(block.aim(c - a, a))
    for solid in extra:
        body.join(solid, material=1)
    return body


# =============================================================================== midship tank


def _mid_box_spec(L):
    """The midship tank's outside: published overall sizes, placed by the estimates above."""
    d = L.spec.dim
    x1 = MID_X_IN + d("fuel.mid_tank.width")
    return {
        "x0": MID_X_IN,
        "x1": x1,
        "z0": MID_Z0,
        "zm": MID_Z0 + MID_BODY_H,
        "zs": MID_Z0 + d("fuel.mid_tank.height"),
        "xs": x1 - MID_STEP_W,
        "y0": MID_Y0,
        "y1": MID_Y0 + d("fuel.mid_tank.length"),
    }


def _l_ring(y, x0, x1, z0, zm, xs, zs, r):
    pts = [(x0, z0), (x1, z0), (x1, zs), (xs, zs), (xs, zm), (x0, zm)]
    return [(x, y, z) for x, z in fillet_polygon(pts, max(r, 0.03), 3)]


def _stepped_tank(box, inset=0.0):
    """The midship tank's outside (``inset`` 0) or its inside surface, lofted front to back."""
    R = MID_R_END - inset
    ys0, ys1 = MID_STEP_Y0, box["y1"] - MID_STEP_REAR

    def ring(y, d, step):
        e = d + inset
        zm = box["zm"] - e
        zs = box["zs"] - e if step else zm + 0.05
        return _l_ring(y, box["x0"] + e, box["x1"] - e, box["z0"] + e, zm, box["xs"] + e, zs, MID_R_EDGE - e)

    n = 4
    rings = []
    for k in range(n + 1):
        a = math.pi / 2.0 * k / n
        rings.append(ring(box["y0"] + inset + R * (1.0 - math.cos(a)), R * (1.0 - math.sin(a)), False))
    rings += [ring(ys0, 0.0, False), ring(ys0 + 0.8, 0.0, True), ring(ys1 - 0.8, 0.0, True), ring(ys1, 0.0, False)]
    for k in range(n, -1, -1):
        a = math.pi / 2.0 * k / n
        rings.append(ring(box["y1"] - inset - R * (1.0 - math.cos(a)), R * (1.0 - math.sin(a)), False))
    return Solid.loft(rings)


def mid_tank_outside(L):
    """The midship tank's outside shape alone (for its volume)."""
    return _stepped_tank(_mid_box_spec(L))


def _mid_stub_axis(L):
    x, y, lean = MID_STUB
    box = _mid_box_spec(L)
    d = Vector((math.sin(math.radians(lean)), 0.0, math.cos(math.radians(lean))))
    base = Vector((x, y, box["zs"] - 0.15))
    return base, d, base + d * 1.9


def mid_tank(L):
    box = _mid_box_spec(L)
    sx, sy = MID_SENDER
    top = box["zs"]
    hole = Solid.cyl(L.spec.dim("fuel.mid_tank.sender_hole") / 2.0, top - 0.5, top + 0.5, 32).move(sx, sy, 0.0)
    tank = _stepped_tank(box).cut(_stepped_tank(box, WALL), hole)
    boss = Solid.tube(2.4, L.spec.dim("fuel.mid_tank.sender_hole") / 2.0, top - 0.04, top + 0.12, 32).move(sx, sy, 0.0)
    base, d, end = _mid_stub_axis(L)
    stub = cyl_between(base, end, PIPE_R, 24)
    bead = cyl_between(end - d * 0.5, end - d * 0.32, PIPE_R + 0.08, 24)
    vent_seat = Solid.tube(0.62, 0.36, top - 0.04, top + 0.08, 20).move(MID_VENT[0], MID_VENT[1], 0.0)
    # two pressed beads along the underside
    beads = [Solid.block(x - 0.35, x + 0.35, box["y0"] + 4.0, box["y1"] - 4.0, box["z0"] - 0.08, box["z0"] + 0.1, chamfer=0.06) for x in (4.6, 11.6)]
    return tank.join(boss, stub, bead, vent_seat, *beads)


def _sender_stack(top):
    """Heights over a tank's top: gasket, sender flange, lock ring."""
    return {"gasket": (top + 0.12, top + 0.2), "flange": (top + 0.2, top + 0.26), "ring": (top + 0.26, top + 0.34)}


def sender(centre, top, bottom, hole_r, outlet_dir, float_dir):
    """Fuel gauge sender with its pickup: flange with a dome, outlet nipple, terminal, pickup tube, sock, float arm."""
    cx, cy = centre
    z = _sender_stack(top)
    f0, f1 = z["flange"]
    flange = Solid.cyl(hole_r + 0.3, f0, f1, 32)
    dome = Solid.cyl(1.3, f1, f1 + 0.2, 28, top_radius=1.1)
    body = flange.join(dome)
    # outlet: a steel nipple up out of the dome, turned to point along ``outlet_dir``
    od = Vector((outlet_dir[0], outlet_dir[1], 0.0)).normalized()
    p0 = Vector((-od.x * 0.4, -od.y * 0.4, f1 + 0.1))
    p1 = p0 + Vector((0.0, 0.0, 0.42))
    nipple = plumbing.tube([tuple(p0), tuple(p1), tuple(p1 + od * 1.4)], TUBE_R, 0.25, 10, 4)
    nipple.join(cyl_between(p1 + od * 1.0, p1 + od * 1.15, TUBE_R + 0.05, 10))
    body.join(nipple)
    # pickup tube down to a sock near the bottom; float on an arm
    pick = Vector((od.x * 0.55, od.y * 0.55, 0.0))
    low = bottom + 0.55
    body.join(cyl_between((pick.x, pick.y, f0), (pick.x, pick.y, low), 0.16, 10))
    sock = cyl_between((pick.x, pick.y, low - 0.05), (pick.x - od.y * 2.2, pick.y + od.x * 2.2, low - 0.05), 0.4, 14)
    fd = Vector(float_dir).normalized()
    pivot = Vector((fd.x * 0.6, fd.y * 0.6, top - 0.8))
    tip = pivot + fd * 4.2 + Vector((0.0, 0.0, -2.6))
    arm = cyl_between((pivot.x, pivot.y, f0), pivot, 0.12, 8).join(cyl_between(pivot, tip, 0.05, 6))
    body.join(arm)
    terminal = Solid.block(-0.35, 0.35, -0.2, 0.2, f1, f1 + 0.5, chamfer=0.05).move(-fd.x * 0.75, -fd.y * 0.75, 0.0)
    fl = cyl_between(tip - Vector((-fd.y, fd.x, 0.0)) * 1.0, tip + Vector((-fd.y, fd.x, 0.0)) * 1.0, 0.55, 16)
    body.join(sock, material=1)
    body.join(fl, terminal, material=1)
    return body.move(cx, cy, 0.0)


def lock_ring(centre, top, hole_r):
    z = _sender_stack(top)
    r0, r1 = z["ring"]
    ring = Solid.tube(hole_r + 0.68, hole_r + 0.12, r0, r1, 36)
    lip = Solid.tube(hole_r + 0.68, hole_r + 0.6, top + 0.13, r0, 36)
    ring.join(lip)
    for k in range(6):
        a = math.radians(60.0 * k + 15.0)
        tab = Solid.block(-0.18, 0.18, -0.12, 0.12, r1, r1 + 0.22).rot("z", 60.0 * k + 15.0)
        ring.join(tab.move((hole_r + 0.4) * math.cos(a), (hole_r + 0.4) * math.sin(a), 0.0))
    return ring.move(centre[0], centre[1], 0.0)


def sender_gasket(centre, top, hole_r):
    g0, g1 = _sender_stack(top)["gasket"]
    return Solid.tube(hole_r + 0.42, hole_r - 0.06, g0, g1, 36).move(centre[0], centre[1], 0.0)


def vapor_valve(centre, top):
    body = Solid.cyl(0.42, top + 0.08, top + 0.62, 20, chamfer=0.05)
    body.join(Solid.cyl(0.3, top - 0.4, top + 0.08, 16))
    body.join(cyl_between((0.0, 0.0, top + 0.45), (0.0, -0.85, top + 0.45), 0.12, 10))
    grommet = Solid.tube(0.62, 0.3, top - 0.02, top + 0.08, 20)
    body.join(grommet, material=1)
    return body.move(centre[0], centre[1], 0.0)


def _mid_strap_geometry(L, which):
    """One midship strap: its path, the hanger bracket on the rail and the fastener points."""
    box = _mid_box_spec(L)
    y = MID_STRAP_Y[which]
    w = L.spec.dim("fuel.mid_tank.strap_width")
    step = MID_STEP_Y0 + 0.8 < y < box["y1"] - MID_STEP_REAR - 0.8
    top_out = box["zs"] if step else box["zm"]
    top_in = box["zm"]
    h = STRAP_T / 2.0
    z_tab_out = top_out + MID_STRAP_RISE  # centre of the strap's hanger tab
    z_rod = top_in + MID_STRAP_RISE
    x_out, x_in = box["x1"] + h, box["x0"] - h
    z_bot = box["z0"] - PAD_T - h
    x_bolt = box["x1"] - 0.55
    strap = [(x_bolt - 0.55, z_tab_out), (x_out, z_tab_out), (x_out, z_bot), (x_in, z_bot), (x_in, z_rod - 0.6)]
    # the bracket: riveted on the rail's top flange, down past the flange tips, then an arm over the tank
    _xo, xi, _zb, zt = L.rail(y)
    arm_out = z_tab_out + h + SHEET / 2.0
    arm_in = z_rod + h + SHEET / 2.0
    xd = min(xi, box["x1"] + 0.3) - 0.01 - SHEET / 2.0
    bracket = [(xi + 1.6, zt + SHEET / 2.0), (xd, zt + SHEET / 2.0), (xd, arm_out)]
    if step:
        bracket += [(box["xs"] - 0.5, arm_out), (box["xs"] - 1.9, arm_in)]
    bracket += [(box["x0"] - 0.4, arm_in)]
    bolt = (x_bolt, y, arm_out + SHEET / 2.0)
    rod = (box["x0"] - h, y, arm_in + SHEET / 2.0)
    return {"y": y, "w": w, "strap": strap, "bracket": bracket, "bolt": bolt, "rod": rod, "z_rod": z_rod - 0.6, "box": box}


def mid_strap(L, which):
    g = _mid_strap_geometry(L, which)
    y, w = g["y"], g["w"]
    strap = _band_y(g["strap"], STRAP_T, y - w / 2.0, y + w / 2.0, 0.9)
    bracket = _band_y(g["bracket"], SHEET, y - w / 2.0 - 0.2, y + w / 2.0 + 0.2)
    bx, _by, bz = g["bolt"]
    rx, _ry, rz = g["rod"]
    hole = 0.36
    strap.cut(Solid.cyl(hole / 2.0, bz - 1.0, bz + 0.2, 12).move(bx, y, 0.0))
    bracket.cut(Solid.cyl(hole / 2.0, bz - 1.0, bz + 0.2, 12).move(bx, y, 0.0), Solid.cyl(hole / 2.0, rz - 1.0, rz + 0.2, 12).move(rx, y, 0.0))
    rod = Solid.cyl(0.156, g["z_rod"] - 0.3, rz + 0.55, 12).move(rx, y, 0.0)
    box = g["box"]
    pad = Solid.block(box["x0"] + 0.9, box["x1"] - 0.9, y - w / 2.0 + 0.05, y + w / 2.0 - 0.05, box["z0"] - PAD_T, box["z0"] - 0.005)
    rivets = [Solid.sphere(0.16, 10, 5).scale(1.0, 1.0, 0.5).move(g["bracket"][0][0] - dx, y + dy, g["bracket"][0][1] + SHEET / 2.0) for dx in (0.5, 1.2) for dy in (-0.6, 0.6)]
    return strap.join(rod, bracket, *rivets).join(pad, material=1)


def mid_shield(L):
    """Formed shield 9K014 round the tank's front end: front plate, bottom, inboard side and top returns."""
    box = _mid_box_spec(L)
    y0 = box["y0"] - 0.55
    x0, x1 = box["x0"] - 0.25, box["x1"] + 0.08
    z0, z1 = box["z0"] - 0.2, box["zm"] + 0.22
    front = Solid.block(x0, x1, y0, y0 + SHEET, z0, z1)
    front.cut(Solid.block(x0 - 1, x0 + 0.6, y0 - 1, y0 + 1, z0 - 1, z0 + 0.6).rot("y", 45.0, (x0, 0.0, z0)))
    bottom = Solid.block(x0 + 0.5, x1, y0, box["y0"] + 1.3, z0, z0 + SHEET)
    side = Solid.block(x0, x0 + SHEET, y0, box["y0"] + 2.6, z0 + 0.5, z1)
    top = Solid.block(x0, x1, y0, box["y0"] + 0.9, z1 - SHEET, z1)
    _xo, xi, _zb, zt = L.rail(box["y0"])
    under = zt - L.rail_t - 0.004  # underside of the rail's top flange
    tab = Solid.block(x1 - 0.02, min(xi, x1 + 0.3) - 0.01, y0, y0 + 1.9, z1 - SHEET, under)
    foot = Solid.block(x1 - 0.02, xi + 1.1, y0, y0 + 1.9, under - SHEET, under)  # under the top flange, clear of the brake tube
    bridge = Solid.block(x1 - 0.1, min(xi, x1 + 0.3) - 0.01, y0, y0 + 1.9, z1 - SHEET, z1)
    return front.join(bottom, side, top, tab, foot, bridge)


def mid_skid_plate(L):
    """Skid plate 9A147 under the straps, with two upright hangers and a front foot up to the rail."""
    box = _mid_box_spec(L)
    z1 = box["z0"] - PAD_T - STRAP_T - 0.05
    z0 = z1 - SHEET
    x0, x1 = box["x0"] - 0.25, box["x1"] + 0.2
    y0, y1 = box["y0"] - 0.2, box["y1"] + 0.2
    plate = Solid.block(x0, x1, y0, y1, z0, z1, chamfer=0.04)
    lip_in = Solid.block(x0, x0 + SHEET, y0, y1, z0, z0 + 0.7)
    lip_rear = Solid.block(x0, x1, y1 - SHEET, y1, z0, z0 + 0.7)
    plate.join(lip_in, lip_rear)
    xp = box["x1"] + 0.1
    for yc, length in ((box["y0"] + 0.9, 1.6), (70.0, 1.6), (79.0, 1.6)):
        ys = (yc - length / 2.0, yc, yc + length / 2.0)
        rails = [L.rail(y) for y in ys]
        zlow = min(r[2] for r in rails)
        up = Solid.block(xp, xp + SHEET, ys[0], ys[-1], z0, zlow - SHEET + 0.02)
        rings = [[(xp, y, r[2] - 0.02), (r[1] + 1.7, y, r[2] - 0.02), (r[1] + 1.7, y, r[2] - 0.02 - SHEET), (xp, y, r[2] - 0.02 - SHEET)] for y, r in zip(ys, rails)]
        plate.join(up, Solid.loft(rings))  # foot under the rail's bottom flange, following its rise behind y 75
    return plate


# =============================================================================== aft tank


def _aft_dims(L):
    d = L.spec.dim
    depth = d("fuel.aft_tank.width")  # the 27 in side runs fore and aft
    bx = AFT_STUB_X
    by = depth / 2.0 - AFT_SEAM_FLANGE
    yc = AFT_Y0 + depth / 2.0
    z0 = AFT_TOP - 7.4
    return {"bx": bx, "by": by, "yc": yc, "z0": z0, "zs": z0 + AFT_H_LOWER, "zt": AFT_TOP, "depth": depth}


def _aft_half(z, dims):
    """Half sizes of the tank's shell (no rounding) at height ``z``."""
    zs, z0, zt = dims["zs"], dims["z0"], dims["zt"]
    if z <= zs:
        t = (zs - z) / (zs - z0)
        step = AFT_DRAFT[0] * t
    else:
        t = (z - zs) / (zt - zs)
        step = AFT_DRAFT[1] * t
    return dims["bx"] - step, dims["by"] - step


def _aft_stack(dims, inset=0.0, z_from=None, z_to=None, lower_only=False):
    """The aft tank's shell (``inset`` 0), its inside (``inset`` > 0) or an offset outside it (``inset`` < 0)."""
    re = AFT_R_EDGE - inset
    z0 = dims["z0"] + inset
    zt = dims["zt"] - inset
    n = 4
    levels = []
    for k in range(n + 1):
        a = math.pi / 2.0 * k / n
        levels.append((z0 + re * (1.0 - math.cos(a)), re * (1.0 - math.sin(a))))
    if lower_only:
        levels.append((z_to, 0.0))
    else:
        levels.append((dims["zs"], 0.0))
        for k in range(n, -1, -1):
            a = math.pi / 2.0 * k / n
            levels.append((zt - re * (1.0 - math.cos(a)), re * (1.0 - math.sin(a))))
    sections = []
    for z, shrink in levels:
        hx, hy = _aft_half(z, dims)
        hx, hy = hx - inset - shrink, hy - inset - shrink
        sections.append((z, rrect(2.0 * hx, 2.0 * hy, max(AFT_R_PLAN - inset - shrink, 0.05), 4)))
    return Solid.stack(sections).move(0.0, dims["yc"], 0.0)


def aft_tank_outside(L):
    return _aft_stack(_aft_dims(L))


def _aft_stub_axis(dims):
    y, z, lean = AFT_STUB
    d = Vector((math.cos(math.radians(lean)), 0.0, math.sin(math.radians(lean))))
    hx, _hy = _aft_half(z, dims)
    base = Vector((hx - 0.25, y, z))
    return base, d, base + d * 2.2


def aft_tank(L):
    dims = _aft_dims(L)
    sx, sy = AFT_SENDER
    zt = dims["zt"]
    hole_r = 1.8125  # not published for this tank: drawn like the midship tank's
    hole = Solid.cyl(hole_r, zt - 0.5, zt + 0.5, 32).move(sx, sy, 0.0)
    tank = _aft_stack(dims).cut(_aft_stack(dims, WALL), hole)
    zs = dims["zs"]
    outer = zprism(rrect(2.0 * (dims["bx"] + AFT_SEAM_FLANGE), 2.0 * (dims["by"] + AFT_SEAM_FLANGE), AFT_R_PLAN + AFT_SEAM_FLANGE, 4), zs - 0.06, zs + 0.06)
    inner = zprism(rrect(2.0 * (dims["bx"] - 0.03), 2.0 * (dims["by"] - 0.03), AFT_R_PLAN - 0.03, 4), zs - 0.2, zs + 0.2)
    flange = outer.cut(inner).move(0.0, dims["yc"], 0.0)
    ribs = []
    for x in AFT_RIB_X:
        ribs.append(zprism(rrect(1.0, 19.0, 0.5, 3), zt - 0.1, zt + 0.15).move(x, dims["yc"], 0.0))
    boss = Solid.tube(2.4, hole_r, zt - 0.04, zt + 0.12, 32).move(sx, sy, 0.0)
    vent_seat = Solid.tube(0.62, 0.36, zt - 0.04, zt + 0.08, 20).move(AFT_VENT[0], AFT_VENT[1], 0.0)
    base, d, end = _aft_stub_axis(dims)
    stub = cyl_between(base, end, PIPE_R, 24)
    bead = cyl_between(end - d * 0.5, end - d * 0.32, PIPE_R + 0.08, 24)
    return tank.join(flange, boss, vent_seat, stub, bead, *ribs)


def _aft_lip_z(dims):
    return dims["zs"] - 0.4


def _aft_pan(L, side):
    dims = _aft_dims(L)
    lip = _aft_lip_z(dims)
    off = PAD_T + 0.03
    outer = _aft_stack(dims, -(off + SHEET), lower_only=True, z_to=lip)
    inner = _aft_stack(dims, -off, lower_only=True, z_to=lip + 1.0)
    other = Solid.block(-40.0, 0.06, 100.0, 190.0, 0.0, 40.0)
    if side == "rh":
        other = Solid.block(-0.06, 40.0, 100.0, 190.0, 0.0, 40.0)
    pan = outer.cut(inner, other)
    sgn = 1.0 if side == "lh" else -1.0
    hx, hy = _aft_half(lip, dims)
    reach = hx + off + SHEET + 0.05
    y_front = dims["yc"] - (hy + off + SHEET)
    y_back = dims["yc"] + (hy + off + SHEET)
    xa, xb = sorted((sgn * 0.06, sgn * (reach - 1.2)))
    front_lip = Solid.block(xa, xb, L.xm4_y[1] + 0.004, y_front + 0.08, lip - SHEET, lip)
    rear_lip = Solid.block(xa, xb, y_back - 0.08, L.xm5_y[0] + 0.7, lip - SHEET, lip)
    seam = Solid.block(min(sgn * 0.06, sgn * 0.06 + sgn * SHEET), max(sgn * 0.06, sgn * 0.06 + sgn * SHEET), y_front + 1.5, y_back - 1.5, dims["z0"] - off - SHEET - 0.8, dims["z0"] - off - SHEET + 0.02)
    parts = [front_lip, rear_lip, seam]
    # front hangers up to crossmember 4's rear wall; one bracket (9053) up under crossmember 5
    top4 = L.truck.rail_top(L.xm4_y[0]) + 0.19 - 2.6 + 0.6
    for xc in (2.7, 13.1):
        x0, x1 = sorted((sgn * (xc - 1.5), sgn * (xc + 1.5)))
        parts.append(Solid.block(x0, x1, L.xm4_y[1] + 0.004, L.xm4_y[1] + 0.004 + SHEET, lip - SHEET, top4))
    # crossmember 5 is a hat open below: the bracket rises behind the tank's seam flange, then steps
    # forward onto the rear face of the hat's front wall (0.19 thick)
    zb5 = L.truck.rail_top(L.xm5_y[0]) + 0.19 - 3.0
    x0, x1 = sorted((sgn * 2.0, sgn * 5.0))
    y5 = L.xm5_y[0] + 0.55
    wall = L.xm5_y[0] + 0.19 + 0.004
    z_step = zb5 - 0.9
    parts.append(Solid.block(x0, x1, y5, y5 + SHEET, lip - SHEET, z_step))
    parts.append(Solid.block(x0, x1, wall, y5 + SHEET, z_step - SHEET, z_step))
    parts.append(Solid.block(x0, x1, wall, wall + SHEET, z_step - SHEET, zb5 + 1.8))
    pan.join(*parts)
    # rubber pads between the tray and the tank's bottom
    pads = []
    for xc in (4.5, 10.5):
        x0, x1 = sorted((sgn * (xc - 1.0), sgn * (xc + 1.0)))
        pads.append(Solid.block(x0, x1, dims["yc"] - 9.0, dims["yc"] + 9.0, dims["z0"] - PAD_T, dims["z0"] - 0.005))
    pan.join(*pads, material=1)
    return pan


def aft_strap(L, which):
    """A 4 in strap over the tank's top, fore and aft: hooked round the tray's front lip, its rear end on the rear lip."""
    dims = _aft_dims(L)
    lip = _aft_lip_z(dims)
    h = STRAP_T / 2.0
    zs, zt = dims["zs"], dims["zt"]
    yc = dims["yc"]
    _hx, hy_s = _aft_half(zs, dims)
    _hx, hy_t = _aft_half(zt, dims)
    yf_tip = yc - (dims["by"] + AFT_SEAM_FLANGE)
    yr_tip = yc + (dims["by"] + AFT_SEAM_FLANGE)
    over = zs + 0.06 + 0.005 + h  # just over the seam flange
    path = [
        (L.xm4_y[1] + 0.22, lip - SHEET - 0.1 - h),
        (L.xm4_y[1] - 0.08, lip - SHEET - 0.1 - h),
        (L.xm4_y[1] - 0.08, lip + 0.08 + h),
        (yf_tip - 0.15, lip + 0.08 + h),
        (yf_tip - 0.15, over),
        (yc - hy_s - 0.08, over),
        (yc - hy_t - 0.1, zt + 0.005 + h),
        (yc + hy_t + 0.1, zt + 0.005 + h),
        (yc + hy_s + 0.08, over),
        (yr_tip + 0.15, over),
        (yr_tip + 0.15, lip + 0.08 + h),
        (yr_tip + 0.75, lip + 0.08 + h),
    ]
    a, b = AFT_STRAP_X
    x0, x1 = (a, b) if which == "lh" else (-b, -a)
    return _band_x(path, STRAP_T, x0, x1, 0.6)


# =============================================================================== fillers


def _door(L, which):
    y, z = L.filler_door[which]
    w, hgt = L.filler_door_size
    return y, z, w, hgt, DOOR_FACE_X


def filler_door(L, which):
    """Filler door and its housing: a shallow cup pressed into the box side behind the door, door hinged at its front edge."""
    y, z, w, hgt, xo = _door(L, which)
    floor = xo - HOUSING_FLOOR
    # the cup fills the skin's opening (w x hgt, cut by the box side); its flange lies behind the skin,
    # clear of the skin's inner face where the side leans in above the crease
    rim = xprism(rrect(w + 0.9, hgt + 0.9, 0.8, 4, (y, z)), xo - RIM_BACK - 0.06, xo - RIM_BACK)
    rim.cut(xprism(rrect(w - 0.02, hgt - 0.02, 0.5, 4, (y, z)), xo - 0.6, xo + 0.1))
    cup = xprism(rrect(w - 0.02, hgt - 0.02, 0.5, 4, (y, z)), floor - 0.06, xo - 0.08)
    cup.cut(xprism(rrect(w - 0.14, hgt - 0.14, 0.44, 4, (y, z)), floor, xo + 0.2), Solid.cyl(1.0, -1.0, 1.0, 28).rot("y", 90.0).move(floor, y, z))
    door = xprism(rrect(w - 0.1, hgt - 0.1, 0.45, 4, (y, z)), xo - 0.06, xo)
    door.join(xprism(rrect(w - 0.9, hgt - 0.9, 0.3, 4, (y, z)), xo - 0.12, xo - 0.06))
    yh = y - w / 2.0 + 0.3
    hinge = Solid.block(floor + 0.15, xo - 0.06, yh - 0.12, yh + 0.12, z - 0.5, z + 0.5)
    pin = Solid.cyl(0.07, z - 0.8, z + 0.8, 8).move(floor + 0.25, yh, 0.0)
    return cup.join(rim, door, hinge, pin)


def _filler_head_axis(L, which):
    y, z, _w, _h, xo = _door(L, which)
    floor = xo - HOUSING_FLOOR
    return floor, y, z


def _screw_points(L, which):
    floor, y, z = _filler_head_axis(L, which)
    face = floor + 0.1
    return [((face, y + 1.45 * math.cos(math.radians(a)), z + 1.45 * math.sin(math.radians(a))), (1.0, 0.0, 0.0)) for a in (90.0, 210.0, 330.0)]


def _filler_pipe_path(L, which):
    floor, y, z = _filler_head_axis(L, which)
    xv = floor - 0.25 - PIPE_R - 0.05  # the pipe's drop inside the box side
    if which == "mid":
        zr = FILLER_RUN_Z["mid"]
        end = Vector((33.0, y, zr))
        return [(floor + 0.1, y, z), (xv, y, z), (xv, y, zr), tuple(end)], end, Vector((-1.0, 0.0, 0.0))
    end = Vector((35.4, y + 2.4, 29.0))
    corner = Vector((xv, y, 31.8))
    direction = (end - corner).normalized()
    return [(floor + 0.1, y, z), (xv, y, z), tuple(corner), tuple(end)], end, direction


def _filler_hose_path(L, which):
    """The hose's centre line from the pipe end (covered 2 in) to the tank's stub, and its two socket ends."""
    _pts, end, u = _filler_pipe_path(L, which)
    if which == "mid":
        base, d, stub_end = _mid_stub_axis(L)
        _xo, xi, _zb, zt = L.rail(end.y)
        zr = end.z
        points = [
            tuple(end - u * 2.2),
            tuple(end),
            (xi + 1.2, end.y - 0.4, zr),
            (stub_end.x + 0.55, stub_end.y + 0.1, zr - 0.9),
            tuple(stub_end + d * 0.6),
            tuple(stub_end - d * 1.4),
        ]
    else:
        dims = _aft_dims(L)
        base, d, stub_end = _aft_stub_axis(dims)
        points = [
            tuple(end - u * 2.2),
            tuple(end),
            (31.0, 149.0, 27.0),
            (25.0, 151.4, 24.0),
            (19.8, stub_end.y + 0.1, 22.0),
            tuple(stub_end + d * 0.8),
            tuple(stub_end - d * 1.4),
        ]
    return points, (end, u), (stub_end, d)


def filler(L, which):
    """Filler head screwed to the housing's floor, rigid pipe dropping inside the box side, hose to the tank, cap."""
    floor, y, z = _filler_head_axis(L, which)
    ears = [(y + 1.45 * math.cos(math.radians(a)), z + 1.45 * math.sin(math.radians(a)), 0.34) for a in (90.0, 210.0, 330.0)]
    head = xprism(lugs([(y, z, 1.6)] + ears, 1.6, 10), floor, floor + 0.1)
    head.drill([pt for pt, _d in _screw_points(L, which)], 0.17, axis=(1.0, 0.0, 0.0), segments=10)
    neck = xtube(1.08, 0.84, floor + 0.1, floor + 0.38, y, z, 28)
    pts, _end, _u = _filler_pipe_path(L, which)
    body = head.join(neck, plumbing.tube(pts, PIPE_R, 1.1, 20, 6))
    hose_pts, (p_end, p_dir), (s_end, s_dir) = _filler_hose_path(L, which)
    hose = plumbing.hose(hose_pts, FILLER_HOSE_R, 1.6, [(tuple(p_end), tuple(p_dir), PIPE_R, 2.2), (tuple(s_end), tuple(s_dir), PIPE_R, 1.4)], 20, 6)
    cap = xcyl(1.28, floor + 0.38, floor + 0.6, y, z, 32, chamfer=0.04)
    cap.join(Solid.block(floor + 0.6, floor + 0.75, y - 0.95, y + 0.95, z - 0.16, z + 0.16, chamfer=0.04))
    body.join(hose, material=1)
    body.join(cap, material=2)
    return body


def _clamp_points(L, which):
    _pts, (p_end, p_dir), (s_end, s_dir) = _filler_hose_path(L, which)
    return [
        (tuple(s_end - s_dir * 0.75), tuple(-s_dir)),
        (tuple(p_end - p_dir * 0.55), tuple(p_dir)),
        (tuple(p_end - p_dir * 1.6), tuple(p_dir)),
    ]


# =============================================================================== valve and lines


def _valve_frame(L):
    xo, _xi, zb, _zt = L.rail((VALVE_Y[0] + VALVE_Y[1]) / 2.0)
    return xo - L.rail_t, zb


def _valve_ports(L):
    """(spigot tip, direction it points) for the engine, midship and aft ports."""
    web, _zb = _valve_frame(L)
    y0, y1 = VALVE_Y
    z0, z1 = VALVE_Z
    return {
        "engine": (Vector((web - 0.85, y0 + 0.6, z1 + 0.45)), Vector((0.0, 0.0, 1.0))),  # top: elbow to the engine tube
        "mid": (Vector((web - 1.05, y1 + 0.45, z1 - 0.45)), Vector((0.0, 1.0, 0.0))),  # rear end: straight, to the midship sender
        "aft": (Vector((web - 0.55, y1 + 0.45, z0 + 0.45)), Vector((0.0, 1.0, 0.0))),  # rear end, low: to the aft sender
    }


def _port_mouth(L, name):
    """Where a tube's connector sleeve starts over a valve spigot, the way it faces, and the tube's own start."""
    tip, d = _valve_ports(L)[name]
    mouth = tip - d * 0.45
    return mouth, -d, mouth + d * 0.7


def _nipple_mouth(nipple_end, out_dir):
    """The same for a sender's outlet nipple that ends at ``nipple_end`` pointing ``out_dir``."""
    od = Vector(out_dir).normalized()
    mouth = Vector(nipple_end) - od * 0.45
    return mouth, -od, mouth + od * 0.7


def selector_valve(L):
    web, _zb = _valve_frame(L)
    y0, y1 = VALVE_Y
    z0, z1 = VALVE_Z
    body = Solid.block(web - 1.6, web - 0.004, y0, y1, z0, z1, chamfer=0.12)
    for tip, d in _valve_ports(L).values():
        base = tip - d * 0.6
        body.join(cyl_between(base, tip, TUBE_R, 12), cyl_between(base, base + d * 0.12, 0.3, 14))
    body.join(Solid.block(web - 1.35, web - 0.35, y1 - 1.15, y1 - 0.3, z1 - 0.05, z1 + 0.42, chamfer=0.05))  # solenoid connector
    for dy in (-0.2, 0.2):
        body.join(Solid.block(web - 0.95, web - 0.75, y1 - 0.78 + dy, y1 - 0.68 + dy, z1 + 0.42, z1 + 0.5))
    return body


PUMP_TUBE_END = Vector((8.3, 2.0, 30.0))


def _engine_tube_points(L):
    mouth, _facing, start = _port_mouth(L, "engine")
    z_over = mouth.z + 1.0
    pts = [tuple(start), (start.x, start.y, z_over), (start.x, start.y - 0.9, z_over)]
    for y in (60.0, 52.0, 46.0, 40.0, 34.0, 30.0, 28.5, 27.0, 25.5, 24.0, 22.5, 21.0, 19.5, 18.0, 16.5, 14.5):
        pts.append(_rail_point(L, y, ENGINE_TUBE_DX, ENGINE_TUBE_DZ))
    # out of the channel inboard, under the steering's intermediate shaft (its axis about 2.3 in above and
    # outboard at y 11.6), then up inboard of the shaft and forward to the hose at the pump
    pts += [(15.6, 13.2, 24.4), (13.2, 11.6, 25.3), (10.6, 9.6, 26.6), (9.6, 6.0, 28.6), tuple(PUMP_TUBE_END)]
    return pts


def _pump_inlet(L):
    """The engine fuel pump's front fitting (taken as the inlet): its nipple tip and the way it points."""
    E = L.E
    z0 = E.cam_z - 0.2
    return Vector(L.eng((6.56, E.fuel_pump_y - 0.5, z0 + 0.65))), Vector(L.eng_dir((0.0, 0.0, 1.0))).normalized()


def _clips(L, ys, dx, dz):
    out = []
    for y in ys:
        on = _rail_point(L, y, dx, dz)
        xo, _xi, _zb, _zt = L.rail(y)
        out.append((on, (xo - L.rail_t - 0.004, on[1], on[2])))
    return out


def line_engine(L):
    mouth, facing, _start = _port_mouth(L, "engine")
    clips = _clips(L, (56.0, 37.0, 23.0, 15.5), ENGINE_TUBE_DX, ENGINE_TUBE_DZ)
    return _nylon(_engine_tube_points(L), ends=[(tuple(mouth), tuple(facing), 0.55)], clips=clips, bend=0.35)


def _pump_hose_points(L):
    tip, d = _pump_inlet(L)
    pts = _engine_tube_points(L)
    t_end = (PUMP_TUBE_END - Vector(pts[-2])).normalized()
    points = [
        tuple(PUMP_TUBE_END - t_end * 0.6),
        tuple(PUMP_TUBE_END + t_end * 0.5),
        (tip.x + 1.0, tip.y + 0.45, tip.z + 1.15),
        tuple(tip + d * 0.75),
        tuple(tip - d * PUMP_HOSE_ON),
    ]
    return points, t_end, tip, d


def pump_hose(L):
    points, t_end, tip, d = _pump_hose_points(L)
    return plumbing.hose(points, PUMP_HOSE_R, 0.45, [(tuple(PUMP_TUBE_END), tuple(t_end), TUBE_R, 0.6), (tuple(tip), tuple(d), 0.13, PUMP_HOSE_ON)], 12, 5)


# where each sender sits: (x, y) of its hole, and the ways its outlet and float arm point
SENDER_DIRS = {"mid": ((0.0, -1.0), (-0.8, 0.0, 0.0)), "aft": ((1.0, 0.0), (-0.3, 0.9, 0.0))}


def _sender_place(L, which):
    """(centre, top of the tank at the sender hole) for the "mid" or "aft" sender."""
    if which == "mid":
        return MID_SENDER, _mid_box_spec(L)["zs"]
    return AFT_SENDER, _aft_dims(L)["zt"]


def sender_terminal(L, which):
    """Where the gauge wire meets the sender ("mid" or "aft"): the top of its terminal block, and the way the
    wire leaves it (straight up). Vehicle frame, inches. For the electrical harness."""
    (cx, cy), top = _sender_place(L, which)
    fd = Vector(SENDER_DIRS[which][1]).normalized()
    f1 = _sender_stack(top)["flange"][1]
    return (cx - fd.x * 0.75, cy - fd.y * 0.75, f1 + 0.5), (0.0, 0.0, 1.0)


def valve_terminal(L):
    """The selector valve solenoid's two-pin connector: the pins' tips (midway between them) and the way the
    harness plug pushes on (it comes down onto them, so the wire leaves straight up). Vehicle frame, inches."""
    web, _zb = _valve_frame(L)
    return (web - 0.85, VALVE_Y[1] - 0.73, VALVE_Z[1] + 0.5), (0.0, 0.0, 1.0)


def _sender_nipple_end(centre, top, out_dir):
    od = Vector((out_dir[0], out_dir[1], 0.0)).normalized()
    f1 = _sender_stack(top)["flange"][1]
    return Vector((centre[0], centre[1], f1 + 0.52)) + od * 1.0


def _mid_tube_points(L):
    _mouth, _facing, start = _port_mouth(L, "mid")
    box = _mid_box_spec(L)
    zx = box["zm"] + 0.25  # over the body's top, behind crossmember 2 and the cab
    nipple_end = _sender_nipple_end(MID_SENDER, box["zs"], SENDER_DIRS["mid"][0])
    _m, _f, end = _nipple_mouth(nipple_end, (0.0, -1.0, 0.0))
    y_cross = MID_STEP_Y0 - 0.6
    pts = [
        tuple(start),
        (start.x, 70.4, start.z),
        (MID_TUBE_X_BOLT, 72.0, start.z),  # inboard of the rear cab mount bolt in the channel (y 73.1..73.9)
        (MID_TUBE_X_BOLT, 74.4, start.z + 0.15),
        (MID_TUBE_X_BOLT + 0.1, 75.6, zx),
        (box["x1"] - 0.6, y_cross, zx),
        (end.x, y_cross, zx),
        (end.x, y_cross, end.z),
        tuple(end),
    ]
    return pts, nipple_end


def line_mid(L):
    pts, nipple_end = _mid_tube_points(L)
    m0, f0, _s0 = _port_mouth(L, "mid")
    m1, f1, _s1 = _nipple_mouth(nipple_end, (0.0, -1.0, 0.0))
    return _nylon(pts, ends=[(tuple(m0), tuple(f0), 0.55), (tuple(m1), tuple(f1), 0.55)], bend=0.45)


def _aft_tube_points(L):
    mouth, _facing, start = _port_mouth(L, "aft")
    dims = _aft_dims(L)
    nipple_end = _sender_nipple_end(AFT_SENDER, dims["zt"], SENDER_DIRS["aft"][0])
    _m, _f, end = _nipple_mouth(nipple_end, (1.0, 0.0, 0.0))
    pts = [tuple(start), (start.x, 69.6, start.z)]
    for y in (71.5, 75.0, 79.0, 83.0, 87.0, 91.0, 95.0, 100.0, 110.0, 120.0, 130.0, 137.0):
        pts.append(_rail_point(L, y, AFT_TUBE_DX, AFT_TUBE_DZ))
    _xo, xi, zb, _zt = L.rail(139.5)
    pts += [(xi - 1.0, 140.6, zb + 0.75), (end.x + 2.2, end.y - 0.2, end.z + 0.35), tuple(end)]
    return pts, nipple_end


def line_aft(L):
    pts, nipple_end = _aft_tube_points(L)
    m0, f0, _s0 = _port_mouth(L, "aft")
    m1, f1, _s1 = _nipple_mouth(nipple_end, (1.0, 0.0, 0.0))
    clips = _clips(L, (79.0, 91.0, 103.0, 120.0, 133.0), AFT_TUBE_DX, AFT_TUBE_DZ)
    return _nylon(pts, ends=[(tuple(m0), tuple(f0), 0.55), (tuple(m1), tuple(f1), 0.55)], clips=clips, bend=0.45)


# =============================================================================== build


def build(b, L):
    b.assembly("fuel")
    b.assembly("fuel.mid_tank")
    box = _mid_box_spec(L)
    hole_r = L.spec.dim("fuel.mid_tank.sender_hole") / 2.0
    b.part("fuel.mid_tank.tank", mid_tank(L), origin=((box["x0"] + box["x1"]) / 2.0, (box["y0"] + box["y1"]) / 2.0, box["z0"]))
    top = box["zs"]
    b.part("fuel.mid_tank.sender", sender(MID_SENDER, top, box["z0"], hole_r, *SENDER_DIRS["mid"]), origin=(MID_SENDER[0], MID_SENDER[1], top), material=["steel_stamped", "plastic_black"])
    b.part("fuel.mid_tank.lock_ring", lock_ring(MID_SENDER, top, hole_r), origin=(MID_SENDER[0], MID_SENDER[1], top))
    b.part("fuel.mid_tank.sender_gasket", sender_gasket(MID_SENDER, top, hole_r), origin=(MID_SENDER[0], MID_SENDER[1], top))
    b.part("fuel.mid_tank.vapor_valve", vapor_valve(MID_VENT, top), origin=(MID_VENT[0], MID_VENT[1], top), material=["plastic_black", "rubber_black"])
    bolt = kit.bolt_nut_mesh(DRAWN["mid_strap_bolt"][0], DRAWN["mid_strap_bolt"][1], SHEET + STRAP_T)
    nut = fasteners.nut_mesh(DRAWN["mid_strap_nut"])
    for which in ("front", "rear"):
        g = _mid_strap_geometry(L, which)
        b.part(f"fuel.mid_tank.strap_{which}", mid_strap(L, which), origin=g["bolt"], material=["steel_stamped", "rubber_black"])
        b.fasteners(f"fuel.mid_tank.strap_{which}.bolt", f"Midship tank {which} strap bolt and nuts", bolt, [(g["bolt"], (0.0, 0.0, 1.0), bolt), (g["rod"], (0.0, 0.0, 1.0), nut)])
    b.part("fuel.mid_tank.shield", mid_shield(L), origin=(box["x1"], box["y0"], box["zm"]))
    b.part("fuel.mid_tank.skid_plate", mid_skid_plate(L), origin=(box["x1"], box["y0"], box["z0"]))

    screw = fasteners.machine_screw_mesh("8", 0.5, head="pan")
    for which, tank in (("mid", "mid_tank"), ("aft", "aft_tank")):
        if which == "aft":
            dims = _aft_dims(L)
            b.assembly("fuel.aft_tank")
            b.part("fuel.aft_tank.tank", aft_tank(L), origin=(0.0, dims["yc"], dims["z0"]))
            atop = dims["zt"]
            b.part("fuel.aft_tank.sender", sender(AFT_SENDER, atop, dims["z0"], 1.8125, *SENDER_DIRS["aft"]), origin=(AFT_SENDER[0], AFT_SENDER[1], atop), material=["steel_stamped", "plastic_black"])
            b.part("fuel.aft_tank.lock_ring", lock_ring(AFT_SENDER, atop, 1.8125), origin=(AFT_SENDER[0], AFT_SENDER[1], atop))
            b.part("fuel.aft_tank.sender_gasket", sender_gasket(AFT_SENDER, atop, 1.8125), origin=(AFT_SENDER[0], AFT_SENDER[1], atop))
            b.part("fuel.aft_tank.vapor_valve", vapor_valve(AFT_VENT, atop), origin=(AFT_VENT[0], AFT_VENT[1], atop), material=["plastic_black", "rubber_black"])
            # the two straps run fore and aft over the top, one each side
            for strap, x in (("lh", 8.0), ("rh", -8.0)):
                b.part(f"fuel.aft_tank.strap_{strap}", aft_strap(L, strap), origin=(x, dims["yc"], atop))
            for side in ("lh", "rh"):
                b.part(f"fuel.aft_tank.skid_plate_{side}", _aft_pan(L, side), origin=((8.0 if side == "lh" else -8.0), dims["yc"], dims["z0"]), material=["paint_chassis_black", "rubber_black"])
        y, z = L.filler_door[which]
        b.part(f"fuel.{tank}.filler", filler(L, which), origin=(_filler_head_axis(L, which)[0], y, z), material=["steel_stamped", "rubber_black", "plastic_black"])
        b.fasteners(f"fuel.{tank}.filler.screw", "Filler pipe to body screw", screw, _screw_points(L, which))
        b.fasteners(f"fuel.{tank}.filler.clamp", "Filler hose clamp", plumbing.clamp_mesh(2.0 * FILLER_HOSE_R), _clamp_points(L, which))
        b.part(f"fuel.{tank}.filler_door", filler_door(L, which), origin=(L.body_half, y - L.filler_door_size[0] / 2.0, z))

    web, _zb = _valve_frame(L)
    b.part("fuel.selector_valve", selector_valve(L), origin=(web, (VALVE_Y[0] + VALVE_Y[1]) / 2.0, VALVE_Z[0]))
    b.part("fuel.line_mid", line_mid(L), material=["plastic_natural", "plastic_black"])
    b.part("fuel.line_aft", line_aft(L), material=["plastic_natural", "plastic_black"])
    b.part("fuel.line_engine", line_engine(L), material=["plastic_natural", "plastic_black"])
    b.part("fuel.pump_hose", pump_hose(L))
