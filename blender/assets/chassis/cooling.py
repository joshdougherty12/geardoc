"""Cooling system outside the engine: radiator and cap, its mounting, fan guard, hoses, recovery bottle.

The radiator's core and tank sizes and which tank carries which neck are a
maker's figures for the replacement aluminium radiator (reference rows
``cooling.radiator.*``). How it is held (tank ears bolted to the support at
the top, feet in cups on the support at the bottom), the fan guard's shape and
the bottle's place follow the 1985 Ford manual and parts drawings for the
4.9L; every size and position of those pieces is an estimate.
"""

from mathutils import Vector

from f150 import fasteners
from f150.shapes import cyl_between, xcyl, ycyl, yprism
from f150.solid import Solid, arc

from ..engine import ports
from . import plumbing

DRAWN = {
    "radiator_hose_wall": 0.19,  # hose wall, so the outside diameter drawn is the published bore plus twice this
    "heater_hose_od": 0.95,  # 5/8 in heater hose
    "overflow_hose_od": 0.42,
    "radiator_bolt": "M8 x 1.25 x 38 mm hex, washer head (members' parts list); drawn as 5/16 in",
}

GUARD_R = 10.3  # fan guard's inside radius, round the fan's axis
GUARD_T = 0.12
GUARD_ARC = (45.0, 135.0)  # a quarter circle over the top of the fan
EAR = 1.7  # how far each tank's mounting ear stands out from the tank
PAD_T = 0.25  # rubber pad under each tank's foot
CUP_T = 0.1  # cup sheet


def d_bore(L, which):
    return L.spec.dim(f"cooling.{which}_hose.bore")


def tanks(L):
    """(side, inner x, outer x, outward sign) for the two end tanks."""
    lh = L.rad_tank_lh
    rh = L.rad_tank_rh
    return [("lh", lh[0], lh[1], 1.0), ("rh", rh[1], rh[0], -1.0)]


def ear_hole(L, side):
    """Centre of the bolt hole in a tank's ear (on the ear's front face) and the ear's fore-aft extent."""
    for s, inner, outer, sign in tanks(L):
        if s == side:
            y0 = L.rad_y[0]
            return Vector((outer + sign * EAR * 0.55, y0, L.rad_z[1] - 0.95)), (y0, y0 + 0.55)
    raise ValueError(side)


def radiator(L):
    """Core (material 0, aluminium) and the two plastic end tanks with their necks, ears, filler and drain (material 1)."""
    cx = L.rad_core_x
    y0, y1 = L.rad_y
    cy0, cy1 = L.rad_core_y
    z0, z1 = L.rad_z
    cz0, cz1 = L.rad_core_z
    # core: a field of fins with the flat tubes standing proud of it, between a top and a bottom channel
    core = Solid.block(-cx, cx, cy0 + 0.04, cy1 - 0.04, cz0, cz1)
    pitch = (cz1 - cz0) / 38.0
    for k in range(38):
        z = cz0 + pitch * (k + 0.5)
        core.join(Solid.block(-cx, cx, cy0, cy1, z - 0.045, z + 0.045))
    core.join(
        Solid.block(-cx, cx, cy0 - 0.12, cy1 + 0.12, cz1, z1 - 0.05, chamfer=0.03),
        Solid.block(-cx, cx, cy0 - 0.12, cy1 + 0.12, z0 + 0.05, cz0, chamfer=0.03),
    )
    plastic = None
    for side, inner, outer, sign in tanks(L):
        xa, xb = min(inner, outer), max(inner, outer)
        tank = Solid.rbox(xb - xa, y1 - y0, z1 - z0, 0.5, rt=0.25, rb=0.25, steps=3).move((xa + xb) / 2.0, (y0 + y1) / 2.0, z0)
        hole, (ey0, ey1) = ear_hole(L, side)
        ex0, ex1 = sorted((outer - sign * 0.2, outer + sign * EAR))
        ear = Solid.block(ex0, ex1, ey0, ey1, hole.z - 0.75, hole.z + 0.7, chamfer=0.08)
        ear.join(Solid.block(ex0, ex1, ey1 - 0.12, y1 - 0.4, hole.z - 0.12, hole.z + 0.12))  # rib back along the tank
        ear.cut(ycyl(0.5, ey0 - 0.1, ey1 + 0.1, hole.x, hole.z, 20))
        tank.join(ear)
        plastic = tank if plastic is None else plastic.join(tank)
    # necks: inlet high on the left tank, outlet low on the right tank, both toward the engine
    inlet_r = d_bore(L, "upper") / 2.0
    outlet_r = d_bore(L, "lower") / 2.0
    i, o = L.rad_inlet, L.rad_outlet
    plastic.join(
        ycyl(inlet_r, y1 - 0.15, i.y, i.x, i.z, 24),
        ycyl(inlet_r + 0.07, i.y - 0.3, i.y - 0.08, i.x, i.z, 24),
        ycyl(outlet_r, y1 - 0.15, o.y, o.x, o.z, 24),
        ycyl(outlet_r + 0.07, o.y - 0.3, o.y - 0.08, o.x, o.z, 24),
    )
    # filler neck with the overflow nipple on top of the left tank, drain cock low at the rear of the right tank
    f = L.rad_filler
    plastic.join(
        Solid.cyl(0.92, f.z - 0.1, f.z + 0.5, 24).move(f.x, f.y, 0.0),
        Solid.cyl(1.0, f.z + 0.38, f.z + 0.5, 24).move(f.x, f.y, 0.0),
        xcyl(0.13, f.x + 0.8, f.x + 1.7, f.y, f.z + 0.12, 8),
    )
    dx = (L.rad_tank_rh[0] + L.rad_tank_rh[1]) / 2.0
    drain = ycyl(0.2, y1 - 0.1, y1 + 0.45, dx, z0 + 0.7, 8)
    drain.join(Solid.block(dx - 0.35, dx + 0.35, y1 + 0.45, y1 + 0.55, z0 + 0.62, z0 + 0.78))
    plastic.join(drain)
    plastic.cut(
        ycyl(inlet_r - 0.1, y1 - 0.6, i.y + 0.1, i.x, i.z, 16),
        ycyl(outlet_r - 0.1, y1 - 0.6, o.y + 0.1, o.x, o.z, 16),
    )
    return core.join(plastic, material=1)


def cap(L):
    """Radiator cap, drawn standing on the filler neck's foot."""
    body = Solid.cyl(1.12, 0.3, 0.72, 28, chamfer=0.08)
    body = body.fuse(Solid.cyl(0.5, 0.7, 0.8, 16), Solid.block(-1.42, 1.42, -0.3, 0.3, 0.36, 0.5))
    body.cut(Solid.cyl(1.04, 0.2, 0.53, 28))  # it fits over the neck's top lip
    return body


def insulator(L, side):
    """Rubber insulator (material 0) with its steel sleeve (material 1) in a tank's ear: origin at the hole's front."""
    hole, (ey0, ey1) = ear_hole(L, side)
    t = ey1 - ey0
    rubber = Solid.tube(0.5, 0.24, 0.0, t, 20)
    rubber.join(Solid.tube(0.7, 0.24, -0.12, 0.0, 20), Solid.tube(0.7, 0.24, t, t + 0.12, 20))
    sleeve = Solid.tube(0.24, 0.165, -0.12, t + 0.14, 16)
    return rubber.join(sleeve, material=1).rot("x", -90)  # local +Z to +Y (rearward)


def bolt_points(L):
    """Bearing face of each radiator bolt's head (the rear end of its sleeve) and the way the head faces."""
    out = []
    for side in ("lh", "rh"):
        hole, (ey0, ey1) = ear_hole(L, side)
        out.append((Vector((hole.x, ey1 + 0.14, hole.z)), Vector((0.0, 1.0, 0.0))))
    return out


def lower_pad(L, side):
    """Rubber pad in a cup on the support, under one tank's foot."""
    inner, outer = (L.rad_tank_lh if side == "lh" else (L.rad_tank_rh[1], L.rad_tank_rh[0]))
    xa, xb = min(inner, outer) - 0.15, max(inner, outer) + 0.15
    y0, y1 = L.rad_y[0] - 0.05, L.rad_y[1] + 0.15
    z = L.rad_z[0]
    pad = Solid.block(xa, xb, y0, y1, z - PAD_T, z)
    pad.join(
        Solid.block(xa, xb, y1 - 0.15, y1, z, z + 0.6),
        Solid.block(xa, xa + 0.12, y0 + 0.4, y1, z, z + 0.6),
        Solid.block(xb - 0.12, xb, y0 + 0.4, y1, z, z + 0.6),
    )
    return pad


def support_cups(L):
    """The two cups spot-welded to the radiator support's rear face (part of the support; joined to it there)."""
    cups = None
    for side in ("lh", "rh"):
        inner, outer = (L.rad_tank_lh if side == "lh" else (L.rad_tank_rh[1], L.rad_tank_rh[0]))
        xa, xb = min(inner, outer) - 0.15 - CUP_T, max(inner, outer) + 0.15 + CUP_T
        y0, y1 = L.support_y[1], L.rad_y[1] + 0.15 + CUP_T
        zf = L.rad_z[0] - PAD_T
        cup = Solid.block(xa, xb, y0, y1, zf - CUP_T, zf)
        cup.join(
            Solid.block(xa, xb, y1 - CUP_T, y1, zf - CUP_T, zf + 0.9),
            Solid.block(xa, xa + CUP_T, y0, y1, zf - CUP_T, zf + 0.9),
            Solid.block(xb - CUP_T, xb, y0, y1, zf - CUP_T, zf + 0.9),
            Solid.block(xa, xb, y0, y0 + CUP_T, zf - CUP_T, zf + 1.6),  # flange spot-welded to the support
        )
        cups = cup if cups is None else cups.join(cup)
    return cups


def fan_axis(L):
    """A point on the fan's axis at the fan, and the truck-frame height and side of that axis."""
    E = L.E
    return L.eng((E.wp_x, E.fan_y, E.wp_z))


def fan_guard(L):
    """Fan guard (no A/C): a quarter-circle strip over the top of the fan, from the radiator back over the blades,
    held by a strap to the radiator's top channel and a second one part-way down on the left."""
    a = fan_axis(L)
    g0, g1 = GUARD_ARC
    y0, y1 = L.rad_core_y[1] + 0.3, a.y + 1.0
    outline = arc(GUARD_R + GUARD_T, g0, g1, 24, centre=(a.x, a.z)) + arc(GUARD_R, g1, g0, 24, centre=(a.x, a.z))
    strip = yprism(outline, y0, y1)
    for y in (y0, y1 - 0.3):  # stiffening flanges at the two ends
        bead = arc(GUARD_R + GUARD_T + 0.18, g0, g1, 24, centre=(a.x, a.z)) + arc(GUARD_R + GUARD_T - 0.02, g1, g0, 24, centre=(a.x, a.z))
        strip.join(yprism(bead, y, y + 0.3))
    # top strap: up from the strip to the radiator's top channel
    top = a.z + GUARD_R + GUARD_T
    face = L.rad_core_y[1] + 0.14
    zc = L.rad_core_z[1] + 0.05
    strap = Solid.block(a.x - 0.7, a.x + 0.7, face, y0 + 1.6, top - 0.02, top + 0.1)
    strap.join(Solid.block(a.x - 0.7, a.x + 0.7, face, face + 0.1, top - 0.02, zc))
    strip.join(strap)
    # second strap part-way down the left side, to the left tank's inboard face
    ang = 60.0
    import math
    px = a.x + (GUARD_R + GUARD_T) * math.cos(math.radians(ang))
    pz = a.z + (GUARD_R + GUARD_T) * math.sin(math.radians(ang))
    inner = L.rad_tank_lh[0]
    side = Solid.block(px - 0.1, inner - 0.02, y0, y0 + 1.2, pz - 0.6, pz + 0.6)
    side.cut(Solid.block(px - 0.3, inner - 0.12, y0 + 0.1, y0 + 1.3, pz - 0.7, pz + 0.7))
    side.join(Solid.block(inner - 0.12, inner - 0.02, y0 - 0.3, y0 + 1.2, pz - 0.6, pz + 0.6))
    side.join(Solid.block(px - 0.6, px + 0.4, y0, y0 + 0.12, pz - 0.6, pz + 0.6))
    return strip.join(side)


def upper_hose(L):
    E = L.E
    p, dvec = ports.upper_hose(E)
    p, dvec = L.eng(p), L.eng_dir(dvec)
    r = d_bore(L, "upper") / 2.0 + DRAWN["radiator_hose_wall"]
    back = Vector((0.0, 1.0, 0.0))
    i = L.rad_inlet
    points = [
        plumbing.onto(p, dvec, 0.9),
        plumbing.off(p, dvec, 1.0),
        (p.x + 3.4, p.y - 0.1, p.z + 3.1),
        (i.x - 6.3, p.y - 0.9, i.z - 0.4),
        (i.x - 1.6, i.y + 4.6, i.z),
        (i.x, i.y + 2.2, i.z),
        tuple(i - back * 1.3),
    ]
    sockets = [(p, dvec, 0.87, 0.9), (i, back, d_bore(L, "upper") / 2.0 + 0.07, 1.3)]
    return plumbing.hose(points, r, 1.7, sockets, 16), [(p - dvec * 0.45, dvec), (i - back * 0.7, back)], r


def lower_hose(L):
    """From the pump's neck over the alternator, round the outside of the fan and down to the outlet tank."""
    E = L.E
    p, dvec = ports.lower_hose(E)
    p, dvec = L.eng(p), L.eng_dir(dvec)
    r = d_bore(L, "lower") / 2.0 + DRAWN["radiator_hose_wall"]
    back = Vector((0.0, 1.0, 0.0))
    o = L.rad_outlet
    points = [
        plumbing.onto(p, dvec, 0.75),
        plumbing.off(p, dvec, 1.4),
        (-13.9, p.y + 0.05, p.z + 0.55),
        (o.x, -11.4, o.z + 0.7),
        (o.x, o.y + 2.3, o.z),
        tuple(o - back * 1.3),
    ]
    sockets = [(p, dvec, 0.95, 0.75), (o, back, d_bore(L, "lower") / 2.0 + 0.07, 1.3)]
    return plumbing.hose(points, r, 1.9, sockets, 16), [(p - dvec * 0.4, dvec), (o - back * 0.7, back)], r


def heater_hose(L, which):
    """Heater hose from its engine nipple back along the right of the engine, beside the valve cover, then across
    behind the engine to its tube in the dash panel. The two hoses run one above the other."""
    E = L.E
    r = DRAWN["heater_hose_od"] / 2.0
    lane_x, z_front, z_rear = L.heater_lane
    y_cross = L.firewall_y - 1.05
    head_front, head_rear = -3.0, 22.0
    if which == "pump":
        # the nipple stands under the water outlet housing, on its left: up beside the housing, over its top,
        # then down the right side as the upper hose of the pair; behind the head it climbs and crosses over to
        # the farther heater tube
        p, dvec = ports.heater_pump(E)
        p, dvec = L.eng(p), L.eng_dir(dvec)
        tube = L.heater_tubes[1]
        lead = [
            plumbing.onto(p, dvec, 0.35),
            plumbing.off(p, dvec, 0.3),
            (1.3, p.y + 0.2, p.z + 2.0),
            (1.3, -4.75, 40.0),
            (0.1, -4.75, 40.75),
            (lane_x + 0.2, -4.75, 40.75),
            (lane_x, -3.6, z_front + 0.95),
        ]
        tail = [
            (lane_x, head_front, z_front + 0.95),
            (lane_x, head_rear, z_rear + 0.95),
            (lane_x, y_cross - 0.9, 41.8),
            (lane_x - 1.0, y_cross, 42.0),
            (tube.x + 1.0, y_cross, 42.0),
            (tube.x, y_cross, tube.z + 0.6),
            (tube.x, L.firewall_y - 0.45, tube.z),
            (tube.x, L.firewall_y + 0.6, tube.z),
        ]
        depth = 0.35
    else:
        # the lower hose of the pair: behind the head it turns across low, under the other, then up to the nearer tube
        p, dvec = ports.heater_outlet(E)
        p, dvec = L.eng(p), L.eng_dir(dvec)
        tube = L.heater_tubes[0]
        lead = [plumbing.onto(p, dvec, 0.4), plumbing.off(p, dvec, 0.25), (lane_x, p.y + 0.3, p.z + 0.65), (lane_x, -3.6, z_front)]
        tail = [
            (lane_x, head_front, z_front),
            (lane_x, head_rear, z_rear),
            (lane_x - 0.4, y_cross - 0.7, z_rear + 0.5),
            (tube.x + 1.2, y_cross - 0.7, z_rear + 0.9),
            (tube.x, y_cross - 0.6, z_rear + 1.6),
            (tube.x, y_cross - 0.2, tube.z - 0.6),
            (tube.x, L.firewall_y - 0.45, tube.z),
            (tube.x, L.firewall_y + 0.6, tube.z),
        ]
        depth = 0.4
    points = lead + tail
    solid = plumbing.hose(points, r, 0.9, [(p, dvec, 0.33, depth)], 12, steps=4)
    solid.join(plumbing.grommet((tube.x, L.firewall_y, tube.z), (0.0, 1.0, 0.0), r - 0.02, r + 0.3))
    return solid


def bottle(L):
    """Combined coolant recovery and washer reservoir: an upright moulding (material 0) with a groove down its
    front, a cap on each chamber, the washer pump low on its inboard side and the coolant hose's nipple
    underneath (material 1 for caps and pump)."""
    x0, x1, y0, y1, z0, z1 = L.bottle
    body = Solid.rbox(x1 - x0, y1 - y0, z1 - z0, 0.7, rt=0.45, rb=0.35, steps=3).move((x0 + x1) / 2.0, (y0 + y1) / 2.0, z0)
    xm = (x0 + x1) / 2.0
    body.cut(Solid.block(xm - 0.12, xm + 0.12, y0 - 0.1, y0 + 0.12, z0 + 1.0, z1 - 1.0))  # the groove down the front
    ym = (y0 + y1) / 2.0
    body.join(Solid.cyl(0.16, z0 - 0.55, z0 + 0.1, 8).move(x0 + 0.75, ym, 0.0))  # coolant hose nipple underneath
    black = Solid.cyl(0.9, z1 - 0.05, z1 + 0.5, 20, chamfer=0.06).move(x0 + 1.5, ym, 0.0)
    black.join(Solid.cyl(0.9, z1 - 0.05, z1 + 0.5, 20, chamfer=0.06).move(x1 - 1.5, ym, 0.0))
    pump = xcyl(0.55, x0 - 1.3, x0 + 0.2, ym + 0.6, z0 + 1.3, 14)
    pump.join(xcyl(0.12, x0 - 1.8, x0 - 1.3, ym + 0.6, z0 + 1.6, 8))
    black.join(pump)
    return body.join(black, material=1)


def bottle_bracket(L):
    """L-shaped bracket: a floor under the bottle and a slotted upright screwed to the inner fender."""
    x0, x1, y0, y1, z0, z1 = L.bottle
    ax = L.apron_x
    floor = Solid.block(x0 + 0.3, ax, y0 + 0.3, y1 - 0.3, z0 - 0.12, z0)
    floor.cut(Solid.cyl(0.4, z0 - 0.3, z0 + 0.2, 10).move(x0 + 0.75, (y0 + y1) / 2.0, 0.0))
    lip = Solid.block(x0 + 0.3, x0 + 0.42, y0 + 0.3, y1 - 0.3, z0 - 0.12, z0 + 0.7)
    upright = Solid.block(ax - 0.12, ax, y0 + 0.6, y1 - 0.6, z0 - 0.12, z0 + 6.5)
    yc = (y0 + y1) / 2.0
    upright.cut(Solid.block(ax - 0.3, ax + 0.1, yc - 0.18, yc + 0.18, z0 + 3.4, z0 + 5.6))  # the slot
    gusset = Solid.block(x1, ax, yc - 0.06, yc + 0.06, z0, z0 + 2.0)
    return floor.join(lip, upright, gusset)


def overflow_hose(L):
    """From the filler neck's nipple down the outboard side of the left tank to the nipple under the bottle."""
    f = L.rad_filler
    x0, x1, y0, y1, z0, z1 = L.bottle
    r = DRAWN["overflow_hose_od"] / 2.0
    start = (f.x + 1.7, f.y, f.z + 0.12)
    end = (x0 + 0.75, (y0 + y1) / 2.0, z0 - 0.55)
    ox = L.rad_tank_lh[1] + 0.95
    points = [
        (start[0] - 0.55, start[1], start[2]),
        (ox, start[1], start[2]),
        (ox, start[1] + 0.5, start[2] - 3.0),
        (ox, start[1] + 0.5, z0 - 1.3),
        (end[0], end[1], z0 - 1.3),
        (end[0], end[1], end[2] + 0.4),
    ]
    return plumbing.hose(points, r, 0.8, [(start, (1.0, 0.0, 0.0), 0.13, 0.55), (end, (0.0, 0.0, -1.0), 0.16, 0.4)], 8)


def build(b, L):
    b.assembly("cooling")
    b.part("cooling.radiator", radiator(L), origin=(0.0, (L.rad_y[0] + L.rad_y[1]) / 2.0, L.rad_z[0]), material=["aluminum_cast", "plastic_black"])
    f = L.rad_filler
    b.part("cooling.cap", cap(L), at=(f.x, f.y, f.z), aim=(0.0, 0.0, 1.0), spin=90.0)
    for side in ("lh", "rh"):
        hole, _ = ear_hole(L, side)
        b.part(f"cooling.insulator_{side}", insulator(L, side), at=tuple(hole), material=["rubber_black", "zinc_plated"])
    bolt = fasteners.bolt_mesh("5/16", 1.5, head="washer", across_flats_in=0.512, head_height_in=0.22, washer_od_in=0.8)
    b.fasteners("cooling.radiator.bolt", "Radiator to support bolt", bolt, bolt_points(L))
    b.part("cooling.lower_pad", lower_pad(L, "lh"), index=1)
    b.part("cooling.lower_pad", lower_pad(L, "rh"), index=2)
    b.part("cooling.fan_guard", fan_guard(L))

    upper, upper_clamps, upper_r = upper_hose(L)
    b.part("cooling.upper_hose", upper)
    b.fasteners("cooling.upper_hose.clamp", "Upper hose clamp", plumbing.clamp_mesh(2.0 * upper_r), upper_clamps)
    lower, lower_clamps, lower_r = lower_hose(L)
    b.part("cooling.lower_hose", lower)
    b.fasteners("cooling.lower_hose.clamp", "Lower hose clamp", plumbing.clamp_mesh(2.0 * lower_r), lower_clamps)
    b.part("cooling.heater_hose_pump", heater_hose(L, "pump"))
    b.part("cooling.heater_hose_outlet", heater_hose(L, "outlet"))

    b.part("cooling.recovery_bottle", bottle(L), material=["plastic_natural", "plastic_black"])
    b.part("cooling.recovery_bracket", bottle_bracket(L))
    b.part("cooling.overflow_hose", overflow_hose(L))
