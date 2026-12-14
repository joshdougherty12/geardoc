"""The refrigerant circuit outside the case: condenser, receiver-drier, the three hoses and what holds them."""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import cyl_between, hex_bar, xcyl, xprism, ycyl, yprism, ytube, zprism
from f150.solid import Solid, fillet_path, hull2d, lugs, obround, rrect

from ..accessories import hoses
from .layout import AHEAD

# flats of the tube nuts, by line
NUT = {"suction": 1.06, "discharge": 0.94, "liquid": 0.75, "tube": 0.69}


def trimmed(path, start, end):
    """A polyline with ``start`` taken off its beginning and ``end`` off its end."""

    def clip(points, length):
        points = [Vector(p) for p in points]
        while len(points) > 2 and (points[1] - points[0]).length <= length:
            length -= (points[1] - points[0]).length
            points.pop(0)
        step = points[1] - points[0]
        points[0] = points[0] + step.normalized() * min(length, step.length * 0.95)
        return points

    out = clip(path, start) if start else [Vector(p) for p in path]
    return clip(out[::-1], end)[::-1] if end else out


def along(path, distance):
    """(point, direction) ``distance`` in along a polyline."""
    points = [Vector(p) for p in path]
    for a, b in zip(points, points[1:]):
        step = (b - a).length
        if distance <= step:
            return a + (b - a) * (distance / step), (b - a).normalized()
        distance -= step
    return points[-1], (points[-1] - points[-2]).normalized()


def line(points, radius, bend, tube_r, seat_r, ends=(1.35, 1.35), segments=14, steps=5):
    """A refrigerant hose: rubber (material 0) and at each end a crimped ferrule and a short tube (material 1)."""
    path = hoses.run(points, bend, steps)
    rubber = Solid.pipe(trimmed(path, ends[0], ends[1]), radius, segments)
    metal = None
    for p, length in ((path, ends[0]), (path[::-1], ends[1])):
        if not length:
            continue
        pieces = [(0.0, length + 0.1, tube_r), (0.0, 0.16, seat_r), (length - 0.5, length + 0.55, radius + 0.06)]
        for a, c, r in pieces:
            p0, _ = along(p, a)
            p1, _ = along(p, c)
            bit = cyl_between(p0, p1, r, segments)
            metal = bit if metal is None else metal.join(bit)
        for t in (length - 0.25, length + 0.25):  # the crimps
            p0, _ = along(p, t - 0.08)
            p1, _ = along(p, t + 0.08)
            metal.join(cyl_between(p0, p1, radius + 0.1, segments))
    return rubber.join(metal, material=1), path


def nuts_at(path, both=True):
    """Tube nut placements at a line's ends: on the seat, the hexagon out along the line."""
    out = [(tuple(path[0]), tuple((Vector(path[1]) - Vector(path[0])).normalized()))]
    if both:
        out.append((tuple(path[-1]), tuple((Vector(path[-2]) - Vector(path[-1])).normalized())))
    return out


# --------------------------------------------------------------------------- condenser


def condenser_screws(L):
    y = L.support_y - 0.2
    return [(s * (L.cond_w / 2.0 + 1.15), y, z) for s in (1.0, -1.0) for z in (24.9, 19.0)]


def condenser(L):
    """Fins and level tubes between two end plates, return bends at the sides, four tabs onto the radiator support."""
    x, y1, z0 = L.cond_w / 2.0, L.cond_y1, L.cond_z0
    y0, z1 = y1 - L.cond_t, z0 + L.cond_h
    core = Solid.block(-x, x, y0 + 0.12, y1 - 0.12, z0, z1)
    for k in range(64):
        fx = -x + 0.2 + (2.0 * x - 0.4) * k / 63.0
        core.join(Solid.block(fx - 0.04, fx + 0.04, y0 + 0.04, y1 - 0.04, z0, z1))
    rows = 12
    pitch = L.cond_h / rows
    for k in range(rows):
        z = z0 + pitch * (k + 0.5)
        core.join(Solid.block(-x - 0.1, x + 0.1, y0, y1, z - 0.1, z + 0.1))
    mid = (y0 + y1) / 2.0
    for k in range(rows - 1):
        s = 1.0 if k % 2 else -1.0
        z = z0 + pitch * (k + 0.5)
        arc = [math.radians(-90.0 + 22.5 * j) for j in range(9)]
        bend = [(s * (x - 0.05), mid, z)] + [(s * (x + 0.05 + 0.42 * math.cos(a)), mid, z + pitch * (0.5 + 0.5 * math.sin(a))) for a in arc] + [(s * (x - 0.05), mid, z + pitch)]
        core.join(Solid.pipe(bend, 0.2, 10))
    for s in (-1.0, 1.0):
        a, c = sorted((s * x, s * (x + 0.07)))
        core.join(Solid.block(a, c, y0 - 0.06, y1 + 0.06, z0 - 0.05, z1 + 0.05))
    core.join(Solid.block(-x, x, y0 - 0.06, y1 + 0.06, z0 - 0.07, z0), Solid.block(-x, x, y0 - 0.06, y1 + 0.06, z1, z1 + 0.07))
    for px, py, pz in condenser_screws(L):
        s = math.copysign(1.0, px)
        tab = Solid.block(*sorted((s * x, s * (x + 0.1))), y1 - 0.3, py + 0.13, pz - 0.5, pz + 0.5)
        tab.join(yprism(rrect(1.55, 1.0, 0.25, 3, (s * (x + 0.8), pz)), py, py + 0.13))
        core.join(tab.cut(ycyl(0.12, py - 0.2, py + 0.4, px, pz, 10)))
    for p, r, seat in ((L.cond_in, L.discharge_tube, 0.4), (L.cond_out, L.liquid_tube, 0.3)):
        d = L.cond_dir
        core.join(Solid.pipe(fillet_path([(x - 0.3, mid, p.z), tuple(p - d * 0.55), tuple(p)], 0.25, 4), r, 12), cyl_between(p - d * 0.32, p, seat, 16))
    return core


def grommet(L):
    g = L.grommet
    plate = yprism(obround(1.5, 0.85, 8, (g.x, g.z), 90.0), g.y - 0.22, g.y + 0.22)
    plate.cut(Solid.block(g.x - 2.0, g.x + 2.0, g.y - 0.06, g.y + 0.06, g.z - 3.0, g.z + 3.0).cut(yprism(obround(1.2, 0.7, 8, (g.x, g.z), 90.0), g.y - 1.0, g.y + 1.0)))
    plate.cut(ycyl(L.discharge_r + 0.01, g.y - 1.0, g.y + 1.0, g.x, g.z + 0.6, 14), ycyl(L.tube_r + 0.01, g.y - 1.0, g.y + 1.0, g.x, g.z - 0.6, 12))
    return plate


# --------------------------------------------------------------------------- receiver-drier


def drier_screws(L):
    c, y = L.drier, L.support_y + 0.16
    return [(c.x - 1.7, y, 28.6), (c.x + 1.9, y, 28.6), (c.x, y, 20.6)]


def drier(L):
    """Black can, a head with its two ports, and the bracket on the back of the radiator support."""
    c, r = L.drier, L.drier_d / 2.0
    h = L.drier_h
    can = Solid.revolve([(0.0, 0.0), (r - 0.35, 0.0), (r - 0.08, 0.1), (r, 0.35), (r, h - 1.35), (r - 0.1, h - 1.1), (r - 0.45, h - 0.9), (0.0, h - 0.9)], 36).move(*c)
    can.join(Solid.cyl(r + 0.05, h * 0.42, h * 0.62, 36).move(*c))
    s = L.support_y
    bracket = yprism(lugs([(x, z, 0.45) for x, _y, z in drier_screws(L)], 0.45, 6), s + 0.07, s + 0.16)
    bracket.cut(*[ycyl(0.12, s - 0.3, s + 0.5, x, z, 10) for x, _y, z in drier_screws(L)])
    bracket.join(Solid.block(c.x - 0.7, c.x + 0.7, s + 0.12, c.y - r + 0.15, c.z + h * 0.42, c.z + h * 0.62))
    can.join(bracket)
    z = L.drier_port
    head = Solid.cyl(0.72, h - 0.95, h, 24, chamfer=0.08).move(*c)
    head.join(hex_bar(0.5, h, h + 0.2).move(c.x, c.y, c.z))
    head.join(xcyl(0.3, c.x - r, c.x, c.y, z, 14), ycyl(0.3, c.y, c.y + r - 0.1, c.x, z, 14), ycyl(0.42, c.y + r - 0.4, c.y + r - 0.05, c.x, z, 6))
    return can.join(head, material=1)


def drier_in(L):
    return Vector((L.drier.x - L.drier_d / 2.0, L.drier.y, L.drier_port))


def drier_out(L):
    return Vector((L.drier.x, L.drier.y + L.drier_d / 2.0 - 0.05, L.drier_port))


# --------------------------------------------------------------------------- lines


def discharge_points(L):
    p, d, _r = L.port("discharge")
    e = L.cond_in
    return [tuple(p), tuple(p + d * 1.7), (14.9, -16.6, 31.2), (14.3, -21.2, 29.35), (L.grommet.x + 0.02, -23.8, L.grommet.z + 0.62), tuple(e + L.cond_dir * 0.75), tuple(e)]


def condenser_tube_points(L):
    e, i = L.cond_out, drier_in(L)
    g = L.grommet
    return [tuple(e), tuple(e + L.cond_dir * 0.7), (g.x, g.y + 0.1, g.z - 0.6), (g.x + 0.95, g.y + 1.4, g.z - 0.3), (g.x + 1.05, i.y - 0.1, i.z - 0.6), (g.x + 1.1, i.y, i.z), tuple(i)]


def liquid_points(L):
    o = drier_out(L)
    e = L.liquid_end
    return [tuple(o), (o.x, o.y + 1.8, o.z), (14.7, -9.5, 31.0), (14.3, 0.0, 31.2), (14.5, 7.4, 32.35), (5.9, 16.9, 32.3), (2.3, 17.35, 31.2), (e.x + 2.6, 17.35, 31.0), (e.x + 0.1, e.y - 1.6, e.z + 0.5), tuple(e)]


def suction_points(L):
    p, d, _r = L.port("suction")
    e = L.suction_end
    return [tuple(e), (e.x, e.y - 1.9, e.z), (e.x + 1.6, e.y - 1.5, 31.6), (-8.0, 16.5, 31.7), (2.3, 16.4, 32.0), (5.2, 15.9, 32.25), (13.6, 6.7, 32.25), (12.4, 0.0, 31.5), (11.0, -4.6, 31.65), tuple(p + d * 1.6), tuple(p)]


def sight_glass(L, path):
    """Brass fitting in the liquid line, 4 in from the drier, its window up."""
    p, d = along(path, 4.0)
    up = (Vector((0.0, 0.0, 1.0)) - d * d.z).normalized()
    body = cyl_between(p - d * 0.75, p + d * 0.75, 0.4, 18)
    for s in (-1.0, 1.0):
        body.join(hex_bar(0.78, -0.2, 0.2).aim(d, p + d * (s * 0.62)))
    body.join(cyl_between(p, p + up * 0.55, 0.36, 18))
    return body.join(cyl_between(p + up * 0.5, p + up * 0.58, 0.26, 18), material=1)


# --------------------------------------------------------------------------- straps, clamp, seal


def leg(L):
    """The left leg of the cowl brace that the two long lines ride under: two points of its centre line."""
    return Vector((17.0, 4.0, 32.8)), Vector((4.5, 17.6, 33.6))


def nearest(path, plane_p, plane_n):
    """Where a polyline crosses a plane."""
    points = [Vector(p) for p in path]
    for a, b in zip(points, points[1:]):
        da, dc = (a - plane_p).dot(plane_n), (b - plane_p).dot(plane_n)
        if da * dc <= 0.0 and abs(da - dc) > 1e-9:
            return a + (b - a) * (da / (da - dc))
    raise ValueError("no crossing")


def strap(L, t, suction, liquid):
    """A rubber band round both hoses and over the brace, square to the brace."""
    a, c = leg(L)
    p = a + (c - a) * t
    n = Vector((c.x - a.x, c.y - a.y, 0.0)).normalized()
    across = Vector((n.y, -n.x, 0.0))  # toward the left front
    up = Vector((0.0, 0.0, 1.0))
    circles = []

    def flat(q):
        v = Vector(q) - p
        return v.dot(across), v.dot(up)

    def outline(grow):
        pts = []
        for path, r in ((suction, L.suction_r), (liquid, L.liquid_r)):
            u, w = flat(nearest(path, p, n))
            pts += [(u + (r + grow) * math.cos(k * math.tau / 14), w + (r + grow) * math.sin(k * math.tau / 14)) for k in range(14)]
        for u, w in ((-1.0, -0.2), (-0.8, 0.2), (0.8, 0.2), (1.0, -0.2)):
            pts += [(u + grow * math.copysign(1.0, u) * 1.1, w + grow * math.copysign(1.0, w))]
        return hull2d(pts)

    def slab(points2d, half):
        rings = []
        for s in (-half, half):
            rings.append([tuple(p + across * u + up * w + n * s) for u, w in points2d])
        return Solid.loft(rings)

    band = slab(outline(0.13), 0.3)
    return band.cut(slab(outline(0.015), 1.0))


def hose_clamp(L, path):
    """P-clamp that ties the liquid line to the firewall, above the blower motor."""
    p, (x, y, z) = nearest(path, Vector((-9.0, 0.0, 0.0)), Vector((1.0, 0.0, 0.0))), clamp_screw(L)
    r = L.liquid_r + 0.02
    band = xprism([(p.y + (r + 0.07) * math.cos(a), p.z + (r + 0.07) * math.sin(a)) for a in (math.tau * k / 20 for k in range(20))], x - 0.25, x + 0.25)
    tab = xprism([(p.y - 0.05, p.z - r - 0.07), (y - 0.01, p.z - r - 0.07), (y + 0.06, p.z - r - 0.14), (y + 0.06, z - 0.35), (y - 0.01, z - 0.35), (y - 0.01, p.z - r - 0.2), (p.y - 0.05, p.z - r)], x - 0.25, x + 0.25)
    band.fuse(tab)
    return band.cut(xcyl(r, x - 1.0, x + 1.0, p.y, p.z, 18), ycyl(0.11, y - 0.5, y + 0.5, x, z, 10))


def clamp_screw(L):
    return (-9.0, L.firewall - 0.06, 30.1)


def seal(L):
    """Rubber block in the firewall's opening, the two tubes through it."""
    c, f = L.seal, L.firewall
    block = yprism(rrect(L.seal_w - 0.5, L.seal_h - 0.5, 0.3, 4, (c.x, c.z)), f - 0.42, f + 0.5)
    block.cut(*[ycyl(r + 0.01, f - 2.0, f + 2.0, e.x, e.z, 16) for e, r in ((L.suction_end, L.suction_tube), (L.liquid_end, L.liquid_tube))])
    return block


def seal_screws(L):
    c = L.seal
    a, h = L.seal_w / 2.0 - 0.3, L.seal_h / 2.0 - 0.3
    return [(c.x + dx, L.firewall - 0.1, c.z + dz) for dz in (h, -h) for dx in (a, 0.0, -a)]


def seal_retainer(L):
    c, f = L.seal, L.firewall
    plate = yprism(rrect(L.seal_w, L.seal_h, 0.35, 4, (c.x, c.z)), f - 0.1, f - 0.01)
    raised = yprism(rrect(L.seal_w - 1.1, L.seal_h - 1.1, 0.3, 4, (c.x, c.z)), f - 0.5, f - 0.05)
    plate.fuse(raised)
    plate.cut(yprism(rrect(L.seal_w - 1.3, L.seal_h - 1.3, 0.25, 4, (c.x, c.z)), f - 1.0, f + 1.0))
    return plate.cut(*[ycyl(0.1, f - 0.6, f + 0.5, x, z, 10) for x, _y, z in seal_screws(L)])


# --------------------------------------------------------------------------- build


def build(b, L):
    ahead, back = (0.0, -1.0, 0.0), (0.0, 1.0, 0.0)
    b.part("ac.condenser", condenser(L))
    small = fasteners.bolt_mesh("1/4", 0.5, head="flange")
    b.fasteners("ac.condenser.screw", "Condenser screw", small, [(p, ahead) for p in condenser_screws(L)])
    b.part("ac.condenser_grommet", grommet(L))
    b.part("ac.drier", drier(L), material=["paint_satin_black", "aluminum_machined"])
    b.fasteners("ac.drier.screw", "Receiver-drier screw", small, [(p, back) for p in drier_screws(L)])

    path = hoses.run(condenser_tube_points(L), 0.6, 4)
    tube = Solid.pipe(path, L.tube_r, 10)
    b.part("ac.condenser_tube", tube)
    nut = hoses.tube_nut_mesh(0.5, NUT["tube"])
    b.fasteners("ac.condenser_tube.nut", "Condenser tube nut", nut, nuts_at(path))

    metal = ["rubber_black", "aluminum_machined"]
    solid, path = line(discharge_points(L), L.discharge_r, 5.0, L.discharge_tube, 0.4, (1.45, 0.75), 14, 7)
    b.part("ac.discharge_hose", solid, material=metal)
    b.fasteners("ac.discharge_hose.nut", "Discharge hose nut", hoses.tube_nut_mesh(0.52, NUT["discharge"]), nuts_at(path))

    solid, suction = line(suction_points(L), L.suction_r, 3.2, L.suction_tube, 0.46, (1.45, 1.45), 14, 7)
    b.part("ac.suction_hose", solid, material=metal)
    b.fasteners("ac.suction_hose.nut", "Suction hose nut", hoses.tube_nut_mesh(0.62, NUT["suction"]), nuts_at(suction))

    solid, liquid = line(liquid_points(L), L.liquid_r, 3.0, L.liquid_tube, 0.32, (1.3, 1.3), 12, 7)
    # the quick-disconnect at the drier
    o, d = Vector(liquid[0]), (Vector(liquid[1]) - Vector(liquid[0])).normalized()
    solid.join(hex_bar(0.8, 0.0, 0.45).aim(d, o), cyl_between(o + d * 0.4, o + d * 0.95, 0.36, 16), material=1)
    b.part("ac.liquid_hose", solid, material=metal)
    b.fasteners("ac.liquid_hose.nut", "Liquid hose nut", hoses.tube_nut_mesh(0.4, NUT["liquid"]), nuts_at(liquid)[1:])
    b.part("ac.sight_glass", sight_glass(L, liquid), material=["brass", "lens_clear"])

    for k, t in enumerate((0.16, 0.36, 0.57, 0.78), start=1):
        b.part(f"ac.hose_strap_{k}", strap(L, t, suction, liquid))
    b.part("ac.hose_clamp", hose_clamp(L, liquid))
    x, y, z = clamp_screw(L)
    b.fasteners("ac.hose_clamp.screw", "A/C hose clamp screw", small, [((x, y - 0.01, z), ahead)])
    b.part("ac.hose_seal", seal(L))
    b.part("ac.hose_seal_retainer", seal_retainer(L))
    b.fasteners("ac.hose_seal_retainer.screw", "Hose seal retainer screw", fasteners.machine_screw_mesh("10", 0.5, head="pan"), [(p, ahead) for p in seal_screws(L)])
