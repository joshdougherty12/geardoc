"""Rear drum brakes: backing plates, wheel cylinders, shoes, springs, self-adjusters, parking brake parts, brake tubes.

Everything is drawn once, for the left wheel, in the wheel-end frame (origin on
the axle at the axle shaft flange face, +X outboard, -Y to the front) and
mirrored for the right. The primary shoe is the front one on both sides.
"""

import math

from f150 import fasteners
from f150.shapes import cyl_between, gear, xcyl, xprism, xtube, ycyl
from f150.solid import Solid, arc, fillet_path, obround, rrect

from ..common import kit
from .housing import BRAKE_TUBE_YZ, junction_x, junction_z

WEB_T = 0.12
WEB_R = (3.95, 5.20)
TABLE_T = 0.10
LINING_T = 0.20


def _polar(radius, phi_deg, front=True):
    """Point (y, z) at ``phi`` degrees from straight up, toward the front (or the rear)."""
    a = math.radians(phi_deg)
    y = radius * math.sin(a)
    return (-y if front else y, radius * math.cos(a))


def _sector(r0, r1, phi0, phi1, front, steps=18):
    outer = [_polar(r1, phi0 + (phi1 - phi0) * k / steps, front) for k in range(steps + 1)]
    inner = [_polar(r0, phi1 + (phi0 - phi1) * k / steps, front) for k in range(steps + 1)]
    points = outer + inner
    return points if front else list(reversed(points))


def backing_plate(L):
    bx, dish, t = L.bp_x, L.bp_dish, L.bp_t
    xo = bx - dish
    profile = [
        (1.34, bx),
        (2.60, bx),
        (3.30, xo),
        (L.bp_r - 0.06, xo),
        (L.bp_r - 0.06, xo + 0.42),
        (L.bp_r, xo + 0.42),
        (L.bp_r, xo - t),
        (3.25, xo - t),
        (2.62, bx - t * 0.2),
        (2.62, bx + t),
        (1.34, bx + t),
    ]
    plate = Solid.revolve(profile, 64, closed=True).rot("y", 90)
    by, bz = L.bp_bolt
    cuts = [xcyl(0.21, bx - 0.3, bx + 0.3, y, z, 12) for y in (-by, by) for z in (-bz, bz)]
    # wheel cylinder opening and its two bolt holes, the adjusting slot, the parking cable hole
    cuts.append(Solid.block(xo - 0.3, xo + 0.3, -0.45, 0.45, L.wc_z - 0.3, L.wc_z + 0.42))
    for y in (-0.72, 0.72):
        cuts.append(xcyl(0.17, xo - 0.3, xo + 0.3, y, L.wc_z - 0.1, 10))
    cuts.append(xprism(obround(0.55, 0.16, 6, (0.0, -5.05)), xo - 0.3, xo + 0.3))
    cuts.append(xcyl(0.3, xo - 0.3, xo + 0.3, 2.7, -3.9, 12))
    plate.cut(*cuts)
    # anchor pin and its boss
    plate.join(xcyl(0.30, xo - 0.12, L.web_x + 0.98, 0.0, L.anchor_z, 16, chamfer=0.03))
    plate.join(xcyl(0.48, xo - 0.02, xo + 0.42, 0.0, L.anchor_z, 20))
    # shoe ledges
    for front in (True, False):
        for phi in (55.0, 100.0, 140.0):
            y, z = _polar(4.75, phi, front)
            plate.join(xcyl(0.3, xo, L.web_x - L.shoe_w / 2.0 - 0.03, y, z, 10))
    return plate


def wheel_cylinder(L):
    x, z = L.web_x - 0.10, L.wc_z
    xo = L.bp_x - L.bp_dish
    body = ycyl(0.52, -1.0, 1.0, x, z, 24, chamfer=0.05)
    body.join(Solid.block(xo + 0.0, x - 0.25, -0.95, 0.95, z - 0.45, z + 0.36, chamfer=0.04))
    body.join(xcyl(0.30, xo - 0.38, xo + 0.1, 0.0, z + 0.05, 14))
    body.join(xcyl(0.10, xo - 0.85, xo + 0.1, -0.25, z + 0.26, 8), xcyl(0.16, xo - 0.55, xo - 0.3, -0.25, z + 0.26, 6))
    boots = None
    for s in (-1.0, 1.0):
        boot = Solid.revolve([(0.50, 0.0), (0.54, 0.08), (0.42, 0.22), (0.42, 0.30), (0.26, 0.40)], 20).rot("x", -90 * s).move(x, s * 0.98, z)
        boots = boot if boots is None else boots.join(boot)
    return body.join(boots, material=1)


def shoe(L, primary):
    """Shoe with its lining: slot 0 the steel, slot 1 the lining."""
    front = primary
    x = L.web_x
    table_r = L.drum_r - 0.015 - LINING_T
    sign = -1.0 if front else 1.0
    web = [_polar(WEB_R[1], 18.0 + (158.0 - 18.0) * k / 20, front) for k in range(21)]
    web += [(sign * 1.55, -4.78), (sign * 1.55, -4.08)]
    web += [_polar(WEB_R[0], 150.0 + (35.0 - 150.0) * k / 16, front) for k in range(17)]
    web += [(sign * 1.75, 4.15), (sign * 0.33, 4.25), (sign * 0.33, 4.95)]
    if not front:
        web.reverse()
    solid = xprism(web, x - WEB_T / 2.0, x + WEB_T / 2.0)
    half = L.shoe_w / 2.0
    solid.join(xprism(_sector(table_r - TABLE_T, table_r, 20.0, 160.0, front, 22), x - half, x + half))
    span = (52.0, 140.0) if primary else (28.0, 152.0)
    lining = xprism(_sector(table_r, table_r + LINING_T, span[0], span[1], front, 20), x - half, x + half)
    return solid.join(lining, material=1)


def hold_down():
    """Pin, spring and two cups, along Z from the backing plate (z = 0)."""
    solid = Solid.cyl(0.05, -0.08, 2.12, 8)
    solid.join(Solid.cyl(0.16, -0.1, -0.02, 10))
    solid.join(Solid.revolve([(0.10, 1.66), (0.34, 1.66), (0.34, 1.74), (0.10, 1.70)], 14, closed=True))
    solid.join(Solid.revolve([(0.10, 2.10), (0.34, 2.06), (0.34, 2.14), (0.10, 2.14)], 14, closed=True))
    solid.join(kit.compression_spring((0.0, 0.0, 1.72), (0.0, 0.0, 2.08), 0.24, 0.035, turns=3, segments=10))
    return solid


def adjuster(L):
    """Star wheel adjusting screw, along Y between the shoe webs' lower ends."""
    x, z = L.web_x, L.adjuster_z
    solid = ycyl(0.30, -1.5, -0.25, x, z, 16, chamfer=0.04)  # socket, on the primary side
    solid.join(ycyl(0.19, -0.3, 1.0, x, z, 12))
    solid.join(gear(14, 0.46, 0.14, addendum=0.07, dedendum=0.07).rot("x", -90).move(x, 0.35, z))
    solid.join(ycyl(0.30, 0.75, 1.5, x, z, 16, chamfer=0.04))
    # slots that sit over the shoe webs
    solid.cut(Solid.block(x - WEB_T / 2.0 - 0.01, x + WEB_T / 2.0 + 0.01, -1.6, -1.25, z - 0.5, z + 0.5), Solid.block(x - WEB_T / 2.0 - 0.01, x + WEB_T / 2.0 + 0.01, 1.25, 1.6, z - 0.5, z + 0.5))
    return solid


def adjuster_lever(L):
    """Self-adjuster lever, its cable and the cable guide, on the secondary shoe."""
    x = L.web_x + WEB_T / 2.0
    lever = xprism([(2.55, -3.35), (3.2, -3.05), (3.3, -3.45), (2.2, -4.2), (0.7, -4.2), (0.45, -4.0), (0.45, -3.86), (1.9, -3.9)], x + 0.02, x + 0.10)
    guide = xcyl(0.55, x + 0.02, x + 0.16, 4.25, 0.9, 20)
    guide.cut(xcyl(0.12, x - 0.1, x + 0.3, 4.25, 0.9, 8))
    path = fillet_path([(x + 0.86, 0.36, L.anchor_z - 0.12), (x + 0.3, 3.6, 2.2), (x + 0.12, 4.82, 0.75), (x + 0.12, 3.25, -3.1)], 0.5, 6)
    cable = Solid.pipe(path, 0.045, 6)
    eye = xtube(0.44, 0.32, x + 0.82, x + 0.89, 0.0, L.anchor_z, 16)
    return lever.join(guide, cable, eye)


def parking_lever(L):
    x = L.web_x - WEB_T / 2.0
    outline = _sector(4.15, 4.70, 33.0, 148.0, False, 16)
    lever = xprism(outline, x - 0.14, x - 0.02)
    y, z = _polar(4.42, 150.0, False)
    lever.join(xcyl(0.16, x - 0.45, x - 0.02, y, z, 10))
    return lever


def parking_strut(L):
    """Parking brake link with its spring, across the brake below the wheel cylinder."""
    x, z = L.web_x, 2.55
    bar = Solid.block(x - 0.05, x + 0.05, -3.45, 3.62, z - 0.32, z + 0.32)
    bar.cut(Solid.block(x - 0.1, x + 0.1, -2.0, 2.0, z - 0.4, z - 0.08))
    bar.join(kit.compression_spring((x, -3.3, z + 0.02), (x, -2.72, z + 0.02), 0.26, 0.035, turns=4, segments=10))
    return bar


def brake_tube(L, name):
    """Steel tube from the junction block to a wheel cylinder, drawn in asset coordinates."""
    s = 1.0 if name == "lh" else -1.0
    jx = junction_x(L)
    port = (jx + s * 0.72, 0.0, junction_z(L) + 0.31)
    ty, tz = BRAKE_TUBE_YZ
    inlet_x = s * (L.flange_x + L.bp_x - L.bp_dish - 0.38)
    inlet_z = L.wc_z + 0.14
    points = [port]
    if name == "lh":
        points += [(jx + 1.4, 0.0, port[2]), (jx + 2.6, ty, tz)]
    else:
        dx = L.diff_x
        # over the top of the centre casting, a little behind its crown
        for x_rel, z in ((7.95, 2.6), (7.3, 3.0), (6.5, 3.25), (5.3, 4.55), (3.6, 5.58), (0.0, 5.78), (-3.4, 5.58), (-5.0, 4.55), (-6.3, 3.05), (-7.5, 2.6)):
            points.append((dx + x_rel, 0.6, z))
        points.append((dx - 8.8, ty, tz))
    points += [(inlet_x - s * 2.4, ty, tz), (inlet_x - s * 0.75, 0.0, inlet_z), (inlet_x, 0.0, inlet_z)]
    tube = Solid.pipe(fillet_path(points, 0.45, 4), 0.095, 8)
    tube.join(cyl_between((inlet_x - s * 0.3, 0.0, inlet_z), (inlet_x, 0.0, inlet_z), 0.17, 6))
    tube.join(cyl_between(port, (port[0] + s * 0.28, port[1], port[2]), 0.17, 6))
    return tube


def build(b, L):
    xo = L.bp_x - L.bp_dish
    web_x = L.web_x
    hold_mesh = hold_down().mesh("raxle_hold_down")
    link_mesh = Solid.cyl(0.085, 0.0, 0.78, 8).mesh("raxle_cylinder_link")
    cyl_bolt = fasteners.bolt_mesh("5/16", 0.5, head="lock")
    bp_nut = fasteners.nut_mesh("3/8")
    table_r = L.drum_r - 0.015 - LINING_T
    for name in ("lh", "rh"):
        sd = L.side(name)
        word = "Left" if name == "lh" else "Right"
        pre = f"raxle.{name}"
        out = sd.d(1.0)

        b.part(f"{pre}.backing_plate", sd.solid(backing_plate(L)), origin=sd.p(L.bp_x))
        by, bz = L.bp_bolt
        b.fasteners(f"{pre}.backing_plate.nut", f"{word} backing plate nut", bp_nut, [(sd.p(L.bp_x + L.bp_t, y, z), out) for z in (bz, -bz) for y in (-by, by)])

        b.part(f"{pre}.wheel_cylinder", sd.solid(wheel_cylinder(L)), material=["cast_iron", "rubber_black"])
        b.fasteners(f"{pre}.wheel_cylinder.bolt", f"{word} wheel cylinder bolt", cyl_bolt, [(sd.p(xo - L.bp_t, y, L.wc_z - 0.1), sd.d(-1.0)) for y in (-0.72, 0.72)])
        b.part(f"{pre}.cylinder_link", link_mesh, index=1, at=sd.p(web_x - 0.05, -1.30, L.wc_z), aim=(0.0, -1.0, 0.0))
        b.part(f"{pre}.cylinder_link", link_mesh, index=2, at=sd.p(web_x - 0.05, 1.30, L.wc_z), aim=(0.0, 1.0, 0.0))

        b.part(f"{pre}.shoe_primary", sd.solid(shoe(L, True)), material=["steel_stamped", "friction_lining"])
        b.part(f"{pre}.shoe_secondary", sd.solid(shoe(L, False)), material=["steel_stamped", "friction_lining"])

        # retracting springs, from a hole in each web up to the anchor pin
        for key, front, dxs in (("spring_primary", True, 0.52), ("spring_secondary", False, 0.70)):
            y, z = _polar(4.85, 38.0, front)
            top = (web_x + dxs, -0.36 if front else 0.36, L.anchor_z)
            b.part(f"{pre}.{key}", sd.solid(kit.extension_spring((web_x + WEB_T, y, z), top, 0.21, 0.04, hook=0.75)))

        guide = xprism(rrect(2.5, 0.95, 0.3, 4, (0.0, L.anchor_z - 0.1)), web_x + WEB_T / 2.0 + 0.01, web_x + WEB_T / 2.0 + 0.09)
        guide.cut(xcyl(0.31, web_x - 0.3, web_x + 0.6, 0.0, L.anchor_z, 14))
        b.part(f"{pre}.anchor_plate", sd.solid(guide))

        for index, front in ((1, True), (2, False)):
            y, z = _polar(4.55, 96.0, front)
            b.part(f"{pre}.hold_down", hold_mesh, index=index, at=sd.p(xo, y, z), aim=out)

        b.part(f"{pre}.adjuster", sd.solid(adjuster(L)))
        b.part(f"{pre}.adjuster_spring", sd.solid(kit.extension_spring((web_x - 0.14, -2.35, -3.72), (web_x - 0.14, 2.35, -3.72), 0.2, 0.04, hook=0.5)))
        b.part(f"{pre}.adjuster_lever", sd.solid(adjuster_lever(L)))
        b.part(f"{pre}.parking_lever", sd.solid(parking_lever(L)))
        py, pzz = _polar(4.42, 36.0, False)
        clip = xtube(0.26, 0.10, web_x + WEB_T / 2.0 + 0.0, web_x + WEB_T / 2.0 + 0.07, py, pzz, 14)
        clip.join(xcyl(0.11, web_x - WEB_T / 2.0 - 0.16, web_x + WEB_T / 2.0 + 0.12, py, pzz, 8))
        b.part(f"{pre}.parking_lever_retainer", sd.solid(clip))
        b.part(f"{pre}.parking_strut", sd.solid(parking_strut(L)))
        retainer = Solid.revolve([(0.12, 0.0), (0.34, 0.0), (0.34, 0.12), (0.28, 0.12), (0.28, 0.04), (0.12, 0.04)], 14, closed=True).rot("x", 90).move(web_x, -2.66, 2.57)
        b.part(f"{pre}.parking_spring_retainer", sd.solid(retainer))
        plug = xprism(obround(0.55, 0.24, 6, (0.0, -5.05)), xo - L.bp_t - 0.10, xo - L.bp_t + 0.02)
        b.part(f"{pre}.adjusting_hole_cover", sd.solid(plug))

        b.part(f"{pre}.brake_tube", brake_tube(L, name))
