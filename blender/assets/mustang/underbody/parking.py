"""The parking brake: the control on the left kick panel, its cable under the floor, and the two pieces that share the pull."""

import math

from mathutils import Vector

from f150.shapes import cyl_between, xcyl, xprism, xtube, ycyl
from f150.solid import Solid, fillet_polygon

from ...common import kit
from . import forms
from .layout import SIDES


def control(L, pivot):
    """The stamped box the pedal hangs in, with the sector its pawl holds."""
    y, z = pivot.y, pivot.z
    side = fillet_polygon([(y - 1.9, z - 4.0), (y + 1.2, z - 4.2), (y + 3.0, z - 1.4), (y + 3.2, z + 0.9), (y + 1.6, z + 1.7), (y - 1.9, z + 1.5)], [0.5, 0.8, 0.8, 0.6, 0.8, 0.5], 3)
    x0, x1 = pivot.x - 0.75, pivot.x + 0.85
    s = xprism(side, x0, x0 + 0.08)
    s.join(xprism(side, x1 - 0.08, x1))
    s.join(Solid.block(x0, x1, y - 1.95, y - 1.87, z - 3.6, z + 1.2))
    s.join(Solid.block(x0, x1, y - 1.5, y + 1.4, z + 1.5, z + 1.58))
    # two feet low on the cowl side; high up, an arm forward to the firewall (inboard of the wiring on the kick panel)
    wall = 26.08
    for fy in (y - 1.0, y + 0.7):
        s.join(Solid.block(x1 - 0.08, wall, fy - 0.35, fy + 0.35, z - 3.9, z - 3.8), Solid.block(wall - 0.1, wall, fy - 0.35, fy + 0.35, z - 3.9, z - 2.9))
    ax = x0 + 0.35
    s.join(Solid.block(ax - 0.3, ax + 0.3, L.cabin_wall + 0.08, y - 1.87, z + 1.1, z + 1.2), Solid.block(ax - 0.3, ax + 0.3, L.cabin_wall, L.cabin_wall + 0.1, z + 0.6, z + 1.2))
    s.join(xcyl(0.22, x0 - 0.12, x1 + 0.1, y, z, 16))
    screws = [((wall - 0.1, y - 1.0, z - 3.3), (-1.0, 0.0, 0.0)), ((wall - 0.1, y + 0.7, z - 3.3), (-1.0, 0.0, 0.0)), ((ax, L.cabin_wall + 0.1, z + 0.85), (0.0, 1.0, 0.0))]
    return s, screws


def pedal_arm(pivot, pad, cable):
    x = pivot.x
    path = forms.smooth([(x, pivot.y - 0.2, pivot.z + 0.9), (x, pivot.y, pivot.z), (x, pivot.y + 1.8, pivot.z - 2.6), (x - 0.3, pad.y - 2.6, pad.z + 2.6), (pad.x + 0.1, pad.y - 0.5, pad.z + 0.1)], 2.0, 15.0)
    s = forms.strap([tuple(p) for p in path], (0.0, 0.55, 0.83), 0.95, 0.22)
    s.join(xtube(0.5, 0.2, x - 0.35, x + 0.35, pivot.y, pivot.z, 20))
    # ratchet sector over the pivot, and the horn the cable hooks to
    sector = [(0.0, 0.0)] + [(1.7 * math.cos(math.radians(a)), 1.7 * math.sin(math.radians(a))) for a in range(200, 49, -10)]
    s.join(xprism([(pivot.y + a, pivot.z + c) for a, c in sector[::-1]], x + 0.2, x + 0.3))
    s.join(forms.plate((x - 0.15, pivot.y, pivot.z), (cable.x + 0.12, cable.y, cable.z), (0.0, 0.8, -0.3), 0.8, 0.16))
    # pad: ribbed rubber, facing up and to the rear
    n = Vector((0.0, 0.62, 0.78)).normalized()
    m, _x, _y, _z = forms.local(n, (1.0, 0.0, 0.0), pad - n * 0.3)
    rubber = Solid.rbox(2.3, 2.9, 0.4, 0.4, 0.12, 0.05, 3).rot("z", 90.0)
    for k in range(5):
        rubber.join(Solid.block(-1.2 + 0.5 * k, -1.0 + 0.5 * k, -1.0, 1.0, 0.36, 0.46))
    return s.join(rubber.transform(m), material=1)


def build(b, L):
    b.assembly("brakes")
    pivot, pad = L.point("brakes.layout.park_pivot"), L.point("brakes.layout.park_pad")
    route = L.route["brakes.park.cable_front"]
    hook = route[0]
    box, screws = control(L, pivot)
    b.part("brakes.park.pedal", box, origin=tuple(pivot))
    b.fasteners("brakes.park.pedal.screw", "Parking brake control screw", forms.hex_screw(0.6, 0.4375, 0.2, 0.62), screws)
    b.part("brakes.park.pedal.arm", pedal_arm(pivot, pad, hook), origin=tuple(pivot), material=["paint_satin_black", "rubber_black"])
    hx, hy, hz = pivot.x - 0.1, pivot.y + 3.1, pivot.z + 0.35
    handle = ycyl(0.11, hy - 1.2, hy + 0.9, hx, hz, 12)
    handle.join(Solid.rbox(2.6, 0.75, 0.5, 0.25, 0.1, 0.1, 3).rot("x", 90.0).move(hx, hy + 1.35, hz))
    b.part("brakes.park.pedal.release", handle, origin=(hx, hy, hz))
    clip = xtube(0.24, 0.12, hook.x - 0.3, hook.x + 0.3, hook.y, hook.z, 14)
    clip.join(Solid.block(hook.x - 0.05, hook.x + 0.05, hook.y - 0.12, hook.y + 0.12, hook.z - 0.6, hook.z))
    b.part("brakes.park.ball_clip", clip)

    # ---- front cable: a rubber-covered housing to the bracket on the body, then bare, ending in a threaded rod
    out = L.point("brakes.layout.park_bracket")
    k = min(range(len(route)), key=lambda i: (route[i] - out).length)
    turn = L.point("brakes.layout.park_equalizer")
    rod_end = Vector((9.1, 42.9, 8.25))
    start = hook + Vector((0.0, 0.0, -0.9))
    housing = forms.smooth([start] + route[1:k] + [out], 3.0, 15.0)
    cable = Solid.pipe(housing, 0.23, 10)
    u = (rod_end - out).normalized()
    steel = cyl_between(hook, start, 0.06, 8)
    steel.join(cyl_between(start + Vector((0, 0, -0.5)), start + Vector((0, 0, 0.1)), 0.32, 14))
    steel.join(cyl_between(out - u * 0.6, out + u * 0.2, 0.28, 14), cyl_between(out - u * 0.12, out, 0.4, 20))
    steel.join(cyl_between(out, rod_end - u * 3.6, 0.07, 8), cyl_between(rod_end - u * 3.7, rod_end, 0.14, 12))
    b.part("brakes.park.cable_front", cable.join(steel, material=1), material=["rubber_black", "steel_machined"])
    b.fasteners("brakes.park.cable_front.clip", "Front cable hairpin clip", forms.hairpin(1.1, "x"), [(tuple(start + Vector((0.0, -0.1, 0.02))), (0, 1, 0)), (tuple(out + u * 0.06), (0, 0, -1))])

    at = lambda y: out + u * ((y - out.y) / u.y)
    b.part("brakes.park.return_spring", kit.compression_spring(tuple(at(out.y + 0.3)), tuple(at(39.3)), 0.34, 0.06, 9, 9))
    seat = Solid.revolve([(0.16, 0.0), (0.46, 0.0), (0.46, 0.06), (0.3, 0.1), (0.26, 0.35), (0.16, 0.35)], 20, closed=True).rot("x", 180.0)
    b.part("brakes.park.spring_seat", seat, at=at(39.4), aim=u)

    # ---- equalizer: a saddle the left cable runs round, below the rod that pulls it
    z = turn.z
    cx, cy = 8.46, 42.2
    arc = [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for r, span in ((1.13, range(-95, 11, 15)), (0.78, range(10, -96, -15))) for a in span]
    eq = Solid.prism(arc, z - 0.16, z + 0.16)
    lip = [(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for r, span in ((1.32, range(-95, 11, 15)), (0.78, range(10, -96, -15))) for a in span]
    eq.join(Solid.prism(lip, z - 0.24, z - 0.1), Solid.prism(lip, z + 0.1, z + 0.18))
    lug = at(41.75)
    web = Solid.block(lug.x - 0.5, lug.x + 0.34, 41.55, 41.95, z + 0.1, z + 0.52, chamfer=0.04)
    web.cut(cyl_between(at(41.0), at(42.6), 0.16, 14))
    eq.join(web)
    eq.cut(cyl_between(at(40.0), at(42.6), 0.16, 14))
    b.part("brakes.park.equalizer", eq)
    nut = forms.flange_nut("1/4")
    b.fasteners("brakes.park.equalizer.nut", "Equalizer nut", nut, [(tuple(at(41.97)), tuple(u)), (tuple(at(42.3)), tuple(u))])

    c = L.point("brakes.layout.park_connector")
    channel = Solid.block(c.x - 1.15, c.x + 1.15, c.y - 0.2, c.y + 0.2, c.z - 0.22, c.z - 0.15)
    for k in (-1.0, 1.0):
        channel.join(Solid.block(c.x - 1.15, c.x + 1.15, c.y + k * 0.2 - 0.035, c.y + k * 0.2 + 0.035, c.z - 0.22, c.z + 0.16))
        channel.join(Solid.block(c.x + k * 1.12 - 0.035, c.x + k * 1.12 + 0.035, c.y - 0.2, c.y + 0.2, c.z - 0.22, c.z - 0.07))
    b.part("brakes.park.connector", channel)

    row = L.row("brakes.layout.park_link")
    floor, tip = Vector(row[:3]), Vector(row[3:6])
    hx, hy = tip.x + 1.2, tip.y + 1.2
    hook_arc = [(hx + 0.98 * math.cos(math.radians(a)), hy + 0.98 * math.sin(math.radians(a)), tip.z) for a in (180, 205, 230, 255, 280, 300)]
    path = forms.smooth([floor - Vector((0.0, 0.0, 0.18)), floor + Vector((0.0, 1.0, -0.45)), (tip.x - 0.05, tip.y - 1.6, tip.z + 0.32), (hook_arc[0][0], hook_arc[0][1] - 0.3, tip.z + 0.22)], 1.0, 20.0)
    link = Solid.pipe(path + [Vector(p) for p in hook_arc], 0.15, 10)
    link.join(Solid.block(floor.x - 0.6, floor.x + 0.6, floor.y - 0.3, floor.y + 0.25, floor.z - 0.28, floor.z, chamfer=0.04))
    b.part("brakes.park.link", link)

    bx, by, bz = L.row("brakes.layout.park_rail_bracket")
    for side in SIDES:
        s = Solid.block(bx - 0.55, 17.3, by - 0.06, by + 0.06, bz - 0.5, bz + 0.36)
        s.cut(Solid.cyl(0.36, by - 1.0, by + 1.0, 18).rot("x", -90.0).move(bx, 0.0, bz + 0.0))
        s.join(Solid.block(17.18, 17.3, by - 1.3, by + 0.06, bz - 0.5, bz + 1.4))
        b.part(f"brakes.park.cable_bracket_{side.name}", side.solid(s))
        b.fasteners(f"brakes.park.cable_bracket_{side.name}.clip", "Rear cable hairpin clip", forms.hairpin(1.5, "x"), side.spots([((bx, by + 0.14, bz), (0, 0, 1))]))
