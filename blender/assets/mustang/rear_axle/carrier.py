"""The third member: the ribbed iron carrier on the front of the housing, its gasket, washers, tag and filler plug."""

import math

from f150 import fasteners
from f150.shapes import bolt_circle, xcyl, ycyl, yprism, yrevolve
from f150.solid import Solid

from ...common import kit
from .shapes9 import xrev

TAU = math.tau

# Angles round the mounting flange, seen from in front with the car's left to the right, that the ribs run out to:
# halfway between the nuts. The left side is the smooth bulge over the ring gear; the filler plug is toward 180.
RIBS = (72.0, 108.0, 144.0, 216.0, 252.0, 288.0, 324.0)
# Outside of the casting between nose and flange: distance from the middle, and Y.
DOME = ((0.0, -3.95), (1.8, -3.85), (3.0, -3.60), (4.0, -3.20), (4.5, -2.80), (4.72, -2.40))
BULGE_R = 4.92
TAG_STUD, TAG_T = 1, 0.035


def _dome_y(r):
    for (r0, y0), (r1, y1) in zip(DOME, DOME[1:]):
        if r <= r1:
            return y0 + (y1 - y0) * (r - r0) / (r1 - r0)
    return DOME[-1][1]


def _rib(L, turn):
    """A web from the pinion nose out to the mounting flange, standing proud of the casting between."""
    a = math.radians(turn)
    tx, tz = 5.08 * math.cos(a), 5.08 * math.sin(a)
    dx, dz = tx - L.px, tz - L.pz
    reach = math.hypot(dx, dz)
    front = L.nose_y + 0.75
    top = [(2.0, front), (2.48, front)]
    start = 2.75
    for k in range(6):
        t = k / 5.0
        s = start + (reach - 0.12 - start) * t
        x, z = L.px + dx / reach * s, L.pz + dz / reach * s
        y = _dome_y(math.hypot(x, z)) - 0.42 * (1.0 - t) - 0.10
        top.append((s, max(y, front + (L.carrier_front - front) * t - 0.05) if t < 0.3 else y))
    top.append((reach, L.carrier_front - 0.02))
    outline = top + [(reach, L.carrier_front + 0.2), (2.0, L.carrier_front + 0.2)]
    rib = Solid.prism(outline, -0.14, 0.14)
    return rib.rot("y", -math.degrees(math.atan2(dz, dx))).move(L.px, 0.0, L.pz)


def carrier(L):
    fy, by = L.carrier_front, L.carrier_back
    px, pz = L.px, L.pz
    ny = L.nose_y
    outer = ycyl(L.body_r, fy, by, segments=48, chamfer=0.04)
    dome = yrevolve([(4.72, fy + 0.1)] + list(reversed(DOME)), segments=36)
    bulge = xrev([(3.2, -0.75), (4.40, -0.40), (BULGE_R, 0.25), (BULGE_R, 2.35), (4.40, 3.0), (3.2, 3.35)], 40).common(ycyl(4.72, -6.0, fy + 0.15, segments=36))
    nose = yrevolve([(2.32, fy + 0.1), (2.36, -4.2), (2.48, -5.1), (2.52, ny + 0.05), (2.47, ny)], px, pz, 32)
    parts = [dome, bulge, nose]
    for x, z in bolt_circle(5, L.ret_bolt_r, -90.0, (px, pz)):
        parts.append(ycyl(0.46, ny, -5.2, x, z, 14))
    parts += [_rib(L, a) for a in RIBS]
    qx, qz = L.plug
    parts.append(ycyl(0.62, L.plug_y, fy, qx, qz, 20, chamfer=0.05))
    outer.fuse(*parts)

    inner = [
        yrevolve([(4.45, by + 0.5), (4.45, -2.30), (4.25, -2.60), (3.8, -2.95), (2.9, -3.30), (1.7, -3.54), (0.0, -3.64)], segments=32),
        xrev([(3.0, -0.35), (4.25, -0.08), (4.64, 0.45), (4.64, 2.12), (4.25, 2.62), (2.9, 2.95)], 32).common(ycyl(4.45, -6.0, by + 0.5, segments=32)),
        yrevolve([(1.70, -1.5), (1.72, L.pilot["y"] - L.pilot["w"] / 2.0), (2.14, -4.28), (L.ret_barrel_r, -4.36), (L.ret_barrel_r, ny - 0.2)], px, pz, 32),
        ycyl(0.42, L.plug_y - 0.3, -2.6, qx, qz, 14),
    ]
    outer.cut(*inner)

    # Pedestals for the side bearings, and the pilot bearing's boss on its web.
    half = L.cap_w / 2.0
    lx, rx = L.cap_x["lh"], L.cap_x["rh"]
    ez = L.cap_bolt_z + 0.43
    pilot = L.pilot
    y_front, y_rear = pilot["y"] - pilot["w"] / 2.0, pilot["y"] + pilot["w"] / 2.0
    legs = [
        Solid.block(lx - half, lx + half, -2.5, 0.0, -ez, ez),
        Solid.block(rx - half, rx + half, -3.0, 0.0, -ez, ez),
        ycyl(1.17, y_front, y_rear + 0.06, px, pz, 24),
        Solid.block(px - 0.42, px + 0.42, -2.3, y_rear + 0.02, -4.75, pz - 0.9),
    ]
    inside = legs[0].fuse(*legs[1:])
    cup_r = L.side_brg["od"] / 2.0
    bores = [
        xcyl(cup_r, lx - 1.0, lx + half - 0.28, segments=32),
        xcyl(L.adj_od / 2.0, lx + half - 0.29, lx + 1.0, segments=32),
        xcyl(cup_r, rx - half + 0.28, rx + 1.0, segments=32),
        xcyl(L.adj_od / 2.0, rx - 1.0, rx - half + 0.29, segments=32),
        yrevolve([(1.66, y_front), (1.70, -1.9), (2.14, -4.28), (2.14, -5.0)], px, pz, 32),
        ycyl(pilot["od"] / 2.0, y_front - 0.2, y_rear + 0.3, px, pz, 24),
    ]
    for x in (lx, rx):
        for z in (-L.cap_bolt_z, L.cap_bolt_z):
            bores.append(ycyl(0.22, -1.6, 0.1, x, z, 10))
    inside.cut(*bores)
    # legs are clipped to what goes through the housing's bore
    inside.common(ycyl(L.bore_r - 0.06, -6.0, 1.0, segments=36))
    outer.join(inside)

    holes = [ycyl(0.215, -4.0, 0.0, x, z, 10) for x, z in L.stud_points()]
    holes += [ycyl(0.18, ny - 0.5, ny + 0.6, x, z, 8) for x, z in bolt_circle(5, L.ret_bolt_r, -90.0, (px, pz))]
    return outer.cut(*holes)


def build(b, L):
    b.part("raxle.carrier", carrier(L), origin=(0.0, L.carrier_back, 0.0))

    gasket = ycyl(L.body_r, L.carrier_back, L.face_y, segments=40)
    gasket.cut(ycyl(L.bore_r - 0.05, -5.0, 1.0, segments=40), *[ycyl(0.22, -4.0, 0.0, x, z, 8) for x, z in L.stud_points()])
    b.part("raxle.carrier_gasket", gasket)

    washers = None
    for x, z in L.stud_points():
        w = Solid.tube(0.36, 0.195, 0.0, L.washer_t, 12).rot("x", 90).move(x, L.carrier_front, z)
        washers = w if washers is None else washers.join(w)
    b.part("raxle.carrier_washers", washers)
    nut = fasteners.nut_mesh("3/8", finish="zinc_plated")
    b.fasteners("raxle.carrier.nut", "Carrier nut", nut, [((x, L.nut_seat_y - (TAG_T if i == TAG_STUD else 0.0), z), (0.0, -1.0, 0.0)) for i, (x, z) in enumerate(L.stud_points())])

    # the ratio tag, under the nut at one o'clock
    x, z = L.stud_points()[TAG_STUD]
    y = L.nut_seat_y
    tag = yprism([(x - 0.32, z - 0.30), (x + 0.32, z - 0.30), (x + 0.36, z + 0.2), (x + 0.75, z + 0.62), (x + 1.15, z + 0.95), (x + 0.80, z + 1.45), (x + 0.30, z + 0.95), (x - 0.22, z + 0.36)], y - TAG_T, y)
    tag.cut(ycyl(0.2, y - 1.0, y + 1.0, x, z, 12))
    b.part("raxle.ratio_tag", tag)

    qx, qz = L.plug
    plug = kit.plug_mesh_solid(0.82, 0.5, head_h=0.34, drive="square_socket")
    b.part("raxle.fill_plug", plug, at=(qx, L.plug_y, qz), aim=(0.0, -1.0, 0.0))
