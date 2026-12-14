"""Rear drum brakes, 10 x 2: backing plates, shoes, springs, self-adjusters, wheel cylinders, parking brake parts and tubes.

Everything is drawn for the left, with X measured out from the middle of the car, and mirrored for
the right. The primary shoe is the front one on both sides.
"""

import math

from f150 import fasteners
from f150.shapes import cyl_between, gear, xcyl, xprism, xtube, ycyl
from f150.solid import Solid, circle, fillet_path, hull2d, obround

from ...common import kit
from .housing import block_port
from .shapes9 import coil_spring, wire, xrev

WEB_T = 0.12
WEB_R = (3.78, 4.70)
TABLE_T = 0.09
LINING_T = 0.20
GAP = 0.03  # lining to drum, brakes off
PIVOT = (2.66, 3.20)  # the parking lever's pivot on the secondary shoe, (y, z)
SPRING_HOLE = (3.55, 2.55)  # where a retracting spring hooks its shoe
GUIDE = (3.05, 2.05)  # middle of the cable guide's curve
LEVER_EYE = (1.55, -2.42)  # where the cable hooks the adjusting lever
INLET = (-0.22, 2.45)  # the wheel cylinder's tube and bleeder, (y, z)
BLEEDER = (0.24, 3.05)


def _polar(radius, phi_deg, front=True):
    """Point (y, z) at ``phi`` degrees from straight up, toward the front (or the rear)."""
    a = math.radians(phi_deg)
    y = radius * math.sin(a)
    return (-y if front else y, radius * math.cos(a))


def _sector(r0, r1, phi0, phi1, front, steps=14):
    outer = [_polar(r1, phi0 + (phi1 - phi0) * k / steps, front) for k in range(steps + 1)]
    inner = [_polar(r0, phi1 + (phi0 - phi1) * k / steps, front) for k in range(steps + 1)]
    points = outer + inner
    return points if front else list(reversed(points))


def backing_plate(L):
    x0, t = L.plate_x, L.plate_t
    xo = L.plate_out_x
    xi = xo - t
    bore, rim = L.plate_bore_r, L.plate_r
    plate = xrev(
        [(bore, x0), (2.42, x0), (2.70, xi), (rim, xi), (rim, xo + 0.06), (rim - 0.10, xo + 0.06), (rim - 0.10, xo), (2.76, xo), (2.48, x0 + t), (bore, x0 + t)],
        48,
        closed=True,
    )
    cuts = [xcyl(0.205, x0 - 0.3, x0 + 0.3, y, z, 10) for y in (-L.bolt_y, L.bolt_y) for z in (-L.bolt_z, L.bolt_z)]
    cuts.append(xprism(obround(0.55, 0.17, 5, (0.62, -4.95)), xo - 0.4, xo + 0.4))
    plate.cut(*cuts)
    # anchor pin on its boss, and the pads the shoes rub on (the two by the anchor pin stand out most)
    plate.join(xcyl(0.30, xo - 0.1, L.shoe_x + 0.80, 0.0, L.anchor_z, 16, chamfer=0.03))
    plate.join(Solid.cyl(0.50, 0.0, L.shoe_x - WEB_T / 2.0 - xo, 18, top_radius=0.40).rot("y", 90).move(xo, 0.0, L.anchor_z))
    edge = L.shoe_x - L.shoe_w / 2.0 - 0.02
    for front in (True, False):
        for phi in (40.0, 92.0, 140.0):
            y, z = _polar(4.62, phi, front)
            plate.join(xcyl(0.26, xo - 0.02, edge, y, z, 10))
    return plate


def wheel_cylinder(L):
    """Two-piston cylinder with its boots (slot 1), and the tube and bleeder bosses that come through the plate."""
    x, z = L.shoe_x - 0.14, L.cyl_z
    xo = L.plate_out_x
    r = 0.62
    body = ycyl(r, -1.10, 1.10, x, z, 22, chamfer=0.05)
    for s in (-1.0, 1.0):
        body.join(ycyl(r + 0.05, min(s * 0.86, s * 1.12), max(s * 0.86, s * 1.12), x, z, 22, chamfer=0.04))
    body.join(Solid.block(xo, x - 0.30, -0.95, 0.95, z - 0.50, z + 0.50, chamfer=0.05))
    xi = xo - L.plate_t
    for y, zz in (INLET, BLEEDER):
        body.join(xcyl(0.20, xi - 0.14, xo + 0.1, y, zz, 10))
    boots = None
    for s in (-1.0, 1.0):
        boot = Solid.revolve([(0.60, 0.0), (0.64, 0.06), (0.52, 0.20), (0.50, 0.28), (0.24, 0.40)], 18).rot("x", -90 * s).move(x, s * 1.10, z)
        boots = boot if boots is None else boots.join(boot)
    return body.join(boots, material=1)


def lining_span(L, primary):
    """Where a lining starts and ends round the shoe, degrees from the top."""
    key = "primary" if primary else "secondary"
    half = math.degrees(L.lining[key] / (L.drum_r - GAP)) / 2.0
    middle = 92.0 if primary else 90.0
    return middle - half, middle + half


def shoe(L, primary):
    """Shoe with its lining: slot 0 the steel, slot 1 the lining."""
    s = -1.0 if primary else 1.0
    front = primary
    x = L.shoe_x
    table_r = L.drum_r - GAP - LINING_T
    web = [_polar(WEB_R[1], 8.0 + (165.0 - 8.0) * k / 16, front) for k in range(17)]
    web += [(s * 1.04, -4.58), (s * 1.04, -4.28)]
    web += [_polar(WEB_R[0], 152.0 + (38.0 - 152.0) * k / 12, front) for k in range(13)]
    web += [(s * 1.10, 3.78), (s * 0.60, 4.00), (s * 0.31, 4.22)]
    if not front:
        web.reverse()
    solid = xprism(web, x - WEB_T / 2.0, x + WEB_T / 2.0)
    half = L.shoe_w / 2.0
    solid.join(xprism(_sector(table_r - TABLE_T, table_r, 19.0, 161.0, front, 18), x - half, x + half))
    p0, p1 = lining_span(L, primary)
    return solid.join(xprism(_sector(table_r, table_r + LINING_T, p0, p1, front, 18), x - half, x + half), material=1)


def hold_down(L):
    """Pin, spring and cup, along Z from the backing plate's outer face (z = 0)."""
    web = L.shoe_x + WEB_T / 2.0 - L.plate_out_x
    top = web + 0.48
    solid = Solid.cyl(0.06, -0.12, top + 0.06, 6)
    solid.join(Solid.cyl(0.18, -0.16, -0.09, 10))
    solid.join(Solid.revolve([(0.08, top), (0.18, top - 0.10), (0.24, top + 0.02), (0.44, top + 0.02), (0.46, top - 0.03), (0.26, top - 0.05), (0.18, top - 0.15), (0.08, top - 0.06)], 16, closed=True))
    solid.join(kit.compression_spring((0.0, 0.0, web + 0.03), (0.0, 0.0, top - 0.05), 0.30, 0.04, turns=3, segments=8))
    return solid


def adjuster(L):
    """Star-wheel screw between the shoes' lower ends: pivot nut in front, star wheel and socket toward the rear shoe."""
    x, z = L.shoe_x, L.adj_z
    solid = ycyl(0.27, -1.36, -0.15, x, z, 14, chamfer=0.04)
    solid.join(ycyl(0.17, -0.2, 0.95, x, z, 10))
    solid.join(ycyl(0.26, 0.82, 1.36, x, z, 14, chamfer=0.04))
    slot = WEB_T / 2.0 + 0.01
    solid.cut(Solid.block(x - slot, x + slot, -1.5, -1.02, z - 0.5, z + 0.5), Solid.block(x - slot, x + slot, 1.02, 1.5, z - 0.5, z + 0.5))
    return solid.join(gear(14, 0.40, 0.13, addendum=0.06, dedendum=0.06).rot("x", -90).move(x, 0.62, z))


def adjuster_lever(L):
    x = L.shoe_x + WEB_T / 2.0 + 0.02
    ey, ez = LEVER_EYE
    plate = xprism(
        [(ey - 0.26, ez - 0.02), (ey - 0.12, ez + 0.20), (ey + 0.12, ez + 0.20), (ey + 0.26, ez - 0.02), (1.98, -3.15), (2.78, -3.30), (2.92, -3.62), (2.20, -3.82), (1.55, -4.00), (0.78, -4.26), (0.56, -4.18), (0.60, -4.03), (1.16, -3.72), (1.42, -3.25)],
        x,
        x + 0.09,
    )
    plate.cut(xcyl(0.11, x - 0.2, x + 0.3, ey, ez, 10))
    return plate.join(xcyl(0.13, x - 0.12, x + 0.14, 2.55, -3.48, 10))


def cable_guide(L):
    x = L.shoe_x + WEB_T / 2.0 + 0.01
    gy, gz = GUIDE
    outline = [(gy + 0.84 * math.cos(math.radians(a)), gz + 0.84 * math.sin(math.radians(a))) for a in range(-35, 96, 10)]
    outline += [(gy + 0.42 * math.cos(math.radians(a)), gz + 0.42 * math.sin(math.radians(a))) for a in range(95, -36, -26)]
    guide = xprism(outline, x, x + 0.07)
    lip = [(gy + 0.95 * math.cos(math.radians(a)), gz + 0.95 * math.sin(math.radians(a))) for a in range(-35, 96, 10)]
    lip += [(gy + 0.80 * math.cos(math.radians(a)), gz + 0.80 * math.sin(math.radians(a))) for a in range(95, -36, -10)]
    return guide.join(xprism(lip, x + 0.17, x + 0.22), xprism(outline[:14] + [(gy + 0.76 * math.cos(math.radians(a)), gz + 0.76 * math.sin(math.radians(a))) for a in range(95, -36, -10)], x + 0.06, x + 0.18))


def adjuster_cable(L):
    """From its eye on the anchor pin, round the guide on the secondary shoe, down to the lever."""
    xp = L.shoe_x + 0.24
    xg = L.shoe_x + WEB_T / 2.0 + 0.12
    gy, gz = GUIDE
    pts = [(xp, 0.40, L.anchor_z - 0.02), (xp - 0.03, 1.2, 4.02)]
    pts += [(xg, gy + 0.89 * math.cos(math.radians(a)), gz + 0.89 * math.sin(math.radians(a))) for a in (80, 55, 30, 5, -20)]
    ey, ez = LEVER_EYE
    pts += [(xg, ey + 0.10, ez + 0.28), (xg - 0.02, ey, ez + 0.02), (xg - 0.15, ey - 0.04, ez)]
    cable = wire(pts, 0.05, 6)
    eye = xtube(0.46, 0.32, xp - 0.04, xp + 0.04, 0.0, L.anchor_z, 16)
    return cable.join(eye)


def parking_lever(L):
    x = L.shoe_x - WEB_T / 2.0
    lever = xprism(_sector(3.58, 4.12, 40.0, 146.0, False, 12), x - 0.15, x - 0.03)
    y, z = _polar(3.85, 147.0, False)
    py, pz = PIVOT
    lever.join(xcyl(0.17, x - 0.34, x - 0.03, y, z, 10), xcyl(0.36, x - 0.15, x - 0.03, py, pz, 14))
    return lever


def parking_strut(L):
    """Flat link from the lever to the primary shoe, under the wheel cylinder, with its spring at the front."""
    x, z = L.shoe_x, L.strut_z
    bar = xprism([(-3.52, z - 0.16), (-2.6, z - 0.22), (2.9, z - 0.22), (3.50, z - 0.14), (3.50, z + 0.14), (2.9, z + 0.22), (-2.6, z + 0.22), (-3.52, z + 0.16)], x - 0.06, x + 0.06)
    bar.join(kit.compression_spring((x, -3.34, z), (x, -2.66, z), 0.31, 0.05, turns=4, segments=8))
    return bar


def parking_cable(L, name):
    """From the lever's foot, out through the front of the plate, inboard over the spring and forward to the equalizer."""
    y, z = _polar(3.85, 147.0, False)
    x = L.shoe_x - WEB_T / 2.0 - 0.26
    xo = L.plate_out_x
    ez = L.entry_z
    entry = (xo, -2.95, ez - 0.35)
    bare = fillet_path([(x, y, z), (x - 0.1, 1.5, -2.95), (xo + 0.35, -1.9, ez - 0.75), entry], 1.0, 4)
    cable = wire(bare, 0.06, 6)
    cable.join(kit.compression_spring((x - 0.14, 1.2, -2.92), (xo + 0.42, -1.5, ez - 0.68), 0.17, 0.045, turns=6, segments=8))
    housing = fillet_path(
        [entry, (xo - 0.9, -3.7, ez - 0.05), (24.9, -5.0, -1.25), (21.5, -7.2, -0.95), (17.8, -9.4, -1.0), (15.4, -13.0, -2.2), (14.4, -18.5, -4.0), L.park_bracket],
        3.0,
        5,
    )
    solid = Solid.pipe(housing, 0.24, 8)
    solid.join(cyl_between((xo + 0.12, entry[1] + 0.08, entry[2] - 0.05), (xo - 0.45, entry[1] - 0.36, entry[2] + 0.14), 0.34, 10))
    bx, by, bz = L.park_bracket
    solid.join(cyl_between((bx, by + 0.8, bz + 0.06), (bx, by - 0.6, bz), 0.33, 10), material=1)
    # bare from there: the left one round the equalizer, the right one round the link's hook, to meet in the middle
    turn = L.park_turn if name == "lh" else L.park_link
    bare = fillet_path([(bx, by - 0.4, bz), turn, L.park_meet], 1.2, 4)
    cable.join(wire(bare, 0.06, 6), cyl_between((1.0, L.park_meet[1] - 0.0, bz - 0.4), (0.3, L.park_meet[1], bz - 0.4), 0.12, 8))
    return solid.join(cable, material=1)


def brake_tube(L, name):
    """Steel tube from the hose block to a wheel cylinder, in the asset's own frame."""
    s = 1.0 if name == "lh" else -1.0
    port = block_port(L, name)
    xi = L.plate_out_x - L.plate_t - 0.14
    y, z = INLET
    run_y, run_z = -0.60, 1.52  # along the top of an axle tube, ahead of the vent
    hop = 2.10  # over the U-bolts
    ux = (L.spring_x - 2.3, L.spring_x + 2.3)
    out = [
        (ux[0] - 0.9, run_y, run_z),
        (ux[0], run_y, hop),
        (ux[1], run_y, hop),
        (ux[1] + 0.8, run_y, 1.75),
        (xi - 1.1, y, z),
        (xi, y, z),
    ]
    out = [(s * px, py, pz) for px, py, pz in out]
    if name == "lh":
        lead = [port, (port[0] + 0.8, 0.0, port[2]), (port[0] + 2.4, run_y, run_z)]
    else:
        lead = [port, (port[0] - 0.8, 0.1, port[2])]
        for x in (8.8, 7.4, 6.4, 5.4, 4.4, 3.2, 1.7, 0.0, -1.7, -3.2, -4.4, -5.4, -6.4, -7.4, -8.8):
            lead.append((x, 1.0 - max(0.0, (abs(x) - 7.0)) * 0.3, L.half_height(x) + 0.16))
        lead += [(-12.5, run_y, run_z + 0.05)]
    path = fillet_path(lead + out, 0.6, 3)
    tube = Solid.pipe(path, L.line_r, 6)
    tube.join(cyl_between((s * (xi - 0.42), y, z), (s * xi, y, z), 0.19, 6))
    tube.join(cyl_between((port[0] - s * 0.06, port[1], port[2]), (port[0] + s * 0.34, port[1], port[2]), 0.19, 6))
    return tube


def _gasket(L):
    cloud = circle(1.80, 24)
    for y in (-L.bolt_y, L.bolt_y):
        for z in (-L.bolt_z, L.bolt_z):
            cloud += circle(0.44, 10, centre=(y, z))
    gasket = xprism(hull2d(cloud), L.hf_x, L.plate_x - 0.003)
    holes = [xcyl(0.21, L.hf_x - 1.0, L.hf_x + 1.0, y, z, 10) for y in (-L.bolt_y, L.bolt_y) for z in (-L.bolt_z, L.bolt_z)]
    return gasket.cut(xcyl(L.plate_bore_r, L.hf_x - 1.0, L.hf_x + 1.0, segments=28), *holes)


def build(b, L):
    x, xo = L.shoe_x, L.plate_out_x
    xi = xo - L.plate_t
    hold_mesh = hold_down(L).mesh("raxle9_hold_down")
    link = Solid.cyl(0.11, 0.0, 1.28, 8)
    link.cut(Solid.block(-0.07, 0.07, -0.3, 0.3, 1.02, 1.4))
    link_mesh = link.mesh("raxle9_cylinder_link")
    bleeder = fasteners._crowned_hex(0.375, 0.10, 0.34)
    bleeder.join(Solid.revolve([(0.10, -0.30), (0.15, 0.10)], 10), Solid.revolve([(0.10, 0.30), (0.085, 0.50), (0.115, 0.56), (0.09, 0.66)], 10))
    bleeder_mesh = bleeder.mesh("raxle9_bleeder")
    cyl_bolt = fasteners.bolt_mesh("5/16", 0.5, head="lock")
    for name in ("lh", "rh"):
        sd = L.side(name)
        word = "Left" if name == "lh" else "Right"
        pre = f"raxle.{name}"
        out, inward = sd.d(1.0), sd.d(-1.0)

        b.part(f"{pre}.backing_gasket", sd.solid(_gasket(L)))
        b.part(f"{pre}.backing_plate", sd.solid(backing_plate(L)), origin=sd.p(L.plate_x))
        plug = xprism(obround(0.55, 0.16, 5, (0.62, -4.95)), xi - 0.06, xo + 0.04)
        plug.join(xprism(obround(0.55, 0.26, 5, (0.62, -4.95)), xi - 0.12, xi))
        b.part(f"{pre}.adjusting_hole_plug", sd.solid(plug))

        b.part(f"{pre}.wheel_cylinder", sd.solid(wheel_cylinder(L)), material=["cast_iron", "rubber_black"])
        b.fasteners(f"{pre}.wheel_cylinder.bolt", f"{word} wheel cylinder bolt", cyl_bolt, [(sd.p(xi, y, L.cyl_z), inward) for y in (-0.66, 0.66)])
        b.part(f"{pre}.bleeder", bleeder_mesh, at=sd.p(xi - 0.14, *BLEEDER), aim=inward)
        for index, s in ((1, -1.0), (2, 1.0)):
            b.part(f"{pre}.cylinder_link", link_mesh, index=index, at=sd.p(x - 0.06, s * 1.46, L.cyl_z), aim=(0.0, s, 0.0))

        steel = ["steel_stamped", "friction_lining"]
        for key, primary in (("shoe_primary", True), ("shoe_secondary", False)):
            s = -1.0 if primary else 1.0
            # a shoe swings on its lower end, at the adjusting screw
            b.part(f"{pre}.{key}", sd.solid(shoe(L, primary)), material=steel, origin=sd.p(x, s * 1.04, L.adj_z))

        hy, hz = SPRING_HOLE
        top = x + WEB_T / 2.0
        b.part(f"{pre}.spring_primary", sd.solid(coil_spring((top + 0.30, -hy, hz), (top + 0.38, -0.30, L.anchor_z), 0.24, 0.05, 9, 1.65, 0.35)))
        b.part(f"{pre}.spring_secondary", sd.solid(coil_spring((top + 0.56, hy, hz), (top + 0.60, 0.30, L.anchor_z), 0.24, 0.05, 9, 1.65, 0.35)))

        guide = xprism(hull2d(circle(0.46, 16, centre=(0.0, L.anchor_z)) + circle(0.2, 10, centre=(-1.05, L.anchor_z - 0.22)) + circle(0.2, 10, centre=(1.05, L.anchor_z - 0.22))), top + 0.01, top + 0.09)
        guide.cut(xcyl(0.305, top - 0.3, top + 0.4, 0.0, L.anchor_z, 14))
        b.part(f"{pre}.anchor_plate", sd.solid(guide))

        for index, s in ((1, -1.0), (2, 1.0)):
            b.part(f"{pre}.hold_down", hold_mesh, index=index, at=sd.p(xo, s * L.hold[0], L.hold[1]), aim=out)

        b.part(f"{pre}.adjuster", sd.solid(adjuster(L)))
        b.part(f"{pre}.adjuster_lever", sd.solid(adjuster_lever(L)))
        b.part(f"{pre}.cable_guide", sd.solid(cable_guide(L)))
        b.part(f"{pre}.adjuster_cable", sd.solid(adjuster_cable(L)))
        b.part(f"{pre}.adjuster_spring", sd.solid(coil_spring((top + 0.16, -2.55, -3.45), (top + 0.18, 1.36, -2.72), 0.27, 0.055, 9, 1.7, 0.5)))

        b.part(f"{pre}.parking_lever", sd.solid(parking_lever(L)))
        py, pz = PIVOT
        clip = xtube(0.27, 0.10, top, top + 0.04, py, pz, 14).join(xcyl(0.12, x - WEB_T / 2.0 - 0.20, top + 0.06, py, pz, 8))
        b.part(f"{pre}.parking_lever_clip", sd.solid(clip))
        b.part(f"{pre}.parking_strut", sd.solid(parking_strut(L)))
        b.part(f"{pre}.parking_cable", sd.solid(parking_cable(L, name)), material=["rubber_black", "steel_machined"])
        b.part(f"{pre}.brake_tube", brake_tube(L, name))
