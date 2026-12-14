"""Round air cleaner on the carburetor: tray, element, cover, snorkel, brace and the crankcase breather.

Built in the carburetor's frame (see carburetor.py). The round housing with a
wing nut is the 1982-86 design; which housing this truck has is an open item,
and every proportion here is an estimate.
"""

from mathutils import Vector

from f150 import fasteners
from f150.shapes import cyl_between, gear_outline, zprism
from f150.solid import Solid, fillet_path

from .carburetor import HORN_TOP, SHOULDER_Z
from .layout import DRAWN

FLOOR_Z = SHOULDER_Z + 0.08  # underside of the tray, on top of its seal
WALL_R = 6.78
LID_Z = 6.78  # where the wing nut bears, in the dished centre of the cover
SNORKEL = Vector((-0.42, -0.907, 0.0))  # forward and outboard
BREATHER = Vector((0.512, -0.859, 0.0))  # toward the oil filler cap


def tray():
    z = FLOOR_Z
    profile = [(1.20, z), (6.70, z), (WALL_R, z + 0.09), (WALL_R, 6.60), (6.90, 6.60), (6.90, 6.66), (6.72, 6.66), (6.72, z + 0.11), (6.66, z + 0.06), (1.26, z + 0.06), (1.26, z + 0.19), (1.20, z + 0.19)]
    return Solid.revolve(profile, 64, closed=True)


def element():
    pleats = zprism(gear_outline(84, 6.18, 0.11, 0.11), FLOOR_Z + 0.20, 6.48)
    pleats.cut(Solid.cyl(5.25, FLOOR_Z, 6.7, 48))
    ends = [Solid.tube(6.32, 5.20, FLOOR_Z + 0.08, FLOOR_Z + 0.22, 48), Solid.tube(6.32, 5.20, 6.46, 6.60, 48)]
    return pleats.join(*ends)


def cover():
    profile = [(0.16, LID_Z), (0.9, LID_Z), (2.0, 6.92), (5.8, 6.92), (6.85, 6.74), (6.98, 6.62), (6.98, 6.52), (6.90, 6.52), (6.90, 6.62), (6.80, 6.68), (5.8, 6.85), (2.0, 6.85), (0.9, LID_Z - 0.07), (0.16, LID_Z - 0.07)]
    return Solid.revolve(profile, 64, closed=True)


def snorkel():
    z = 5.55
    points = [SNORKEL * 6.45 + Vector((0.0, 0.0, z)), SNORKEL * 10.0 + Vector((0.0, 0.0, z - 0.05)), SNORKEL * 13.4 + Vector((0.0, 0.0, z - 0.20))]
    duct = Solid.pipe([tuple(p) for p in points], 0.95, 20, radii=[0.95, 0.95, 1.05])
    end = points[-1]
    tangent = (points[-1] - points[-2]).normalized()
    duct.cut(cyl_between(tuple(end - tangent * 0.9), tuple(end + tangent * 0.2), 0.90, 18))
    return duct


def brace(L):
    """Strap from the underside of the tray down to the head's manifold-side ledge."""
    bx, _by, bz = L.carb_base
    x0 = L.head_right + 0.05 - bx
    z_foot = L.head_ledge - bz
    foot = Solid.block(x0, x0 + 0.75, 1.0, 1.7, z_foot, z_foot + 0.08)
    riser = Solid.block(x0, x0 + 0.07, 1.0, 1.7, z_foot, FLOOR_Z)
    tab = Solid.block(x0 - 0.65, x0 + 0.07, 1.0, 1.7, FLOOR_Z - 0.07, FLOOR_Z)
    return foot.join(riser, tab)


def breather():
    z = 5.55
    # A pack in the tray wall: inside, it stops short of the element; outside, the hose nipple.
    body = cyl_between(tuple(BREATHER * 6.40 + Vector((0.0, 0.0, z))), tuple(BREATHER * 7.10 + Vector((0.0, 0.0, z))), 0.62, 20)
    nipple = cyl_between(tuple(BREATHER * 7.06 + Vector((0.0, 0.0, z))), tuple(BREATHER * 7.80 + Vector((0.0, 0.0, z))), 0.31, 14)
    return body.join(nipple)


def inlet_hose(L):
    """From the oil filler cap's nipple up to the breather on the tray."""
    bx, by, bz = L.carb_base
    base = Vector((bx, by, bz))
    cap = Vector(((L.cover_x0 + L.cover_x1) / 2.0, L.oil_cap_y, L.cover_top + 0.16 + 0.45))
    axis = Vector((-1.45, 0.25, 0.0)).normalized()  # the cap's nipple, as head.py draws it
    tip = cap + axis * 1.47
    z = 5.55
    points = [tip - axis * 0.55, tip + axis * 1.0, base + BREATHER * 9.55 + Vector((0.0, 0.0, z - 1.3)), base + BREATHER * 8.55 + Vector((0.0, 0.0, z)), base + BREATHER * 7.50 + Vector((0.0, 0.0, z))]
    path = fillet_path([tuple(p) for p in points], 0.9, 6)
    return Solid.pipe(path, 0.42, 14)


def build(b, L):
    bx, by, bz = L.carb_base

    def put(solid):
        return solid.move(bx, by, bz)

    b.part("eng.air_cleaner.cover", put(cover()))
    b.fasteners(
        "eng.air_cleaner.cover.nut",
        "Air cleaner wing nut",
        fasteners.wing_nut_mesh(DRAWN["air_cleaner_stud"]),
        [((bx, by, bz + LID_Z), (0.0, 0.0, 1.0))],
    )
    b.part("eng.air_cleaner.element", put(element()))
    b.part("eng.air_cleaner.inlet_hose", inlet_hose(L))
    b.part("eng.air_cleaner.breather", put(breather()))
    b.part("eng.air_cleaner.snorkel", put(snorkel()))
    b.part("eng.air_cleaner.brace", put(brace(L)))
    b.part("eng.air_cleaner.tray", put(tray()))
    b.part("eng.air_cleaner.seal", put(Solid.tube(1.50, 1.17, SHOULDER_Z, FLOOR_Z, 32)))
    assert HORN_TOP + 2.35 > LID_Z, "the air cleaner stud must reach through the cover"
