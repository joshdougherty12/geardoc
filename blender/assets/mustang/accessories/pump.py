"""Water pump, its pulley, the fan clutch and fan, the thermostat housing, the bypass hose and the heater fitting."""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import bolt_circle, cyl_between, hex_bar, ycyl, yprism, yrevolve, ystack, ytube
from f150.solid import Solid, fillet_path, lugs

from . import drive, hoses

FAN_BLADES = 7
HOLE = 0.18
SCALLOPS = ((-4.75, 6.1, 0.8), (-4.2, 8.65, 0.85), (4.2, 8.85, 0.7), (2.45, 3.5, 0.8), (-1.2, 3.1, 0.55))  # bites out of the flange between its ears: x, z, radius


def flange_face(L):
    """Front of the pump's mounting flange."""
    return L.pump_face - L.gasket - L.pump_flange


def pads(L):
    """Circles the flange's outline wraps: every bolt, the adjusting arm's boss and the idler bracket's two."""
    out = [(x, z, 0.44) for x, z, _length, _seat in L.pump_bolts]
    out += [(L.pump_x, L.pump_z, 2.9), (-3.4, 5.6, 0.6), (3.5, 5.5, 0.5)]  # the body, and round the two passages
    out.append((*L.arm_boss, 0.46))
    out += [(x, z, 0.42) for x, z in L.idler_bosses]
    return out


def outlets(L, y0, y1, grow=0.0):
    """The two water passages into the timing cover, left and right of the impeller."""
    return [yprism(lugs([(s * 3.25, 5.75, 0.45 + grow), (s * 3.25, 6.6, 0.45 + grow)], 0.45, 6), y0, y1) for s in (-1.0, 1.0)]


def water_pump(L):
    cx, cz = L.pump_x, L.pump_z
    back = L.pump_face - L.gasket
    f = flange_face(L)
    flange = yprism(lugs(pads(L), 0.4, 6), f, back)
    # scallops between the bolts, so the casting reads as ears round a body
    flange.cut(*[ycyl(r, f - 0.5, back + 0.5, x, z, 20) for x, z, r in SCALLOPS])
    outline = lugs([(cx - 3.2, cz - 0.75, 0.55), (cx - 3.2, cz + 0.1, 0.55), (cx + 3.2, cz - 0.75, 0.55), (cx + 3.2, cz + 0.1, 0.55), (cx, cz, 2.75)], 0.5, 9)
    body = ystack([(y, [(cx + (x - cx) * s, cz + (z - cz) * s) for x, z in outline]) for y, s in ((f + 0.05, 1.0), (f - 0.4, 0.98), (f - 0.7, 0.92), (f - 0.82, 0.84))])
    nose = L.hub_face + 0.62  # front of the bearing housing, behind the hub
    snout = yrevolve([(2.45, f - 0.6), (2.4, f - 0.95), (2.0, f - 1.3), (1.3, f - 1.6), (1.08, f - 2.0), (0.98, nose + 0.12), (0.88, nose), (0.0, nose), (0.0, f - 0.6)], cx, cz, 36)
    webs = []
    for k in range(4):
        web = Solid.block(-0.11, 0.11, f - 2.5, f - 0.8, 0.8, 1.9)
        web.cut(Solid.block(-1.0, 1.0, -2.2, 0.0, 0.0, 1.2).rot("x", -50).move(0.0, f - 1.35, 2.0))
        webs.append(web.rot("y", 45.0 + 90.0 * k).move(cx, 0.0, cz))
    # inlet: out of the right side of the body, curving over and down
    tip, d, r = L.port("pump_inlet")
    neck_path = fillet_path([(cx - 0.9, f - 0.75, cz - 0.1), (tip.x + 0.1, tip.y + 0.05, cz + 0.35), tuple(tip)], 1.25, 7)
    neck = Solid.pipe(neck_path, r - 0.03, 24)
    bead = cyl_between(tip - d * 0.28, tip - d * 0.04, r + 0.05, 24)
    # heater nipple and bypass tube
    h, hd, hr = L.port("pump_heater")
    heater = cyl_between(Vector((cx - 1.6, f - 0.7, cz + 0.6)), h, hr - 0.03, 14)
    heater_boss = cyl_between(Vector((cx - 1.6, f - 0.7, cz + 0.6)), h - hd * 0.9, hr + 0.14, 14)
    bp = L.bypass_pump
    br = L.bypass_bore / 2.0
    bypass = cyl_between(Vector((bp.x, bp.y, cz + 1.2)), bp, br, 14)
    bypass_bead = cyl_between(bp - Vector((0.0, 0.0, 0.2)), bp - Vector((0.0, 0.0, 0.05)), br + 0.04, 14)
    bypass_boss = cyl_between(Vector((bp.x, bp.y, cz + 1.2)), Vector((bp.x, bp.y, bp.z - 0.75)), br + 0.14, 14)
    bosses = [ycyl(0.42, L.idler_boss_y, f + 0.05, x, z, 16) for x, z in L.idler_bosses]
    for x, z, _length, seat in L.pump_bolts:
        if seat < f - 0.1:
            bosses.append(ycyl(0.4, seat, f + 0.05, x, z, 16))
            bosses.append(yprism(lugs([(cx + (x - cx) * 0.72, cz + (z - cz) * 0.72, 0.2), (x, z, 0.28)], 0.28, 5), max(seat + 0.5, f - 1.1), f))
    pump = flange.fuse(body, snout, neck, bead, heater, heater_boss, bypass, bypass_bead, bypass_boss, *bosses, *webs)
    cuts = [ycyl(2.15, f - 0.35, back + 0.1, cx, cz, 32)]  # impeller pocket
    cuts += outlets(L, f - 0.1, back + 0.1)
    cuts += [Solid.block(cx + min(0.0, s * 3.3), cx + max(0.0, s * 3.3), f - 0.1, back + 0.1, cz - 0.5, cz + 0.1) for s in (-1.0, 1.0)]
    cuts.append(cyl_between(tip - d * 1.2, tip + d * 0.2, r - 0.14, 18))
    cuts.append(cyl_between(h - hd * 1.0, h + hd * 0.2, hr - 0.1, 10))
    cuts.append(cyl_between(bp - Vector((0.0, 0.0, 0.9)), bp + Vector((0.0, 0.0, 0.2)), br - 0.09, 10))
    cuts += [ycyl(HOLE, seat - 0.2, back + 0.2, x, z, 12) for x, z, _length, seat in L.pump_bolts]
    cuts.append(ycyl(HOLE, f - 0.3, back + 0.2, *L.arm_boss, 12))
    cuts += [ycyl(HOLE, L.idler_boss_y - 0.2, f, x, z, 12) for x, z in L.idler_bosses]
    return pump.cut(*cuts)


def gasket(L):
    sheet = yprism(lugs(pads(L), 0.4, 6), L.pump_face - L.gasket, L.pump_face)
    y0, y1 = L.pump_face - 0.2, L.pump_face + 0.2
    sheet.cut(*[ycyl(r, y0, y1, x, z, 20) for x, z, r in SCALLOPS])
    sheet.cut(ycyl(2.2, y0, y1, L.pump_x, L.pump_z, 32), *outlets(L, y0, y1, 0.05), *[ycyl(HOLE, y0, y1, x, z, 10) for x, z, _length, _seat in L.pump_bolts])
    return sheet


def hub(L):
    """Hub flange, shaft and impeller in one."""
    cx, cz, y = L.pump_x, L.pump_z, L.hub_face
    f = flange_face(L)
    solid = yrevolve([(0.0, y - 0.42), (L.hub_pilot_r - 0.05, y - 0.42), (L.hub_pilot_r, y - 0.36), (L.hub_pilot_r, y), (L.hub_r, y), (L.hub_r, y + 0.24), (0.72, y + 0.3), (0.68, y + 0.55), (L.hub_pilot_r, y + 0.55), (L.hub_pilot_r, f - 0.2), (0.0, f - 0.2)], cx, cz, 32)
    solid.cut(*[ycyl(0.13, y - 0.1, y + 0.3, cx + x, cz + z, 10) for x, z in bolt_circle(4, L.hub_bc, 45.0)])
    disc = ycyl(1.95, f - 0.22, f - 0.12, cx, cz, 28)
    for k in range(6):
        vane = Solid.block(0.55, 1.95, f - 0.14, f + 0.3, -0.05, 0.05).rot("y", 18.0, about=(0.6, 0.0, 0.0)).rot("y", 60.0 * k)
        disc.join(vane.move(cx, 0.0, cz))
    return solid.join(disc)


def pulley(L):
    r, y = L.pump_r, L.hub_face
    web = y - L.pulley_web
    profile = [(r, L.line_alt + 0.36)]
    for line in (L.line_alt, L.line_ps):
        profile += drive.groove(L, r, line)
    edge = L.line_ps - 0.36
    profile += [(r, edge), (r - 0.12, edge - 0.04), (2.08, edge - 0.16), (1.72, web + 0.04), (1.62, web), (L.hub_pilot_r + 0.02, web)]
    profile += [(L.hub_pilot_r + 0.02, y), (1.58, y), (1.92, edge - 0.02), (2.5, edge + 0.12), (r - 0.5, edge + 0.3), (r - 0.5, L.line_alt + 0.36)]
    disc = yrevolve(profile, L.pump_x, L.pump_z, 56, closed=True)
    return disc.cut(*[ycyl(0.15, web - 0.2, y + 0.2, L.pump_x + x, L.pump_z + z, 10) for x, z in bolt_circle(4, L.hub_bc, 45.0)])


def fan_clutch(L):
    cx, cz = L.pump_x, L.pump_z
    y0 = L.hub_face - L.pulley_web  # rear of the flange, on the pulley
    fy, top = L.fan_y, L.clutch_front
    r = L.clutch_r
    body = yrevolve(
        [(0.0, y0), (1.5, y0), (1.5, y0 - 0.22), (0.78, y0 - 0.3), (0.74, y0 - 0.62), (2.0, y0 - 0.66), (r - 0.2, y0 - 0.74), (r, y0 - 0.92), (r, y0 - 1.3), (r - 0.18, y0 - 1.44),
         (2.1, y0 - 1.44), (2.0, fy), (1.12, fy), (1.1, top + 0.5), (0.95, top + 0.32), (0.0, top + 0.32)],
        cx, cz, 44,
    )
    body.cut(ycyl(L.hub_pilot_r + 0.02, y0 - 0.4, y0 + 0.1, cx, cz, 16), *[ycyl(0.14, y0 - 0.4, y0 + 0.1, cx + x, cz + z, 10) for x, z in bolt_circle(4, L.hub_bc, 45.0)])
    for k in range(28):
        rear = Solid.block(1.6, r - 0.16, y0 - 0.72, y0 - 0.5, -0.045, 0.045)
        front = Solid.block(2.25, r - 0.12, y0 - 1.6, y0 - 1.42, -0.045, 0.045)
        body.join(rear.join(front).rot("y", 360.0 * k / 28).move(cx, 0.0, cz))
    # the thermostatic coil and its bridge, on the nose
    coil = ytube(0.72, 0.2, top + 0.12, top + 0.32, cx, cz, 24)
    coil.join(ycyl(0.16, top + 0.04, top + 0.32, cx, cz, 12), Solid.block(cx - 0.85, cx + 0.85, top, top + 0.1, cz - 0.16, cz + 0.16, chamfer=0.02))
    return body.join(coil, material=1)


def fan(L):
    """Seven steel blades riveted to a flat spider. Seen from the front it turns clockwise and blows rearward."""
    cx, cz, y = L.pump_x, L.pump_z, L.fan_y
    t = 0.1
    spider = ytube(2.35, 1.14, y - t, y, 0.0, 0.0, 42)
    spider.cut(*[ycyl(0.17, y - 0.3, y + 0.2, x, z, 10) for x, z in bolt_circle(4, L.fan_bc, 45.0)])
    centre = y - 0.32  # the blades stand a little ahead of the spider

    def section(radius, chord, pitch, camber, thick, points, mid):
        c, s = math.cos(math.radians(pitch)), math.sin(math.radians(pitch))
        front, rear = [], []
        for k in range(points):
            u = -0.5 + k / (points - 1)
            bow = camber * (1.0 - 4.0 * u * u)
            x, yy = u * chord * c - bow * s, mid - u * chord * s - bow * c
            front.append((x - thick / 2 * s, yy - thick / 2 * c, radius))
            rear.append((x + thick / 2 * s, yy + thick / 2 * c, radius))
        return front + rear[::-1]

    tip = L.fan_r
    blade = Solid.loft([
        section(3.55, 2.4, 44.0, 0.10, 0.07, 4, centre),
        section(4.6, 2.95, 41.0, 0.20, 0.07, 4, centre),
        section(6.6, 3.55, 38.0, 0.26, 0.07, 4, centre),
        section(tip - 0.35, L.fan_width / math.sin(math.radians(35.0)), 35.0, 0.26, 0.07, 4, centre),
        section(tip, 2.9, 35.0, 0.16, 0.07, 4, centre),
    ])
    arm = Solid.loft([
        section(2.0, 1.75, 0.0, 0.0, t, 2, y - t / 2),
        section(2.5, 1.65, 8.0, 0.0, t, 2, y - t / 2),
        section(3.5, 1.45, 42.0, 0.0, t, 2, centre + 0.09),
        section(5.2, 1.25, 40.0, 0.0, t, 2, centre - 0.12),
    ])
    for k in range(FAN_BLADES):
        a = 360.0 * k / FAN_BLADES
        spider.join(blade.copy().rot("y", a), arm.copy().rot("y", a))
    for k in range(FAN_BLADES):
        for radius in (3.95, 4.75):
            lean = math.radians(41.0)
            rivet = Solid.cyl(0.13, 0.0, 0.07, 8, top_radius=0.07).aim((-math.sin(lean), -math.cos(lean), 0.0), (0.0, centre - 0.18, radius))
            spider.join(rivet.rot("y", 360.0 * k / FAN_BLADES))
    return spider.move(cx, 0.0, cz)


# --------------------------------------------------------------------------- thermostat housing


def outlet_ears(L):
    """The housing's two bolt holes, as (x, z)."""
    f, a, h = L.outlet_face, math.radians(L.outlet_tilt), L.outlet_bolts / 2.0
    return [(f.x + s * h * math.cos(a), f.z + s * h * math.sin(a)) for s in (-1.0, 1.0)]


def outlet_outline(L):
    f = L.outlet_face
    return lugs([(x, z, 0.46) for x, z in outlet_ears(L)] + [(f.x, f.z, 1.08)], 0.4, 8)


def lean(L, solid):
    """Something drawn facing straight ahead, tipped back onto the manifold's pad."""
    return solid.rot("x", -L.outlet_lean, about=tuple(L.outlet_face))


def lean_point(L, x, z, out):
    """A point ``out`` ahead of the pad, as it lies once tipped back."""
    f, n = L.outlet_face, L.outlet_normal
    up = Vector((0.0, n.z, -n.y))
    return f + Vector((x - f.x, 0.0, 0.0)) + up * (z - f.z) + n * out


def thermostat_housing(L):
    f, n = L.outlet_face, L.outlet_normal
    y1 = f.y - L.gasket
    flange = yprism(outlet_outline(L), y1 - 0.38, y1)
    tip, d, r = L.port("outlet")
    dome = yrevolve([(1.06, y1 - 0.36), (1.0, y1 - 0.55), (0.8, y1 - 0.85), (0.0, y1 - 0.9), (0.0, y1 - 0.3), (1.06, y1 - 0.3)], f.x, f.z, 28)
    path = fillet_path([tuple(f + n * 0.25), tuple(f + n * 1.15), tuple(tip - d * 0.9), tuple(tip)], 0.8, 6)
    neck = Solid.pipe(path, r - 0.03, 24)
    bead = cyl_between(tip - d * 0.28, tip - d * 0.04, r + 0.05, 24)
    vx, vy, vz = L.vacuum_boss
    boss = Solid.cyl(0.42, vz - 0.75, vz, 16).move(vx, vy, 0.0)
    housing = lean(L, flange.fuse(dome)).fuse(neck, bead, boss)
    under = lean(L, Solid.block(f.x - 4.0, f.x + 4.0, y1, y1 + 3.0, f.z - 4.0, f.z + 4.0))  # nothing below the pad
    cuts = [under, Solid.pipe(path[1:-1] + [tuple(tip + d * 0.3)], r - 0.15, 18), lean(L, ycyl(L.thermostat_r - 0.14, y1 - 0.5, y1 + 0.1, f.x, f.z, 28))]
    cuts += [lean(L, ycyl(HOLE, y1 - 0.6, y1 + 0.1, x, z, 12)) for x, z in outlet_ears(L)]
    cuts.append(Solid.cyl(0.2, vz - 0.5, vz + 0.1, 12).move(vx, vy, 0.0))
    return housing.cut(*cuts)


def thermostat(L):
    """Flange in the manifold's recess, spring and pellet toward the engine."""
    f = L.outlet_face
    r = L.thermostat_r
    y = f.y
    body = yrevolve([(0.0, y), (r - 0.02, y), (r - 0.02, y + 0.06), (0.8, y + 0.08), (0.74, y + 0.3), (0.42, y + 0.34), (0.42, y + 0.8), (0.3, y + 1.0), (0.3, y + 1.35), (0.0, y + 1.35)], f.x, f.z, 28)
    bridge = Solid.block(-0.66, 0.66, -0.5, 0.02, -0.1, 0.1)
    bridge.cut(Solid.block(-0.42, 0.42, -0.4, 0.1, -0.3, 0.3))
    valve = yrevolve([(0.0, y - 0.1), (0.55, y - 0.06), (0.62, y), (0.0, y)], f.x, f.z, 24)
    legs = Solid.block(-0.72, 0.72, 0.1, 0.95, -0.1, 0.1)
    legs.cut(Solid.block(-0.6, 0.6, 0.0, 0.83, -0.3, 0.3))
    return lean(L, body.join(bridge.join(legs).rot("y", 40).move(f.x, y, f.z), valve, ycyl(0.1, y - 0.46, y, f.x, f.z, 8)))


def thermostat_gasket(L):
    f = L.outlet_face
    sheet = yprism(outlet_outline(L), f.y - L.gasket, f.y)
    return lean(L, sheet.cut(ycyl(L.thermostat_r - 0.12, f.y - 0.2, f.y + 0.2, f.x, f.z, 24), *[ycyl(HOLE, f.y - 0.2, f.y + 0.2, x, z, 10) for x, z in outlet_ears(L)]))


# --------------------------------------------------------------------------- bypass hose, heater fitting


def bypass(L):
    """(hose, clamp placements, outside radius): from the top of the pump, up and back to the manifold's nipple."""
    p, q = L.bypass_pump, L.bypass_intake
    up, front = Vector((0.0, 0.0, 1.0)), Vector((0.0, -1.0, 0.0))
    br = L.bypass_bore / 2.0
    r = br + 0.15
    points = [hoses.onto(p, up, 0.55), (p.x, p.y, q.z), tuple(q - front * 0.5)]
    hose = hoses.hose(points, r, 0.95, [(p, up, br, 0.55), (q, front, br, 0.5)], 16, 7)
    return hose, [(p - up * 0.3, up), (q - front * 0.25, front)], r


def heater_fitting(L):
    tip, d, r = L.port("heater_fitting")
    root = L.heater_fitting_root
    up = Vector((0.0, 0.0, 1.0))
    solid = Solid.cyl(0.42, -0.5, 0.0, 16).move(*root)  # the threads, in the manifold
    solid.join(hex_bar(0.94, 0.0, 0.42).move(*root))
    path = fillet_path([tuple(root + up * 0.4), tuple(root + up * 0.85), tuple(tip)], 0.5, 6)
    solid.join(Solid.pipe(path, r - 0.02, 14), cyl_between(tip - d * 0.2, tip - d * 0.05, r + 0.04, 14))
    return solid


# --------------------------------------------------------------------------- build


def build(b, L):
    cx, cz = L.pump_x, L.pump_z
    f = flange_face(L)
    b.part("eng.cool.water_pump", water_pump(L), origin=(cx, f - 1.0, cz))
    ahead = (0.0, -1.0, 0.0)
    b.fasteners(
        "eng.cool.water_pump.bolt",
        "Water pump bolt",
        fasteners.bolt_mesh("5/16", 1.75, head="washer"),
        [((x, seat, z), ahead, fasteners.bolt_mesh("5/16", length, head="washer")) for x, z, length, seat in L.pump_bolts],
    )
    b.part("eng.cool.water_pump_gasket", gasket(L))
    b.part("eng.cool.water_pump_hub", hub(L), origin=(cx, L.hub_face, cz))
    b.part("eng.cool.pulley", pulley(L), origin=(cx, L.line_ps, cz))
    b.part("eng.cool.fan_clutch", fan_clutch(L), origin=(cx, L.hub_face, cz), material=["aluminum_cast", "steel_machined"])
    seat = L.hub_face - L.pulley_web - 0.22
    b.fasteners(
        "eng.cool.fan_clutch.bolt",
        "Fan clutch bolt",
        fasteners.bolt_mesh("1/4", 0.75, head="lock"),
        [((cx + x, seat, cz + z), ahead) for x, z in bolt_circle(4, L.hub_bc, 45.0)],
    )
    b.part("eng.cool.fan", fan(L), origin=(cx, L.fan_y, cz))
    b.fasteners(
        "eng.cool.fan.bolt",
        "Fan bolt",
        fasteners.bolt_mesh("5/16", 0.75, head="lock"),
        [((cx + x, L.fan_y - 0.1, cz + z), ahead) for x, z in bolt_circle(4, L.fan_bc, 45.0)],
    )

    o = L.outlet_face
    b.part("eng.cool.thermostat_housing", thermostat_housing(L), origin=tuple(o))
    b.fasteners(
        "eng.cool.thermostat_housing.bolt",
        "Thermostat housing bolt",
        fasteners.bolt_mesh("5/16", 1.0, head="lock"),
        [(tuple(lean_point(L, x, z, L.gasket + 0.38)), tuple(L.outlet_normal)) for x, z in outlet_ears(L)],
    )
    b.part("eng.cool.thermostat", thermostat(L), origin=tuple(o))
    b.part("eng.cool.thermostat_gasket", thermostat_gasket(L))
    hose, clamps, r = bypass(L)
    b.part("eng.cool.bypass_hose", hose)
    b.fasteners("eng.cool.bypass_hose.clamp", "Bypass hose clamp", hoses.clamp_mesh(2.0 * r), clamps)
    b.part("eng.cool.heater_fitting", heater_fitting(L), origin=tuple(L.heater_fitting_root))
