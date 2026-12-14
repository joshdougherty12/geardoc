"""Inside the BorgWarner 13-45: input shaft and planetary reduction, output shafts, sprockets and chain,
lockup hub and collar, forks, rail, shift cam, oil pump and filter, speedometer gear, magnet.

No tooth count, pitch or dimension of this unit was found. Everything here is drawn to the
layout rows rated U in docs/VEHICLE_SPEC.md and to plain proportions.
"""

import math

from f150 import fasteners
from f150.shapes import xcyl, xprism, ycyl, yprism, yrevolve, ytube
from f150.solid import Solid, fillet_path

from ..common import gears, kit
from .parts import arc_band, band2d, bore_y, frame, ring_gear_y

TAU = math.tau

# Sizes the sources do not print, drawn like this (see docs/VEHICLE_SPEC.md).
DRAWN = {
    "pump_screw": ("1/4", 0.75),
    "setscrew_d": 0.25,
}

TOOTH = (0.045, 0.055)  # planetary teeth: height above and below the pitch circle
DOG = (1.58, 1.45, 30)  # lockup clutch teeth: tip, root, count
PUMP_Y = (4.45, 5.05)  # behind the adapter face
PUMP_SCREW_R = 1.55
PLATE_Y = (4.30, 4.38)


def _planet_angles(L):
    """For each of the four planets: its place round the sun (degrees) and how far the nearest sun tooth space is from it."""
    step = 360.0 / L.sun_teeth
    out = []
    for k in range(4):
        theta = 90.0 * k
        frac = (theta / step) % 1.0
        delta = -frac * step if frac <= 0.5 else (1.0 - frac) * step
        out.append((theta, delta))
    return out


def input_shaft(L):
    """Hollow input shaft: splined inside for the transmission's output shaft, the sun gear cut on it."""
    t0 = L.t0
    p0, p1 = L.planet_y
    root = L.sun_r - TOOTH[1]
    body = yrevolve(
        [(0.635, t0 + 0.12), (1.05, t0 + 0.12), (1.05, p0 - 0.02), (root, p0 - 0.02), (root, p1), (1.10, p1), (1.10, t0 + 3.45), (0.47, t0 + 3.45), (0.47, t0 + 3.18), (0.635, t0 + 3.18)],
        segments=40,
        closed=True,
    )
    body.cut(gears.spline(2.0 * L.out_spline_r + 0.016, 3.3, L.tc_splines, depth=0.075).rot("x", -90).move(0.0, t0, 0.0))
    sun = ring_gear_y(L.sun_teeth, L.sun_r + TOOTH[0], root, p0, p1)
    bore_y(sun, root - 0.02, p0, p1)
    dogs = ring_gear_y(24, 1.22, 1.10, t0 + 2.75, t0 + 3.45)
    bore_y(dogs, 1.08, t0 + 2.75, t0 + 3.45)
    return body.join(sun, dogs)


def planetary(L):
    """Ring gear, four planets on their carrier, and the sleeve the reduction fork moves."""
    t0 = L.t0
    p0, p1 = L.planet_y
    rr, rs, rp = L.ring_pitch_r, L.sun_r, L.planet_r
    ring = ytube(3.10, rr - TOOTH[0], p0, p1, segments=64)
    ring.cut(ring_gear_y(L.ring_teeth, rr + TOOTH[1], rr - TOOTH[0] - 0.01, p0 - 0.1, p1 + 0.1))
    solid = ring
    step_p = TAU / L.planet_teeth
    for theta, delta in _planet_angles(L):
        a = math.radians(theta)
        x, z = (rs + rp) * math.cos(a), -(rs + rp) * math.sin(a)
        toward_sun = a + math.pi - math.radians(delta) * rs / rp
        planet = ring_gear_y(L.planet_teeth, rp + TOOTH[0], rp - TOOTH[1], p0 + 0.02, p1 - 0.02, x, z, phase=toward_sun - 0.5 * step_p)
        solid.join(planet, ycyl(0.20, p0 - 0.17, p1 + 0.17, x, z, 12))
    solid.join(
        ytube(2.55, 1.25, p0 - 0.17, p0 - 0.05, segments=40),
        ytube(2.55, 1.30, p1 + 0.05, p1 + 0.17, segments=40),
        ytube(1.75, 1.30, p1 + 0.17, p1 + 0.40, segments=40),
    )
    y = L.red_fork_y
    sleeve = yrevolve([(0.81, y - 0.35), (1.40, y - 0.35), (1.40, y - 0.13), (1.18, y - 0.13), (1.18, y + 0.13), (1.40, y + 0.13), (1.40, y + 0.35), (0.81, y + 0.35)], segments=40, closed=True)
    return solid.join(sleeve)


def upper_output(L):
    """Rear output shaft, from its pilot in the input shaft to the thread for the yoke nut."""
    t0 = L.t0
    rb = L.tc_rear_bearing
    by = L.tc_rear_bearing_y
    nut_seat = L.rear_joint.y - L.yoke_depth + L.yoke_base
    body = yrevolve(
        [
            (0.42, t0 + 3.20),
            (0.45, t0 + 3.23),
            (0.45, t0 + 3.45),
            (0.74, t0 + 3.50),
            (0.74, t0 + 4.30),
            (0.85, t0 + 4.30),
            (0.85, t0 + 5.15),
            (0.95, t0 + 5.15),
            (0.95, t0 + 6.90),
            (0.74, t0 + 6.90),
            (0.74, t0 + 7.75),
            (0.80, t0 + 7.80),
            (0.80, t0 + 8.55),
            (rb["bore"] / 2.0, by - rb["w"] / 2.0 - 0.6),
            (rb["bore"] / 2.0, by + rb["w"] / 2.0),
            (0.70, by + rb["w"] / 2.0),
            (0.70, nut_seat - 0.05),
            (0.375, nut_seat),
            (0.375, nut_seat + 0.80),
        ],
        segments=36,
    )
    y = L.red_fork_y
    parts = [
        gears.spline(1.60, 0.76, 24, depth=0.06).rot("x", -90).move(0.0, t0 + 3.52, 0.0),
        gears.spline(1.60, 0.80, 24, depth=0.06).rot("x", -90).move(0.0, t0 + 6.92, 0.0),
        gears.spline(1.50, nut_seat - 0.1 - (by + rb["w"] / 2.0 + 0.1), 30, depth=0.05).rot("x", -90).move(0.0, by + rb["w"] / 2.0 + 0.1, 0.0),
        # the gear that drives the speedometer gear
        bore_y(ring_gear_y(9, 0.95, 0.82, L.speedo_y - 0.3, L.speedo_y + 0.3), 0.79, L.speedo_y - 0.3, L.speedo_y + 0.3),
    ]
    return body.join(*parts)


def sprocket(L, x, z, bore_r, y_hub0, y_hub1, dogs):
    """Chain sprocket on the axis (x, z). ``dogs`` adds the ring of lockup teeth on the rear of its hub."""
    y0, y1 = L.chain_y - L.chain_w / 2.0, L.chain_y + L.chain_w / 2.0
    tip, root = L.sprocket_r - 0.17, L.sprocket_r - 0.40
    hub_r = 1.42
    body = yrevolve([(bore_r, y_hub0), (hub_r, y_hub0), (hub_r, y0), (root, y0), (root, y1), (hub_r, y1), (hub_r, y_hub1), (bore_r, y_hub1)], x, z, segments=40, closed=True)
    teeth = ring_gear_y(L.sprocket_teeth, tip, root, y0, y1, x, z)
    bore_y(teeth, root - 0.02, y0, y1, x, z)
    body.join(teeth)
    if dogs:
        ring = ring_gear_y(DOG[2], DOG[0], DOG[1], y1 + 0.03, y_hub1, x, z)
        body.join(bore_y(ring, hub_r - 0.02, y1, y_hub1, x, z))
    return body


def chain(L):
    lx, lz = L.lower
    ux, uz = lx / L.centres, lz / L.centres
    band = gears.chain_loop(L.centres, L.sprocket_r, L.sprocket_r, L.chain_w - 0.04, L.chain_t, L.chain_pitch)
    return band.transform(frame((ux, 0.0, uz), (uz, 0.0, -ux), (0.0, 1.0, 0.0), (0.0, L.chain_y, 0.0)))


def lower_output(L):
    """Front output shaft: threaded and splined for its yoke, the driven sprocket's seat, a journal at the rear."""
    t0 = L.t0
    lx, lz = L.lower
    fb = L.tc_front_bearing
    by = L.tc_front_bearing_y
    nut_seat = L.front_joint.y + L.yoke_depth - L.yoke_base
    body = yrevolve(
        [
            (0.375, nut_seat - 0.80),
            (0.375, nut_seat),
            (0.70, nut_seat + 0.05),
            (0.70, by - fb["w"] / 2.0 - 0.05),
            (fb["bore"] / 2.0, by - fb["w"] / 2.0 - 0.05),
            (fb["bore"] / 2.0, by + fb["w"] / 2.0 + 0.1),
            (0.95, by + fb["w"] / 2.0 + 0.1),
            (0.95, L.chain_y + 0.85),
            (0.60, L.chain_y + 0.85),
            (0.60, L.tc_needle_y + 0.28),
        ],
        lx,
        lz,
        segments=36,
    )
    spline = gears.spline(1.50, by - fb["w"] / 2.0 - 0.2 - (nut_seat + 0.1), 30, depth=0.05).rot("x", -90).move(lx, nut_seat + 0.1, lz)
    return body.join(spline)


def fork(L, y, ring_in, ring_out, hub=(-0.30, 0.30)):
    """Shift fork on the rail: a hub, an arm, and a half ring in the groove round the upper shaft."""
    rx, rz = L.tc_rail
    t = 0.22
    toward = math.degrees(math.atan2(rz, rx))  # direction of the rail seen from the upper shaft, in (X, Z)
    ring = yprism(arc_band(ring_in, ring_out, toward - 95.0, toward + 95.0, steps=20), y - t / 2.0, y + t / 2.0)
    n = math.hypot(rx, rz)
    arm = yprism(band2d([(rx * ring_in / n, rz * ring_in / n), (rx, rz)], 0.7), y - t / 2.0, y + t / 2.0)
    ring.fuse(arm, ycyl(0.52, y + hub[0], y + hub[1], rx, rz, 20))
    return ring.cut(ycyl(0.3125, y - 1.0, y + 1.0, rx, rz, 16), ycyl(ring_in, y - 1.0, y + 1.0, 0.0, 0.0, 32))


def lockup_collar(L):
    t0 = L.t0
    y = L.lock_fork_y
    collar = yrevolve([(DOG[0] + 0.02, y - 0.35), (1.95, y - 0.35), (1.95, y - 0.13), (1.78, y - 0.13), (1.78, y + 0.13), (1.95, y + 0.13), (1.95, y + 0.35), (DOG[0] + 0.02, y + 0.35)], segments=40, closed=True)
    spring = kit.compression_spring((0.0, y + 0.43, 0.0), (0.0, y + 1.05, 0.0), 1.74, 0.06, 3, 16)
    return collar.join(spring)


def shift_cam(L):
    """Shift cam on its cross shaft, with the lever outside the case that the shift link moves."""
    cy, cz = L.cam_y, L.cam_z
    px, py, pz = L.cam_pin
    shaft = xcyl(0.27, 3.85, px + 0.45, cy, cz, 14)
    plate = xprism([(cy - 1.5, cz - 0.9), (cy + 1.5, cz - 0.9), (cy + 0.5, cz + 0.3), (cy - 0.5, cz + 0.3)], 3.85, 4.0)
    collar = xcyl(0.45, 4.0, 4.45, cy, cz, 16)
    arm = xprism(band2d([(cy, cz), (py, pz)], 0.7), px + 0.30, px + 0.45)
    pin = xcyl(0.16, px + 0.17, px + 0.45, py, pz, 10)
    return shaft.join(plate, collar, arm, pin)


def setscrew_mesh():
    def build():
        r = DRAWN["setscrew_d"] / 2.0
        screw = Solid.cyl(r, -0.30, 0.0, 12, chamfer=0.02)
        return screw.cut(fasteners._crowned_hex(0.125, -0.10, 0.05))

    return kit.custom_mesh(("tcase_setscrew",), "tcase_setscrew", build, "steel_black_oxide")


def oil_pump(L):
    t0 = L.t0
    y0, y1 = t0 + PUMP_Y[0], t0 + PUMP_Y[1]
    body = ytube(1.90, 0.87, y0, y1, segments=40, chamfer=0.04)
    body.fuse(Solid.block(0.9, 1.7, y0 + 0.1, y1, -1.75, -0.9, chamfer=0.05))  # the pickup's boss
    cuts = [ycyl(0.14, y0 - 0.1, y1 + 0.1, x, z, 8) for x, z in pump_screw_points()]
    body.cut(*cuts)
    return body.join(ytube(1.90, 0.87, t0 + PLATE_Y[1], y0, segments=40))


def pump_screw_points():
    return [(PUMP_SCREW_R * math.cos(math.radians(a)), PUMP_SCREW_R * math.sin(math.radians(a))) for a in (45.0, 135.0, 225.0, 315.0)]


def oil_filter(L):
    """Pickup screen in the bottom of the case and the hose up to the pump."""
    t0 = L.t0
    lx, lz = L.lower
    z = lz - (L.lower_r - L.tc_wall) + 0.42
    screen = Solid.rbox(1.9, 1.1, 0.42, 0.25, rt=0.1).move(lx - 0.4, t0 + 4.35, z)
    path = fillet_path([(lx - 0.9, t0 + 4.35, z + 0.40), (lx - 1.5, t0 + 4.35, z + 1.1), (3.4, t0 + 4.45, -5.6), (2.4, t0 + 4.75, -2.9), (1.3, t0 + 4.75, -2.45), (1.3, t0 + 4.75, -1.755)], 0.5, 5)
    return screen.join(Solid.pipe(path, 0.17, 8))


def speedo_gear(L):
    y, z = L.speedo_y, L.speedo_z
    body = xcyl(L.speedo_bore_r - 0.004, 0.55, 3.25, y, z, 16, chamfer=0.03)
    teeth = gears.spur(15, 0.385, 0.6, 0.09, helix_deg=30.0).rot("y", 90).move(-0.2, y, z)
    cable = xcyl(0.26, 3.25, 3.75, y, z, 12)
    return body.join(teeth, cable)


def build(b, L):
    t0 = L.t0
    lx, lz = L.lower
    rx, rz = L.tc_rail

    b.part("tcase.input_shaft", input_shaft(L), origin=(0.0, t0 + 0.12, 0.0))
    b.part("tcase.planetary", planetary(L), origin=(0.0, L.planet_y[0], 0.0))
    b.part("tcase.upper_output", upper_output(L), origin=(0.0, L.tc_rear_bearing_y, 0.0))
    b.part("tcase.lower_output", lower_output(L), origin=(lx, L.tc_front_bearing_y, lz))

    plate = ytube(2.6, 0.90, t0 + PLATE_Y[0], t0 + PLATE_Y[1], segments=40)
    plate.cut(*[ycyl(0.11, t0 + PLATE_Y[0] - 0.1, t0 + PLATE_Y[1] + 0.1, x, z, 8) for x, z in pump_screw_points()])
    b.part("tcase.retainer_plate", plate, origin=(0.0, t0 + PLATE_Y[0], 0.0))
    b.part("tcase.oil_pump", oil_pump(L), origin=(0.0, t0 + PUMP_Y[0], 0.0))
    screw = fasteners.bolt_mesh(*DRAWN["pump_screw"], head="hex")
    b.fasteners("tcase.oil_pump.screw", "Oil pump screw", screw, [((x, t0 + PUMP_Y[1], z), (0.0, 1.0, 0.0)) for x, z in pump_screw_points()])
    b.part("tcase.oil_filter", oil_filter(L))

    y1 = L.chain_y + L.chain_w / 2.0
    b.part("tcase.drive_sprocket", sprocket(L, 0.0, 0.0, 0.955, t0 + 5.20, y1 + 0.30, True), origin=(0.0, L.chain_y, 0.0))
    b.part("tcase.driven_sprocket", sprocket(L, lx, lz, 0.955, L.chain_y - 0.80, L.chain_y + 0.80, False), origin=(lx, L.chain_y, lz))
    b.part("tcase.chain", chain(L), origin=(lx / 2.0, L.chain_y, lz / 2.0))

    y = L.lock_fork_y
    hub = ring_gear_y(DOG[2], DOG[0], DOG[1], y - 0.38, y + 0.36)
    hub.cut(gears.spline(1.61, 1.2, 24, depth=0.06).rot("x", -90).move(0.0, y - 0.6, 0.0))
    b.part("tcase.lockup_hub", hub, origin=(0.0, y, 0.0))
    b.part("tcase.lockup_collar", lockup_collar(L), origin=(0.0, y, 0.0))
    b.part("tcase.lockup_fork", fork(L, y, 1.80, 2.22), origin=(rx, y, rz))
    b.part("tcase.reduction_fork", fork(L, L.red_fork_y, 1.20, 1.72, hub=(-0.20, 0.40)), origin=(rx, L.red_fork_y, rz))
    y0, y1 = L.tc_rail_y
    b.part("tcase.shift_rail", ycyl(0.3125, y0, y1, rx, rz, 16, chamfer=0.03), origin=(rx, (y0 + y1) / 2.0, rz))

    b.part("tcase.shift_cam", shift_cam(L), origin=(4.2, L.cam_y, L.cam_z))
    b.fasteners("tcase.shift_cam.setscrew", "Shift cam setscrew", setscrew_mesh(), [((4.22, L.cam_y, L.cam_z + 0.45), (0.0, 0.0, 1.0))])

    b.part("tcase.speedo_gear", speedo_gear(L), origin=(2.9, L.speedo_y, L.speedo_z))
    z = lz - math.sqrt((L.lower_r - L.tc_wall) ** 2 - 0.6**2)
    b.part("tcase.magnet", Solid.block(lx - 0.6, lx + 0.6, t0 + 5.45, t0 + 5.95, z, z + 0.28, chamfer=0.03))
