"""The dash: padded top with its two brows, the panels under them, the center stack, the lower edge and the glove box."""

import math

import numpy as np
from mathutils import Vector

from f150 import shapes
from f150.solid import Solid, arc, circle, fillet_path, fillet_polygon, rect, rrect

from . import forms
from .forms import ease, interp, sheet

JOIN_Y = 39.6  # where the pad's deck ends and the brows' hoods begin
LEG = 2.9  # inner face of a brow's inner leg
OPEN = (3.9, 25.3, 29.0, 35.6)  # opening under a brow: X in, X out, Z bottom, Z top
END = 27.5
FOOT = 29.0  # foot of the brows' legs

# --------------------------------------------------------------------------- pad


def _outer():
    """Outside of a brow where the deck meets it, up the inner leg, over and down the outer: (x, z, hood fraction, drop)."""
    top = 37.06
    saddle = 35.45
    leg = [(LEG, z) for z in np.linspace(FOOT, saddle, 6)]
    turn = [(2.95, 35.95), (3.08, 36.38), (3.32, 36.7), (3.66, 36.92), (4.1, 37.03)]
    flat = [(x, top - 0.06 * ease(x, 16.0, 24.4)) for x in np.linspace(4.7, 24.0, 9)]
    end = [(END - 2.6 + 2.6 * math.sin(a), 34.5 + 2.5 * math.cos(a)) for a in np.radians([12, 26, 40, 54, 68, 80])]
    side = [(END, z) for z in np.linspace(34.1, FOOT, 4)]
    return leg, turn, flat, end, side


def _inner():
    """Edge of the opening under a brow, point for point with ``_outer``."""
    xi, xo, zb, zt = OPEN
    leg = [(xi, z) for z in np.linspace(FOOT, 34.3, 6)]
    turn = [(xi + 1.2 - 1.2 * math.cos(a), 34.4 + 1.2 * math.sin(a)) for a in np.radians([14, 30, 46, 62, 78])]
    flat = [(x, zt) for x in np.linspace(5.4, 22.9, 9)]
    end = [(xo - 2.3 + 2.3 * math.sin(a), 33.3 + 2.3 * math.cos(a)) for a in np.radians([12, 27, 42, 57, 72, 84])]
    side = [(xo, z) for z in np.linspace(32.8, FOOT, 4)]
    return leg, turn, flat, end, side


def lip_y(z):
    return interp(z, [FOOT, 30.2, 32.0, 34.0, 36.3], [41.45, 41.9, 42.45, 42.85, 43.0])


def _deck_columns():
    """The deck's columns from the centre line out: (x at the glass, x at the rear, z at the rear, hood fraction, drop)."""
    _leg, turn, flat, end, side = _outer()
    columns = [(x * 0.62, x, 35.45, 0.0, 0.0) for x in (0.0, 1.0, 2.0)]
    columns.append((1.8, LEG, 35.45, 0.0, 0.0))
    for (x, z), front, hood in zip(turn, (2.5, 3.2, 4.0, 4.9, 5.8), (0.31, 0.58, 0.78, 0.92, 0.98)):
        columns.append((front, x, z, hood, 0.0))
    for x, z in flat:
        columns.append((max(x, 6.4 + (x - 4.7) * 0.9), x, z, 1.0, 0.0))
    for x, z in end + side:
        columns.append((x, x, z, 1.0, 37.0 - z))
    return columns


def _deck_point(L, column, v):
    front_x, rear_x, rear_z, hood, drop = column
    x = front_x + (rear_x - front_x) * v
    edge = L.own["dash.front_edge"]
    xs, ys, zs = zip(*edge)
    y0, z0 = interp(x, xs, ys), interp(x, xs, zs)
    waist = L.yz("dash.waist")[:4]
    t = [(y - waist[0][0]) / (waist[3][0] - waist[0][0]) for y, _z in waist]
    low = z0 + interp(v, t, [z - waist[0][1] for _y, z in waist])
    crown = rear_z + drop
    high = z0 + (max(crown, 37.0) - z0) * (1.0 - (1.0 - v) ** 2.2)
    z = low + (high - low) * hood
    z -= drop * (z - FOOT) / (37.0 - FOOT)
    if v >= 1.0:
        z = rear_z
    return (x, y0 + (JOIN_Y - y0) * v, z)


def _pad(B, L):
    columns = _deck_columns()
    full = [(-fx, -rx, z, h, d) for fx, rx, z, h, d in reversed(columns[1:])] + columns
    rows = [[_deck_point(L, (abs(c[0]), abs(c[1]), *c[2:]), v) for c in full] for v in np.linspace(0.0, 1.0, 8)]
    rows = [[(math.copysign(x, c[1]) if c[1] else 0.0, y, z) for (x, y, z), c in zip(row, full)] for row in rows]
    pad = sheet(rows, 0.35)

    # The hoods: from the deck's rear edge over the lip and in to the panels.
    outer = [p for part in _outer() for p in part]
    inner = [p for part in _inner() for p in part]
    section = [(0.0, 0.0), (0.0, 0.35), (0.02, 0.62), (0.12, 0.83), (0.28, 0.95), (0.48, 1.0), (0.68, 0.97), (0.86, 0.87), (1.0, 0.68)]
    rows = []
    for weight, reach in section:
        row = []
        for (xo, zo), (xi, zi) in zip(outer, inner):
            x, z = xo + (xi - xo) * weight, zo + (zi - zo) * weight
            lip = lip_y(min(z, 36.3))
            row.append((x, JOIN_Y + (lip - JOIN_Y) * reach, z))
        rows.append(row)
    rows.append([(xi, L.panel_y(zi) + 0.02, zi) for xi, zi in inner])
    hood = sheet(rows, 0.3)
    pad.join(hood.copy(), hood.mirror("x"))

    # The saddle's rear face, down to the louver.
    waist = [(39.6, 35.45), (39.84, 35.05), (39.97, 34.6), (40.02, 34.2), (40.02, 33.75)]
    xs = np.linspace(-LEG - 0.15, LEG + 0.15, 7)
    pad.join(sheet([[(x, y, z) for x in xs] for y, z in waist], 0.3))

    # The speaker's holes in the top of the saddle.
    def top(x, y):
        edge = L.own["dash.front_edge"]
        y0 = interp(abs(x), [p[0] for p in edge], [p[1] for p in edge])
        v = (y - y0) / (JOIN_Y - y0)
        points = [_deck_point(L, c, v) for c in columns[:14]]
        return interp(abs(x), [p[0] for p in points], [p[2] for p in points])

    cx, cy, _cz, deep, wide = L.row("speaker")
    holes = Solid()
    for i in range(10):
        y = cy - deep / 2.0 + deep * (i + 0.5) / 10.0
        for j in range(24):
            x = cx - wide / 2.0 + wide * (j + 0.5) / 24.0
            holes.join(Solid.revolve([(0.085, 0.0), (0.0, 0.012)], 4).move(x, y, top(x, y) + 0.004))
    pad.join(holes, material=1)
    B.part("cabin.dash.pad", pad, material=["leather_black", "carpet_black"])

    screw = forms.screw_mesh(0.16, 0.6)
    up, down, back = (0, 0, 1), (0, 0, -1), (0, 1, 0)
    places = [((x, _edge_y(L, x) + 0.5, _edge_z(L, x) + 0.16), up) for x in (-13.0, 0.0, 13.0)]
    places += [((side * x, 41.6, OPEN[3] - 0.0), down) for side in (1, -1) for x in (8.0, 14.6, 21.0)]
    places += [((x, 40.04, 33.95), back) for x in (1.9, -1.9)]
    B.fasteners("cabin.dash.pad.screw", "Dash pad screw", screw, places)


def _edge_y(L, x):
    edge = L.own["dash.front_edge"]
    return interp(abs(x), [p[0] for p in edge], [p[1] for p in edge])


def _edge_z(L, x):
    edge = L.own["dash.front_edge"]
    return interp(abs(x), [p[0] for p in edge], [p[2] for p in edge])


# --------------------------------------------------------------------------- frame


def column_clearance(L, radius=1.95):
    """A bore along the steering column, for the notches it passes through."""
    a = L.column_at(37.0)
    b = L.column_at(44.0)
    return shapes.cyl_between(a, b, radius, 40)


def _frame(B, L):
    t = 0.09
    # The sheet metal behind it all, bent in section and run right across.
    line = [(31.9, 34.5), (34.5, 35.1), (39.3, 34.9), (39.5, 33.9), (39.62, 29.3), (40.2, 29.0), (40.25, 24.6), (38.9, 24.2), (37.6, 24.4)]
    xs = [-25.8, -20.0, -10.0, 0.0, 10.0, 20.0, 25.8]
    rows = [[(x, _edge_y(L, x) + 0.6, _edge_z(L, x) - 0.75) for x in xs], [(x, max(34.6, _edge_y(L, x) + 1.2), 35.0) for x in xs]]
    frame = sheet(rows + [[(x, y, z) for x in xs] for y, z in line[2:]], t)
    cuts = [
        Solid.block(3.9, 25.3, 35.4, 40.0, 29.6, 36.0),
        Solid.block(-11.0, -5.0, 36.0, 40.0, 30.0, 36.0),
        Solid.block(-24.0, -12.5, 38.8, 40.0, 30.0, 34.4),
        Solid.block(-2.75, 2.75, 38.8, 40.0, 31.2, 33.45),
        Solid.block(-3.4, 3.4, 39.0, 41.0, 27.75, 29.65),
        Solid.block(-3.6, 3.6, 39.0, 41.0, 24.75, 26.95),
        Solid.block(-20.6, -8.4, 39.0, 41.0, 24.75, 28.4),
        column_clearance(L, 2.2),
        shapes.ycyl(1.5, 38.5, 41.5, 24.8, 27.0, 20),
        shapes.ycyl(1.5, 38.5, 41.5, -24.5, 26.8, 20),
        Solid.block(-5.2, 5.2, 33.3, 37.7, 34.0, 36.0),
        # the ignition, wiper and headlight switches behind the key and knobs (85-electrical.md)
        shapes.ycyl(0.92, 38.5, 41.5, 8.5, 28.0, 20),
        Solid.block(17.55, 19.25, 38.5, 41.5, 26.55, 27.85),
        Solid.block(19.8, 22.15, 38.5, 41.5, 26.75, 28.05),
        Solid.block(5.85, 6.55, 38.5, 41.5, 27.05, 27.75),  # the ignition switch's feed
    ]
    for cut in cuts:
        frame.cut(cut)
    for side in (1, -1):
        end = shapes.xprism([(35.4, 33.6), (39.4, 34.6), (39.7, 29.2), (40.2, 28.9), (40.2, 24.4), (37.5, 24.4), (36.0, 26.6), (35.6, 29.0)], side * 25.95, side * 26.05)
        frame.join(end)
        # the braces either side of the center stack
        frame.join(shapes.xprism([(32.0, 34.4), (39.2, 34.7), (39.5, 29.3), (40.1, 28.9), (40.1, 24.7), (38.8, 24.4), (38.0, 28.6), (36.0, 31.5)], side * 3.5, side * 3.6))
    B.part("cabin.dash.frame", frame)


# --------------------------------------------------------------------------- panels


def panel_outline():
    """The driver's panel in (X, up its face), its edge tucked under the brow's lip."""
    xi, xo, _zb, _zt = OPEN
    return fillet_polygon([(xi - 0.2, -3.3), (xo + 0.2, -3.3), (xo + 0.2, 3.25), (xi - 0.2, 3.25)], [0.2, 0.2, 2.4, 1.3], 8)


def bright_ring(radius):
    """Thin bright ring at the mouth of a pod, standing on the panel's face."""
    return Solid.revolve([(radius - 0.13, -0.16), (radius + 0.06, -0.06), (radius + 0.06, 0.03), (radius - 0.05, 0.08)], 40, closed=True)


def _panels(B, L):
    t = 0.12
    face = L.face_frame()
    panel = Solid.prism(panel_outline(), -t, 0.0)
    pods = [(L.pods[n], L.pod_large if n in ("speedo", "tach") else L.pod_small) for n in L.pods]
    panel.cut(*[Solid.cyl(radii[1], -1.0, 1.0, 48).move(x, 0.0, 0.0) for x, radii in pods])
    panel.transform(face)
    panel.cut(column_clearance(L, 1.6))
    for x, radii in pods:
        panel.join(bright_ring(radii[0]).move(x, 0.0, 0.0).transform(face), material=1)
    B.part("cabin.dash.cluster_bezel", panel, material=["woodgrain", "chrome"])
    out = face.to_3x3() @ Vector((0.0, 0.0, 1.0))
    screw = forms.screw_mesh(0.13, 0.45, "chrome")
    spots = [(21.42, 2.45), (14.6, 2.5), (8.0, 2.45), (8.0, -2.55), (21.42, -2.55)]
    B.fasteners("cabin.dash.cluster_bezel.screw", "Gauge panel screw", screw, [(face @ Vector((x, u, 0.0)), out) for x, u in spots])

    ring, opening, _dial = L.clock_r
    right = Solid.prism(panel_outline(), -t, 0.0).mirror("x")
    right.cut(Solid.cyl(opening, -1.0, 1.0, 48).move(L.clock_x, 0.0, 0.0))
    right.join(bright_ring(ring).move(L.clock_x, 0.0, 0.0), material=1)
    right.transform(face)
    B.part("cabin.dash.passenger_panel", right, material=["woodgrain", "chrome"])
    edge = [(x, 2.75) for x in (-6.6, -10.4, -14.2, -18.0, -21.8)] + [(x, -2.95) for x in (-5.0, -9.0, -13.0, -17.0, -21.0, -24.6)]
    edge += [(-4.2, 0.4), (-25.1, 0.6), (-4.4, -1.6)]
    B.fasteners("cabin.dash.passenger_panel.screw", "Passenger's dash panel screw", forms.screw_mesh(0.13, 0.45), [(face @ Vector((x, u, -t)), -out) for x, u in edge])

    badge = Solid.prism(rrect(3.0, 0.5, 0.1), 0.0, 0.06).join(Solid.prism(rrect(2.8, 0.34, 0.04), 0.055, 0.07), material=1)
    for k in range(5):
        for j in range(2):
            if (k + j) % 2 == 0:
                badge.join(Solid.block(0.75 + k * 0.11, 0.86 + k * 0.11, -0.11 + j * 0.11, j * 0.11, 0.066, 0.078))
    badge.move(-21.0, -2.1, 0.0).transform(face)
    B.part("cabin.dash.badge", badge, material=["chrome", "gauge_face"])


# --------------------------------------------------------------------------- lower edge


def _lower_line(L):
    pts = L.yz("dash.lower")
    return forms.smooth([(40.55, 29.35)] + pts[1:], 12)


def _lower_sheet(line, x0, x1, t=0.2):
    xs = np.linspace(x0, x1, max(2, round((x1 - x0) / 1.4)))
    return sheet([[(x, y, z) for x in xs] for y, z in line], t)


def lower_y(L, z):
    """Station of the lower edge's face at a height."""
    pts = [p for p in _lower_line(L)][2:11]
    zs = [p[1] for p in reversed(pts)]
    ys = [p[0] for p in reversed(pts)]
    return interp(z, zs, ys)


def _lower(B, L):
    line = _lower_line(L)
    trim = _lower_sheet(line, 4.25, 27.0)
    trim.cut(column_clearance(L, 1.85))
    # the open throat under the column, closed by the column's lower cover
    c = L.column_at(40.5)
    trim.cut(Solid.block(c.x - 1.85, c.x + 1.85, 38.6, 43.0, 22.0, c.z))
    right = _lower_sheet(line, -27.0, -4.25)
    gx0, gx1, gz0, gz1 = L.row("glove_door")[:4]
    right.cut(Solid.block(gx1 - 0.06, gx0 + 0.06, 39.0, 43.0, gz0 - 0.06, gz1 + 0.06))
    # returned edges round the glove box's mouth
    for x in (gx0 + 0.1, gx1 - 0.1):
        right.join(shapes.xprism([(y - 0.02, z) for y, z in line[3:]] + [(39.6, 24.4), (39.6, 28.9)], x - 0.05, x + 0.05))
    trim.join(right)
    for side, louver in ((1, "louver_lh"), (-1, "louver_rh")):
        x, y, z, d = L.row(louver)
        trim.cut(shapes.ycyl(d / 2.0 - 0.05, 38.0, 43.0, x, z, 32))
    B.part("cabin.dash.lower_trim", trim)

    for side, name in ((1, "lh"), (-1, "rh")):
        outline = [(35.4, 29.1), (41.2, 29.1), (41.75, 28.8), (41.95, 27.8), (41.0, 25.0), (39.8, 23.8), (37.5, 23.9), (35.8, 26.5)]
        end = shapes.xprism(fillet_polygon(outline, 0.3, 3), side * 27.0, side * 27.45)
        end.bevel(0.12, 60.0)
        B.part(f"cabin.dash.side_trim_{name}", end)
        spots = [(40.4, 25.4), (38.0, 24.8), (40.9, 28.2), (37.2, 28.3)]
        B.fasteners(f"cabin.dash.side_trim_{name}.screw", f"{'Left' if side > 0 else 'Right'} dash end trim screw", forms.screw_mesh(0.15, 0.4), [((side * 27.45, y, z), (side, 0, 0)) for y, z in spots])


# --------------------------------------------------------------------------- center stack


def _slab(x, z, width, height, y0, y1, radius=0.2, chamfer=0.0):
    """A rounded plate facing the rear, from y0 to y1."""
    s = shapes.yprism(rrect(width, height, radius, 4, (x, z)), y0, y1)
    if chamfer:
        s.bevel(chamfer, 60.0)
    return s


def _center(B, L):
    lx, ly, lz, lw, lh = L.row("louver_center")
    rx, ry, rz, rw, rh = L.row("radio")
    ax, ay, az, aw, ah = L.row("ac_control")
    bw, bh = L.row("center_bezel")
    low, high = az - ah / 2.0 - 0.45, rz + rh / 2.0 + 0.35

    # louver: two frames, six upright vanes and one level bar in each, and the duct's throat behind
    louver = Solid.block(lx - lw / 2.0, lx + lw / 2.0, 38.2, ly + 0.12, lz - 1.2, 33.75, 0.04)
    for side in (1, -1):
        louver.cut(Solid.block(side * 0.14, side * (lw / 2.0 - 0.22), 38.5, 42.0, lz - lh / 2.0 + 0.22, lz + lh / 2.0 - 0.1))
    vanes = Solid()
    for side in (1, -1):
        for k in range(3):
            x = side * (0.14 + (lw / 2.0 - 0.36) * (k + 0.5) / 3.0)
            vanes.join(Solid.block(-0.04, 0.04, 38.9, ly + 0.02, lz - 1.0, lz + 1.1).rot("z", side * 12.0, (0.0, 39.5, 0.0)).move(x, 0.0, 0.0))
        for dz in (-0.5, 0.05, 0.6):
            vanes.join(Solid.block(side * 0.14, side * (lw / 2.0 - 0.22), 39.3, ly - 0.12, lz + dz - 0.03, lz + dz + 0.03))
    louver.join(vanes)
    # the blank below it, where Ford's own speed control switch goes
    louver.join(Solid.block(-lw / 2.0, lw / 2.0, 39.7, ly + 0.02, high - 0.1, lz - 1.18))
    B.part("cabin.dash.louver_center", louver)
    B.fasteners("cabin.dash.louver_center.nut", "Center louver nut", forms.hex_mesh(0.375, 0.16, 0.0, "steel_black_oxide", 0.26), [((x, 38.2, lz), (0, -1, 0)) for x in (-1.5, 1.5)])

    # bezel
    bezel = _slab(0.0, (low + high) / 2.0, bw, high - low, 39.95, ay + 0.02, 0.35, 0.0)
    bezel.cut(_slab(0.0, rz, rw + 0.04, rh + 0.04, 38.0, 42.0, 0.12), _slab(0.0, az, aw + 0.04, ah + 0.04, 38.0, 42.0, 0.15))
    for z, w, h in ((rz, rw, rh), (az, aw, ah)):
        rim = _slab(0.0, z, w + 0.34, h + 0.34, ay, ay + 0.1, 0.25)
        rim.cut(_slab(0.0, z, w + 0.04, h + 0.04, 38.0, 42.0, 0.14))
        bezel.join(rim)
    B.part("cabin.dash.center_bezel", bezel)
    B.fasteners("cabin.dash.center_bezel.nut", "Radio and climate control bezel nut", forms.hex_mesh(0.375, 0.16, 0.0, "steel_black_oxide", 0.24), [((x, 39.95, low + 0.25), (0, -1, 0)) for x in (-3.9, 3.9)])

    for side, name in ((1, "lh"), (-1, "rh")):
        cap = Solid.loft([[(side * x, y, z) for x, y in section] for z, section in (
            (low - 0.1, [(4.0, 40.1), (4.42, 40.1), (4.4, 40.6), (4.05, 40.62)]),
            (low + 1.4, [(3.98, 40.1), (4.5, 40.1), (4.48, 40.75), (4.05, 40.8)]),
            (high, [(3.75, 40.1), (4.4, 40.1), (4.36, 40.7), (3.8, 40.72)]),
            (lz - 0.4, [(3.0, 40.05), (3.75, 40.05), (3.72, 40.55), (3.05, 40.55)]),
            (33.4, [(2.85, 40.0), (3.3, 40.0), (3.28, 40.3), (2.9, 40.3)]),
        )])
        cap.bevel(0.08, 50.0)
        B.part(f"cabin.dash.radio_cap_{name}", cap)
        B.fasteners(f"cabin.dash.radio_cap_{name}.screw", f"{'Left' if side > 0 else 'Right'} radio trim cap screw", forms.screw_mesh(0.13, 0.4, "steel_black_oxide"), [((side * 4.22, 40.64, low + 0.25), (0, 1, 0))])

    # radio
    knob_x = L.row("radio_knobs")[0]
    radio = Solid.block(-rw / 2.0, rw / 2.0, 34.2, ry, rz - rh / 2.0, rz + rh / 2.0, 0.05)
    radio.join(_slab(0.0, rz, rw, rh, ry - 0.05, ry + 0.14, 0.14, 0.04))
    radio.join(_slab(0.0, rz + 0.3, 3.9, 0.62, ry + 0.1, ry + 0.17, 0.06), material=1)
    radio.join(_slab(0.0, rz + 0.3, 3.7, 0.44, ry + 0.12, ry + 0.18, 0.04), material=2)
    for k in range(5):
        radio.join(_slab(-1.6 + 0.8 * k, rz - 0.5, 0.7, 0.36, ry + 0.1, ry + 0.42, 0.06, 0.04), material=1)
    for x in (-knob_x, knob_x):
        radio.join(Solid.cyl(0.46, 0.0, 0.08, 20).aim((0, 1, 0), (x, ry + 0.12, rz)), material=1)
        radio.join(forms.knob(0.38, 0.62, 18).aim((0, 1, 0), (x, ry + 0.16, rz)))
    dial = Solid()
    for k in range(9):
        dial.join(Solid.block(-1.62 + 0.4 * k, -1.59 + 0.4 * k, ry + 0.18, ry + 0.19, rz + 0.2, rz + (0.42 if k % 2 else 0.36)))
    radio.join(dial, material=3)
    B.part("cabin.dash.radio", radio, material=["plastic_black", "chrome", "gauge_face", "gauge_white"])

    # heater and air conditioning control
    control = Solid.block(-aw / 2.0, aw / 2.0, 36.6, ay - 0.02, az - ah / 2.0 + 0.1, az + ah / 2.0 - 0.1, 0.05)
    control.join(_slab(0.0, az, aw, ah, ay - 0.1, ay + 0.1, 0.15, 0.04))
    slots = Solid()
    for dz, x0, x1 in ((0.42, -2.6, 2.6), (-0.42, -2.6, 2.6)):
        slots.join(_slab((x0 + x1) / 2.0, az + dz, x1 - x0, 0.13, ay + 0.1, ay + 0.112, 0.05))
    for k in range(6):
        slots.join(Solid.block(-2.4 + k * 0.96, -2.1 + k * 0.96, ay + 0.1, ay + 0.112, az + 0.68, az + 0.74))
    for k in range(2):
        slots.join(Solid.block(-2.4 + k * 3.9, -1.5 + k * 3.9, ay + 0.1, ay + 0.112, az - 0.8, az - 0.73))
    control.join(slots, material=1)
    control.join(_slab(-1.4, az + 0.42, 0.3, 0.42, ay + 0.1, ay + 0.5, 0.06, 0.05), material=2)
    control.join(_slab(3.2, az + 0.42, 0.26, 0.6, ay + 0.1, ay + 0.45, 0.06, 0.04), material=2)
    B.part("cabin.dash.ac_control", control, material=["plastic_black", "gauge_white", "chrome"])
    B.part("cabin.dash.ac_control.face", _slab(0.0, az, aw - 0.5, ah - 0.4, ay + 0.125, ay + 0.15, 0.1), material="glass")
    B.part("cabin.dash.ac_control.lever", _slab(0.6, az - 0.42, 0.3, 0.42, ay + 0.1, ay + 0.5, 0.06, 0.05).join(Solid.block(0.55, 0.65, 38.0, ay + 0.2, az - 0.47, az - 0.37)))
    spots = [(x, az + dz) for x in (-3.62, 3.62) for dz in (0.95, 0.0, -0.95)]
    B.fasteners("cabin.dash.ac_control.screw", "Heater and A/C control screw", forms.screw_mesh(0.11, 0.35), [((x, ay + 0.1, z), (0, 1, 0)) for x, z in spots])

    # speaker under its grille
    sx, sy, sz, deep, wide = L.row("speaker")
    speaker = Solid.loft([[(x, y, z) for x, y in rrect(w, d, r, 4, (sx, sy))] for z, w, d, r in ((sz - 0.5, wide, deep, 1.0), (sz - 0.65, wide, deep, 1.0), (sz - 0.7, wide - 0.7, deep - 0.6, 0.9), (sz - 2.0, 3.0, 2.2, 0.9))])
    speaker.join(Solid.cyl(1.3, sz - 2.9, sz - 1.95, 24, 0.1).move(sx, sy, 0.0))
    B.part("cabin.dash.speaker", speaker)


# --------------------------------------------------------------------------- knobs and louvers


def _round_louver(B, L, name):
    x, y, z, d = L.row(f"louver_{name}")
    r = d / 2.0
    s = Solid.revolve([(r - 0.08, -1.9), (r - 0.08, 0.0), (r + 0.1, 0.02), (r + 0.1, 0.14), (r - 0.16, 0.3), (r - 0.24, 0.14), (r - 0.2, -1.9)], 36, closed=True)
    s.join(Solid.cyl(r - 0.15, -1.9, -1.8, 24))
    for k in (-0.8, -0.28, 0.28, 0.8):
        half = math.sqrt(max((r - 0.26) ** 2 - k * k, 0.01))
        s.join(Solid.block(-half, half, k - 0.035, k + 0.035, -0.5, 0.06).rot("x", 18.0, (0.0, k, 0.0)))
    s.join(Solid.block(-0.05, 0.05, -(r - 0.24), r - 0.24, -0.55, -0.4))
    s.rot("x", -90).move(x, y, z)
    B.part(f"cabin.dash.louver_{name}", s)


def _knobs(B, L):
    for name in ("lh", "rh"):
        _round_louver(B, L, name)
    rear = (0.0, 1.0, 0.0)

    def mount(at, radius):
        """Bezel of a knob on the lower edge, its foot buried in the trim."""
        return Solid.revolve([(0.0, -0.6), (radius, -0.6), (radius, -0.06), (radius * 0.86, 0.02), (radius * 0.6, 0.02)], 24).aim(rear, at)

    x, y, z = L.row("light_knob")
    light = mount((x, y, z), 0.42).join(forms.knob(0.45, 0.85, 20).aim(rear, (x, y, z)))
    B.part("cabin.dash.light_knob", light)
    x, y, z = L.row("wiper_knob")
    wiper = mount((x, y, z), 0.42).join(forms.knob(0.42, 0.75, 20).aim(rear, (x, y, z)))
    B.part("cabin.dash.wiper_knob", wiper)
    x, y, z = 22.9, 41.0, 25.2
    vent = mount((x, y, z), 0.36).join(forms.knob(0.38, 0.6, 18).aim(rear, (x, y, z)))
    B.part("cabin.dash.vent_knob", vent)
    x, y, z = L.row("lighter")
    lighter = mount((x, y, z), 0.5).join(forms.knob(0.4, 0.7, 20, 0.9).aim(rear, (x, y, z)), Solid.cyl(0.36, 0.69, 0.72, 20).aim(rear, (x, y, z)))
    B.part("cabin.dash.lighter", lighter)

    x, y, z = L.row("ignition_key")
    key = Solid.revolve([(0.0, -0.9), (0.62, -0.9), (0.62, -0.15), (0.5, 0.1), (0.36, 0.14), (0.36, 0.05), (0.0, 0.05)], 28)
    key.join(Solid.cyl(0.3, 0.04, 0.1, 20))
    key.join(Solid.block(-0.05, 0.05, -0.16, 0.16, 0.0, 0.6))
    bow = Solid.prism(fillet_polygon([(-0.18, 0.55), (0.18, 0.55), (0.46, 0.8), (0.46, 1.2), (0.2, 1.42), (-0.2, 1.42), (-0.46, 1.2), (-0.46, 0.8)], 0.1, 2), -0.045, 0.045)
    bow.cut(Solid.cyl(0.12, -1.0, 1.0, 12).move(0.0, 1.2, 0.0))
    key.join(bow.rot("x", 90).rot("z", 90).move(0.0, 0.0, 0.0))
    key.aim(rear, (x, y, z))
    B.part("cabin.dash.ignition_bezel", key)


# --------------------------------------------------------------------------- glove box


def _glove(B, L):
    x0, x1, z0, z1, y = L.row("glove_door")  # x0 inboard (-8), x1 outboard (-21)
    hy, hz = L.row("glove_hinge")
    line = [(yy, zz) for yy, zz in _lower_line(L) if z0 + 0.1 < zz < z1 - 0.1]
    face = [(lower_y(L, z) + 0.05, z) for z in np.linspace(z1, z0, 7)]
    door = sheet([[(x, yy, zz) for x in np.linspace(x1, x0, 4)] for yy, zz in face], 0.45)
    door.bevel(0.08, 60.0)
    # hinge leaf along the foot
    door.join(Solid.block(x1 + 1.0, x0 - 1.0, hy - 0.75, hy + 0.1, hz - 0.02, hz + 0.06))
    door.join(shapes.xcyl(0.1, x1 + 1.0, x0 - 1.0, hy, hz, 8))
    # the inside face's stiffener
    door.join(Solid.block(x1 + 1.2, x0 - 1.2, 40.2, 40.65, z0 + 0.7, z1 - 0.6, 0.1))
    B.part("cabin.dash.glove_door", door, origin=((x0 + x1) / 2.0, hy, hz))
    B.fasteners("cabin.dash.glove_door.hinge_screw", "Glove box door hinge screw", forms.screw_mesh(0.14, 0.35), [((x, hy - 0.5, hz - 0.02), (0, 0, -1)) for x in (x1 + 1.6, x1 + 4.6, x0 - 4.6, x0 - 1.6)])

    wall = 0.08
    ya, yb = 33.6, 39.45
    box = Solid.block(x1 + 0.5, x0 - 0.5, ya, yb, 24.6, 28.5)
    box.cut(Solid.block(x1 + 0.5 + wall, x0 - 0.5 - wall, ya + wall, yb + 1.0, 24.6 + wall, 28.5 - wall))
    # flange round the mouth
    rim = Solid.block(x1 + 0.1, x0 - 0.1, yb - 0.06, yb, 24.3, 28.9)
    rim.cut(Solid.block(x1 + 0.58, x0 - 0.58, yb - 1.0, yb + 1.0, 24.68, 28.42))
    box.join(rim)
    B.part("cabin.dash.glove_box", box)
    spots = [(x1 + 0.35, 25.6), (x1 + 0.35, 27.6), (x0 - 0.35, 25.6), (x0 - 0.35, 27.6), ((x0 + x1) / 2.0 - 2.5, 28.66)]
    B.fasteners("cabin.dash.glove_box.screw", "Glove box liner screw", forms.screw_mesh(0.14, 0.35), [((x, yb, z), (0, 1, 0)) for x, z in spots])

    mid = (x0 + x1) / 2.0
    top = z1 - 0.8
    fy = lower_y(L, top) + 0.05
    latch = Solid.revolve([(0.0, -0.9), (0.45, -0.9), (0.45, -0.02), (0.52, 0.0), (0.52, 0.1), (0.4, 0.18), (0.3, 0.14), (0.3, 0.3), (0.0, 0.32)], 24).aim((0, 1, 0), (mid, fy, top))
    latch.join(Solid.block(mid - 0.6, mid + 0.6, fy - 0.62, fy - 0.5, top - 0.35, top + 0.35, 0.02), Solid.block(mid - 0.25, mid + 0.25, fy - 0.95, fy - 0.6, top + 0.1, top + 0.62, 0.04))
    B.part("cabin.dash.glove_latch", latch)
    B.fasteners("cabin.dash.glove_latch.screw", "Glove box latch screw", forms.screw_mesh(0.1, 0.3), [((mid + dx, fy - 0.62, top), (0, -1, 0)) for dx in (-0.5, 0.5)])

    catch = Solid.block(mid - 0.7, mid + 0.7, 39.2, 40.1, 28.68, 28.76)
    catch.join(Solid.block(mid - 0.3, mid + 0.3, 39.9, 39.98, 28.2, 28.72))
    B.part("cabin.dash.glove_catch", catch)
    B.fasteners("cabin.dash.glove_catch.screw", "Glove box catch screw", forms.screw_mesh(0.1, 0.3), [((mid + dx, 39.45, 28.68), (0, 0, -1)) for dx in (-0.5, 0.5)])
    # the cable that stops the door, lying slack in the box's corner while it is shut
    cx = x1 + 0.9
    cable = Solid.pipe(forms.smooth([(cx, 40.35, 27.4), (cx + 0.1, 39.6, 26.4), (cx + 0.1, 38.2, 25.4), (cx, 37.4, 26.4), (cx, 37.8, 27.6), (cx, 39.2, 28.1)], 18), 0.045, 6)
    for p in ((cx, 40.35, 27.4), (cx, 39.2, 28.1)):
        cable.join(Solid.cyl(0.14, -0.04, 0.04, 10).rot("y", 90).move(*p))
    B.part("cabin.dash.glove_cable", cable)


def build(B, L):
    _frame(B, L)
    _pad(B, L)
    _panels(B, L)
    _lower(B, L)
    _center(B, L)
    _knobs(B, L)
    _glove(B, L)
