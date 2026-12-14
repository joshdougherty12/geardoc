"""Axle housing: two tubes and a round-backed banjo, pressed from sheet; its vent and the rear brake hose."""

import math

from f150 import fasteners
from f150.shapes import cyl_between, xcyl, xprism, ycyl, yrevolve
from f150.solid import Solid, circle, fillet_path, hull2d, rrect

from .shapes9 import xrev

STATIONS = (0.0, 1.1, 2.2, 3.2, 4.2, 5.0, 5.8, 6.7, 7.6)


def _shell(L, inset, end):
    """Tubes and banjo as one skin, ``inset`` in from the outside, running out to X ``end`` either way."""
    xs = list(STATIONS) + [L.tube_inner_x + 0.6, 21.5, end]
    xs = [-x for x in reversed(xs[1:])] + xs
    join, flare = 4.2, L.tube_inner_x + 0.6
    rings = []
    for x in xs:
        a = abs(x)
        r = L.tube_at(x)
        t = max(0.0, min(1.0, (flare - a) / (flare - join)))
        t = t * t * (3.0 - 2.0 * t)
        y0 = -r + (-1.72 + r) * t + inset
        y1 = r + (2.75 - r) * t - inset
        h = L.half_height(x) - inset
        corner = min(h, (y1 - y0) / 2.0) * (1.0 - t) + 0.9 * t
        rings.append([(x, y, z) for y, z in rrect(y1 - y0, 2.0 * h, corner, 4, ((y0 + y1) / 2.0, 0.0))])
    return Solid.loft(rings)


# The closed back, by distance from the middle of the banjo: a shallow dome inside the welded rim.
DOME = ((0.0, 4.30), (1.2, 4.26), (2.4, 4.10), (3.4, 3.86), (4.1, 3.62), (4.6, 3.36), (5.0, 2.98))
# The raised band down it that clears the ring gear is part of a drum about the axle's own line: X, and the drum's radius there.
HUMP = ((-3.2, 3.0), (-2.4, 3.9), (-1.7, 4.85), (-1.15, 5.28), (-0.6, 1.0), (1.8, 1.0), (2.5, 5.25), (3.2, 4.85), (4.2, 3.9), (5.0, 3.0))


def _between(table, x):
    if x <= table[0][0]:
        return table[0][1]
    for (x0, v0), (x1, v1) in zip(table, table[1:]):
        if x <= x1:
            return v0 + (v1 - v0) * (x - x0) / (x1 - x0)
    return table[-1][1]


def _back_y(L, r, x, z, inset=0.0):
    """Y of the back's outside at distance ``r`` from the middle: the dome, or the hump where that stands higher."""
    dome = _between(DOME, r) - inset
    radius = _between([(hx, L.rear_y if hr == 1.0 else hr) for hx, hr in HUMP], x) - inset
    hump = math.sqrt(max(0.0, radius * radius - z * z))
    # the hump dies away into the dome before the rim
    hump -= max(0.0, r - 4.3) * 0.55
    blend = 0.30
    near = max(0.0, blend - abs(hump - dome))
    return max(hump, dome) + near * near / (4.0 * blend)


def _back(L, inset):
    count = 48
    rings = []
    for k, r in enumerate((5.0, 5.0, 4.7, 4.25, 3.75, 3.2, 2.6, 2.0, 1.4, 0.8, 0.25)):
        rr = r - inset * r / 5.0
        ring = []
        for i in range(count):
            a = math.tau * i / count
            x, z = rr * math.cos(a), rr * math.sin(a)
            ring.append((x, 2.0 if k == 0 else _back_y(L, r, x, z, inset), z))
        rings.append(ring)
    return Solid.loft(rings)


def housing(L):
    fy = L.face_y
    body = _shell(L, 0.0, 26.0)
    ring = ycyl(L.body_r, fy, fy + 0.42, segments=56, chamfer=0.05)
    rim = yrevolve([(5.0, 2.2), (5.22, 2.75), (5.22, 3.02), (5.0, 3.12)], segments=48)
    body.fuse(ring, rim, _back(L, 0.0))
    w = L.wall
    cuts = [_shell(L, w, 27.0), _back(L, w), ycyl(L.bore_r, fy - 0.5, 2.0, segments=48)]
    # the two tapped holes on top of the left tube
    for x in (L.block_x, L.vent_x):
        cuts.append(Solid.cyl(0.20, 0.8, 2.5, 10).move(x, 0.0, 0.0))
    body.cut(*cuts)
    # a dimple either side of the hump
    for s in (-1.0, 1.0):
        body.join(Solid.sphere(0.30, 12, 6).scale(1.0, 0.6, 1.0).move(s * 4.45, _back_y(L, 4.45, s * 4.45, 0.4), 0.4))

    for x, z in L.stud_points():
        body.join(ycyl(0.1875, fy - L.stud_len, fy + 0.1, x, z, 10, chamfer=0.04))

    for name in ("lh", "rh"):
        sd = L.side(name)
        # bearing seat and seal seat, turned in a forging on the end of the tube
        b_r, s_r = L.brg["od"] / 2.0, L.axle_seal_od / 2.0
        end = xrev(
            [(1.30, 25.35), (L.tube_end_r + 0.02, 25.35), (1.60, 25.95), (1.64, L.hf_x - 0.1), (b_r + 0.02, L.hf_x - 0.1), (b_r, L.brg_x - 0.36), (s_r, L.ring_x - 0.05), (s_r, 25.15)],
            32,
            closed=True,
        )
        outline = []
        for y in (-L.bolt_y, L.bolt_y):
            for z in (-L.bolt_z, L.bolt_z):
                outline += circle(0.46, 16, centre=(y, z))
        outline += circle(1.82, 32)
        flange = xprism(hull2d(outline), L.hf_x - 0.40, L.hf_x)
        flange.cut(xcyl(b_r, L.hf_x - 1.0, L.hf_x + 1.0, segments=32))
        end.join(flange)
        for y in (-L.bolt_y, L.bolt_y):
            for z in (-L.bolt_z, L.bolt_z):
                end.join(xcyl(0.1875, L.hf_x - 0.1, L.hf_x + 0.95, y, z, 10, chamfer=0.04))
                end.join(xcyl(0.33, L.hf_x - 0.56, L.hf_x - 0.39, y, z, 10, chamfer=0.04))
        # spring pad: a pressed saddle under the tube, its plate showing ahead of and behind it
        sx, half, pz = L.spring_x, L.perch_half, L.perch_z
        pad = Solid.block(sx - half, sx + half, -L.perch_len / 2.0, L.perch_len / 2.0, pz, pz + 0.18, chamfer=0.04)
        pad.cut(Solid.cyl(0.29, pz - 1.0, pz + 1.0, 14).move(sx, 0.0, 0.0))
        for x in (sx - half, sx + half - 0.18):
            cheek = xprism([(-1.95, pz + 0.12), (1.95, pz + 0.12), (1.42, -0.55), (-1.42, -0.55)], x, x + 0.18)
            cheek.cut(xcyl(L.tube_at(sx) - 0.04, x - 1.0, x + 1.0, segments=28))
            pad.join(cheek)
        end.join(pad)
        body.join(sd.solid(end))
    return body


def build(b, L):
    b.assembly("raxle")
    b.part("raxle.housing", housing(L), origin=(0.0, 0.0, 0.0))

    # ---- vent and its hose ----------------------------------------------------------
    vz = L.tube_at(L.vent_x)
    vent = fasteners._crowned_hex(0.5625, 0.06, 0.34)
    vent.join(Solid.tube(0.30, 0.16, -0.01, 0.06, 14), Solid.revolve([(0.14, -0.45), (0.19, 0.02)], 12))
    vent.join(Solid.revolve([(0.14, 0.32), (0.14, 0.62), (0.19, 0.66), (0.14, 0.78)], 12))
    b.part("raxle.vent", vent, at=(L.vent_x, 0.0, vz), aim=(0.0, 0.0, 1.0))
    top = (L.vent_x, 0.0, vz + 0.42)
    path = fillet_path([top, (L.vent_x, 0.0, vz + 2.4), (16.6, -2.0, 4.9), (16.2, -3.2, L.rail_z - 0.4)], 1.2, 6)
    hose = Solid.pipe(path, 0.22, 10)
    b.part("raxle.vent_hose", hose)

    # ---- brake hose, the block it ends in, and the strap under the block ------------
    bx = L.block_x
    r = L.tube_at(bx)
    t = 0.09
    arc = [math.radians(a) for a in range(68, 201, 12)]
    outer = [((r + t) * math.cos(a), (r + t) * math.sin(a)) for a in arc]
    inner = [((r + 0.004) * math.cos(a), (r + 0.004) * math.sin(a)) for a in reversed(arc)]
    # its lower end curls out round the parking cable
    tip = outer[-1]
    outer += [(tip[0] - 0.10, tip[1] - 0.28), (tip[0] - 0.42, tip[1] - 0.40)]
    inner = [(tip[0] - 0.38, tip[1] - 0.48), (tip[0] - 0.02, tip[1] - 0.34)] + inner
    strap = xprism(list(outer) + list(inner), bx - 0.50, bx + 0.50)
    strap.cut(Solid.cyl(0.20, 0.5, 2.5, 12).move(bx, 0.0, 0.0))
    b.part("raxle.hose_bracket", strap)

    z0 = r + t
    block = Solid.block(bx - 0.52, bx + 0.52, -0.40, 0.40, z0 - 0.02, z0 + 0.60, chamfer=0.05)
    block.join(xcyl(0.22, bx + 0.50, bx + 0.66, 0.0, z0 + 0.30, 10), xcyl(0.22, bx - 0.66, bx - 0.50, 0.0, z0 + 0.30, 10))
    start = (bx, -0.38, z0 + 0.30)
    ex, ey, ez = L.hose_end
    path = fillet_path([start, (bx, -1.9, z0 + 0.35), (bx - 0.6, -4.6, 3.4), (ex, ey + 0.4, 5.2), (ex, ey, ez)], 1.5, 6)
    hose = Solid.pipe(path, 0.24, 10)
    hose.join(cyl_between(start, (bx, -0.95, z0 + 0.31), 0.31, 10), cyl_between((ex, ey, ez - 0.75), (ex, ey, ez + 0.15), 0.31, 6), material=2)
    hose.join(block, material=1)
    b.part("raxle.brake_hose", hose, material=["rubber_black", "brass", "steel_machined"])
    b.fasteners("raxle.brake_hose.bolt", "Brake hose block bolt", fasteners.bolt_mesh("3/8", 1.0, head="lock"), [((bx, 0.0, z0 + 0.60), (0.0, 0.0, 1.0))])


def block_port(L, side):
    """Where a brake tube screws into the hose block: (x, y, z)."""
    s = 1.0 if side == "lh" else -1.0
    return (L.block_x + s * 0.60, 0.0, L.tube_at(L.block_x) + 0.39)
