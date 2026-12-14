"""Rear mount and the crossmember it stands on."""

from f150.shapes import ycyl, zprism
from f150.solid import Solid, obround

from . import hardware
from .layout import DRAWN

# The crossmember's top and bottom, out from the middle: (x, top z, bottom z)
T = 0.12  # sheet


def stations(L):
    top, low = L.ins_bottom, L.xm_bottom
    return [(0.0, top, low), (2.2, top, low), (3.3, top + 0.25, low + 0.12), (4.6, top + 0.40, low + 0.35), (6.4, top + 0.10, low + 0.10), (8.0, top - 0.85, low - 0.60), (9.2, top - 1.15, low - 0.75), (L.xm_half, top - 1.18, low - 0.77)]


HALF = 1.55  # front to rear, half-width
STUDS = (-1.0, 1.0)


def _loft(L, y, dz_top, dz_low):
    half = stations(L)
    full = [(-x, t, w) for x, t, w in reversed(half[1:])] + half
    return Solid.loft([[(x, L.mount_y - y, w + dz_low), (x, L.mount_y + y, w + dz_low), (x, L.mount_y + y, t + dz_top), (x, L.mount_y - y, t + dz_top)] for x, t, w in full])


def crossmember(L):
    """Two flanged rails joined by a web on top: an inverted channel with turned-out lips."""
    m = L.mount_y
    body = _loft(L, HALF, 0.0, 0.0)
    inside = _loft(L, HALF - T, -T, -2.0)
    inside.scale(1.02, 1.0, 1.0)
    body.cut(inside)
    half = stations(L)
    full = [(-x, t, w) for x, t, w in reversed(half[1:])] + half
    for s in (-1.0, 1.0):
        rings = []
        for x, _t, w in full:
            keep = 0.42 if abs(x) < 9.0 else 0.12
            a, c = m + s * (HALF - 0.02), m + s * (HALF + keep)
            rings.append([(x, min(a, c), w), (x, max(a, c), w), (x, max(a, c), w + T), (x, min(a, c), w + T)])
        body.join(Solid.loft(rings))
    top = L.ins_bottom
    cuts = [zprism(obround(0.5, 0.22, 6, (x, m)), top - 1.0, top + 1.0) for x in STUDS]
    cuts += [ycyl(0.24, m - 3.0, m + 3.0, s * L.xm_bolt_x, L.xm_bolt_z, 14) for s in (-1.0, 1.0)]
    # lightening holes in the web, each side of the mount
    cuts += [zprism(obround(1.2, 0.5, 6, (s * 5.4, m)), top - 1.0, top + 2.0) for s in (-1.0, 1.0)]
    return body.cut(*cuts)


def insulator(L):
    """Rubber block between two steel plates, with two studs down (slots: rubber, steel)."""
    m = L.mount_y
    z1, z0 = L.pad_z, L.ins_bottom
    rubber = Solid.stack([(z0 + 0.12, [(-1.45, m - 0.80), (1.45, m - 0.80), (1.45, m + 0.80), (-1.45, m + 0.80)]), ((z0 + z1) / 2.0, [(-1.28, m - 0.68), (1.28, m - 0.68), (1.28, m + 0.68), (-1.28, m + 0.68)]), (z1 - 0.12, [(-1.35, m - 0.80), (1.35, m - 0.80), (1.35, m + 0.80), (-1.35, m + 0.80)])])
    upper = Solid.block(-1.45, 1.45, m - 1.62, m + 1.62, z1 - 0.13, z1, chamfer=0.03)
    upper.cut(*[Solid.cyl(0.2, z1 - 0.5, z1 + 0.5, 12).move(0.0, m + s * 1.25, 0.0) for s in (-1.0, 1.0)])
    lower = Solid.block(-1.75, 1.75, m - 0.9, m + 0.9, z0, z0 + 0.13, chamfer=0.03)
    studs = [Solid.cyl(0.185, z0 - 0.75, z0 + 0.2, 14, chamfer=0.03).move(x, m, 0.0) for x in STUDS]
    return rubber.join(upper, lower, *studs, material=1)


def build(b, L):
    m = L.mount_y
    b.part("trans.support.crossmember", crossmember(L))
    size = DRAWN["crossmember_bolt"]
    grip = 2.0 * HALF
    plain, washered = hardware.through_bolt(size, grip), hardware.through_bolt(size, grip, 1.12)
    front = (0.0, -1.0, 0.0)
    b.fasteners("trans.support.crossmember.bolt", "Crossmember bolt", plain, [((L.xm_bolt_x, m - HALF, L.xm_bolt_z), front, plain), ((-L.xm_bolt_x, m - HALF, L.xm_bolt_z), front, washered)])
    b.part("trans.support.insulator", insulator(L), material=["rubber_black", "steel_stamped"])
    size, length = DRAWN["mount_bolt"]
    down = (0.0, 0.0, -1.0)
    b.fasteners("trans.support.insulator.bolt", "Mount to tailhousing bolt", hardware.bolt(size, length), [((0.0, m + s * 1.25, L.pad_z - 0.13), down) for s in (-1.0, 1.0)])
    nut = hardware.nut(DRAWN["mount_nut"], 1.0)
    b.fasteners("trans.support.insulator.nut", "Mount to crossmember nut", nut, [((x, m, L.ins_bottom - T), down) for x in STUDS])
