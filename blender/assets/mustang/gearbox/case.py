"""The iron case, input bearing retainer, aluminium tailhousing and what bolts to them."""

import math

from f150.shapes import xcyl, xprism, ycyl, yprism, yrevolve, ytube, zprism
from f150.solid import Solid, fillet_polygon, lugs, rrect

from ...common import bearings
from . import hardware
from .layout import DRAWN
from .shapes import polar, polar_ring, tooth_outline

COUNT = 48


# --------------------------------------------------------------------------- case


def section(L, inset=0.0, top=None):
    """The box in (X, Z): straight sides, rounded bottom corners, narrowing to the cover at the top."""
    i = inset
    t = L.top if top is None else top
    points = [(3.36 - i, t), (L.left - i, 1.75), (L.left - i, -4.95 + 0.4 * i), (3.2 - 0.6 * i, L.bottom + i), (-3.05 + 0.6 * i, L.bottom + i), (L.right + i, -4.95 + 0.4 * i), (L.right + i, 1.45), (-2.84 + i, t)]
    return fillet_polygon(points, [0.0, 0.5, 0.4, 0.4, 0.4, 0.4, 0.6, 0.0], 4)


def flange_outline(L):
    """Front flange: a butterfly, wide at the top and bottom corners and waisted between."""
    w, b = 4.73, 4.7
    t, low, waist = L.flange_top, L.flange_bottom, L.flange_waist
    half = [(0.9, t - 0.12), (w - 0.9, t), (w, t - 0.75), (w, 1.35), (waist + 0.2, 0.1), (waist, -1.0), (waist + 0.2, -2.4), (b, -3.6), (b, low + 0.7), (b - 0.8, low), (1.2, low - 0.3)]
    points = half + [(-x, z) for x, z in reversed(half)]
    return fillet_polygon(points, [0.3, 0.5, 0.5, 0.5, 0.8, 0.8, 0.8, 0.5, 0.5, 0.5, 0.4] + [0.4, 0.5, 0.5, 0.5, 0.8, 0.8, 0.8, 0.5, 0.5, 0.5, 0.3], 3)


SPARE = [(3.52, 2.42), (-3.52, 2.42), (3.45, -4.86), (-3.45, -4.86)]  # the flange's second set of holes, not used here
FILL_Z = -1.7
TAG = (7.65, -0.8)


def fill_seat(L):
    return (L.right - 0.10, L.spec.dim("trans.layout.fill_plug_y"), FILL_Z), (-1.0, 0.0, 0.0)


def drain_seat(L):
    return (0.4, 11.2, L.bottom - 0.08), (0.0, 0.0, -1.0)


def housing(L):
    c0, c1 = L.c0, L.c1
    cx, cz = L.counter
    ix, iz = L.idler
    r_in, r_out = L.in_brg["od"] / 2.0, L.out_brg["od"] / 2.0
    dy, rx = L.detent_y, L.rail_x
    (fx, fy, fz), _ = fill_seat(L)
    (dx, d_y, dz), _ = drain_seat(L)

    body = yprism(section(L), c0, c1)
    body.fuse(
        yprism(flange_outline(L), c0, c0 + L.flange_t),
        xcyl(0.72, fx, fx + 0.5, fy, fz, 28, chamfer=0.04),
        Solid.cyl(0.75, dz, dz + 0.5, 28, chamfer=0.04).move(dx, d_y, 0.0),
        # two raised panels on the left wall, with the groove between them
        Solid.block(L.left - 0.2, L.left + 0.10, 7.35, 10.05, -2.35, 1.35, chamfer=0.09),
        Solid.block(L.left - 0.2, L.left + 0.10, 11.50, 15.35, -2.35, 1.35, chamfer=0.09),
        # ribs along the right wall and the underside
        *[Solid.block(L.right - 0.14, L.right + 0.2, 8.6, 15.6, z - 0.11, z + 0.11, chamfer=0.05) for z in (0.2, -3.6)],
        # the rim the cover sits on
        zprism(fillet_polygon([(x + (0.06 if x > 0 else -0.06), y) for x, y in L.cover_outline], 0.3, 3), L.top - 0.42, L.top),
    )
    # groove in the left wall, level with the detents
    body.cut(Solid.block(L.left - 0.22, L.left + 1.0, 10.22, 11.32, -3.6, 1.2, chamfer=0.12))
    body.cut(*[ycyl(0.55, c0 + L.flange_t, c0 + L.flange_t + 0.75, x, z, 18) for x, z in L.bell_bolts])
    shafts = [xcyl(0.62, L.left - 0.2, 4.36, y, L.lever_z, 28, chamfer=0.05) for y in L.lever_y.values()]
    boss = xcyl(0.46, L.left - 0.3, L.left + 0.05, dy, L.detent_bolt_z, 20)
    body.fuse(*shafts, boss)

    # the inside and its opening as one cutter: a closed hollow would be taken for solid
    cavity = yprism(section(L, inset=L.wall, top=L.top - 0.42), L.front_wall, L.rear_wall)
    cavity.fuse(zprism(fillet_polygon(L.cover_opening, 0.3, 3), L.top - 1.0, L.top + 0.5))
    body.cut(cavity)

    # inside: bearing bosses, the idler's front bearer, and the web the rails run through
    web = Solid.block(rx - 0.50, L.left - 0.2, dy - 0.45, dy + 0.45, -2.95, L.top, chamfer=0.03).common(yprism(section(L, 0.04, L.top), dy - 1.0, dy + 1.0))
    bearer = Solid.block(ix - 0.28, ix + 0.28, 11.30, 11.66, L.bottom + 0.1, iz)
    body.fuse(
        ycyl(r_in + 0.30, L.front_wall - 0.1, L.front_wall + 0.22, segments=40),
        ycyl(0.82, L.front_wall - 0.1, L.y_cluster[0] - 0.07, cx, cz, 28),
        ycyl(0.82, L.y_cluster[1] + 0.07, L.rear_wall + 0.1, cx, cz, 28),
        ycyl(0.78, L.y_idler[1] + 0.07, L.rear_wall + 0.1, ix, iz, 28),
        ycyl(0.62, 11.30, 11.68, ix, iz, 28),
        ycyl(0.56, L.front_wall - 0.1, 7.15, rx, L.rails["34"][0], 24),
        bearer,
        web,
    )
    cuts = [
        ycyl(r_in + 0.003, c0 - 0.2, 7.6, segments=48),
        ycyl(r_out + 0.003, L.rear_wall - 0.5, c1 + 0.2, segments=48),
        ycyl(L.shaft_r, c0 - 0.2, c1 + 0.2, cx, cz, 28),
        ycyl(L.shaft_r, 11.0, c1 + 0.2, ix, iz, 28),
        ycyl(L.rail_r + 0.004, c0 - 0.2, 11.6, rx, L.rails["34"][0], 20),
        ycyl(L.rail_r + 0.04, c0 - 0.2, c0 + 0.12, rx, L.rails["34"][0], 24),
        ycyl(L.rail_r + 0.004, 9.0, c1 + 0.2, rx, L.rails["12"][0], 20),
        ycyl(L.rail_r + 0.004, 8.5, c1 + 0.2, rx, L.rails["rev"][0], 20),
        Solid.cyl(0.185, -2.6, L.top + 0.2, 16).move(rx, dy, 0.0),
        xcyl(0.185, rx, L.left + 0.4, dy, L.detent_bolt_z, 16),
        xcyl(0.52, fx - 0.2, L.right + L.wall + 0.2, fy, fz, 20),
        Solid.cyl(0.36, dz - 0.2, L.bottom + L.wall + 0.2, 20).move(dx, d_y, 0.0),
    ]
    cuts += [xcyl(0.302, L.left - 0.7, 4.6, y, L.lever_z, 24) for y in L.lever_y.values()]
    cuts += [ycyl(0.26, c0 - 0.2, c0 + L.flange_t + 0.2, x, z, 14) for x, z in L.bell_bolts + SPARE]
    cuts += [ycyl(0.16, c0 - 0.2, c0 + 0.5, x, z, 12) for x, z in L.retainer_bolts]
    cuts += [ycyl(0.22, c1 - 0.75, c1 + 0.2, x, z, 12) for x, z in L.tail_bolts[:4]]
    cuts += [ycyl(0.22, c1 - 0.5, c1 + 0.2, x, z, 12) for x, z in L.tail_bolts[4:]]
    cuts += [Solid.cyl(0.16, L.top - 0.6, L.top + 0.2, 12).move(x, y, 0.0) for x, y in L.cover_bolts]
    return body.cut(*cuts)


# --------------------------------------------------------------------------- plugs, tag, retainer


def plug(thread_d, length, square, flange_r=None):
    """Square-head pipe plug in the fastener frame."""
    r = thread_d / 2.0
    thread = Solid.revolve([(r * 0.88, -length), (r, -0.04), (r, 0.02)], 20)
    collar = Solid.cyl(flange_r or r * 1.12, 0.0, 0.10, 24, chamfer=0.02)
    head = Solid.block(-square / 2.0, square / 2.0, -square / 2.0, square / 2.0, 0.05, 0.42, chamfer=0.04)
    return thread.join(collar, head)


def tag(L):
    y, z = TAG
    x = L.right
    plate = xprism(rrect(1.45, 0.75, 0.12, 3, (y + 0.25, z)), x - 0.05, x + 0.01)
    for k in range(3):  # stamped lines
        plate.join(Solid.block(x - 0.056, x - 0.04, y - 0.25, y + 0.70 - 0.2 * k, z + 0.16 - 0.18 * k, z + 0.22 - 0.18 * k))
    for s in (-0.38, 0.88):
        plate.join(xcyl(0.08, x - 0.09, x, y + s, z, 10))
    return plate


def front_retainer(L):
    """Retainer: the flange that centres the gearbox in the bellhousing, and the sleeve the release bearing slides on."""
    f0, f1 = L.retainer_front, L.retainer_rear
    tip, r = L.retainer_tip, L.retainer_r
    groove = L.in_brg["od"] / 2.0 + 0.13
    profile = [
        (0.585, tip), (r - 0.04, tip), (r, tip + 0.04), (r, f0 - 0.95), (0.86, f0 - 0.72), (1.18, f0 - 0.30), (1.28, f0),
        (L.index_r - 0.05, f0), (L.index_r, f0 + 0.05), (L.index_r, f1), (groove, f1), (groove, f0 + 0.24), (1.05, f0 + 0.24),
        (1.05, f0 + 0.10), (0.905, f0 + 0.02), (0.905, f0 - 0.36), (0.70, f0 - 0.40), (0.585, f0 - 0.80),
    ]
    body = yrevolve(profile, segments=56, closed=True)
    pads = [ycyl(0.36, f0 - 0.06, f0 + 0.02, x, z, 16) for x, z in L.retainer_bolts]
    body.join(*pads)
    holes = [ycyl(0.17, f0 - 0.3, f1 + 0.2, x, z, 12) for x, z in L.retainer_bolts]
    for h in holes:
        body.cut(h)
    return body


def retainer_gasket(L):
    y0, y1 = L.retainer_rear, L.c0
    ring = ytube(L.index_r - 0.04, L.in_brg["od"] / 2.0 + 0.14, y0, y1, segments=48)
    return ring.cut(*[ycyl(0.17, y0 - 0.1, y1 + 0.1, x, z, 10) for x, z in L.retainer_bolts])


# --------------------------------------------------------------------------- tailhousing


def tail_body_outline():
    points = [(3.36, 0.86), (1.62, 1.22), (1.38, 1.98), (-1.22, 1.98), (-1.38, 1.15), (-2.08, 0.82), (-2.08, -1.10), (-1.36, -1.45), (-1.45, -3.25), (-0.75, -3.72), (1.10, -3.80), (2.00, -3.45), (2.02, -1.72), (2.62, -1.12), (3.36, -0.45)]
    return fillet_polygon(points, 0.28, 3)


def tail_flange_outline(L):
    return lugs([(x, z, 0.52) for x, z in L.tail_bolts] + [(2.70, 0.35, 0.78), (2.70, -1.23, 0.55), (0.0, 0.0, 2.05), (1.38, -3.27, 0.72), (-0.78, -2.93, 0.85)], 0.5, 8)


def tail_sections(L):
    def box(x0, x1, z0, z1, r):
        return rrect(x1 - x0, z1 - z0, r, 4, ((x0 + x1) / 2.0, (z0 + z1) / 2.0))

    c1 = L.c1
    end = L.tail_end
    return [
        (c1 + 0.3, tail_body_outline()),
        (c1 + 1.35, tail_body_outline()),
        (c1 + 2.5, box(-1.72, 2.15, -2.55, 1.78, 0.75)),
        (c1 + 4.6, box(-1.58, 1.98, -2.10, 1.66, 0.75)),
        (c1 + 8.2, box(-1.42, 1.78, -1.66, 1.50, 0.85)),
        (c1 + 10.2, box(-1.32, 1.50, -1.40, 1.36, 1.1)),
        (c1 + 11.3, box(-1.24, 1.24, -1.24, 1.24, 1.2)),
        (end - 0.1, box(-1.22, 1.22, -1.22, 1.22, 1.2)),
    ]


TAIL_C = (0.15, -0.45)
BARREL_CLEAR = 1.02  # bore past the slip yoke


def tailhousing(L):
    c1, g = L.c1, L.gasket_t
    f0 = c1 + g
    end = L.tail_end
    ft = L.tail_flange_t
    sections = [(y, polar(o, TAIL_C if k < 7 else (0.0, 0.0), COUNT), TAIL_C if k < 7 else (0.0, 0.0)) for k, (y, o) in enumerate(tail_sections(L))]
    body = Solid.loft([polar_ring(r, c, y) for y, r, c in sections])
    sy, sz = L.speedo
    body.fuse(
        yprism(tail_flange_outline(L), f0, f0 + ft),
        yrevolve([(1.2, end - 2.1), (L.collar_r - 0.12, end - 1.8), (L.collar_r - 0.12, end - 1.15), (L.collar_r, end - 1.05), (L.collar_r, end - 0.04), (L.collar_r - 0.04, end)], segments=40),
        Solid.block(-1.55, 1.55, L.mount_y - 1.65, L.mount_y + 1.65, L.pad_z, -1.6, chamfer=0.10),
        *[xcyl(0.56, 1.2, L.boss_x, y, z, 24, chamfer=0.05) for y, z in L.bosses],
        # web between the two rear bosses, and the speedometer's boss
        Solid.block(1.2, L.boss_x - 0.18, L.bosses[1][0] - 0.16, L.bosses[1][0] + 0.16, L.bosses[2][1], L.bosses[1][1], chamfer=0.04),
        xcyl(0.60, 1.0, 2.74, sy, sz, 28, chamfer=0.05),
    )
    inner = [(f0 - 0.2, 0)] + [(y, k) for k, (y, _r, _c) in enumerate(sections)]
    rings = []
    for y, k in inner:
        _, r, c = sections[k]
        rings.append(polar_ring(r, c, y if k < 7 else end - 2.0, 0.24))
    cavity = Solid.loft(rings)
    cuts = [cavity, ycyl(1.72, f0 - 0.2, f0 + 0.12, segments=40), ycyl(BARREL_CLEAR, end - 3.2, end + 0.2, segments=36), ycyl(1.155, end - 0.62, end + 0.2, segments=36)]
    cuts += [ycyl(0.24, f0 - 0.2, f0 + ft + 0.2, x, z, 14) for x, z in L.tail_bolts]
    cuts += [xcyl(0.17, 1.35, L.boss_x + 0.2, y, z, 12) for y, z in L.bosses]
    cuts += [Solid.cyl(0.17, L.pad_z - 0.2, L.pad_z + 0.7, 12).move(0.0, L.mount_y + s * 1.25, 0.0) for s in (-1.0, 1.0)]
    cuts.append(xcyl(0.44, 0.6, 2.9, sy, sz, 24))
    body.cut(*cuts)
    # the wall the bushing is pressed into
    return body.fuse(ytube(1.12, 0.865, end - 2.0, end - 0.85, segments=36))


def tail_gasket(L):
    y0, y1 = L.c1, L.c1 + L.gasket_t
    plate = yprism(tail_flange_outline(L), y0, y1)
    radii = polar(tail_body_outline(), TAIL_C, COUNT)
    cuts = [Solid.loft([polar_ring(radii, TAIL_C, y, 0.24) for y in (y0 - 0.1, y1 + 0.1)]), ycyl(1.72, y0 - 0.1, y1 + 0.1, segments=40)]
    cuts += [ycyl(0.24, y0 - 0.1, y1 + 0.1, x, z, 12) for x, z in L.tail_bolts]
    return plate.cut(*cuts)


def rear_seal(L):
    end = L.tail_end
    case_ = yrevolve([(1.15, end - 0.5), (1.15, end - 0.02), (1.24, end), (1.24, end + 0.09), (1.02, end + 0.09), (0.98, end + 0.34), (0.80, end + 0.46), (0.757, end + 0.42), (0.90, end + 0.28), (0.92, end - 0.02), (0.80, end - 0.16), (0.757, end - 0.24), (0.80, end - 0.36), (0.94, end - 0.3), (0.94, end - 0.5)], segments=36, closed=True)
    return case_


# --------------------------------------------------------------------------- speedometer


SPEEDO_TEETH = (8, 16)  # drive, driven: drawn, not a specification


SPEEDO_LEAD = 8 * 2.0 * math.pi * 0.355 / 16  # the drive is a worm of eight threads: an inch of it per turn, to suit the driven teeth


def speedo_drive(L):
    y0, y1 = L.speedo_drive_y
    teeth = SPEEDO_TEETH[0]
    rate = 2.0 * math.pi / SPEEDO_LEAD  # radians an inch
    # a thread's crest over the driven gear, straight down
    start = -math.pi / teeth - rate * (L.speedo[0] - y0)
    layers = [((y1 - y0) * k / 15.0, tooth_outline(teeth, 1.0, 0.88, start + rate * (y1 - y0) * k / 15.0)) for k in range(16)]
    gear = Solid.stack(layers).rot("x", -90).move(0.0, y0, 0.0)
    return gear.cut(ycyl(0.712, y0 - 0.2, y1 + 0.2, segments=28))


def speedo_driven(L):
    y, z = L.speedo
    teeth = SPEEDO_TEETH[1]
    gear = Solid.stack([(-0.45, tooth_outline(teeth, 0.40, 0.31, -0.25)), (0.45, tooth_outline(teeth, 0.40, 0.31, 0.25))])
    gear.rot("y", 90)
    gear.join(xcyl(0.20, -0.6, 2.2, segments=16), xcyl(0.425, 1.95, 2.86, segments=24, chamfer=0.03), xcyl(0.26, 2.8, 3.05, segments=16))
    ring = Solid.torus(0.42, 0.045, 24, 6).rot("y", 90).move(2.4, 0.0, 0.0)
    return gear.join(ring, material=1).move(0.0, y, z)


def speedo_retainer(L):
    """Pressed fork that hooks in the driven gear's shoulder."""
    y, z = L.speedo
    x = 2.74
    plate = xprism(fillet_polygon([(y - 0.52, z - 0.42), (y + 1.15, z - 0.36), (y + 1.15, z + 0.36), (y - 0.52, z + 0.42)], 0.2, 3), x + 0.12, x + 0.20)
    return plate.cut(xcyl(0.27, x, x + 0.5, y, z, 20), Solid.block(x, x + 0.5, y - 1.0, y, z - 0.27, z + 0.27), xcyl(0.15, x, x + 0.5, y + 0.82, z, 12)).join(Solid.block(x - 0.02, x + 0.16, y + 1.05, y + 1.15, z - 0.3, z + 0.3))


# --------------------------------------------------------------------------- build


def build(b, L):
    c0, c1, g = L.c0, L.c1, L.gasket_t
    b.part("trans.case.housing", housing(L), origin=(0.0, (c0 + c1) / 2.0, 0.0))
    size, length = DRAWN["bell_bolt"]
    b.fasteners("trans.case.housing.clutch_housing_bolt", "Transmission to bellhousing bolt", hardware.bolt(size, length), [((x, c0 + L.flange_t, z), (0.0, 1.0, 0.0)) for x, z in L.bell_bolts])
    at, out = fill_seat(L)
    b.part("trans.case.fill_plug", plug(1.06, 0.55, 0.62), at=at, aim=out)
    at, out = drain_seat(L)
    b.part("trans.case.drain_plug", plug(0.74, 0.5, 0.50, 0.5), at=at, aim=out)
    b.part("trans.case.tag", tag(L))

    b.part("trans.case.front_retainer", front_retainer(L), origin=(0.0, L.retainer_front, 0.0))
    size, length = DRAWN["retainer_bolt"]
    b.fasteners("trans.case.front_retainer.bolt", "Input bearing retainer bolt", hardware.bolt(size, length, "flange"), [((x, L.retainer_front - 0.06, z), (0.0, -1.0, 0.0)) for x, z in L.retainer_bolts])
    b.part("trans.case.front_retainer_gasket", retainer_gasket(L))
    b.part("trans.case.front_seal", bearings.seal(1.80, 1.21, 0.32), at=(0.0, L.retainer_front - 0.19, 0.0), aim=(0.0, 1.0, 0.0))

    b.part("trans.case.tailhousing", tailhousing(L), origin=(0.0, 22.0, 0.0))
    size, length = DRAWN["tail_bolt"]
    b.fasteners("trans.case.tailhousing.bolt", "Tailhousing bolt", hardware.bolt(size, length), [((x, c1 + g + L.tail_flange_t, z), (0.0, 1.0, 0.0)) for x, z in L.tail_bolts])
    b.part("trans.case.tailhousing_gasket", tail_gasket(L))
    end = L.tail_end
    b.part("trans.case.tail_bushing", ytube(0.862, L.slip_r + 0.004, end - 1.98, end - 0.87, segments=32, chamfer=0.02))
    b.part("trans.case.rear_seal", rear_seal(L))
    y, z = L.speedo
    b.part("trans.case.speedo_driven", speedo_driven(L), origin=(0.0, y, z), material=["plastic_natural", "rubber_black"])
    b.part("trans.case.speedo_retainer", speedo_retainer(L))
