"""Air cleaner. Drawn in the carburetor's frame, round the air horn's seat."""

import math

from mathutils import Matrix, Vector

from f150 import fasteners
from f150.shapes import cyl_between, hex_bar
from f150.solid import Solid, circle, fillet_path, rrect

from ..carburetor.shapes4 import screw_mesh
from .layout import build_carb

SEAL = 0.09
TUBE_AT = 9.7  # hot-air collar and the vacuum motor, out along the snorkel
MOTOR_AT = 8.5


def along(L, reach, across=0.0, z=0.0):
    """A point out along the snorkel, in the carburetor's frame."""
    a = math.radians(-90.0 - L.snorkel_deg)
    return Vector((reach * math.cos(a) + across * math.sin(a), L.air_y + reach * math.sin(a) - across * math.cos(a), z))


def snorkel_frame(L):
    """x out along the snorkel, y across it, z up."""
    a = math.radians(-90.0 - L.snorkel_deg)
    return Matrix.Translation((0.0, L.air_y, 0.0)) @ Matrix.Rotation(a, 4, "Z")


def seat(L):
    return L.carb.seat_z + SEAL


def round_(L, profile, segments=44):
    return Solid.revolve(profile, segments, closed=True).move(0.0, L.air_y, 0.0)


def nipple_at(L):
    """Breather hose's nipple on the left front of the body: its end, and the way it points."""
    a = math.radians(-42.0)
    out = Vector((math.cos(a), math.sin(a), 0.0))
    return Vector((0.0, L.air_y, 3.75)) + out * (L.air_r + 0.75), out


RISE = 0.55  # the floor inside the element stands this far above the seat: the pump lever rises under it


def tray(L):
    f, s, r, t = L.air_floor, seat(L), L.air_r - 0.05, 0.05
    inner = L.element_r[1] - 0.06
    top = L.lid_z - 0.27
    profile = [
        (2.4, s), (2.85, s), (3.25, s + RISE), (inner - 0.12, s + RISE), (inner - 0.04, s + RISE - 0.08), (inner, f + 0.1), (inner + 0.08, f), (r - 0.12, f), (r, f + 0.12), (r, top),
        (r - t, top), (r - t, f + 0.14), (r - 0.14, f + t), (inner + 0.1, f + t), (inner + t, f + 0.12), (inner + 0.01, s + RISE - 0.04), (inner - 0.09, s + RISE + t), (3.23, s + RISE + t), (2.83, s + t), (2.4, s + t),
    ]
    pan = round_(L, profile)
    w, h, _len = L.snorkel
    mouth = Solid.block(r - 1.2, r + 0.5, -w / 2.0 + 0.1, w / 2.0 - 0.1, f + 0.2, f + h - 0.1).transform(snorkel_frame(L))
    tip, out = nipple_at(L)
    pan.cut(mouth)
    pan.join(cyl_between(tuple(tip - out * 0.95), tuple(tip), 0.31, 16), cyl_between(tuple(tip - out * 0.2), tuple(tip - out * 0.08), 0.35, 16))
    return pan


def lid(L):
    r, z, t = L.air_r, L.lid_z, 0.05
    e = L.element_r[0] + 0.12
    low = L.air_floor + 0.05 + L.element_h + 0.02
    profile = [
        (0.0, z), (4.6, z - 0.03), (4.85, low + 0.02), (e, low), (e + 0.15, low + 0.1), (r - 0.18, low + 0.06), (r + 0.01, low - 0.06), (r + 0.01, low - 0.3),
        (r + 0.06, low - 0.3), (r + 0.06, low - 0.02), (r - 0.14, low + 0.12), (e + 0.1, low + 0.16), (e - 0.1, low + 0.07), (4.95, low + 0.08), (4.7, z + 0.02), (0.0, z + t),
    ]
    solid = Solid.revolve(profile, 44).move(0.0, L.air_y, 0.0)
    solid.cut(Solid.cyl(0.14, z - 0.2, z + 0.2, 12).move(0.0, L.carb.stud_at[0], 0.0))
    return solid


def element(L):
    z0 = L.air_floor + 0.05
    z1 = z0 + L.element_h
    ro, ri = L.element_r
    count = 48
    pleats = []
    for k in range(count * 2):
        a = math.pi * k / count
        rr = ro - 0.08 if k % 2 else ro - 0.22
        pleats.append((rr * math.cos(a), rr * math.sin(a)))
    paper = Solid.prism(pleats, z0 + 0.12, z1 - 0.12).cut(Solid.cyl(ri + 0.12, z0 - 1.0, z1 + 1.0, 40))
    for z in (z0, z1 - 0.14):
        paper.join(Solid.tube(ro, ri, z, z + 0.14, 44), material=1)
    return paper.move(0.0, L.air_y, 0.0)


def snorkel(L):
    w, h, length = L.snorkel
    f = L.air_floor
    r = L.air_r
    z0, z1 = f + 0.1, f + 0.1 + h - 0.1
    zm = (z0 + z1) / 2.0
    end = r + length
    sect = lambda x, ww, hh: [(x, a, zm + c) for a, c in rrect(ww, hh, 0.4, 4)]
    horn = Solid.loft([sect(r - 0.75, w, h - 0.1), sect(end - 0.6, w, h - 0.1), sect(end - 0.25, w + 0.1, h), sect(end, w + 0.4, h + 0.25)])
    hollow = Solid.loft([sect(r - 1.0, w - 0.12, h - 0.22), sect(end - 0.6, w - 0.12, h - 0.22), sect(end - 0.25, w - 0.02, h - 0.12), sect(end + 0.02, w + 0.28, h + 0.13)])
    # heat valve's door inside, down: cold air
    horn.cut(hollow)
    door = Solid.block(end - 2.3, end - 1.0, -w / 2.0 + 0.15, w / 2.0 - 0.15, z0 + 0.08, z0 + 0.13)
    collar = Solid.tube(0.98, 0.92, z0 - 0.45, z0 + 0.06, 24).move(TUBE_AT, 0.0, 0.0)
    ears = [Solid.block(r - 0.7, r - 0.28, s * (w / 2.0) + (0.0 if s > 0 else -0.5), s * (w / 2.0) + (0.5 if s > 0 else 0.0), zm - 0.3, zm + 0.3, chamfer=0.03) for s in (-1.0, 1.0)]
    return horn.join(door, collar, *ears).transform(snorkel_frame(L))


def motor(L):
    """Vacuum motor on top of the snorkel: a flat round can with a hose nipple."""
    z = L.air_floor + 0.1 + L.snorkel[1] - 0.1
    can = Solid.revolve([(0.0, z), (0.55, z), (0.6, z + 0.1), (0.95, z + 0.16), (1.0, z + 0.2), (1.0, z + 0.26), (0.9, z + 0.3), (0.7, z + 0.46), (0.0, z + 0.5)], 28).move(MOTOR_AT, 0.0, 0.0)
    can.join(Solid.pipe(fillet_path([(MOTOR_AT, 0.0, z + 0.3), (MOTOR_AT, 0.0, z + 0.62), (MOTOR_AT - 0.75, 0.0, z + 0.62)], 0.12, 3), 0.1, 8))
    return can.transform(snorkel_frame(L))


def motor_nipple(L):
    z = L.air_floor + 0.1 + L.snorkel[1] - 0.1
    return along(L, MOTOR_AT - 0.75, 0.0, z + 0.62)


def collar_end(L):
    """Bottom of the snorkel's hot-air collar."""
    return along(L, TUBE_AT, 0.0, L.air_floor - 0.35)


def ribbed(path, radius, pitch, segments=16):
    """Flexible tube: rings of alternating radius along a line."""
    pts = [Vector(p) for p in path]
    out, radii = [pts[0]], [radius]
    for a, b in zip(pts, pts[1:]):
        n = max(1, round((b - a).length / (pitch / 2.0)))
        for k in range(1, n + 1):
            out.append(a.lerp(b, k / n))
            radii.append(radius if len(out) % 2 else radius * 0.93)
    return Solid.pipe([tuple(p) for p in out], radius, segments, radii=radii)


def hot_tube(L):
    c = L.carb
    top, up = c.p(collar_end(L)), c.d(0.0, 0.0, 1.0)
    base = Vector((-12.0, -11.0, L.log[1] + 0.8))
    path = [tuple(base), (-12.0, -11.0, 8.0), (-12.0, -11.2, 11.6), (-11.0, -13.6, 13.6), (-9.0, -16.6, 14.1), tuple(top - up * 1.3), tuple(top + up * 0.25)]
    return ribbed(fillet_path(path, 1.6, 4), 0.94, 0.5)


def wing_nut():
    """Stamped wing nut, low enough to clear the hood."""

    def make():
        boss = Solid.cyl(0.26, 0.0, 0.3, 16, top_radius=0.2).cut(Solid.cyl(0.11, -0.1, 0.5, 10))
        for k in (1.0, -1.0):
            ear = Solid.prism([(0.16, 0.05), (0.55, 0.22), (0.6, 0.42), (0.45, 0.47), (0.18, 0.3)], -0.03, 0.03).rot("x", 90)
            boss.join(ear if k > 0 else ear.rot("z", 180))
        return boss

    from assets.common import kit

    return kit.custom_mesh(("induction_wing_nut",), "air_cleaner_wing_nut", make, "zinc_plated")


def build(b, L):
    f = L.air_floor
    build_carb(b, L, "eng.air.tray", tray(L))
    build_carb(b, L, "eng.air.cover", lid(L))
    build_carb(b, L, "eng.air.element", element(L), material=["gasket_paper", "rubber_black"])
    s = L.carb.seat_z
    build_carb(b, L, "eng.air.seal", Solid.tube(2.56, 2.42, s, s + SEAL, 40).move(0.0, L.air_y, 0.0))
    build_carb(b, L, "eng.air.snorkel", snorkel(L))
    build_carb(b, L, "eng.air.vacuum_motor", motor(L))
    b.part("eng.air.hot_tube", hot_tube(L))
    c = L.carb
    up = tuple(c.d(0.0, 0.0, 1.0))
    b.fasteners("eng.air.cover.nut", "Air cleaner wing nut", wing_nut(), [(tuple(c.p(0.0, c.stud_at[0], L.lid_z + 0.05)), up)])
    out = along(L, 1.0) - along(L, 0.0)
    w, h, _length = L.snorkel
    zm = f + 0.1 + (h - 0.1) / 2.0
    spots = [(tuple(c.p(along(L, L.air_r - 0.28, k * (w / 2.0 + 0.25), zm))), tuple(c.d(out))) for k in (-1.0, 1.0)]
    b.fasteners("eng.air.snorkel.screw", "Snorkel screw", fasteners.bolt_mesh("1/4", 0.6, head="flange", across_flats_in=0.375), spots)
