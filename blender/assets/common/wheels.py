"""Road wheel, tire and lug nut.

Built along Z: the wheel's mounting face is at z = 0, outboard is +Z.
"""

import math

from f150 import fasteners
from f150.solid import Solid, obround

TAU = math.tau


def tire_profile(od, section_w, rim_d, rim_w, tread_w=None, grooves=4):
    """Closed (radius, z) section of the tire, centred on z = 0."""
    ro, rb = od / 2.0, rim_d / 2.0
    half, bead = section_w / 2.0, rim_w / 2.0
    tread = (tread_w if tread_w is not None else section_w * 0.74) / 2.0
    height = ro - rb
    # Outside of one sidewall, bead to shoulder (z negative), then mirrored:
    # a bulge that is widest a little below half height, and a rounded shoulder.
    zb = bead + 0.40
    shoulder_r = ro - height * 0.07
    side = [(rb, -bead + 0.05), (rb + 0.02, -zb)]
    steps = 9
    for i in range(1, steps + 1):
        u = i / steps
        r = rb + 0.02 + (shoulder_r - rb - 0.02) * u
        bulge = math.sin(math.pi * u ** 0.85) ** 0.75
        z = zb + (tread + (half - tread) * 0.30 - zb) * u + (half - max(zb, tread)) * bulge
        side.append((r, -min(z, half)))
    side.append((ro - height * 0.012, -tread - (half - tread) * 0.06))
    side.append((ro, -tread + 0.18))
    face = []
    count = max(grooves, 0)
    if count:
        rib = 2.0 * tread / (count + 1)
        groove_w, groove_d = rib * 0.24, 0.30
        for k in range(1, count + 1):
            z = -tread + rib * k
            face += [(ro, z - groove_w / 2.0), (ro - groove_d, z - groove_w / 2.0 + 0.04), (ro - groove_d, z + groove_w / 2.0 - 0.04), (ro, z + groove_w / 2.0)]
    outside = side + face + [(r, -z) for r, z in reversed(side)]
    wall = 0.40
    inside = [
        (rb + 0.30, bead - 0.42),
        (rb + height * 0.50, half - wall),
        (ro - 0.62, tread * 0.78),
        (ro - 0.62, -tread * 0.78),
        (rb + height * 0.50, -half + wall),
        (rb + 0.30, -bead + 0.42),
    ]
    return outside + inside


def tire(od, section_w, rim_d, rim_w, tread_w=None, grooves=4, centre_z=0.0):
    """Tire as a lathed ring, centred on ``centre_z``."""
    profile = tire_profile(od, section_w, rim_d, rim_w, tread_w, grooves)
    return Solid.revolve(profile, 56, closed=True).move(0.0, 0.0, centre_z)


def steel_wheel(rim_d, rim_w, bolt_circle, studs, centre_bore, face_z, stud_hole=0.60, vents=8, disc_t=0.16):
    """Drop-centre steel disc wheel: rim and disc as one solid (see ``wheel_parts``)."""
    rim, disc = wheel_parts(rim_d, rim_w, bolt_circle, studs, centre_bore, face_z, stud_hole, vents, disc_t)
    return rim.join(disc)


def wheel_parts(rim_d, rim_w, bolt_circle, studs, centre_bore, face_z, stud_hole=0.60, vents=8, disc_t=0.16):
    """Rim and disc of a drop-centre steel wheel, as two solids.

    The rim is centred on ``z = face_z`` *relative to the mounting face*: a
    wheel whose mounting face is outboard of the rim centre has a negative
    ``face_z``. Mounting face at z = 0, outboard +Z.
    """
    rb, half = rim_d / 2.0, rim_w / 2.0
    t = 0.14
    flange_h, well = 0.68, 0.95

    def rim_line(offset):
        return [
            (rb + flange_h - offset, -half - 0.42),
            (rb + flange_h - offset, -half - 0.12),
            (rb - offset, -half + 0.10),
            (rb - offset, -half + 1.15),
            (rb - well - offset, -half + 1.75),
            (rb - well - offset, half - 2.45),
            (rb - 0.18 - offset, half - 1.55),
            (rb - offset, half - 0.85),
            (rb - offset, half - 0.10),
            (rb + flange_h - offset, half + 0.12),
            (rb + flange_h - offset, half + 0.42),
        ]

    outside = rim_line(0.0)
    inside = list(reversed(rim_line(t)))
    rim = Solid.revolve(outside + inside, 56, closed=True).move(0.0, 0.0, face_z)

    # Disc: flat mounting pad, then a dish out to the rim's drop centre.
    pad_r = bolt_circle / 2.0 + 0.95
    weld_r = rb - well - t + 0.02
    weld_z = face_z + (half - 2.2 if face_z < 0 else -half + 1.9)
    bulge = 0.55 if weld_z < 0.9 else 0.0
    line = [
        (centre_bore / 2.0, 0.0),
        (pad_r, 0.0),
        (pad_r + 0.45, 0.35 + bulge),
        (weld_r - 1.25, max(weld_z, 0.35 + bulge) + 0.25),
        (weld_r - 0.35, weld_z + 0.20),
        (weld_r, weld_z - 0.25),
        (weld_r, weld_z - 0.75),
    ]
    back = [(r - (disc_t if i >= 5 else 0.0), z - (disc_t if i < 5 else 0.0)) for i, (r, z) in enumerate(line)]
    disc = Solid.revolve(line + list(reversed(back)), 56, closed=True)
    cutters = []
    for i in range(studs):
        a = TAU * i / studs + math.pi / 2.0
        cutters.append(Solid.cyl(stud_hole / 2.0, -1.0, 1.0, 14).move(bolt_circle / 2.0 * math.cos(a), bolt_circle / 2.0 * math.sin(a), 0.0))
    if vents:
        vent_r = (pad_r + 0.45 + weld_r - 1.25) / 2.0 + 0.15
        slot = obround(0.0001 + vent_r * 0.30, 0.42, 6)
        for i in range(vents):
            a = TAU * (i + 0.5) / vents
            cutter = Solid.prism(slot, -3.0, 6.0).rot("z", 90.0).move(vent_r, 0.0, 0.0).rot("z", math.degrees(a))
            cutters.append(cutter)
    disc.cut(*cutters)
    return rim, disc


def wheel_and_tire(spec_tire, rim_d, rim_w, bolt_circle, studs, centre_bore, face_z):
    """One solid with two material slots: 0 the wheel, 1 the tire.

    ``spec_tire`` is ``(overall diameter, section width)`` in inches.
    """
    wheel = steel_wheel(rim_d, rim_w, bolt_circle, studs, centre_bore, face_z)
    rubber = tire(spec_tire[0], spec_tire[1], rim_d, rim_w, centre_z=face_z)
    return wheel.join(rubber, material=1)


def lug_nut_mesh(nominal="1/2", across_flats=0.75, height=0.72, finish="zinc_plated"):
    """Conical-seat wheel nut. Bearing plane (the wheel's face) at z = 0, body toward +Z; the cone sits in the wheel."""
    key = ("lug_nut", nominal, across_flats, height, finish)
    cache = fasteners._mesh_cache
    if key in cache:
        return cache[key]
    d = fasteners.nominal_inches(nominal)
    bore = d / 2.0 * 0.92
    body = fasteners._crowned_hex(across_flats, 0.0, height)
    body.cut(Solid.cyl(bore, -0.3, height + 0.1, 14))
    body.join(Solid.revolve([(bore, -0.16), (d / 2.0 + 0.05, -0.16), (across_flats / 2.0 * 0.98, 0.02), (bore, 0.02)], 20, closed=True))
    return fasteners._store(key, f"lug_nut_{nominal.replace('/', '-')}_{finish}", body, finish)


def stud_circle(count, bolt_circle, top_deg=90.0, clockwise_from="outboard"):
    """Stud positions (x, y) numbered clockwise from the top stud as seen from outboard (+Z toward the viewer)."""
    points = []
    for i in range(count):
        a = math.radians(top_deg) - TAU * i / count
        points.append((bolt_circle / 2.0 * math.cos(a), bolt_circle / 2.0 * math.sin(a)))
    return points
