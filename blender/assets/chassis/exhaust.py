"""Exhaust system, the version without a catalytic converter.

Ford built the 1985-86 F-150 4x4 4.9L both ways (Exhaust Systems Model Application Chart, research R15
section E); this model draws the "w/o converter" parts list: the inlet pipe is one long pipe from the
exhaust manifold's flange to the muffler, with a heat deflector tray under its front bend, a U-bolt
clamp at the muffler inlet, the muffler with its outlet (tail) pipe, a hanger from the frame at the
muffler's rear head and a rear hanger on the rail's outer web behind the axle.

The muffler's sizes are a replacement maker's (spec rows ``exhaust.muffler.*``); where the system runs
is an estimate set at the top of this file: down the inner side of the right frame rail, outboard of
the starter and bell housing, under the transmission's rear support, the muffler inboard of the right
rail ahead of the rear axle, the tail pipe up over the axle and out behind the right rear wheel.
"""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import cyl_between, yprism, ytube, zprism
from f150.solid import Solid, lugs

from ..drivetrain.parts import band2d, frame
from . import plumbing

# Thread sizes the sources do not settle, drawn like this (see docs/VEHICLE_SPEC.md).
DRAWN = {
    "hanger_muffler_screw": ("5/16", 0.75),  # spec: "5/16-18 or 3/8-16"; the two screws at the muffler's bracket
    "hanger_muffler_nut": "5/16",  # the two nuts on the hanger's studs, over the rail's bottom flange
}

PIPE_R = 1.125  # inlet pipe, 2.25 in: it slips into the muffler's 2.25 in inlet
TAIL_R = 1.0  # outlet and tail pipe, 2 in (spec exhaust.muffler.outlet)
SHEET = 0.15
GASKET_T = 0.12
FLANGE_T = 0.3

# ---- estimates ------------------------------------------------------------------------------------
MUFFLER_AXIS = (-11.6, 16.3)  # x, z of the muffler body's axis: inboard of the right rail, under crossmember 2
MUFFLER_Y0 = 73.0  # front head; the rear head is a body length behind
INLET_OFFSET = (0.6, -1.38)  # inlet neck's axis from the body's (1.5 in, Walker 18319)
OUTLET_OFFSET = (0.0, 1.5)
NECK_LEN = 3.2
CLAMP_Y = MUFFLER_Y0 - 1.8
ROUTE = [  # inlet pipe centre line after its drop from the flange
    (-9.6, 11.4, 26.6),
    (-12.6, 15.6, 23.6),  # outboard of the starter
    (-13.0, 24.0, 19.7),  # beside the bell housing, inside the rail's S-bend
    (-13.0, 33.0, 14.7),  # inboard of the right radius arm bracket
    (-12.8, 40.0, 13.0),  # under the transmission's rear support crossmember
    (-12.6, 47.5, 13.0),
    (-12.0, 60.0, 13.4),
]
TAIL_ROUTE = [  # tail pipe after the outlet neck
    (-11.2, 105.5, 20.2),
    (-11.0, 110.5, 20.6),  # over the axle housing, between the differential and the right shock
    (-11.4, 118.5, 20.2),
    (-14.5, 123.5, 17.2),
    (-20.5, 126.0, 16.1),  # under the right spring
    (-25.8, 130.2, 16.0),
    (-26.6, 133.3, 15.9),  # behind the right rear tire
]
TAIL_TIP = (-30.5, 134.6, 15.6)
REAR_HANGER_Y = 132.1
DEFLECTOR_S = (0.3, 3.0)  # along the pipe's front bend (inches from its second point)


# =============================================================================== helpers


def _plate(a, b, width_dir, width, thickness):
    """Flat plate from ``a`` to ``b``, ``width`` along ``width_dir`` (which also sets the faces' plane)."""
    a, b = Vector(a), Vector(b)
    along = (b - a).normalized()
    across = Vector(width_dir)
    across = (across - along * across.dot(along)).normalized()
    normal = along.cross(across).normalized()
    rings = []
    for p in (a, b):
        rings.append([p + across * (sx * width / 2.0) + normal * (sz * thickness / 2.0) for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
    return Solid.loft(rings)


def _muffler_axes(L):
    x, z = MUFFLER_AXIS
    y1 = MUFFLER_Y0 + L.spec.dim("exhaust.muffler.body_length")
    inlet = (x + INLET_OFFSET[0], z + INLET_OFFSET[1])
    outlet = (x + OUTLET_OFFSET[0], z + OUTLET_OFFSET[1])
    return x, z, y1, inlet, outlet


def _flange_lugs(L):
    lx, _lz, _lr = L.E.exhaust_log
    cy = L.E.mid_y
    return lugs([(lx - 0.3, cy - 1.6, 0.48), (lx - 0.3, cy + 1.6, 0.48), (lx - 0.3, cy, 1.3)], 0.48, 10)


def _flange_frame(L):
    """Engine-frame heights of the manifold flange's face, the gasket and the inlet pipe's flange."""
    lx, lz, _lr = L.E.exhaust_log
    fz = lz - 2.7
    face = fz - 0.1  # underside of the manifold's outlet flange
    return lx - 0.3, L.E.mid_y, face, face - GASKET_T, face - GASKET_T - FLANGE_T


def _stud_points(L):
    x, cy, _face, _g, low = _flange_frame(L)
    return [L.eng((x, cy + s, low)) for s in (-1.6, 1.6)]


# =============================================================================== gasket and inlet pipe


def flange_gasket(L):
    x, cy, face, g, _low = _flange_frame(L)
    gasket = zprism(_flange_lugs(L), g, face)
    gasket.cut(*[Solid.cyl(0.25, g - 0.2, face + 0.2, 14).move(x, cy + s, 0.0) for s in (-1.6, 1.6)], Solid.cyl(0.9, g - 0.2, face + 0.2, 28).move(x, cy, 0.0))
    return gasket.transform(L.truck.matrix("300_i6"))


def _inlet_points(L):
    x, cy, _face, g, low = _flange_frame(L)
    p0 = Vector(L.eng((x, cy, low)))
    down = Vector(L.eng_dir((0.0, 0.0, -1.0))).normalized()
    _mx, _mz, _y1, inlet, _outlet = _muffler_axes(L)
    end = Vector((inlet[0], MUFFLER_Y0 - 1.0, inlet[1]))
    pts = [p0 + down * 0.2, p0 + down * 1.3] + [Vector(p) for p in ROUTE]
    pts += [Vector((inlet[0], MUFFLER_Y0 - 6.5, inlet[1])), end]
    return [tuple(p) for p in pts], p0, down


def inlet_pipe(L):
    pts, p0, down = _inlet_points(L)
    pts = [tuple(p0 - down * 0.05)] + pts
    pipe = plumbing.tube(pts, PIPE_R, 3.0, 22, 6)
    x, cy, _face, g, low = _flange_frame(L)
    flange = zprism(_flange_lugs(L), low, g)
    flange.cut(*[Solid.cyl(0.25, low - 0.2, g + 0.2, 14).move(x, cy + s, 0.0) for s in (-1.6, 1.6)])
    flange.transform(L.truck.matrix("300_i6"))
    # a pressed collar where the pipe meets its flange
    collar = cyl_between(p0 - down * 0.02, p0 + down * 0.45, PIPE_R + 0.18, 24)
    return pipe.join(flange, collar)


def deflector(L):
    """Heat deflector: a pressed tray under the inlet pipe's front bend, two tabs up to the right rail."""
    a, b = Vector(ROUTE[0]), Vector(ROUTE[1])
    u = (b - a).normalized()
    w = (Vector((0.0, 0.0, 1.0)) - u * u.z).normalized()  # the tray's "up", square to the pipe
    v = u.cross(w)
    if v.x > 0.0:  # +v toward the outboard (right) side; a mirrored frame is fine, transform() rewinds the faces
        v = -v
    s0, s1 = DEFLECTOR_S
    half, deep = 1.85, PIPE_R + 0.55
    outline = band2d([(-half, -0.35), (-half, -deep), (half, -deep), (half, -0.35)], 0.06)
    tray = Solid.prism(outline, 0.0, s1 - s0)
    tray.transform(frame(v, w, u, a + u * s0))
    tabs = []
    for s in (s0 + 0.5, s1 - 0.5):
        root = a + u * s + v * half + w * (-0.35)
        xo, _xi, _zb, zt = L.rail(root.y)
        web = -(xo - L.rail_t)  # the right rail's web, inner face
        tip = Vector((web + 0.13, root.y, min(root.z + 1.4, zt - 0.9)))  # the plate is skewed: keep its corners off the web
        tabs.append(_plate(root, tip, u, 0.9, 0.06))
        tabs.append(Solid.block(web + 0.004, web + 0.064, root.y - 0.45, root.y + 0.45, tip.z - 0.8, tip.z + 0.4))  # foot on the web
    return tray.join(*tabs)


# =============================================================================== muffler and tail pipe


def _tail_points(L):
    x, z, y1, _inlet, outlet = _muffler_axes(L)
    pts = [(outlet[0], y1 - 0.4, outlet[1]), (outlet[0], y1 + 3.0, outlet[1])] + list(TAIL_ROUTE) + [TAIL_TIP]
    return pts


def tail_length(L):
    pts = plumbing.run(_tail_points(L), 3.0, 6)
    return sum((Vector(b) - Vector(a)).length for a, b in zip(pts, pts[1:]))


def _hanger_tab(L):
    """The muffler's welded tab on its rear head, outboard and high, for the hanger's two screws."""
    x, z, y1, _inlet, _outlet = _muffler_axes(L)
    r = L.spec.dim("exhaust.muffler.body_diameter") / 2.0
    xt = x - r + 0.85  # tab's inboard face
    return xt - SHEET, xt, y1, y1 + 1.4, z + 1.0, z + 3.2


def _hanger_screw_points(L):
    t0, _t1, y0, y1, z0, z1 = _hanger_tab(L)
    face = t0 - SHEET  # outboard face of the hanger's lower strap
    yc = (y0 + y1) / 2.0 + 0.1
    return [((face, yc, z0 + 0.55), (-1.0, 0.0, 0.0)), ((face, yc, z0 + 1.55), (-1.0, 0.0, 0.0))]


def muffler(L):
    d = L.spec.dim
    x, z, y1, inlet, outlet = _muffler_axes(L)
    y0 = MUFFLER_Y0
    r = d("exhaust.muffler.body_diameter") / 2.0
    body = Solid.cyl(r, y0 + 0.25, y1 - 0.25, 40).rot("x", -90.0).move(x, 0.0, z)
    for ya, yb in ((y0, y0 + 0.3), (y1 - 0.3, y1)):
        body.join(Solid.cyl(r + 0.07, ya, yb, 40).rot("x", -90.0).move(x, 0.0, z))
    for ya, yb in ((y0 - 0.12, y0 + 0.05), (y1 - 0.05, y1 + 0.12)):
        body.join(Solid.cyl(r - 0.35, ya, yb, 40).rot("x", -90.0).move(x, 0.0, z))
    body.join(Solid.block(x - 0.22, x + 0.22, y0 + 0.3, y1 - 0.3, z - r - 0.1, z - r + 0.15))  # lock seam
    inlet_r = d("exhaust.muffler.inlet") / 2.0
    neck = ytube(inlet_r + 0.11, inlet_r + 0.01, y0 - NECK_LEN, y0 + 0.2, inlet[0], inlet[1], 32)
    tail = plumbing.tube(_tail_points(L), d("exhaust.muffler.outlet") / 2.0, 3.0, 20, 6)
    tip = Vector(TAIL_TIP)
    tip_dir = (tip - Vector(TAIL_ROUTE[-1])).normalized()
    tail.cut(cyl_between(tip - tip_dir * 3.0, tip + tip_dir * 0.2, TAIL_R - 0.065, 20))
    t0, t1, ty0, ty1, tz0, tz1 = _hanger_tab(L)
    tab = Solid.block(t0, t1, ty0 - 0.1, ty1, tz0, tz1, chamfer=0.03)
    tab.drill([p for p, _d in _hanger_screw_points(L)], 0.34, axis=(1.0, 0.0, 0.0), segments=10)
    # welded saddle and hanger rod on the tail pipe, for the rear hanger
    yh = REAR_HANGER_Y
    on_pipe = _tail_at(L, yh)
    saddle = Solid.tube(TAIL_R + 0.12, TAIL_R - 0.05, -0.6, 0.6, 24).rot("x", -90.0).move(on_pipe.x, on_pipe.y, on_pipe.z)
    saddle.cut(Solid.block(on_pipe.x - 2, on_pipe.x + 2, on_pipe.y - 1, on_pipe.y + 1, on_pipe.z - 2, on_pipe.z - 0.2))
    rod = cyl_between((on_pipe.x, on_pipe.y, on_pipe.z + TAIL_R), (on_pipe.x, on_pipe.y, on_pipe.z + TAIL_R + 1.45), 0.19, 10)
    return body.join(neck, tail, tab, saddle, rod)


def _tail_at(L, y):
    """The tail pipe's centre where it crosses station ``y`` (first crossing)."""
    pts = plumbing.run(_tail_points(L), 3.0, 6)
    for a, b in zip(pts, pts[1:]):
        a, b = Vector(a), Vector(b)
        if (a.y - y) * (b.y - y) <= 0.0 and a.y != b.y:
            return a.lerp(b, (y - a.y) / (b.y - a.y))
    raise ValueError(f"the tail pipe does not cross y {y}")


# =============================================================================== clamp and hangers


def _clamp_geometry(L):
    _x, _z, _y1, inlet, _outlet = _muffler_axes(L)
    neck_r = L.spec.dim("exhaust.muffler.inlet") / 2.0 + 0.11
    rod_r = 0.1875  # 3/8 in U-bolt (spec: 3/8-16 nuts)
    rc = neck_r + rod_r
    ear_z = inlet[1] - neck_r - 0.05
    return inlet, neck_r, rod_r, rc, ear_z


def clamp_muffler(L):
    """U-bolt over the muffler's inlet neck, legs down through a saddle underneath."""
    (cx, cz), neck_r, rod_r, rc, ear_z = _clamp_geometry(L)
    y = CLAMP_Y
    leg_end = ear_z - SHEET - 0.62
    arc = [(cx + rc * math.cos(math.radians(a)), y, cz + rc * math.sin(math.radians(a))) for a in range(180, -1, -15)]
    path = [(cx - rc, y, leg_end)] + arc + [(cx + rc, y, leg_end)]
    ubolt = Solid.pipe(path, rod_r, 10)
    seat = [(cx + (neck_r + SHEET / 2.0) * math.cos(math.radians(a)), cz + (neck_r + SHEET / 2.0) * math.sin(math.radians(a))) for a in range(232, 309, 12)]
    saddle_pts = [(cx - rc - 0.45, ear_z - SHEET / 2.0), (cx - rc + 0.3, ear_z - SHEET / 2.0)] + seat + [(cx + rc - 0.3, ear_z - SHEET / 2.0), (cx + rc + 0.45, ear_z - SHEET / 2.0)]
    saddle = yprism(band2d(saddle_pts, SHEET), y - 0.45, y + 0.45)
    saddle.drill([(cx - rc, y, ear_z), (cx + rc, y, ear_z)], 2.0 * rod_r + 0.04, segments=10)
    return ubolt.join(saddle)


def _clamp_nut_points(L):
    (cx, _cz), _neck_r, _rod_r, rc, ear_z = _clamp_geometry(L)
    z = ear_z - SHEET
    return [((cx - rc, CLAMP_Y, z), (0.0, 0.0, -1.0)), ((cx + rc, CLAMP_Y, z), (0.0, 0.0, -1.0))]


def _hanger_muffler_layout(L):
    _x, _z, y1, _inlet, _outlet = _muffler_axes(L)
    xo, xi, zb, _zt = L.rail(y1)
    xo, xi = -xo, -xi  # right rail
    web = xo + L.rail_t
    xs = (web + xi) / 2.0
    ys = (y1 - 0.3, y1 + 0.9)
    return xo, xi, zb, xs, ys


def _hanger_stud_points(L):
    _xo, _xi, zb, xs, ys = _hanger_muffler_layout(L)
    return [((xs, y, zb + L.rail_t), (0.0, 0.0, 1.0)) for y in ys]


def hanger_muffler(L):
    """Muffler hanger: plate with two studs under the right rail's bottom flange, rubber block, strap to the muffler's tab."""
    xo, xi, zb, xs, ys = _hanger_muffler_layout(L)
    t0, _t1, ty0, ty1, tz0, _tz1 = _hanger_tab(L)
    yA, yB = ys[0] - 0.55, ys[1] + 0.55
    top = Solid.block(xo + 0.25, xi + 0.15, yA, yB, zb - SHEET, zb - 0.004)
    studs = [Solid.cyl(0.15, zb - SHEET, zb + L.rail_t + 0.65, 10).move(xs, y, 0.0) for y in ys]
    x_leg = xi + 0.05
    leg = Solid.block(x_leg, x_leg + SHEET, yA + 0.3, yB - 0.3, zb - 1.9, zb - SHEET)
    zr0, zr1 = zb - 3.0, zb - 1.75
    block_x0, block_x1 = x_leg - 0.1, t0 - SHEET + 0.05
    lower = Solid.block(t0 - SHEET, t0 - 0.004, ty0 + 0.16, ty1, tz0, zr0 + 0.4)  # starts behind the muffler's rolled head
    lower.drill([p for p, _d in _hanger_screw_points(L)], 0.34, axis=(1.0, 0.0, 0.0), segments=10)
    rubber = Solid.block(min(block_x0, block_x1), max(block_x0, block_x1) + SHEET, yA + 0.3, yB - 0.3, zr0, zr1, chamfer=0.12)
    steel = top.join(*studs, leg, lower)
    return steel.join(rubber, material=1)


def hanger_rear(L):
    """Rear hanger: bracket on the right rail's outer web behind the axle, arm outboard over the spring, rubber link down to the tail pipe's rod."""
    y = REAR_HANGER_Y
    xo, _xi, zb, zt = L.rail(y)
    xo = -xo
    on_pipe = _tail_at(L, y)
    rod_top = on_pipe.z + TAIL_R + 1.45
    plate = Solid.block(xo - SHEET, xo - 0.004, y - 0.8, y + 0.8, zb + 0.6, zt - 1.2)
    z_arm = zb + 0.7
    x_end = on_pipe.x - 0.5
    arm = Solid.block(x_end, xo - SHEET + 0.01, y - 0.45, y + 0.45, z_arm, z_arm + SHEET)
    leg = Solid.block(x_end, x_end + SHEET, y - 0.45, y + 0.45, rod_top + 1.5, z_arm + SHEET)
    rubber = Solid.block(on_pipe.x - 0.55, on_pipe.x + 0.55, y - 0.5, y + 0.5, rod_top - 0.35, rod_top + 1.5, chamfer=0.12)
    rubber.cut(Solid.cyl(0.2, rod_top - 0.6, rod_top + 0.02, 10).move(on_pipe.x, on_pipe.y, 0.0))
    steel = plate.join(arm, leg)
    return steel.join(rubber, material=1)


# =============================================================================== build


def build(b, L):
    b.assembly("exhaust")
    x, cy, _face, _g, low = _flange_frame(L)
    b.part("exhaust.flange_gasket", flange_gasket(L), origin=tuple(L.eng((x, cy, low + FLANGE_T))))
    pts, p0, _down = _inlet_points(L)
    b.part("exhaust.inlet_pipe", inlet_pipe(L), origin=tuple(p0))
    nut = fasteners.nut_mesh("7/16", style="lock")
    down = tuple(L.eng_dir((0.0, 0.0, -1.0)))
    b.fasteners("exhaust.inlet_pipe.flange_nut", "Inlet pipe to manifold nut", nut, [(tuple(p), down) for p in _stud_points(L)])
    b.part("exhaust.deflector", deflector(L), origin=ROUTE[0])
    mx, mz, y1, _inlet, _outlet = _muffler_axes(L)
    b.part("exhaust.muffler", muffler(L), origin=(mx, (MUFFLER_Y0 + y1) / 2.0, mz))
    b.part("exhaust.clamp_muffler", clamp_muffler(L), origin=(_inlet[0], CLAMP_Y, _inlet[1]))
    b.fasteners("exhaust.clamp_muffler.nut", "U-bolt clamp nut", fasteners.nut_mesh("3/8"), _clamp_nut_points(L))
    b.part("exhaust.hanger_muffler", hanger_muffler(L), origin=_hanger_stud_points(L)[0][0], material=["steel_stamped", "rubber_black"])
    screw_nom, screw_len = DRAWN["hanger_muffler_screw"]
    screw = fasteners.bolt_mesh(screw_nom, screw_len)
    stud_nut = fasteners.nut_mesh(DRAWN["hanger_muffler_nut"])
    placements = [(p, d, stud_nut) for p, d in _hanger_stud_points(L)] + [(p, d, screw) for p, d in _hanger_screw_points(L)]
    b.fasteners("exhaust.hanger_muffler.screw", "Muffler hanger nut or screw", stud_nut, placements)
    b.part("exhaust.hanger_rear", hanger_rear(L), origin=(-L.rail(REAR_HANGER_Y)[0], REAR_HANGER_Y, L.rail(REAR_HANGER_Y)[2]), material=["steel_stamped", "rubber_black"])
