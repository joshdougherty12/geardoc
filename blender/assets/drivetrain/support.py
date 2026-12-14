"""Rear support: mount bracket under the adapter housing, insulator, crossmember, damper and the two gussets.

Ford's 1985-86 four-wheel-drive illustration names these parts; none of their dimensions was found.
The crossmember's ends reach into the frame rails (channels that open toward the middle of the truck)
and each gusset stands against the inside of a rail's web, so both meet the rails of the chassis model.
"""

from f150 import fasteners
from f150.shapes import xprism, yprism
from f150.solid import Solid

from . import np435_case
from .parts import band2d

# Sizes the sources do not print, drawn like this (see docs/VEHICLE_SPEC.md).
DRAWN = {
    "bracket_bolt": ("7/16", 1.0),
}

BRACKET_T = 0.19
RUBBER_H = 1.2
BEAM_W = 3.0  # crossmember, fore and aft
SHEET = 0.14


def build(b, L):
    sy = L.support_y
    z_plate = L.pad_z - BRACKET_T
    x_lh, x_rh = L.frame_x

    holes = [Solid.cyl(0.25, z_plate - 0.1, L.pad_z + 0.1, 10).move(x, y, 0.0) for x, y in np435_case.mount_bolt_points(L)]
    # cut first, then add the side flanges: a cut after a join would leave nothing
    plate = Solid.block(-2.4, 2.4, sy - 1.6, sy + 1.7, z_plate, L.pad_z).cut(*holes)
    for sx in (-1.0, 1.0):
        x0, x1 = sorted((sx * 2.4, sx * (2.4 - BRACKET_T)))
        plate.join(Solid.block(x0, x1, sy - 1.6, sy + 1.7, z_plate - 0.8, z_plate))
    b.part("trans.support.bracket", plate, origin=(0.0, sy, L.pad_z))
    bolt = fasteners.bolt_mesh(*DRAWN["bracket_bolt"], head="hex")
    b.fasteners("trans.support.bracket.bolt", "Rear mount bracket bolt", bolt, [((x, y, z_plate), (0.0, 0.0, -1.0)) for x, y in np435_case.mount_bolt_points(L)])

    z_rubber = z_plate - RUBBER_H
    rubber = Solid.rbox(2.6, 1.5, RUBBER_H, 0.25).move(0.0, sy - 0.15, z_rubber)
    foot = Solid.block(-1.7, 1.7, sy - 1.0, sy + 0.7, z_rubber - 0.12, z_rubber)
    b.part("trans.support.insulator", rubber.join(foot, material=1), origin=(0.0, sy - 0.15, z_plate), material=["rubber_black", "steel_stamped"])

    # Crossmember: a channel, open underneath, that drops in the middle to carry the mount.
    zc = z_rubber - 0.12  # top of the crossmember under the mount
    zr = L.xmember_end_z  # top of its ends, inside the frame rails
    if zr - L.xmember_h < L.frame_rail_z[0] + L.frame_rail_t - 1e-6 or zr > L.frame_rail_z[1] - L.frame_rail_t:
        raise ValueError("the rear support crossmember's ends do not fit inside the frame rails")
    h = L.xmember_h

    def beam(top_shift, width):
        path = [(x_rh, zr), (-4.8, zr), (-2.8, zc), (2.8, zc), (4.8, zr), (x_lh, zr)]
        return band2d([(x, z - h / 2.0 - top_shift) for x, z in path], width)

    outer = yprism(beam(0.0, h), sy - BEAM_W / 2.0, sy + BEAM_W / 2.0)
    outer.cut(yprism(beam(SHEET, h), sy - BEAM_W / 2.0 + SHEET, sy + BEAM_W / 2.0 - SHEET))
    b.part("trans.support.crossmember", outer, origin=(0.0, sy, zc))

    damper = Solid.block(-2.0, 2.0, sy - 1.0, sy + 1.0, zc - h - 0.55, zc - h, chamfer=0.06)
    b.part("trans.support.damper", damper, origin=(0.0, sy, zc - h))

    for name, sx, fh in (("lh", 1.0, x_lh), ("rh", -1.0, x_rh)):
        x0, x1 = sorted((fh, fh - sx * SHEET))
        top = min(zr + 4.6, L.frame_rail_z[1] - L.frame_rail_t - 0.04)  # it stops under the rail's upper flange
        web = xprism([(sy - 1.5, zr), (sy + 3.2, zr), (sy + 3.2, zr + 1.2), (sy + 0.6, top), (sy - 1.5, top)], x0, x1)
        f0, f1 = sorted((fh - sx * SHEET, fh - sx * 2.6))
        foot = Solid.block(f0, f1, sy - 1.5, sy + 3.2, zr, zr + SHEET)
        b.part(f"trans.support.gusset_{name}", web.join(foot), origin=(fh, sy, zr))
