"""Water pump, its pulley, fan clutch and fan, and the water outlet with the thermostat."""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import bolt_circle, cyl_between, hex_bar, ycyl, yprism, yrevolve, ytube
from f150.solid import Solid, fillet_path, lugs

from .layout import DRAWN


def pump_flange_outline(L, margin=0.0):
    return lugs([(dx, dz, 0.33 + margin) for dx, dz in L.wp_bolts] + [(0.0, 0.0, 1.50 + margin)], 0.33, 8)


def lower_neck_path(L):
    """Centre line of the water pump's inlet neck, round the pump's own shaft axis."""
    y0 = L.wp_face_y - L.front
    return [(-0.55, y0 - 0.72, -0.05), (-2.2, y0 - 0.74, 0.15), (-4.3, y0 - 0.76, 0.5)]


def water_pump(L):
    """Externally modelled unit, drawn round its own shaft axis (x = z = 0), block face at y = 0."""
    y0 = L.wp_face_y - L.front  # front of the mounting flange, relative to the block face
    hub_y = L.wp_hub_y - L.front
    nose = hub_y + 0.42  # front of the bearing housing, just behind the hub
    flange = yprism(pump_flange_outline(L), y0, -0.15)
    body = yrevolve([(1.30, y0 + 0.02), (1.30, y0 - 0.35), (0.95, y0 - 0.85), (0.74, y0 - 1.0), (0.74, nose + 0.05), (0.55, nose), (0.0, nose)], segments=36)
    # Inlet for the lower radiator hose: out to the right between the pump's two right-hand bolts, rising a
    # little so the hose clears the alternator's adjusting arm and passes over the alternator, toward the
    # radiator's outlet low on its right-hand tank.
    neck_path = lower_neck_path(L)
    neck_dir = (Vector(neck_path[2]) - Vector(neck_path[1])).normalized()
    neck = Solid.pipe(neck_path, 0.88, 20)
    bead = cyl_between(Vector(neck_path[2]) - neck_dir * 0.22, neck_path[2], 0.95, 20)
    heater = cyl_between((0.55, y0 - 0.62, 0.9), (1.0, y0 - 0.72, 2.3), 0.33, 12)
    bypass = cyl_between((-0.2, y0 - 0.55, 1.0), (-0.2, y0 - 0.65, 1.75), 0.40, 12)
    pump = flange.fuse(body, neck, bead, heater, bypass)
    cuts = [Solid.pipe([neck_path[0], neck_path[1], tuple(Vector(neck_path[2]) + neck_dir * 0.25)], 0.74, 16)]
    cuts.append(cyl_between((0.75, y0 - 0.67, 1.4), (1.05, y0 - 0.73, 2.45), 0.24, 10))
    cuts.append(cyl_between((-0.2, y0 - 0.6, 1.4), (-0.2, y0 - 0.66, 1.9), 0.30, 10))
    for dx, dz in L.wp_bolts:
        cuts.append(ycyl(0.17, y0 - 0.2, 0.0, dx, dz, 10))
    pump.cut(*cuts)
    # Shaft, the hub the pulley bolts to, and the threaded end the fan clutch screws onto.
    seat = L.wp_clutch_seat_y - L.front
    hub = yrevolve(
        [(0.0, seat - 0.62), (0.44, seat - 0.62), (0.47, seat - 0.58), (0.47, seat), (0.62, seat), (0.62, hub_y), (1.42, hub_y), (1.42, hub_y + 0.22), (0.62, hub_y + 0.34), (0.31, hub_y + 0.36), (0.31, nose - 0.1), (0.0, nose - 0.1)],
        segments=28,
    )
    hub.cut(*[ycyl(0.135, hub_y - 0.1, hub_y + 0.3, x, z, 8) for x, z in bolt_circle(4, L.wp_hub_bc, 45.0)])
    pump.join(hub, material=1)
    return pump


def pulley(L):
    hub_y = L.wp_hub_y - L.front
    a = L.belt_a - L.front
    r = L.wp_pulley_r
    profile = [(0.66, hub_y), (1.62, hub_y), (2.32, a + 0.34), (r, a + 0.30), (r, a + 0.25), (r - 0.42, a + 0.06), (r - 0.42, a - 0.06), (r, a - 0.25), (r, a - 0.30)]
    profile += [(r - 0.60, a - 0.32), (r - 0.60, a + 0.24), (1.59, hub_y - 0.07), (0.66, hub_y - 0.07)]
    disc = yrevolve(profile, segments=56, closed=True)
    disc.cut(*[ycyl(0.17, hub_y - 0.2, hub_y + 0.1, x, z, 8) for x, z in bolt_circle(4, L.wp_hub_bc, 45.0)])
    return disc


def fan_clutch(L):
    """Thread-on clutch in its own frame: origin where its nut seats on the pump hub, +Z forward."""
    zf = L.wp_clutch_seat_y - L.fan_y  # the fan's plane
    nut = hex_bar(1.25, 0.0, 0.55)
    nut.cut(Solid.cyl(0.47, -0.1, 0.45, 16))
    shaft = Solid.revolve([(0.0, 0.5), (0.50, 0.5), (0.50, zf - 0.1), (0.0, zf - 0.1)], 24)
    body = Solid.revolve([(0.0, zf + 0.08), (3.30, zf + 0.08), (3.38, zf + 0.2), (3.38, zf + 0.75), (2.9, zf + 1.05), (1.1, zf + 1.25), (0.0, zf + 1.25)], 48)
    for k in range(24):
        fin = Solid.block(1.25, 3.2, -0.035, 0.035, 0.0, 0.22).rot("y", -6.0).rot("z", 15.0 * k)
        body.join(fin.move(0.0, 0.0, zf + 0.98))
    coil = Solid.cyl(0.62, zf + 1.2, zf + 1.42, 20)
    coil.join(Solid.block(-0.55, 0.55, -0.07, 0.07, zf + 1.4, zf + 1.5))
    body.join(shaft)
    body.join(nut, coil, material=1)
    return body


def fan(L):
    """Five-blade steel fan round the shaft axis, spider at y = 0."""
    spider = ytube(3.9, 2.0, -0.04, 0.04, segments=40)
    rings = []
    for radius, chord, pitch in ((3.3, 3.0, 36.0), (6.2, 3.9, 28.0), (L.fan_r, 4.4, 21.0)):
        c, s = math.cos(math.radians(pitch)), math.sin(math.radians(pitch))
        ring = []
        for x, y in ((-chord / 2.0, -0.03), (chord / 2.0, -0.03), (chord / 2.0, 0.03), (-chord / 2.0, 0.03)):
            ring.append((x * c - y * s, x * s + y * c, radius))
        rings.append(ring)
    blade = Solid.loft(rings)
    for k in range(5):
        spider.join(blade.copy().rot("y", 72.0 * k))
    return spider


def heater_nipple(L):
    """Root and tip of the heater hose nipple on the water outlet housing: on its right side, rising, for the
    heater hoses that run back along the right of the engine."""
    t = L.thermostat
    y1 = L.front - 0.03
    return Vector((t.x - 0.45, y1 - 1.05, t.z + 0.35)), Vector((t.x - 1.5, y1 - 1.05, t.z + 0.95))


def thermostat_housing(L):
    t = L.thermostat
    dx = L.thermostat_bolt_dx
    y1 = L.front - 0.03
    flange = yprism(lugs([(t.x - dx, t.z, 0.42), (t.x + dx, t.z, 0.42), (t.x, t.z, 1.12)], 0.42, 8), y1 - 0.42, y1)
    path = fillet_path([(t.x, y1 - 0.2, t.z), (t.x, y1 - 1.35, t.z), (t.x - 0.35, y1 - 2.3, t.z + 1.7)], 0.9, 8)
    neck = Solid.pipe(path, 0.80, 24)
    end = Vector(path[-1])
    tangent = (end - Vector(path[-2])).normalized()
    bead = cyl_between(end - tangent * 0.25, end, 0.87, 24)
    # heater hose nipple on the housing's right side
    n0, n1 = heater_nipple(L)
    nipple = cyl_between(n0, n1, 0.33, 12)
    housing = flange.fuse(neck, bead, nipple)
    cuts = [Solid.pipe(path[:-1] + [tuple(end + tangent * 0.3)], 0.66, 20), ycyl(0.98, y1 - 0.14, y1 + 0.1, t.x, t.z, 28)]
    cuts.append(cyl_between(n0, n1 + (n1 - n0).normalized() * 0.1, 0.24, 10))
    cuts += [ycyl(0.17, y1 - 0.6, y1 + 0.1, t.x + s * dx, t.z, 10) for s in (-1.0, 1.0)]
    return housing.cut(*cuts)


def thermostat(L):
    """Flange in the housing's counterbore, pellet toward the engine."""
    t = L.thermostat
    y1 = L.front - 0.03
    body = yrevolve([(0.62, -0.13), (0.96, -0.13), (0.96, -0.08), (0.80, -0.06), (0.80, 0.25), (0.45, 0.5), (0.30, 0.85), (0.0, 0.85), (0.0, -0.13)], segments=28)
    bridge = Solid.block(-0.62, 0.62, -0.62, -0.13, -0.09, 0.09)
    bridge.cut(Solid.block(-0.42, 0.42, -0.52, -0.1, -0.2, 0.2))
    stem = ycyl(0.09, -0.6, 0.3, segments=8)
    valve = ycyl(0.60, -0.19, -0.13, segments=24)
    return body.join(bridge, stem, valve).move(t.x, y1, t.z)


def build(b, L):
    cx, cz, f = L.wp_x, L.wp_z, L.front
    fan_solid = fan(L).move(cx, L.fan_y, cz)
    b.part("eng.cool.fan", fan_solid, origin=(cx, L.fan_y, cz))
    # (The fan's screws to the clutch are not drawn: no source prints their count.)
    b.part("eng.cool.fan_clutch", fan_clutch(L), at=(cx, L.wp_clutch_seat_y, cz), aim=(0.0, -1.0, 0.0), material=["aluminum_cast", "steel_machined"])
    b.part("eng.cool.pulley", pulley(L).move(cx, f, cz), origin=(cx, L.belt_a, cz))
    size, length = DRAWN["wp_pulley_bolt"]
    b.fasteners(
        "eng.cool.pulley.bolt",
        "Water pump pulley bolt",
        fasteners.bolt_mesh(size, length, head="lock"),
        [((cx + x, L.wp_hub_y - 0.07, cz + z), (0.0, -1.0, 0.0)) for x, z in bolt_circle(4, L.wp_hub_bc, 45.0)],
    )
    b.part("eng.cool.water_pump", water_pump(L).move(cx, f, cz), origin=(cx, f - 1.2, cz), material=["cast_iron", "steel_machined"])
    b.fasteners(
        "eng.cool.water_pump.bolt",
        "Water pump bolt",
        fasteners.bolt_mesh("5/16", 0.875),
        [((cx + dx, L.wp_face_y, cz + dz), (0.0, -1.0, 0.0)) for dx, dz in L.wp_bolts],
    )
    gasket = yprism(pump_flange_outline(L), -0.15, -0.12)
    gasket.cut(ycyl(1.05, -0.3, 0.0, segments=28), *[ycyl(0.17, -0.3, 0.0, dx, dz, 10) for dx, dz in L.wp_bolts])
    b.part("eng.cool.water_pump_gasket", gasket.move(cx, f, cz))

    t = L.thermostat
    b.part("eng.cool.thermostat_housing", thermostat_housing(L))
    b.fasteners(
        "eng.cool.thermostat_housing.bolt",
        "Water outlet housing bolt",
        fasteners.bolt_mesh("5/16", 0.875, head="flange"),
        [((t.x + s * L.thermostat_bolt_dx, f - 0.45, t.z), (0.0, -1.0, 0.0)) for s in (1.0, -1.0)],
    )
    b.part("eng.cool.thermostat", thermostat(L))
    dx = L.thermostat_bolt_dx
    gasket = yprism(lugs([(t.x - dx, t.z, 0.42), (t.x + dx, t.z, 0.42), (t.x, t.z, 1.12)], 0.42, 8), f - 0.03, f)
    gasket.cut(ycyl(0.80, f - 0.1, f + 0.1, t.x, t.z, 24), *[ycyl(0.17, f - 0.1, f + 0.1, t.x + s * dx, t.z, 10) for s in (-1.0, 1.0)])
    b.part("eng.cool.thermostat_gasket", gasket)
