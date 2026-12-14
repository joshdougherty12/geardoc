"""Carpet, sill and kick panels, doors, quarter trim, headliner, visors, mirror and package tray."""

import math

import numpy as np
from mathutils import Vector

from f150 import shapes
from f150.solid import Solid, fillet_path, fillet_polygon, rrect

from . import forms
from .forms import ease, interp, sheet

SIDES = ((1, "lh", "Left"), (-1, "rh", "Right"))


def put(solid, side):
    """The left-hand shape, or its mirror image."""
    return solid if side > 0 else solid.mirror("x")


# --------------------------------------------------------------------------- floor


def _carpet(B, L):
    def edge(y):
        return interp(y, [19.6, 33.0, 36.0], [26.1, 27.0, 27.05])

    def pile(x, y):
        """Top of the carpet here: thicker measured upright where the metal slopes, and bridging the corner at the toe board's foot."""
        z = L.carpet_z(x, y)
        slope = math.hypot((L.carpet_z(x + 0.2, y) - L.carpet_z(x - 0.2, y)) / 0.4, (L.carpet_z(x, y + 0.2) - L.carpet_z(x, y - 0.2)) / 0.4)
        bridge = 0.55 * ease(abs(x), 10.0, 12.5) * ease(y, 23.0, 25.5) * (1.0 - ease(y, 28.5, 33.0))
        return z + 0.4 * (math.sqrt(1.0 + slope * slope) - 1.0) + bridge

    half = [0.0, 2.2, 3.4, 4.4, 5.4, 6.4, 7.4, 8.4, 9.6, 12.0, 17.3, 22.0]  # the same stations as the body's floor, to lie even on it
    ys = [18.98, 20.0, 22.5, 24.8, 26.2, 27.5, 28.6, 30.0, 34.0, 38.0, 42.0, 46.0, 52.0, 58.0, 64.0, 70.0, 74.0, 76.0, 78.0, 80.5]
    rows = []
    for y in ys:
        e = edge(y)
        side = [(x, y, pile(x, y)) for x in half]
        side += [(e - 0.9, y, pile(e, y)), (e - 0.25, y, L.carpet_z(e, y) + 0.35), (e, y, L.carpet_z(e, y) + 1.2), (e + 0.05, y, 14.55 if y > 35.0 else L.carpet_z(e, y) + 1.35)]
        rows.append([(-x, yy, z) for x, yy, z in side[:0:-1]] + side)
    carpet = sheet(rows, 0.1)
    _fx, fy, _flong, _fwide, hlong, hwide = L.row("boot_floor")
    carpet.cut(Solid.prism(rrect(hwide, hlong, 0.7, 4, (1.6, fy)), 10.0, 22.0))
    # and for the dimmer switch on the toe board (85-electrical.md)
    carpet.cut(Solid.prism(rrect(2.8, 2.2, 0.4, 3, (24.2, 23.5)), 5.0, 20.0))
    # and where the parking brake cable goes down through its grommet in the floor (80-chassis.md)
    carpet.cut(Solid.cyl(0.6, 5.0, 20.0, 20).move(22.6, 21.3, 0.0))
    B.part("cabin.carpet", carpet)


def _sills(B, L):
    for side, name, label in SIDES:
        s = Solid.loft([[(x, y, z) for x, z in ((27.15, 14.4), (27.1, 14.95), (27.3, 15.1), (28.4, 15.06), (28.65, 14.93), (27.35, 14.94), (27.28, 14.4))] for y in (36.6, 82.6)])
        for x in np.linspace(27.5, 28.3, 4):
            s.join(Solid.block(x - 0.06, x + 0.06, 37.6, 81.6, 14.98, 15.17))
        B.part(f"cabin.scuff_plate_{name}", put(s, side))
        B.fasteners(f"cabin.scuff_plate_{name}.screw", f"{label} sill plate screw", forms.screw_mesh(0.15, 0.5, "chrome"), [((side * 27.9, y, 15.09), (0, 0, 1)) for y in (38.6, 52.6, 66.6, 80.6)])

        def wall(y):
            return interp(y, [19.2, 33.0], [26.2, 27.1])

        outline = fillet_polygon([(19.3, L.carpet_z(26.0, 19.3) + 0.4), (24.8, L.carpet_z(26.0, 24.8) + 0.4), (27.5, L.carpet_z(26.0, 27.5) + 0.4), (33.2, 9.4), (33.4, 15.0), (32.4, 24.0), (31.6, 29.0), (19.3, 29.0)], 0.3, 2)
        kick = Solid.loft([[(wall(y) - t, y, z) for y, z in outline] for t in (-0.14, 0.0)])
        # the pressed-out middle
        inner = fillet_polygon([(21.0, 16.6), (25.0, 13.0), (31.6, 11.4), (31.2, 22.6), (30.4, 27.6), (21.0, 27.6)], 0.8, 3)
        mid = [(sum(p[0] for p in inner) / len(inner), sum(p[1] for p in inner) / len(inner))][0]
        small = [(mid[0] + (y - mid[0]) * 0.95, mid[1] + (z - mid[1]) * 0.96) for y, z in inner]
        kick.join(Solid.loft([[(wall(y) + 0.02, y, z) for y, z in inner], [(wall(y) - 0.22, y, z) for y, z in small]]))
        B.part(f"cabin.kick_panel_{name}", put(kick, side))
        B.fasteners(f"cabin.kick_panel_{name}.screw", f"{label} kick panel screw", forms.screw_mesh(0.16, 0.5), [((side * wall(y), y, z), (-side, 0, 0)) for y, z in ((32.5, 12.0), (20.0, 27.6))])


# --------------------------------------------------------------------------- doors

# The panel's face, (z, x), and how far its front edge is from the front of the car at each height.
FACE = [(15.5, 28.55), (16.2, 28.4), (18.4, 28.15), (18.9, 27.95), (22.0, 27.95), (26.0, 27.9), (30.0, 27.95), (31.8, 28.05), (32.7, 28.3), (33.2, 28.8)]
FRONT = [(15.5, 36.4), (19.0, 35.4), (23.0, 34.9), (27.5, 35.4), (31.0, 36.6), (33.2, 38.6)]
REAR = 80.9


def face_x(z):
    return interp(z, [p[0] for p in FACE], [p[1] for p in FACE])


def _on_door(outline, out0, out1):
    """A plate lying on the door panel: an outline in (y, z), standing from ``out0`` to ``out1`` proud of its face."""
    return Solid.loft([[(face_x(z) - t, y, z) for y, z in outline] for t in (out0, out1)])


def _rim(outline, width, out0, out1):
    """A bright edge round such a plate."""
    pts = [Vector((y, z)) for y, z in outline]
    n = len(pts)
    inner = []
    for i in range(n):
        d = (pts[(i + 1) % n] - pts[i - 1]).normalized()
        inner.append(pts[i] + Vector((-d.y, d.x)) * width)
    inner = [(v.x, v.y) for v in inner]
    rings = [[(face_x(z) - t, y, z) for y, z in loop] for t, loop in ((out0, outline), (out1, outline), (out1, inner), (out0, inner))]
    return Solid.loft(list(map(list, zip(*rings))), closed=True)


def _pony():
    """The running pony, about 1.9 in long, facing the front of the car (local x = -Y, y = Z)."""
    horse = [(-0.95, 0.1), (-0.6, 0.3), (-0.2, 0.22), (0.3, 0.2), (0.55, 0.36), (0.82, 0.42), (0.98, 0.26), (0.86, 0.2), (0.6, 0.16), (0.5, 0.0), (0.82, -0.16), (0.7, -0.24), (0.36, -0.1), (-0.15, -0.1), (-0.42, -0.24), (-0.86, -0.26), (-0.7, -0.14), (-0.52, 0.0), (-0.66, 0.1)]
    return horse


def _doors(B, L):
    crank = L.row("window_crank")
    handle = L.row("door_handle")
    for side, name, label in SIDES:
        root = f"cabin.door_panel_{name}"
        # panel: the molded face, its carpeted foot (below a bright bead that dips toward the rear) and the bead
        zs = sorted({z for z, _x in FACE} | {20.2, 24.0, 28.0})
        us = np.linspace(0.0, 1.0, 13)
        rows = []
        for z in zs:
            y0 = interp(z, [p[0] for p in FRONT], [p[1] for p in FRONT])
            rows.append([(face_x(z), y0 + (REAR - y0) * u, z) for u in us])
        panel = sheet([list(reversed(r)) for r in rows], 0.16)

        def foot(y):
            return 19.4 - 1.6 * ease(y, 47.0, 53.0)

        ys = list(np.linspace(36.0, 46.0, 4)) + list(np.linspace(47.5, 53.0, 6)) + list(np.linspace(58.0, REAR - 0.1, 5))
        strip = sheet([[(face_x(z) - 0.1, y, z) for y in reversed(ys)] for z in (15.6,)] + [[(face_x(15.6 + (foot(y) - 15.6) * t) - 0.1, y, 15.6 + (foot(y) - 15.6) * t) for y in reversed(ys)] for t in (0.35, 0.8, 1.0)], 0.1)
        panel.join(strip, material=1)
        panel.join(Solid.pipe([(face_x(foot(y)) - 0.1, y, foot(y) + 0.02) for y in ys], 0.1, 6), material=2)
        B.part(f"{root}.panel", put(panel, side), material=["plastic_black", "carpet_black", "chrome"])
        clips = [(y, 16.3) for y in (39.0, 46.0, 53.0, 60.0, 67.0, 74.0, 80.0)] + [(37.2, 20.5), (36.4, 25.0), (38.2, 30.0), (80.4, 21.0), (80.4, 26.0), (80.4, 31.0), (50.0, 32.0), (66.0, 32.0)]
        B.fasteners(f"{root}.clip", f"{label} door panel clip", forms.clip_mesh(), [((side * (face_x(z) + 0.16), y, z), (-side, 0, 0)) for y, z in clips])

        # woodgrain, with its notch over the pull cup
        wood = fillet_polygon([(50.6, 26.9), (54.6, 31.2), (79.6, 31.2), (80.2, 30.6), (80.2, 25.0), (66.4, 25.0), (65.0, 26.3), (63.9, 27.9), (57.2, 27.9), (55.8, 26.9)], [0.5, 1.0, 0.5, 0.3, 0.4, 0.8, 0.8, 0.5, 0.5, 0.5], 3)
        insert = _on_door(wood, 0.0, 0.16)
        insert.join(_rim(wood, 0.16, 0.0, 0.25), material=1)
        B.part(f"{root}.insert", put(insert, side), material=["woodgrain", "chrome"])

        emblem = Solid()
        cy, cz = 60.5, 29.6
        # bars behind the pony, then the pony: it runs toward the front on both doors
        for k in (-0.13, 0.0, 0.13):
            emblem.join(Solid.block(face_x(cz) - 0.22, face_x(cz) - 0.12, cy + k - 0.045, cy + k + 0.045, cz - 0.65, cz + 0.65))
        pts = [(cy - x, cz + y) for x, y in _pony()]
        emblem.join(Solid.loft([[(face_x(cz) - t, y, z) for y, z in pts] for t in (0.14, 0.27)]))
        B.part(f"{root}.emblem", put(emblem, side))

        # armrest, below the wood from the pull cup back
        rings = []
        for y, reach, rise in ((60.5, 0.15, 0.2), (61.4, 0.75, 0.6), (63.5, 0.95, 0.9), (70.0, 1.0, 1.0), (76.0, 1.0, 1.0), (78.6, 0.85, 0.9), (79.4, 0.2, 0.4)):
            def at(x, z, base=face_x(24.0)):
                return (base + 0.02 - (base - x) * reach, y, 23.7 + (z - 23.7) * rise)

            rings.append([at(28.0, 21.6), at(26.6, 21.9), at(25.6, 22.4), at(25.25, 23.0), at(25.2, 24.3), at(25.5, 24.75), at(26.2, 24.95), at(28.0, 24.85)])
        rest = Solid.loft(rings)
        B.part(f"{root}.armrest", put(rest, side))
        B.fasteners(f"{root}.armrest.screw", f"{label} armrest screw", forms.screw_mesh(0.16, 0.6), [((side * 26.9, y, 21.86), (0, 0, -1)) for y in (63.5, 67.5, 71.5, 75.5)])

        # upper rail, round the top of the door under the glass
        rail = Solid.loft([[(x, y, z) for x, z in ((28.15, 32.75), (28.1, 33.25), (28.3, 33.75), (28.6, 33.95), (29.05, 33.95), (29.05, 33.6), (28.65, 33.4))] for y in (39.2, 50.0, 66.0, 80.8)])
        B.part(f"{root}.rail", put(rail, side))
        B.fasteners(f"{root}.rail.screw", f"{label} upper door rail screw", forms.screw_mesh(0.13, 0.5), [((side * 28.8, y, 33.95), (0, 0, 1)) for y in (42.0, 54.0, 66.0, 77.0)])

        # window crank
        x, y, z = crank
        x = face_x(z)
        c = Solid.revolve([(0.0, -0.08), (0.95, -0.08), (1.0, 0.05), (0.82, 0.14), (0.0, 0.14)], 24).join(Solid.cyl(0.42, 0.0, 0.75, 20, 0.06)).aim((-1, 0, 0), (x, y, z))
        arm = Solid.loft([[(x - dx - 0.12, yy - w * 0.35, zz - w), (x - dx + 0.12, yy - w * 0.35, zz - w), (x - dx + 0.12, yy + w * 0.35, zz + w), (x - dx - 0.12, yy + w * 0.35, zz + w)] for yy, zz, dx, w in ((y - 0.2, z + 0.1, 0.62, 0.42), (y + 1.2, z - 0.7, 0.7, 0.34), (y + 2.6, z - 1.5, 0.95, 0.28), (y + 3.5, z - 2.0, 1.15, 0.3))])
        c.join(arm)
        c.join(Solid.revolve([(0.0, 0.95), (0.2, 0.95), (0.2, 1.3), (0.34, 1.45), (0.46, 1.8), (0.42, 2.2), (0.25, 2.4), (0.0, 2.42)], 18).aim((-1, 0, 0), (x, y + 3.3, z - 1.9)), material=1)
        B.part(f"{root}.crank", put(c, side), origin=(side * x, y, z), material=["chrome", "plastic_black"])
        B.fasteners(f"{root}.crank.screw", f"{label} window crank screw", forms.screw_mesh(0.22, 0.625, "chrome", 0.1), [((side * (x - 0.75), y, z), (-side, 0, 0))])

        # pull cup and paddle
        _hx, hy, hz = handle
        cup = fillet_polygon([(57.6, 27.5), (63.4, 27.5), (64.3, 26.2), (63.8, 25.2), (57.8, 25.2), (57.2, 26.2)], 0.4, 3)
        frame = _rim(cup, 0.22, 0.0, 0.24)
        frame.join(_on_door(cup, -0.02, 0.03), material=1)
        frame.join(Solid.loft([[(face_x(z) - t, yy, z) for yy, z in fillet_polygon([(58.6, 26.0), (62.6, 26.0), (62.9, 27.1), (58.3, 27.1)], 0.25, 3)] for t in (0.1, 0.34)]))
        B.part(f"{root}.handle", put(frame, side), origin=(side * face_x(hz), 58.4, 26.6), material=["chrome", "plastic_black"])
        B.fasteners(f"{root}.handle.screw", f"{label} inside handle screw", forms.screw_mesh(0.14, 0.5, "chrome"), [((side * (face_x(26.6) - 0.34), 62.2, 26.55), (-side, 0, 0))])

        # courtesy lamp: white lens ahead of a red one, in a bright frame
        box = [(70.2, 18.9), (77.8, 18.9), (77.8, 20.2), (70.2, 20.2)]
        outline = fillet_polygon(box, 0.15, 2)
        lamp = _on_door(fillet_polygon([(70.6, 19.1), (74.4, 19.1), (74.4, 20.0), (70.6, 20.0)], 0.1, 2), 0.0, 0.2)
        lamp.join(_on_door(fillet_polygon([(74.5, 19.1), (77.4, 19.1), (77.4, 20.0), (74.5, 20.0)], 0.1, 2), 0.0, 0.2), material=1)
        lamp.join(_rim(outline, 0.2, 0.0, 0.26), material=2)
        B.part(f"{root}.lamp", put(lamp, side), material=["lens_white", "lens_red", "chrome"])
        B.fasteners(f"{root}.lamp.screw", f"{label} door lamp screw", forms.screw_mesh(0.09, 0.4, "chrome"), [((side * (face_x(19.55) - 0.26), yy, 19.55), (-side, 0, 0)) for yy in (70.32, 77.68)])

        button = Solid.revolve([(0.0, -0.3), (0.09, -0.3), (0.09, 0.15), (0.13, 0.2), (0.13, 0.75), (0.22, 0.95), (0.24, 1.15), (0.16, 1.3), (0.0, 1.32)], 16)
        button.join(Solid.revolve([(0.1, 0.0), (0.3, 0.0), (0.26, 0.1), (0.1, 0.12)], 16, closed=True))
        B.part(f"{root}.lock_button", button, at=(side * 28.8, 78.8, 33.94))


# --------------------------------------------------------------------------- quarters


def edge_line(L, y):
    """Where the headliner meets the trim over the side glass and down the rear pillar: (x, z)."""
    pts = L.own["headliner.edge"] + [(21.8, 119.0, 37.4)]
    ys = [p[1] for p in pts]
    return interp(y, ys, [p[0] for p in pts]), interp(y, ys, [p[2] for p in pts])


def ledge(y):
    """The quarter trim's shoulder, where the rear pillar's trim stands on it: (x, z)."""
    ys = [83.0, 88.0, 91.0, 97.0, 102.5, 110.0, 119.0]
    return interp(y, ys, [27.4, 27.4, 27.2, 26.2, 25.0, 23.4, 21.7]), interp(y, ys, [34.0, 34.3, 34.7, 34.9, 34.5, 35.4, 37.1])


def _quarters(B, L):
    lx, ly, lz = L.row("pillar_lamp")[0], *L.row("pillar_lamp")[2:4]
    for side, name, label in SIDES:
        plan = fillet_path([(27.15, 83.5, 0.0), (27.15, 90.0, 0.0), (23.6, 91.9, 0.0), (23.6, 105.0, 0.0)], 1.4, 3)
        plan = [plan[0], plan[0].lerp(plan[1], 0.5)] + plan[1:-1] + [plan[-1].lerp(plan[-2], t) for t in (0.66, 0.33)] + [plan[-1]]
        rows = []
        for z in (15.0, 18.0, 24.0, 30.0, 32.6):
            rows.append([(p.x, p.y, max(z, min(L.carpet_z(23.6, p.y) + 0.1 + 0.01 * z, 27.0 + 0.1 * z))) for p in plan])
        rows.append([(p.x + (ledge(p.y)[0] - p.x) * 0.25, p.y, ledge(p.y)[1] - 0.5) for p in plan])
        rows.append([(ledge(p.y)[0], p.y, ledge(p.y)[1]) for p in plan])
        trim = sheet([list(reversed(r)) for r in rows], 0.14)
        # a molded armrest ledge ahead of the seat
        rest = Solid.rbox(1.5, 5.6, 5.4, 0.6, 0.4, 0.3, 3).move(26.5, 87.0, 21.6)
        trim.join(rest)
        # the pillar, from the quarter window's rear edge back beside the rear glass
        rows = []
        for t in np.linspace(0.0, 1.0, 5):
            row = []
            for u in np.linspace(0.0, 1.0, 13):
                a, b = 91.0 + u * 27.8, 84.4 + u * 34.0
                (x0, z0), (x1, z1) = ledge(a), edge_line(L, b)
                bulge = 0.5 * math.sin(math.pi * t) * (1.0 - u)
                row.append((x0 + (x1 - x0) * t + bulge, a + (b - a) * t, z0 + (z1 - z0) * t))
            rows.append(row)
        pillar = sheet([list(reversed(r)) for r in rows], 0.14)
        # a hole for the lamp's wires (85-electrical.md), under the lamp's rim
        (x0, z0), (x1, z1) = ledge(ly + 0.5), edge_line(L, ly - 0.5)
        n = Vector((-(z1 - z0), 0.0, -(x0 - x1))).normalized()
        k = (40.15 - z0) / (z1 - z0)
        p = Vector((x0 + (x1 - x0) * k, ly + 0.1, 40.15))
        pillar.cut(shapes.cyl_between(p - n * 1.0, p + n * 1.0, 0.6, 16))
        trim.join(pillar)
        rows = []
        for t in (0.0, 0.5, 1.0):
            row = []
            for y in np.linspace(93.6, 118.4, 9):
                x1, z1 = edge_line(L, y)
                gx = interp(y, [93.4, 108, 120.6], [19.6, 20.2, 20.9])
                gz = interp(y, [93.4, 108, 120.6], [45.1, 41.4, 37.7])
                row.append((x1 + (gx - x1) * t, y, z1 + (gz - z1) * t + 0.25 * math.sin(math.pi * t)))
            rows.append(row)
        trim.join(sheet([list(reversed(r)) for r in rows], 0.12))
        B.part(f"cabin.quarter_trim_{name}", put(trim, side))

        bracket = Solid()
        screws = []
        spots = (((84.6, 17.0), (84.6, 24.5)), ((84.6, 27.0), (84.6, 32.2)), ((86.4, 32.0), (90.6, 32.0)))
        for (y0, z0), (y1, z1) in spots:
            d = Vector((0.0, y1 - y0, z1 - z0)).normalized()
            n = Vector((0.0, -d.z, d.y)) * 0.6
            bracket.join(Solid.loft([[Vector((x, y0, z0)) - n, Vector((x, y0, z0)) + n, Vector((x, y1, z1)) + n, Vector((x, y1, z1)) - n] for x in (27.38, 27.46)]))
            for t in (0.12, 0.37, 0.63, 0.88):
                screws.append(((side * 27.38, y0 + (y1 - y0) * t, z0 + (z1 - z0) * t), (-side, 0, 0)))
        B.part(f"cabin.quarter_bracket_{name}", put(bracket, side))
        B.fasteners(f"cabin.quarter_bracket_{name}.screw", f"{label} quarter trim bracket screw", forms.screw_mesh(0.15, 0.4, "zinc_plated"), screws)

        # round lamp on the pillar's inside face
        (x0, z0), (x1, z1) = ledge(ly + 0.5), edge_line(L, ly - 0.5)
        t = (lz - z0) / (z1 - z0)
        normal = Vector((-(z1 - z0), 0.0, -(x0 - x1))).normalized()
        at = Vector((x0 + (x1 - x0) * t + 0.15, ly, lz))
        lamp = Solid.revolve([(0.0, 0.0), (1.25, 0.0), (1.2, 0.3), (0.85, 0.5), (0.0, 0.58)], 28)
        lamp.join(Solid.revolve([(1.2, -0.1), (1.55, -0.1), (1.5, 0.2), (1.22, 0.32)], 28, closed=True), material=1)
        lamp.aim(normal, at)
        B.part(f"cabin.pillar_lamp_{name}", put(lamp, side), material=["lens_white", "chrome"])


# --------------------------------------------------------------------------- overhead


def roof_z(L, x, y):
    ce = L.own["headliner.center"]
    zc = interp(y, [p[1] for p in ce], [p[2] for p in ce])
    xe, ze = edge_line(L, y)
    t = min(1.0, abs(x) / xe)
    return zc + (ze - zc) * (0.35 * t**2 + 0.65 * t**5)


def _overhead(B, L):
    front = [(0.0, 47.8), (8.0, 48.0), (14.0, 48.6), (20.0, 49.7), (22.4, 50.6)]

    def front_y(x):
        return interp(abs(x), [p[0] for p in front], [p[1] for p in front])

    rear = 92.4
    us = [-1.0, -0.97, -0.92, -0.84, -0.72, -0.55, -0.36, -0.18, 0.0]
    us = us + [-u for u in reversed(us[:-1])]
    rows = []
    for v in np.linspace(0.0, 1.0, 12):
        row = []
        for u in us:
            x = u * 22.4
            y = front_y(x) + (rear - front_y(x)) * v
            x = u * edge_line(L, y)[0]
            row.append((x, y, roof_z(L, x, y)))
        rows.append(row)
    liner = sheet([list(reversed(r)) for r in rows], 0.16)
    # the seams its bows hang in
    for y in (56.0, 63.5, 71.0, 78.5, 86.0):
        xe = edge_line(L, y)[0] - 0.6
        path = [(x, y, roof_z(L, x, y) - 0.05) for x in np.linspace(-xe, xe, 15)]
        liner.join(Solid.pipe(path, 0.09, 5))
    B.part("cabin.headliner", liner)

    line = [(-x, y + 0.35, z - 0.25) for x, y, z in ((22.2, 50.5, 45.9), (20.0, 49.5, 46.6), (12.0, 48.2, 47.4), (0.0, 47.65, 47.75))]
    line = line + [(-x, y, z) for x, y, z in reversed(line[:-1])]
    path = forms.smooth(line, 21)
    ring = [(-0.15, -0.75), (0.1, -0.7), (0.22, -0.2), (0.22, 0.35), (0.05, 0.75), (-0.15, 0.75)]
    s = Solid.loft([[(x, y + b, z - a - 0.25 * b * 0.0) for a, b in ring] for x, y, z in path])
    B.part("cabin.header_moulding", s)
    spots = []
    for x in (-16.0, -5.5, 5.5, 16.0):
        y = interp(abs(x), [0, 12, 20, 22.2], [47.65, 48.2, 49.5, 50.5])
        z = interp(abs(x), [0, 12, 20, 22.2], [47.75, 47.4, 46.6, 45.9])
        spots.append(((x, y + 0.45, z - 0.47), (0, 0, -1)))
    B.fasteners("cabin.header_moulding.screw", "Header moulding screw", forms.screw_mesh(0.13, 0.5, "chrome"), spots)

    strip = Solid.loft([[(x, y, roof_z(L, x, y) + dz) for y, dz in ((91.0, 0.16), (92.6, 0.16), (92.6, 0.24), (91.0, 0.24))] for x in np.linspace(-18.5, 18.5, 9)])
    B.part("cabin.headliner_strip", strip)
    B.fasteners("cabin.headliner_strip.screw", "Headliner tack strip screw", forms.screw_mesh(0.14, 0.4, "zinc_plated"), [((x, 91.8, roof_z(L, x, 91.8) + 0.16), (0, 0, -1)) for x in (-16.5, -10.0, -3.3, 3.3, 10.0, 16.5)])
    for side, name, label in SIDES:
        ys = np.linspace(86.0, 104.0, 7)
        keep = Solid.loft([[(edge_line(L, y)[0] + dx, y, edge_line(L, y)[1] + dz) for dx, dz in ((0.22, 0.2), (0.72, -0.5), (0.8, -0.44), (0.3, 0.26))] for y in ys])
        B.part(f"cabin.headliner_retainer_{name}", put(keep, side))
        spots = []
        for y in (88.5, 95.0, 101.5):
            x, z = edge_line(L, y)
            spots.append(((side * (x + 0.47), y, z - 0.15), (-side * 0.81, 0, -0.58)))
        B.fasteners(f"cabin.headliner_retainer_{name}.screw", f"{label} headliner retainer screw", forms.screw_mesh(0.13, 0.4, "zinc_plated"), spots)


def _visors(B, L):
    row = L.row("visor")
    px, py, pz = row[0], row[2], row[3]
    long, deep = row[4], row[5]
    s = Solid()
    spots = []
    for side in (1, -1):
        blade = Solid.rbox(long, deep, 0.55, 0.8, 0.25, 0.25, 3).move(-long / 2.0 + 0.4, deep / 2.0 - 0.45, -0.3)
        blade.rot("x", 13.0).rot("y", 2.4).move(px - 0.6, py + 1.0, pz - 0.45)
        if side < 0:
            blade.mirror("x")
        s.join(blade)
        rod = Solid.pipe(fillet_path([(side * (px + 0.6), py + 0.2, pz + 0.05), (side * (px - 0.2), py + 0.95, pz - 0.2), (side * (px - long + 0.3), py + 0.95, pz + 0.25)], 0.5, 3), 0.13, 8)
        s.join(rod, material=1)
        foot = Vector((side * (px + 0.8), py + 0.25, pz + 0.15))
        s.join(Solid.rbox(1.7, 1.3, 0.14, 0.4, 0.05, 0.0, 3).aim((-side * 0.3, 0.1, -0.95), foot), material=1)
        for dx, dy in ((-0.55, 0.0), (0.4, 0.4), (0.4, -0.4)):
            n = Vector((-side * 0.3, 0.1, -0.95)).normalized()
            spots.append((foot + Vector((side * dx, dy, side * 0.0 - 0.3 * dx)) + n * 0.14, n))
    s.join(Solid.rbox(2.2, 1.0, 0.16, 0.4, 0.05, 0.0, 3).aim((0, 0.1, -0.99), (0.0, 50.4, 47.75)), material=1)
    for side in (1, -1):
        s.join(shapes.xcyl(0.2, side * 1.1, side * 2.6, 50.45, pz + 0.75, 10), material=1)
    spots.append(((0.0, 50.4, 47.58), (0, 0.1, -0.99)))
    B.part("cabin.visors", s, material=["leather_black", "plastic_black"])
    B.fasteners("cabin.visors.screw", "Sun visor bracket screw", forms.screw_mesh(0.12, 0.5, "chrome"), spots)

    row = L.row("mirror")
    foot, glass, wide, tall = Vector(row[:3]), Vector(row[3:6]), row[6], row[7]
    m = Solid.prism(rrect(wide, tall, 1.0, 6), -0.35, 0.0)
    m.bevel(0.12, 60.0, 2)
    face = Solid.prism(rrect(wide - 0.3, tall - 0.3, 0.9, 6), -0.02, 0.02)
    m.join(face, material=1)
    # the face looks rearward and a little down at the driver
    m.transform(_mirror_frame(glass))
    m.join(Solid.pipe(fillet_path([tuple(foot), (0.0, foot.y + 0.7, foot.z - 0.7), tuple(glass + Vector((0.0, -0.35, 0.1)))], 0.5, 4), 0.18, 10))
    m.join(Solid.rbox(1.2, 2.0, 0.2, 0.4, 0.06, 0.0, 3).aim((0, 0.1, -1.0), (foot.x, foot.y, foot.z + 0.1)))
    B.part("cabin.mirror", m, material=["chrome", "glass"])
    B.fasteners("cabin.mirror.screw", "Inside mirror screw", forms.screw_mesh(0.12, 0.5, "chrome"), [((0.0, foot.y + dy, foot.z - 0.1 + 0.1 * dy), (0, 0.1, -1.0)) for dy in (-0.72, 0.72)])


def _mirror_frame(at):
    from .layout import frame

    n = Vector((0.16, 1.0, -0.06)).normalized()
    u = Vector((-1.0, 0.16, 0.0)).normalized()
    return frame(at, u, n.cross(u))


def _tray(B, L):
    pts = L.own["tray.outline"]
    half = [(x, y, z) for x, y, z in pts]
    rows = []
    for t in np.linspace(0.0, 1.0, 5):
        y0, y1 = half[1][1], half[2][1]
        x = half[1][0] + (half[2][0] - half[1][0]) * t
        row = []
        for u in np.linspace(-1.0, 1.0, 13):
            rear = half[3][1] + (half[2][1] - half[3][1]) * u * u
            rz = half[3][2] + (half[2][2] - half[3][2]) * u * u
            y = y0 + (rear - y0) * t
            row.append((x * u, y, half[0][2] + (rz - half[0][2]) * t))
        rows.append(row)
    rows.insert(0, [(x, y - 0.1, z - 0.9) for x, y, z in rows[0]])
    tray = sheet(rows, 0.18)
    B.part("cabin.package_tray", tray)

    def z_at(x, y):
        y0 = half[0][1]
        t = (y - y0) / (half[3][1] - y0)
        return half[0][2] + (half[3][2] - half[0][2]) * t

    spots = [(x, 103.4) for x in (-21.0, -12.6, -4.2, 4.2, 12.6, 21.0)] + [(x, 118.2) for x in (-18.0, -9.0, 0.0, 9.0, 18.0)] + [(-22.4, 111.0), (22.4, 111.0)]
    B.fasteners("cabin.package_tray.screw", "Package tray fastener", forms.clip_mesh("plastic_black"), [((x, y, z_at(x, y) + 0.04), (0, -0.2, 0.98)) for x, y in spots])


def build(B, L):
    _carpet(B, L)
    _sills(B, L)
    _doors(B, L)
    _quarters(B, L)
    _overhead(B, L)
    _visors(B, L)
    _tray(B, L)
