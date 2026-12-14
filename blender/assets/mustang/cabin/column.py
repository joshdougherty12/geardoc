"""Steering wheel and column. Drawn along the column's own axis: z toward the driver, zero at the middle of the rim's plane."""

import math

import numpy as np
from mathutils import Vector

from f150 import shapes
from f150.solid import Solid, fillet_polygon, rrect

from . import dash, forms
from .forms import ease, sheet

HUB = -2.5  # the wheel nut's seat


def spoke_z(r):
    """The front face of a spoke: dished from the hub up to the rim."""
    return -1.95 + 1.85 * ease(r, 0.6, 7.6)


def _spoke(angle):
    """One spoke, out along +X before it is turned to its angle."""
    rings = []
    for r in np.linspace(1.2, 7.25, 12):
        w = 0.98 - 0.45 * ease(r, 1.2, 6.2) + 0.16 * ease(r, 6.4, 7.25)
        z = spoke_z(r)
        rings.append([(r, -w, z - 0.11), (r, w, z - 0.11), (r, w, z), (r, -w, z)])
    s = Solid.loft(rings)
    # a raised rib down each edge, as pressed
    for side in (1, -1):
        path = [(r, side * (0.8 - 0.45 * ease(r, 1.2, 6.2)), spoke_z(r) + 0.005) for r in np.linspace(2.0, 6.7, 9)]
        s.join(Solid.pipe(path, 0.05, 5))
    return s.rot("z", angle)


def _wheel(B, L):
    f = L.column()
    B.assembly("cabin.wheel", at=L.wheel)
    origin = L.wheel
    half = L.row("rim_section")[0] / 2.0
    major = L.wheel_r - half

    rim = Solid.torus(major, half, 64, 12)
    hub = Solid.revolve([(0.42, -3.2), (1.5, -3.2), (1.7, -2.9), (1.7, -2.1), (1.55, -2.02), (0.95, -2.02), (0.95, HUB), (0.42, HUB)], 32, closed=True)
    rim.join(hub, material=1)
    B.part("cabin.wheel.rim", rim.transform(f), origin=origin, material=["woodgrain", "paint_satin_black"])

    spokes = Solid()
    for angle in (0.0, 180.0, -90.0):
        spokes.join(_spoke(angle))
    spokes.join(Solid.tube(1.5, 0.95, -2.06, -1.95, 32))
    B.part("cabin.wheel.spokes", spokes.transform(f), origin=origin)

    strip = Solid.revolve([(major + (half + 0.045) * math.cos(a), (half + 0.045) * math.sin(a)) for a in np.radians([120, 140, 160, 180, 200, 220, 240])] + [(major - 0.2, -0.18), (major - 0.2, 0.18)], 64, closed=True)
    B.part("cabin.wheel.rim_blow", strip.transform(f), origin=origin)

    def lobes(grow):
        """The pad's outline: the hub with a short arm along each spoke."""
        w, long, low = 0.72 + grow, 2.75 + grow, 2.6 + grow
        pts = [(1.35 + grow, 1.35 + grow), (-1.35 - grow, 1.35 + grow), (-long, w), (-long, -w), (-1.3 - grow, -1.15 - grow), (-w - 0.1, -low), (w + 0.1, -low), (1.3 + grow, -1.15 - grow), (long, -w), (long, w)]
        return fillet_polygon(pts, [0.9, 0.9, 0.3, 0.3, 0.8, 0.4, 0.4, 0.8, 0.3, 0.3], 4)

    pad = Solid.stack([(-1.72, lobes(0.0)), (-1.1, lobes(0.06)), (-0.86, lobes(0.0)), (-0.74, lobes(-0.14)), (-0.7, lobes(-0.34))])
    pad.join(Solid.tube(1.12, 0.92, -0.72, -0.62, 32))
    B.part("cabin.wheel.pad", pad.transform(f), origin=origin)
    emblem = Solid.revolve([(0.0, -0.75), (0.94, -0.75), (0.94, -0.6), (0.86, -0.55), (0.8, -0.58), (0.0, -0.58)], 32)
    emblem.join(Solid.cyl(0.78, -0.585, -0.565, 32), material=1)
    for dx, h in ((-0.12, 0.42), (0.0, 0.42), (0.12, 0.42)):
        emblem.join(Solid.block(dx - 0.045, dx + 0.045, -h, h, -0.57, -0.55))
    emblem.join(Solid.prism(fillet_polygon([(-0.5, -0.02), (-0.2, 0.06), (0.25, 0.1), (0.5, 0.2), (0.42, 0.05), (0.2, -0.1), (-0.25, -0.1)], 0.02, 1), -0.57, -0.53))
    B.part("cabin.wheel.emblem", emblem.transform(f), origin=origin, material=["chrome", "gauge_face"])

    out, long, wide = L.row("speed_switch")[0], *L.row("speed_switch")[1:3]
    for name, side in (("lh", -1), ("rh", 1)):  # local x is the driver's right
        x = side * (out + 0.02)
        z = spoke_z(out) - 0.12
        s = Solid.rbox(wide + 0.24, long + 0.24, 0.34, 0.16, 0.06, 0.0, 3).move(x, 0.0, z)
        for k in (1, -1):
            s.join(Solid.rbox(wide, long / 2.0 - 0.04, 0.16, 0.08, 0.05, 0.0, 3).rot("x", -k * 6.0).move(x, k * long / 4.0, z + 0.3))
        s.join(Solid.block(x - 0.12, x + 0.12, 0.34, 0.39, z + 0.46, z + 0.5), material=1)
        s.join(Solid.block(x - 0.12, x + 0.12, -0.39, -0.34, z + 0.46, z + 0.5), material=1)
        B.part(f"cabin.wheel.speed_switch_{name}", s.transform(f), material=["plastic_black", "gauge_white"])

    cam = Solid.tube(1.15, 0.6, -3.42, -3.2, 28)
    for side in (1, -1):
        cam.join(Solid.cyl(0.22, -3.42, -3.2, 12).move(side * 1.2, 0.0, 0.0))
    B.part("cabin.wheel.cancel_cam", cam.transform(f), origin=origin)

    nut = forms.hex_mesh(15.0 / 16.0, 0.5, 0.0, "steel_black_oxide", 0.62)
    B.fasteners("cabin.wheel.nut", "Steering wheel nut", nut, [(f @ Vector((0.0, 0.0, HUB)), L.axis)])
    spots = []
    for angle in (0.0, 180.0, -90.0):
        a = math.radians(angle)
        for r in (1.75, 2.5):
            spots.append((f @ Vector((r * math.cos(a), r * math.sin(a), spoke_z(r) - 0.11)), -L.axis))
    B.fasteners("cabin.wheel.pad.screw", "Steering wheel pad screw", forms.screw_mesh(0.14, 0.5), spots)


def _column(B, L):
    f = L.column()

    def s_at(y):
        return (y - L.wheel.y) / L.axis.y

    c0, c1, cd = L.row("column_collar")
    t0, t1, td = L.row("column_tube")
    r = td / 2.0
    cr = cd / 2.0
    z0, z1, lip0, lip1 = s_at(t0), s_at(t1), s_at(c0), s_at(c1)

    tube = Solid.revolve([(r - 0.09, z0), (r, z0), (r, lip0 - 0.3), (r + 0.12, lip0), (cr - 0.16, lip0 + 0.5), (cr, lip0 + 0.8), (cr, lip1 - 0.12), (cr - 0.1, lip1), (cr - 0.22, lip1), (cr - 0.22, lip0 + 1.0), (r - 0.09, lip0 + 0.4)], 36, closed=True)
    # the clamp that hangs it from the pedal support: a strap under it and an ear either side
    clamp = Vector(L.row("column_clamp"))
    cz = s_at(clamp.y)
    strap = Solid.tube(r + 0.12, r - 0.02, cz - 0.6, cz + 0.6, 32)
    for side in (1, -1):
        strap.join(Solid.block(side * (r + 0.02), side * (r + 1.05), -0.06, 0.06, cz - 0.6, cz + 0.6))
    tube.join(strap)
    B.part("cabin.column.tube", tube.transform(f))
    B.fasteners("cabin.column.nut", "Column clamp nut", forms.hex_mesh(0.5, 0.28, 0.0, "zinc_plated", 0.36), [(f @ Vector((side * (r + 0.6), -0.06, cz)), -L.up) for side in (1, -1)])

    d = L.row("column_shaft")[0] / 2.0
    low = s_at(L.flange.y)
    shaft = Solid.cyl(d, low, HUB + 0.75, 24, 0.04)
    shaft.join(Solid.cyl(d * 0.8, HUB + 0.2, HUB + 0.8, 16))
    # the flat that takes the coupling's bolt
    shaft.join(Solid.tube(d + 0.16, d - 0.02, low + 1.6, low + 2.0, 20))
    B.part("cabin.column.shaft", shaft.transform(f), origin=L.wheel)

    top = lip1
    B.part("cabin.column.upper_bearing", Solid.revolve([(d, top - 0.95), (0.85, top - 0.95), (0.85, top - 0.5), (d, top - 0.5)], 28, closed=True).transform(f))
    B.part("cabin.column.bearing_insulator", Solid.revolve([(0.85, top - 1.05), (1.06, top - 1.05), (1.06, top - 0.4), (0.85, top - 0.4)], 28, closed=True).transform(f))
    B.part("cabin.column.bearing_sleeve", Solid.revolve([(d, top - 0.5), (0.62, top - 0.5), (0.52, top - 0.2), (d, top - 0.2)], 24, closed=True).transform(f))
    spring = Solid.helix(0.48, 0.045, 0.16, 2.5, 12, 6).move(0.0, 0.0, top - 0.2)
    B.part("cabin.column.bearing_spring", spring.transform(f))
    B.part("cabin.column.lower_bearing", Solid.revolve([(d, z0 + 0.3), (r - 0.1, z0 + 0.3), (r - 0.1, z0 + 0.85), (d, z0 + 0.85)], 28, closed=True).transform(f))

    switch = Solid.revolve([(1.08, top - 1.1), (cr - 0.26, top - 1.1), (cr - 0.26, top - 0.35), (1.3, top - 0.25), (1.08, top - 0.35)], 32, closed=True)
    for a in (40, 160, 280):
        x, y = 1.28 * math.cos(math.radians(a)), 1.28 * math.sin(math.radians(a))
        switch.join(Solid.cyl(0.16, top - 0.4, top - 0.2, 12).move(x, y, 0.0))
    for side in (1, -1):
        switch.join(Solid.block(side * 0.95 - 0.2, side * 0.95 + 0.2, -0.2, 0.2, top - 0.32, top - 0.12, 0.03))
    B.part("cabin.column.turn_switch", switch.transform(f))
    spots = [(f @ Vector((1.28 * math.cos(math.radians(a)), 1.28 * math.sin(math.radians(a)), top - 0.2)), L.axis) for a in (40, 160, 280)]
    B.fasteners("cabin.column.turn_switch.screw", "Turn signal switch screw", forms.screw_mesh(0.13, 0.6), spots)

    row = L.row("turn_lever")
    root, tip = Vector(row[:3]), Vector(row[3:6])
    start = L.column_at(root.y) + (root - L.column_at(root.y)).normalized() * 1.35
    lever = Solid.pipe([start, root + (tip - root) * 0.5 + Vector((0, 0.1, 0)), tip], 0.15, 12)
    d_tip = (tip - root).normalized()
    lever.join(Solid.revolve([(0.0, -0.2), (0.17, -0.2), (0.24, 0.15), (0.26, 0.9), (0.2, 1.1), (0.0, 1.14)], 16).aim(d_tip, tip))
    lever.join(Solid.cyl(0.14, 1.1, 1.22, 12, 0.02).aim(d_tip, tip), material=1)
    lever.join(Solid.revolve([(0.15, 0.0), (0.26, 0.05), (0.26, 0.3), (0.16, 0.36)], 14).aim((root - start).normalized(), start + (root - start) * 0.45), material=1)
    B.part("cabin.column.turn_lever", lever, origin=L.column_at(root.y), material=["chrome", "plastic_black"])

    at = f @ Vector((cr - 0.05, 0.0, s_at(43.2)))
    knob = forms.knob(0.26, 0.6, 14).aim(f.to_3x3() @ Vector((1.0, 0.0, 0.0)), at)
    B.part("cabin.column.flasher_knob", knob)

    # Lower cover: fills the dash's notch below the column, with a half-round channel over it.
    c = L.column_at(40.6)
    line = [(y + 0.02, z) for y, z in dash._lower_line(L) if z < c.z + 0.6]
    xs = np.linspace(c.x - 1.82, c.x + 1.82, 4)
    cover = sheet([[(x, y, z) for x in xs] for y, z in line], 0.12)
    bore = shapes.cyl_between(L.column_at(36.0), L.column_at(46.0), cr + 0.06, 36)
    cover.cut(bore)
    ring = Solid.revolve([(cr + 0.02, lip0 - 0.35), (cr + 0.14, lip0 - 0.35), (cr + 0.14, lip0 + 0.65), (cr + 0.02, lip0 + 0.65)], 36, closed=True)
    ring.cut(Solid.block(-4.0, 4.0, 0.55, 4.0, lip0 - 2.0, lip0 + 2.0))
    cover.join(ring.transform(f))
    B.part("cabin.column.shroud", cover)
    spots = []
    for side in (1, -1):
        z = 25.0
        spots.append(((c.x + side * 1.45, dash.lower_y(L, z) + 0.02, z), (0, 1, 0)))
    B.fasteners("cabin.column.shroud.screw", "Column lower cover screw", forms.screw_mesh(0.14, 0.4), spots)

    at = Vector(L.row("column_floor"))
    wall = L.row("firewall")[0]
    plate = shapes.yprism(rrect(5.2, 5.6, 0.7, 4, (at.x, at.z)), wall - 0.02, wall + 0.08)
    plate.cut(shapes.cyl_between(L.column_at(wall - 3.0), L.column_at(wall + 3.0), r + 0.1, 32))
    B.part("cabin.column.floor_plate", plate)
    spots = [((at.x + dx, wall + 0.08, at.z + dz), (0, 1, 0)) for dx in (-2.15, 2.15) for dz in (-2.3, 2.3)]
    B.fasteners("cabin.column.floor_plate.screw", "Column floor plate screw", forms.hex_mesh(0.375, 0.2, 0.5, "zinc_plated", 0.28), spots)
    seal = Solid.revolve([(r + 0.005, s_at(wall) - 0.1), (r + 0.85, s_at(wall) + 0.35), (r + 0.75, s_at(wall) + 0.7), (r + 0.3, s_at(wall) + 0.9), (r + 0.25, s_at(wall) + 1.5), (r + 0.005, s_at(wall) + 1.5)], 32, closed=True)
    B.part("cabin.column.floor_seal", seal.transform(f))


def build(B, L):
    _wheel(B, L)
    _column(B, L)
