"""The power steering pump on the left: teardrop reservoir, pulley, and the slotted plate it hangs on."""

import math

from f150 import fasteners
from f150.shapes import cyl_between, ycyl, yprism, yrevolve, ystack
from f150.solid import arc, lugs

from . import drive

NECK = (2.1, 0.0, 1.9)  # the filler's foot, from the shaft


def pump(L):
    """Round its own shaft (x = z = 0): pressed reservoir, filler neck and dipstick cap, ports at the rear."""
    f, e = L.ps_front, L.ps_rear
    r = L.ps_body_r
    nx, _ny, nz = NECK
    outline = lugs([(0.0, 0.0, r), (nx, nz, 1.05)], 0.5, 12)

    def at(scale):
        return [(x * scale + (1.0 - scale) * 0.4, z * scale + (1.0 - scale) * 0.4) for x, z in outline]

    can = ystack([(f, at(0.86)), (f + 0.16, at(0.96)), (f + 0.4, at(1.0)), (e - 0.9, at(1.0)), (e - 0.4, at(0.95)), (e - 0.12, at(0.84)), (e, at(0.7))])
    # the lip where the can's halves are crimped
    seam = ystack([(f + 1.1, at(1.0)), (f + 1.12, at(1.03)), (f + 1.24, at(1.03)), (f + 1.26, at(1.0))])
    yn = f + 2.2
    neck = cyl_between((nx, yn, nz + 0.6), (nx + 0.35, yn, nz + 2.35), 0.48, 18)
    nose = yrevolve([(0.95, f + 0.05), (0.95, f - 0.1), (0.55, f - 0.18), (0.0, f - 0.18), (0.0, f + 0.05)], segments=28)
    can.join(seam, neck, nose)
    cap = cyl_between((nx + 0.33, yn, nz + 2.3), (nx + 0.41, yn, nz + 2.68), 0.66, 20, chamfer=0.06)
    cap.join(cyl_between((nx + 0.4, yn, nz + 2.66), (nx + 0.44, yn, nz + 2.85), 0.22, 12))
    ports = ycyl(0.36, e - 0.1, e + 0.35, -0.55, 0.45, 6)
    ports.join(ycyl(0.2, e + 0.3, e + 0.7, -0.55, 0.45, 12), ycyl(0.3, e - 0.1, e + 0.75, 0.75, -0.6, 14))
    shaft = ycyl(0.33, L.line_ps - 0.62, f, 0.0, 0.0, 16)
    return can.join(ports, shaft, material=1).join(cap, material=2)


def pulley(L):
    r, y = L.ps_pulley_r, L.line_ps
    rear, front = y + 0.36, y - 0.36
    profile = [(0.34, y + 0.5), (0.72, y + 0.5), (0.8, y + 0.1), (r - 0.66, y + 0.1), (r - 0.54, rear), (r, rear)] + drive.groove(L, r, y)
    profile += [(r, front), (r - 0.54, front), (r - 0.6, y - 0.02), (0.8, y - 0.02), (0.72, y - 0.5), (0.34, y - 0.5)]
    disc = yrevolve(profile, segments=48, closed=True)
    disc.cut(*[ycyl(0.34, y - 0.3, y + 0.4, 1.4 * math.cos(a), 1.4 * math.sin(a), 14) for a in (math.tau * k / 5 for k in range(5))])
    return disc


def body_bolts(L):
    """Three bolts that hold the plate to the pump, and the one in the curved slot (x, z from the shaft)."""
    return [(1.72 * math.cos(math.radians(a)), 1.72 * math.sin(math.radians(a))) for a in (150.0, 270.0, 30.0)]


def slot_bolt(L):
    return (-2.75 * math.cos(math.radians(38.0)), 2.75 * math.sin(math.radians(38.0)))


def hanger_bolts(L):
    """Three bolts that hold the plate to the front lip of the compressor's bracket (engine frame x, z)."""
    z = L.bracket_top - 0.42
    return [(x, z) for x in L.ps_hanger_x]


def bracket(L):
    """Engine frame: pressed plate across the pump's front, up to the compressor bracket's lip."""
    px, pz = L.ps
    y1, y0 = L.ps_front, L.ps_front - L.ps_plate
    sx, sz = slot_bolt(L)
    cloud = [(px + x, pz + z, 0.45) for x, z in body_bolts(L)] + [(px + sx, pz + sz, 0.5)] + [(x, z, 0.4) for x, z in hanger_bolts(L)]
    plate = yprism(lugs(cloud, 0.45, 7), y0, y1)
    cuts = [ycyl(1.02, y0 - 0.2, y1 + 0.2, px, pz, 28)]
    cuts += [ycyl(0.19, y0 - 0.2, y1 + 0.2, px + x, pz + z, 10) for x, z in body_bolts(L)]
    cuts += [ycyl(0.19, y0 - 0.2, y1 + 0.2, x, z, 10) for x, z in hanger_bolts(L)]
    mid = 180.0 - 38.0
    slot = arc(2.94, mid - 13.0, mid + 13.0, 8, centre=(px, pz)) + arc(2.56, mid + 13.0, mid - 13.0, 8, centre=(px, pz))
    cuts.append(yprism(slot, y0 - 0.2, y1 + 0.2))
    plate.cut(*cuts)
    return plate


def build(b, L):
    px, pz = L.ps
    b.part("eng.acc.ps_bracket", bracket(L))
    solid = pump(L)
    sx, sz = slot_bolt(L)
    tab = yprism(lugs([(sx, sz, 0.42), (sx * 0.55, sz * 0.55, 0.6)], 0.4, 6), L.ps_front, L.ps_front + 0.22)
    solid.join(tab)
    b.part("eng.acc.ps_pump", solid.move(px, 0.0, pz), origin=(px, (L.ps_front + L.ps_rear) / 2.0, pz), material=["paint_satin_black", "steel_machined", "plastic_black"])
    ahead = (0.0, -1.0, 0.0)
    face = L.ps_front - L.ps_plate
    points = [(px + x, pz + z) for x, z in body_bolts(L)] + [(px + sx, pz + sz)] + hanger_bolts(L)
    b.fasteners("eng.acc.ps_pump.bolt", "Power steering pump bolt", fasteners.bolt_mesh("3/8", 0.75, head="washer"), [((x, face, z), ahead) for x, z in points])
    b.part("eng.acc.ps_pulley", pulley(L).move(px, 0.0, pz), origin=(px, L.line_ps, pz))
