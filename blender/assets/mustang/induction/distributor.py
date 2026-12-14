"""Distributor, drawn about its own axis (z up the axis from its seat on the block, x toward the car's left), and the coil."""

import math

from mathutils import Vector

from f150.shapes import cyl_between, gear, hex_bar, zprism
from f150.solid import Solid, arc, circle, fillet_path, lugs, rrect

from . import hardware
from .layout import build_dist

RUB = 150.0  # where the rubbing block meets the cam, degrees counterclockwise from +x seen from above
LEAD = 330.0  # the primary lead's grommet, toward the coil
CLAMP = 262.0  # the hold-down bolt, in front
CLIPS = (12.0, 192.0)


def polar(r, deg, z=0.0):
    a = math.radians(deg)
    return Vector((r * math.cos(a), r * math.sin(a), z))


def turned(solid, deg):
    return solid.rot("z", deg)


# --------------------------------------------------------------------------- housing


def housing(L):
    b0, b1 = L.bowl
    R = L.bowl_r
    out = [(0.5, -2.95), (0.55, -2.85), (0.55, -0.55), (0.52, -0.5), (0.52, -0.25), (0.55, -0.2), (0.55, 0.0), (0.78, 0.0), (0.78, 0.22), (L.neck_r, 0.3),
           (L.neck_r, b0 - 0.35), (R - 0.35, b0 + 0.05), (R, b0 + 0.3), (R, b1 - 0.12), (R + 0.05, b1 - 0.08), (R + 0.05, b1)]
    inner = [(R - 0.12, b1), (R - 0.12, L.plate_fixed), (1.5, L.plate_fixed), (1.5, b0 + 0.4), (0.3, b0 + 0.3), (0.27, b0 + 0.3), (0.27, -2.95)]
    body = Solid.revolve(out + inner, 40, closed=True)
    # the vacuum can's mounting and the slot its rod passes through
    can = L.can_deg
    body.fuse(turned(Solid.block(R - 0.2, R + 0.35, -0.6, 0.6, L.can_z - 0.42, L.can_z + 0.42, chamfer=0.05), can))
    body.cut(turned(Solid.block(R - 0.4, R + 0.6, -0.22, 0.22, L.can_z - 0.12, L.plate_moving + ROD_Z + 0.12), can))
    # cap clips' anchors and the lead's grommet
    for deg in CLIPS:
        body.fuse(turned(Solid.block(R - 0.05, R + 0.12, -0.2, 0.2, b0 + 0.6, b0 + 0.95), deg))
    body.fuse(turned(Solid.block(R - 0.15, R + 0.1, -0.16, 0.16, 1.8, 2.25), LEAD))
    body.cut(turned(Solid.cyl(0.08, 0.0, 1.0, 8).rot("y", 90).move(R - 0.6, 0.0, 2.02), LEAD))
    # sub-plate screw bosses inside
    for deg in (60.0, 240.0):
        body.fuse(turned(Solid.cyl(0.16, b0 + 0.4, L.plate_fixed, 10).move(1.55, 0.0, 0.0), deg))
    clips = []
    for deg in CLIPS:
        clip = Solid.pipe(fillet_path([(R + 0.1, 0.0, b0 + 0.75), (R + 0.2, 0.0, b1 - 0.1), (R + 0.15, 0.0, L.cap_base + 0.4), (R - 0.12, 0.0, L.cap_base + 0.52)], 0.12, 3), 0.05, 6)
        clips.append(turned(clip.join(Solid.block(R + 0.06, R + 0.13, -0.18, 0.18, b0 + 0.6, b0 + 0.95)), deg))
    body.join(*clips, material=1)
    grommet = turned(Solid.cyl(0.14, R, R + 0.25, 12).rot("y", 90).move(0.0, 0.0, 2.02), LEAD)
    return body.join(grommet, material=2)


def shaft(L):
    g0, g1 = L.gear
    tip = L.shaft_tip
    body = Solid.cyl(0.245, -tip, L.weight_z, 14).join(Solid.cyl(0.2, L.weight_z, L.cam[0] + 0.2, 12))
    body.join(gear(13, L.gear_r - 0.06, g1 - g0, bore=0.0, helix_deg=45.0).move(0.0, 0.0, -g1))
    body.join(Solid.cyl(0.4, -g0 + 0.02, -g0 + 0.2, 16))
    plate = Solid.prism(lugs([(0.85, 0.0), (-0.85, 0.0), (0.0, 0.0, 0.55)], 0.3, 5), L.weight_z - 0.09, L.weight_z)
    pins = [Solid.cyl(0.07, L.weight_z, L.weight_z + 0.22, 8).move(s * L.weight_r, 0.0, 0.0) for s in (-1.0, 1.0)]
    body.join(plate, *pins)
    return body.cut(hex_bar(0.33, -tip - 0.1, -tip + 0.5))


def weight(L, s):
    z = L.weight_z
    outline = arc(1.25, -70.0, 70.0, 10) + arc(0.75, 70.0, -70.0, 8)
    w = Solid.prism(outline, z + 0.01, z + 0.15).cut(Solid.cyl(0.4, z - 0.5, z + 0.5, 12))
    w = w.join(Solid.cyl(0.13, z + 0.01, z + 0.15, 10).move(0.0, 0.0, 0.0).move(L.weight_r * math.cos(math.radians(60.0)), L.weight_r * math.sin(math.radians(60.0)), 0.0))
    w.join(cyl_between((-0.45, 0.62, z + 0.25), (0.45, 0.62, z + 0.25), 0.07, 8))
    return w.rot("z", 0.0 if s > 0 else 180.0)


def cam(L):
    c0, c1 = L.cam
    pts = []
    for k in range(96):
        a = 360.0 * k / 96
        phase = ((a - (RUB - 8.0)) % 45.0)
        lobe = max(0.0, 1.0 - abs(phase - 0.0) / 8.0, 1.0 - abs(phase - 45.0) / 8.0)
        r = L.cam_r + L.cam_lift * (0.5 - 0.5 * math.cos(math.pi * lobe))
        pts.append((r * math.cos(math.radians(a)), r * math.sin(math.radians(a))))
    lobes = Solid.prism(pts, c1 - 0.42, c1)
    sleeve = Solid.cyl(0.32, c0 - 0.1, c1, 16).join(Solid.prism(lugs([(0.55, 0.0), (-0.55, 0.0)], 0.22, 5), c0 - 0.28, c0 - 0.2))
    sleeve.join(Solid.cyl(0.23, c1, L.rotor[0] + 0.05, 12))
    return lobes.join(sleeve).cut(Solid.cyl(0.205, c0 - 1.0, c1 + 1.0, 12))


def sub_plate(L):
    z = L.plate_fixed
    disc = Solid.tube(L.bowl_r - 0.14, 0.5, z, z + 0.03, 36)
    return disc.cut(*[turned(Solid.cyl(0.08, z - 0.1, z + 0.1, 8).move(1.55, 0.0, 0.0), deg) for deg in (60.0, 240.0)])


def breaker_plate(L):
    z = L.plate_moving
    disc = Solid.tube(1.32, 0.42, z, z + 0.035, 36)
    a, d = HOOK
    disc.join(turned(Solid.cyl(0.07, z + 0.03, z + 0.12, 8).move(a, d, 0.0), L.can_deg))
    return disc


# The advance rod's hook on the plate: out along the can's line, and to one side of it (counterclockwise seen from
# above), so that the diaphragm's pull turns the plate clockwise, against the shaft.
HOOK = (1.0, 0.55)
ROD_Z = 0.08  # above the advance plate


def arm_frame(solid):
    """Points parts are drawn with the rubbing block on +x; this turns them to where it is."""
    return turned(solid, RUB)


PIVOT = (0.62, -0.74)
TIP = (0.66, 0.46)


def breaker_arm(L):
    z0 = L.plate_moving + 0.18
    arm = Solid.prism(lugs([PIVOT, (0.6, 0.0), TIP], 0.06, 4), z0, z0 + 0.22)
    arm.cut(Solid.prism(lugs([(PIVOT[0], PIVOT[1] + 0.05), (0.6, 0.0), (TIP[0], TIP[1] - 0.1)], 0.02, 3), z0 + 0.02, z0 + 0.2))
    arm.join(Solid.cyl(0.08, z0 - 0.04, z0 + 0.26, 12).move(*PIVOT, 0.0))
    arm.join(Solid.block(L.cam_r, L.cam_r + 0.15, -0.07, 0.07, z0 + 0.04, z0 + 0.18), material=1)  # rubbing block, on the cam's flats
    arm.join(Solid.cyl(0.08, 0.0, 0.05, 10).rot("y", -90).move(TIP[0] - 0.06, TIP[1], z0 + 0.11))
    spring = Solid.pipe(fillet_path([(0.66, -0.2, z0 + 0.11), (0.95, -0.3, z0 + 0.11), (1.12, -0.62, z0 + 0.11), (1.0, -0.9, z0 + 0.11)], 0.18, 3), 0.025, 6)
    arm.join(spring)
    return arm_frame(arm)


def points(L):
    z = L.plate_moving + 0.035
    base = Solid.prism(lugs([(0.95, -0.95), (1.0, 0.15), (0.6, 0.62)], 0.16, 4), z, z + 0.03)
    tab = Solid.block(0.45, 0.51, 0.36, 0.56, z, z + 0.42)
    post = Solid.cyl(0.05, z, z + 0.42, 8).move(*PIVOT, 0.0)
    contact = Solid.cyl(0.08, 0.0, 0.04, 10).rot("y", 90).move(0.51, TIP[1], z + 0.29)
    term = Solid.block(1.0, 1.2, -0.95, -0.75, z, z + 0.3)
    return arm_frame(base.join(tab, post, contact, term))


CONDENSER = 30.0  # degrees, counterclockwise from +x seen from above


def condenser(L):
    """Can lying across the plate with its strap and screw; its pigtail runs round to the points' terminal."""
    z = L.plate_moving + 0.035
    can = Solid.cyl(0.27, -0.45, 0.45, 16, chamfer=0.04).rot("x", 90).move(0.95, 0.0, z + 0.3)
    strap = Solid.block(0.38, 1.0, -0.15, 0.15, z, z + 0.04)
    body = turned(can.join(strap), CONDENSER)
    term = polar(1.1, RUB + math.degrees(math.atan2(-0.85, 1.1)), z + 0.25)
    path = [polar(0.95, CONDENSER) + polar(0.5, CONDENSER + 90.0, z + 0.3), polar(1.0, CONDENSER + 50.0, z + 0.32), polar(1.1, 95.0, z + 0.3), term]
    lead = Solid.pipe(fillet_path([tuple(p) for p in path], 0.3, 3), 0.035, 6)
    return body.join(lead)


def condenser_screw(L):
    return polar(0.5, CONDENSER, L.plate_moving + 0.075)


def advance_rod(L):
    """Out of the diaphragm along the can's line, through the bowl's slot, then cranked over to the hook on the plate."""
    z = L.plate_moving + ROD_Z
    a, d = HOOK
    path = [(L.can_out, 0.0, L.can_z), (L.can_out, 0.0, z - 0.06), (L.can_out - 0.1, 0.0, z), (1.65, 0.0, z), (1.3, d, z), (a + 0.05, d, z)]
    rod = Solid.pipe(fillet_path(path, 0.12, 3), 0.04, 8)
    rod.join(Solid.tube(0.12, 0.07, z - 0.04, z + 0.03, 12).move(a, d, 0.0))
    return turned(rod, L.can_deg)


def vacuum_can(L):
    r, z, half = L.can_r, L.can_z, L.can_len / 2.0
    can = Solid.revolve([(0.0, -half), (r * 0.6, -half), (r - 0.08, -0.15), (r + 0.06, -0.05), (r + 0.06, 0.05), (r - 0.08, 0.15), (r * 0.55, half), (0.0, half)], 32)
    can.join(Solid.cyl(0.12, half - 0.02, half + 0.5, 10), Solid.cyl(0.16, half + 0.3, half + 0.36, 10))
    can.join(Solid.cyl(0.18, -half - 0.6, -half + 0.05, 12))
    can.rot("y", 90).move(L.can_out, 0.0, z)
    bracket = Solid.block(L.bowl_r + 0.33, L.bowl_r + 0.4, -0.55, 0.55, z - 0.42, z + 0.42).join(Solid.block(L.bowl_r + 0.35, L.can_out - half + 0.05, -0.3, 0.3, z - 0.05, z + 0.05))
    return turned(can.join(bracket), L.can_deg)


def can_nipple(L):
    """End of the can's hose nipple, and the way it points, in the distributor's frame."""
    a = math.radians(L.can_deg)
    out = Vector((math.cos(a), math.sin(a), 0.0))
    return out * (L.can_out + L.can_len / 2.0 + 0.5) + Vector((0.0, 0.0, L.can_z)), out


def can_screws(L):
    return [(polar(L.bowl_r + 0.4, L.can_deg) + polar(0.42, L.can_deg + 90.0 * s) + Vector((0.0, 0.0, L.can_z)), polar(1.0, L.can_deg)) for s in (-1.0, 1.0)]


def rotor(L):
    r0, r1 = L.rotor
    body = Solid.revolve([(0.21, r0), (0.6, r0), (0.6, r0 + 0.18), (0.4, r0 + 0.3), (0.32, r1), (0.0, r1), (0.0, r0 + 0.55), (0.21, r0 + 0.55)], 24, closed=True)
    blade = Solid.block(0.1, L.rotor_r, -0.12, 0.12, r0 + 0.3, r0 + 0.38)
    blade.join(Solid.block(L.rotor_r - 0.04, L.rotor_r, -0.12, 0.12, r0 + 0.2, r0 + 0.48), Solid.block(-0.05, 0.12, -0.08, 0.08, r0 + 0.38, r1 + 0.08))
    arm = Solid.block(0.3, L.rotor_r - 0.1, -0.17, 0.17, r0 + 0.18, r0 + 0.32)
    body.join(arm)
    body.join(blade, material=1)
    return turned(body, L.rest)


def cap(L):
    b, c, t, R = L.cap_base, L.cap_crown, L.cap_top, L.cap_r
    outside = [(R, b), (R, b + 0.42), (R - 0.12, b + 0.5), (R - 0.12, b + 0.75), (R - 0.22, c - 0.2), (R - 0.5, c), (0.55, c + 0.05), (0.0, c + 0.05)]
    shell = Solid.revolve(outside, 40)
    towers = []
    for deg in list(L.towers_deg) + [None]:
        p = polar(L.tower_r, deg) if deg is not None else Vector((0.0, 0.0, 0.0))
        top = t if deg is not None else t + 0.15
        tower = Solid.revolve([(0.0, c - 0.5), (0.33, c - 0.5), (0.33, top - 0.3), (0.3, top - 0.25), (0.26, top), (0.0, top)], 14).move(p.x, p.y, 0.0)
        towers.append(tower)
    shell.fuse(*towers)
    hollow = Solid.revolve([(0.0, b - 0.1), (R - 0.1, b - 0.1), (R - 0.1, b + 0.4), (R - 0.24, b + 0.5), (R - 0.3, c - 0.28), (R - 0.55, c - 0.12), (0.0, c - 0.12)], 40)
    shell.cut(hollow)
    for deg in L.towers_deg:
        shell.cut(Solid.cyl(0.13, c - 0.3, t + 0.5, 10).move(*polar(L.tower_r, deg)[:2], 0.0))
    shell.cut(Solid.cyl(0.13, c - 0.3, t + 1.0, 10))
    pins = [Solid.block(L.rotor_r + 0.04, L.rotor_r + 0.16, -0.06, 0.06, L.rotor[0] + 0.22, c - 0.1) for _ in L.towers_deg]
    pins = [turned(pin, deg) for pin, deg in zip(pins, L.towers_deg)]
    button = Solid.cyl(0.07, L.rotor[1] + 0.06, c - 0.1, 8)
    return shell.join(*pins, button, material=1)


def clamp(L):
    p = polar(0.98, CLAMP)
    z0, z1 = 0.22, 0.34
    fork = Solid.prism(lugs([(0.0, 0.0, 0.98), (p.x, p.y, 0.32)], 0.25, 6), z0, z1)
    fork.cut(Solid.cyl(0.79, z0 - 0.5, z1 + 0.5, 32), Solid.cyl(0.17, z0 - 0.5, z1 + 0.5, 10).move(p.x, p.y, 0.0))
    fork.cut(turned(Solid.block(0.0, 2.0, -0.2, 0.2, z0 - 0.5, z1 + 0.5), CLAMP + 180.0))
    return fork


def coil(L):
    """The can stands upright: z = 0 at its middle."""
    r, h = L.coil_r, L.coil_len / 2.0
    can = Solid.revolve([(0.0, -h), (r - 0.15, -h), (r, -h + 0.15), (r, h - 0.1), (r - 0.05, h), (0.0, h)], 32)
    top = Solid.revolve([(0.0, h), (r - 0.12, h), (r - 0.12, h + 0.22), (0.62, h + 0.3), (0.38, h + 0.4), (0.36, h + 1.05), (0.3, h + 1.1), (0.0, h + 1.1)], 28)
    can.join(top, material=1)
    for s in (-1.0, 1.0):
        can.join(Solid.cyl(0.09, h + 0.2, h + 0.55, 8).move(0.0, s * 0.62, 0.0), hardware_nut(0.0, s * 0.62, h + 0.32), material=2)
    return can


def hardware_nut(x, y, z):
    return Solid.prism(circle(0.18, 6), z, z + 0.12).move(x, y, 0.0)


def coil_bracket(L):
    """Clamp band round the can, its ears at the front, a leg down to the compressor bracket's shelf."""
    c, r = L.coil, L.coil_r
    band = Solid.tube(r + 0.05, r, -0.5, 0.5, 32).move(c.x, c.y, c.z - 0.3)
    band.cut(Solid.block(c.x - 0.12, c.x + 0.12, c.y - r - 1.0, c.y, c.z - 1.0, c.z + 1.0))
    ears = [Solid.block(c.x + s * 0.12 - 0.03, c.x + s * 0.12 + 0.03, c.y - r - 0.42, c.y - r + 0.08, c.z - 0.8, c.z + 0.2) for s in (-1.0, 1.0)]
    band.join(*ears)
    foot = SHELF
    leg = [(foot.y + 0.2, foot.z), (c.y + r + 0.4, foot.z), (c.y + r + 0.06, foot.z + 0.5), (c.y + r + 0.05, c.z - 0.3)]
    rail = [(p[1], p[2]) for p in fillet_path([(0.0, y, z) for y, z in leg], 0.25, 3)]
    rings = [[(c.x - 0.5, y, z), (c.x + 0.5, y, z), (c.x + 0.5, y, z + 0.06), (c.x - 0.5, y, z + 0.06)] for y, z in rail]
    band.join(Solid.loft(rings))
    return band.cut(Solid.cyl(0.18, foot.z - 0.5, foot.z + 0.5, 10).move(c.x, foot.y, 0.0))


SHELF = Vector((5.6, -21.0, 7.33))  # coil bracket's bolt, down into the compressor bracket's shelf


def build(b, L):
    L.towers_deg = [L.rest + 45.0 * k for k in range(8)]
    build_dist(b, L, "eng.ign.distributor", housing(L), material=["aluminum_cast", "steel_stamped", "rubber_black"])
    build_dist(b, L, "eng.ign.dist_o_ring", Solid.torus(0.56, 0.06, 24, 6).move(0.0, 0.0, -0.38))
    build_dist(b, L, "eng.ign.shaft", shaft(L))
    for k, s in ((1, 1.0), (2, -1.0)):
        build_dist(b, L, f"eng.ign.weight_{k}", weight(L, s))
    build_dist(b, L, "eng.ign.cam", cam(L))
    build_dist(b, L, "eng.ign.sub_plate", sub_plate(L))
    build_dist(b, L, "eng.ign.breaker_plate", breaker_plate(L))
    build_dist(b, L, "eng.ign.points", points(L))
    pivot = polar(math.hypot(*PIVOT), RUB + math.degrees(math.atan2(PIVOT[1], PIVOT[0])), L.plate_moving + 0.2)
    b.part("eng.ign.breaker_arm", L.dist_put(breaker_arm(L)), origin=tuple(L.dist(*pivot)), material=["steel_stamped", "phenolic"])
    build_dist(b, L, "eng.ign.condenser", condenser(L))
    build_dist(b, L, "eng.ign.advance_rod", advance_rod(L))
    build_dist(b, L, "eng.ign.vacuum_advance", vacuum_can(L))
    build_dist(b, L, "eng.ign.rotor", rotor(L), material=["plastic_black", "brass"])
    build_dist(b, L, "eng.ign.cap", cap(L), material=["plastic_black", "brass"])
    build_dist(b, L, "eng.ign.dist_clamp", clamp(L))

    up = L.dist_d(0.0, 0.0, 1.0)
    screw = hardware.screw(0.138, 0.25)
    z = L.plate_moving + 0.065
    spots = [L.dist(*polar(math.hypot(x, y), RUB + math.degrees(math.atan2(y, x)), z)) for x, y in ((0.95, -0.95), (1.0, 0.15))]
    b.fasteners("eng.ign.points.screw", "Point set screw", screw, [(p, up) for p in spots])
    spot = L.dist(*condenser_screw(L))
    b.fasteners("eng.ign.condenser.screw", "Condenser screw", screw, [(spot, up)])
    zf = L.plate_fixed + 0.03
    b.fasteners("eng.ign.sub_plate.screw", "Fixed plate screw", screw, [(L.dist(*polar(1.55, deg, zf)), up) for deg in (60.0, 240.0)])
    spots = [(L.dist(*(p + polar(0.08, L.can_deg))), L.dist_d(*o)) for p, o in can_screws(L)]
    b.fasteners("eng.ign.vacuum_advance.screw", "Vacuum advance screw", screw, spots)
    p = polar(0.98, CLAMP, 0.34)
    b.fasteners("eng.ign.dist_clamp.bolt", "Distributor hold-down bolt", hardware.bolt(0.5, 0.2, 0.3125, 1.0, washer=0.62), [(L.dist(*p), up)])

    b.part("eng.ign.coil", coil(L), at=tuple(L.coil), material=["paint_satin_black", "plastic_black", "zinc_plated"])
    b.part("eng.ign.coil_bracket", coil_bracket(L))
    c = L.coil
    b.fasteners("eng.ign.coil.screw", "Coil strap screw and nut", hardware.bolt(0.3125, 0.14, 0.19, 0.6, "zinc_plated"), [((c.x + 0.15, c.y - L.coil_r - 0.25, c.z - 0.3), (1.0, 0.0, 0.0))])
    b.fasteners("eng.ign.coil_bracket.bolt", "Coil bracket bolt", hardware.bolt(0.5, 0.2, 0.3125, 0.75, washer=0.6), [((c.x, SHELF.y, SHELF.z + 0.06), (0.0, 0.0, 1.0))])
