"""Bellhousing, and the fork, bearing and bracket that live in it."""

import math

from f150.shapes import xprism, ycyl, yprism, yrevolve, ytube
from f150.solid import Solid, lugs, rrect

from . import hardware
from .shapes import blend, polar, polar_ring

COUNT = 56
FACE_CZ = -1.2
# how far the housing has come from round to its square gearbox face, at each station
SHAPE = [(0.0, 0.0), (2.3, 0.0), (3.1, 0.10), (3.9, 0.28), (4.7, 0.53), (5.4, 0.80), (5.75, 0.95), (6.25, 1.0)]
WALL = 0.26


def _face_outline(L):
    return lugs([(x, z, 0.75) for x, z in L.bell_bolts] + [(0.0, 2.1, 1.0), (0.0, -4.5, 0.9)], 0.75, 8)


def _ring(L, y, f, inset=0.0):
    """The housing's outside at station ``y``, ``f`` of the way from the round end to the square one."""
    round_ = [L.bell_in_r + WALL] * COUNT
    square = polar(_face_outline(L), (0.0, FACE_CZ), COUNT)
    return polar_ring(blend(round_, square, f), (0.0, FACE_CZ * f), y, inset)


def _f(y):
    for (y0, f0), (y1, f1) in zip(SHAPE, SHAPE[1:]):
        if y <= y1:
            return f0 + (f1 - f0) * (y - y0) / (y1 - y0)
    return 1.0


def _rib(L, degrees, y0, y1, height=0.24, thick=0.15):
    """A rib up the outside of the cone."""
    k = round(degrees / 360.0 * COUNT) % COUNT
    rings = []
    for i in range(9):
        y = y0 + (y1 - y0) * i / 8.0
        f = _f(y)
        cx, cz = 0.0, FACE_CZ * f
        x, _, z = _ring(L, y, f)[k]
        r = math.hypot(x - cx, z - cz)
        ux, uz = (x - cx) / r, (z - cz) / r
        tx, tz = -uz, ux
        h = height * min(1.0, (i + 0.35) / 2.0, (8.35 - i) / 2.0)
        inner, outer = r - 0.15, r + h
        rings.append([(cx + ux * inner + tx * thick, y, cz + uz * inner + tz * thick), (cx + ux * outer + tx * thick * 0.7, y, cz + uz * outer + tz * thick * 0.7), (cx + ux * outer - tx * thick * 0.7, y, cz + uz * outer - tz * thick * 0.7), (cx + ux * inner - tx * thick, y, cz + uz * inner - tz * thick)])
    return Solid.loft(rings)


def housing(L):
    sx, sz = L.starter
    c0 = L.c0
    body = Solid.loft([_ring(L, y, f) for y, f in SHAPE])
    flange = ycyl(L.flange_r, 0.0, L.bell_flange_t, 0.0, L.flange_cz, 60)
    skirt = ycyl(8.0, 0.0, 0.42, segments=52)
    ear = yprism(lugs([(sx, sz, 2.62)] + [(x, z, 0.58) for x, z in L.starter_ears], 0.5, 10), 0.0, 0.5)
    pocket = ycyl(2.45, 0.0, 2.35, sx, sz, 32, chamfer=0.12)
    frame = Solid.block(5.2, L.window_x, L.window_y - 1.38, L.window_y + 1.38, -1.28, 1.28, chamfer=0.12)
    bosses = [ycyl(0.47, 0.0, L.bolt_boss, x, z, 20) for x, z in L.engine_bolts[:4]]
    bosses += [ycyl(0.47, 0.0, L.bell_flange_t, x, z, 20) for x, z in L.engine_bolts[4:]]
    ribs = [_rib(L, a, 0.4, 6.15) for a in (34.0, 62.0, 118.0, 146.0, 270.0, 300.0)]
    ribs += [_rib(L, a, 2.2, 6.15) for a in (180.0, 236.0)]
    body.fuse(flange, skirt, ear, pocket, frame, *bosses, *ribs)

    inner = [(-0.2, 0.0)] + SHAPE[1:6] + [(5.70, 0.92)]
    cavity = Solid.loft([_ring(L, y, f, WALL) for y, f in inner])
    # one at a time: the cutters overlap
    body.cut(cavity)
    body.cut(ycyl(L.starter_hole_r, -0.2, 1.95, sx, sz, 40))
    body.cut(Solid.block(4.6, 7.4, L.window_y - L.window[0], L.window_y + L.window[0], -L.window[1], L.window[1]))
    # threaded bosses for the gearbox's bolts, inside the corners
    body.fuse(*[ycyl(0.60, c0 - 1.25, c0 - 0.1, x, z, 20) for x, z in L.bell_bolts])
    holes = [ycyl(L.index_r + 0.006, 5.2, c0 + 0.2, segments=48)]
    holes += [ycyl(0.225, -0.2, 1.6, x, z, 14) for x, z in L.engine_bolts]
    holes += [ycyl(0.32, -0.2, 0.9, x, z, 14) for x, z in L.dowels]
    holes += [ycyl(0.2, -0.2, 0.9, x, z, 12) for x, z in L.starter_ears]
    holes += [ycyl(0.25, c0 - 1.0, c0 + 0.2, x, z, 14) for x, z in L.bell_bolts]
    # cooling slot at the top, drain slots underneath
    holes.append(Solid.block(-0.95, 0.95, 2.75, 3.65, 5.0, 8.6, chamfer=0.1))
    holes += [Solid.block(x - 0.5, x + 0.5, 1.1, 1.75, -8.6, -6.0, chamfer=0.08) for x in (-1.5, 1.5)]
    return body.cut(*holes)


def dust_shield(L):
    """The rubber boot: a plate over the window with a bellows collar the fork comes out through."""
    y, x = L.window_y, L.window_x
    plate = xprism(rrect(2.62, 2.42, 0.3, 4, (y, 0.0)), x, x + 0.10)
    ridges = [(0.0, 1.00), (0.16, 1.00), (0.24, 0.90), (0.34, 0.97), (0.44, 0.86), (0.54, 0.92), (0.66, 0.80)]
    collar = Solid.loft([[(x + 0.05 + dx, py, pz) for py, pz in rrect(1.95 * k, 1.75 * k, 0.4 * k, 4, (y - 0.05, 0.0))] for dx, k in ridges])
    plate.fuse(collar)
    return plate.cut(Solid.block(x - 0.5, x + 0.6, y - 0.72, y + 0.62, -0.66, 0.66, chamfer=0.1), Solid.block(x + 0.5, x + 1.5, y - 0.55, y + 0.45, -0.56, 0.56, chamfer=0.06))


FORK_FRONT, FORK_REAR = 4.06, 4.46


def _fork_half(L):
    """Half-width of the fork at stations along X."""
    return [(-0.25, 1.48), (0.0, 1.52), (0.9, 1.50), (1.8, 1.12), (L.fork_pivot[0], 0.92), (4.2, 0.72), (6.0, 0.56), (8.6, 0.48), (9.5, 0.44)]


def release_lever(L):
    """Pressed steel channel, open to the front: a yoke round the bearing's hub, a pocket at the fulcrum, a cup for the rod at the tip."""
    tip = L.fork_tip[0]

    def outline(inset):
        side = [(x + (inset if i == 0 else 0.0), h - inset) for i, (x, h) in enumerate(_fork_half(L))]
        end = [(tip - 0.44 + (0.44 - inset) * math.cos(math.radians(a)), (0.44 - inset) * math.sin(math.radians(a))) for a in (60, 30, 0, -30, -60)]
        return side + end + [(x, -h) for x, h in reversed(side)]

    web = 0.11
    body = yprism(outline(0.0), FORK_FRONT, FORK_REAR)
    body.cut(yprism(outline(web), FORK_FRONT - 0.2, FORK_REAR - web))
    ring = ytube(1.26, 1.08, FORK_FRONT + 0.1, FORK_REAR, segments=32)
    body.fuse(ring)
    body.cut(ycyl(1.09, 3.0, 5.0, segments=32), Solid.block(-2.5, 0.0, 3.0, 5.0, -1.09, 1.09))
    px, py = L.fork_pivot
    pocket = Solid.cyl(0.16, -0.62, 0.62, 12).move(px, FORK_REAR - 0.03, 0.0)
    cup = ytube(0.27, 0.16, FORK_FRONT + 0.02, FORK_REAR - 0.05, tip - 0.42, 0.0, 20)
    return body.join(pocket, cup)


def fork_spring(L):
    """Wire clip that keeps the fork on its fulcrum."""
    px, py = L.fork_pivot
    path = [(px + 0.5, FORK_FRONT + 0.22, 0.42), (px + 0.1, FORK_FRONT + 0.18, 0.30), (px - 0.1, FORK_FRONT + 0.16, 0.0), (px + 0.1, FORK_FRONT + 0.18, -0.30), (px + 0.5, FORK_FRONT + 0.22, -0.42)]
    return Solid.pipe(path, 0.045, 8)


def fulcrum(L):
    """Pressed bracket riveted to the back wall; the fork rocks on its rolled front edge."""
    px, py = L.fork_pivot
    back = 5.70
    base = Solid.block(px - 0.02, 4.0, back - 0.09, back, -0.72, 0.72, chamfer=0.02)
    legs = []
    for s in (-1.0, 1.0):
        legs.append(Solid.prism([(px - 0.12, py + 0.14), (px + 0.16, py + 0.14), (px + 1.1, back - 0.03), (px, back - 0.03)], s * 0.52 - 0.045, s * 0.52 + 0.045))
    bar = Solid.cyl(0.10, -0.60, 0.60, 14).move(px, py + 0.16, 0.0)
    rivets = [ycyl(0.13, back - 0.16, back - 0.05, 3.72, z, 12) for z in (-0.42, 0.42)]
    return base.join(*legs, bar, *rivets)


def release_bearing(L):
    y0 = L.bearing_face
    y1 = y0 + L.bearing_len
    bore = L.retainer_r + 0.004
    hub = yrevolve([(bore, y0 + 0.06), (1.0, y0 + 0.06), (1.0, FORK_FRONT - 0.08), (1.34, FORK_FRONT - 0.08), (1.34, FORK_FRONT - 0.03), (1.06, FORK_FRONT + 0.01), (1.0, FORK_REAR + 0.06), (1.02, y1), (bore, y1)], segments=36, closed=True)
    ears = [Solid.block(-0.2, 0.2, FORK_FRONT - 0.12, FORK_FRONT - 0.02, z0, z1, chamfer=0.02) for z0, z1 in ((1.0, 1.46), (-1.46, -1.0))]
    race = yrevolve([(1.02, y0 + 0.03), (0.86, y0 + 0.02), (0.90, y0), (1.40, y0), (1.48, y0 + 0.06), (1.48, y0 + 0.22), (1.02, y0 + 0.22)], segments=36, closed=True)
    shell = yrevolve([(1.02, y0 + 0.25), (1.58, y0 + 0.25), (1.62, y0 + 0.30), (1.62, y0 + 0.66), (1.40, y0 + 0.72), (1.02, y0 + 0.72)], segments=36, closed=True)
    return hub.join(race, shell, *ears)


def build(b, L):
    b.part("trans.clutch.housing", housing(L), origin=(0.0, 3.0, 0.0))
    long_, short = hardware.bolt("7/16", 2.25), hardware.bolt("7/16", 1.5)
    out = (0.0, 1.0, 0.0)
    placed = [((x, L.bolt_boss, z), out, long_) for x, z in L.engine_bolts[:4]] + [((x, L.bell_flange_t, z), out, short) for x, z in L.engine_bolts[4:]]
    b.fasteners("trans.clutch.housing.engine_bolt", "Bellhousing to engine bolt", long_, placed)
    b.part("trans.clutch.dust_shield", dust_shield(L))
    b.part("trans.clutch.fulcrum", fulcrum(L))
    pivot = (L.fork_pivot[0], L.fork_pivot[1], 0.0)
    b.part("trans.clutch.release_lever", release_lever(L), origin=pivot)
    b.part("trans.clutch.fork_spring", fork_spring(L), origin=pivot)
    b.part("trans.clutch.release_bearing", release_bearing(L), origin=(0.0, L.bearing_face, 0.0))
