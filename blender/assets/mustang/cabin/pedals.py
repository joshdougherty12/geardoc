"""The three pedals and the bracket they hang from. A pedal's origin is on its pivot; pressing turns it negative about +X."""

import math

from mathutils import Vector

from f150 import shapes
from f150.solid import Solid, fillet_path, fillet_polygon, rrect

from ...common import kit
from . import forms
from .forms import bar

A, MID, C = 10.3, 13.3, 17.7  # the bracket's three plates, right to left


def _pad(centre, wide, tall, thick, lean, ribs):
    """A ribbed pad facing the driver, its face leaning back ``lean`` degrees from upright."""
    s = Solid.rbox(wide, tall, thick, 0.35, 0.12, 0.05, 3)
    for k in range(ribs):
        y = -tall / 2.0 + tall * (k + 0.5) / ribs
        s.join(Solid.block(-wide / 2.0 + 0.3, wide / 2.0 - 0.3, y - 0.09, y + 0.09, thick - 0.02, thick + 0.07, 0.03))
    normal = Vector((0.0, math.cos(math.radians(lean)), math.sin(math.radians(lean))))
    f = frame_at(centre, normal)
    return s.transform(f), normal


def frame_at(centre, normal):
    from .layout import frame

    u = Vector((-1.0, 0.0, 0.0))
    return frame(Vector(centre) - normal * 0.25, u, normal.cross(u))


def _hub(x0, x1, pivot, outer, inner):
    return shapes.xtube(outer, inner, x0, x1, pivot.y, pivot.z, 20)


def _support(B, L):
    x0, x1, y0, y1, z0, z1 = L.row("pedal_support")
    brake = Vector(L.row("brake_pivot"))
    clutch = Vector(L.row("clutch_pivot"))
    clamp = Vector(L.row("column_clamp"))
    side = fillet_polygon([(y0, 23.2), (22.6, 23.0), (25.2, 24.6), (28.5, 26.3), (y1, 26.5), (y1, 27.2), (30.0, 29.2), (24.0, z1), (y0, z1)], [0.2, 1.2, 0.8, 0.8, 0.1, 0.3, 1.5, 1.0, 0.1], 4)
    s = Solid()
    for x in (A, MID, C):
        s.join(shapes.xprism(side, x - 0.05, x + 0.05))
    # flanges on the firewall, roof, and the rear saddle over the column
    s.join(Solid.block(x0 - 0.2, x1 + 0.1, y0 + 0.02, y0 + 0.12, 25.8, z1 + 0.2))
    for x, left, right in ((A, 0.5, 0.5), (MID, 0.6, 0.05), (C, 0.5, 0.5)):
        s.join(Solid.block(x - right, x + left, y0 + 0.02, y0 + 0.1, 23.2, z1))
    s.join(Solid.block(A, C, y0, 24.2, z1 - 0.08, z1))
    s.join(Solid.loft([[(x, y, z) for x, y, z in ((A, yy, zz), (C, yy, zz), (C, yy, zz - 0.1), (A, yy, zz - 0.1))] for yy, zz in ((24.0, z1), (30.0, 29.2), (y1, 27.2))]))
    s.join(Solid.block(A, C, 31.4, y1, 26.42, 26.52))
    # studs the column clamps up to
    r = L.row("column_tube")[2] / 2.0 + 0.6
    for k in (1, -1):
        base = Vector((clamp.x, clamp.y, clamp.z)) - Vector((k * r, 0.0, 0.0))
        s.join(shapes.cyl_between(base - Vector((0.0, 0.0, 0.35)), (base.x, base.y - 0.1, 26.5), 0.16, 10))
    # top lug to the cowl, and the arms up to the cowl brace
    s.join(Solid.block(13.6, 15.2, 20.6, 22.4, z1 - 0.05, z1 + 0.14), Solid.block(13.2, 15.6, 20.2, 22.8, z1 + 0.1, z1 + 0.2))
    for x in (A, C):
        s.join(Solid.block(x - 0.6, x + 0.6, 29.6, 31.2, 29.0, 29.1), Solid.block(x - 0.05, x + 0.05, 29.6, 31.2, 28.4, 29.1))
    # the clutch bumper's ear
    s.join(Solid.block(16.2, C, 26.5, 26.6, 25.4, 27.6))
    # holes for the brake booster's four studs, which come through the firewall and this flange (80-chassis.md; the nuts are its)
    for x, z in ((11.1, 23.5), (14.5, 23.5), (14.5, 27.0), (11.1, 27.0)):
        s.cut(shapes.ycyl(0.24, y0 - 0.5, y0 + 0.6, x, z, 12))
    B.part("cabin.pedals.support", s)
    B.fasteners("cabin.pedals.support.cowl_screw", "Pedal support to cowl bracket screw", forms.hex_mesh(0.5, 0.22, 0.7, "zinc_plated", 0.36), [((14.4, 21.4, z1 + 0.2), (0, 0, 1))])
    B.fasteners("cabin.pedals.support.brace_screw", "Pedal support to cowl brace screw", forms.hex_mesh(0.5, 0.22, 0.6, "zinc_plated", 0.36), [((x, 30.4, 29.1), (0, 0, 1)) for x in (A, C)])
    B.fasteners("cabin.pedals.support.dash_screw", "Pedal support to firewall screw", forms.hex_mesh(0.375, 0.18, 0.5, "zinc_plated", 0.28), [((x, y0 + 0.12, z1 - 0.5), (0, 1, 0)) for x in (11.2, 17.2)])

    brace = Solid.loft([[(x, yy, zz), (x + 1.4, yy, zz), (x + 1.4, yy + 0.1, zz + 0.1), (x, yy + 0.1, zz + 0.1)] for x, yy, zz in ((14.6, 29.4, 29.5), (14.6, 31.6, 31.2), (14.6, 33.4, 33.9))])
    brace.join(Solid.block(14.4, 16.2, 28.2, 29.7, 29.45, 29.56), Solid.block(14.6, 16.0, 33.2, 34.3, 33.9, 34.0))
    B.part("cabin.pedals.brace", brace)
    B.fasteners("cabin.pedals.brace.screw", "Pedal support center brace screw", forms.hex_mesh(0.4375, 0.2, 0.5, "zinc_plated", 0.3), [((14.9, 28.9, 29.56), (0, 0, 1)), ((15.7, 28.9, 29.56), (0, 0, 1)), ((15.3, 33.9, 34.0), (0, 0, 1))])


def _brake(B, L):
    p = Vector(L.row("brake_pivot"))
    pin = Vector(L.row("brake_pin"))
    cx, cy, cz, wide, tall = L.row("brake_pad")
    path = fillet_path([(p.x, p.y - 0.15, p.z + 0.7), (p.x, p.y, p.z), (p.x - 0.05, pin.y - 0.1, pin.z), (11.25, 25.7, 21.6), (11.2, 26.7, 18.6), (cx - 0.1, 27.7, 16.4), (cx, 28.05, 15.1)], 1.2, 3)
    arm = bar(path, 0.3, [1.15 if v.z > 24.5 else 0.95 for v in path])
    arm.join(_hub(A + 0.12, MID - 0.14, p, 0.5, 0.36))
    arm.join(shapes.xcyl(0.2, p.x - 0.2, pin.x + 0.45, pin.y, pin.z, 14, 0.03))
    pad, normal = _pad((cx, cy, cz), wide, tall, 0.5, 32.0, 5)
    back = Solid.rbox(wide - 0.4, tall - 0.3, 0.12, 0.3, 0.0, 0.0, 3).transform(frame_at((cx, cy, cz), normal)).move(*(normal * -0.1))
    arm.join(back)
    B.part("cabin.pedals.brake", arm, origin=p)
    B.part("cabin.pedals.brake.pad", pad, origin=p)

    nut_x = MID + 0.32
    shaft = shapes.xcyl(0.24, A - 0.05, nut_x + 0.55, p.y, p.z, 16)
    shaft.join(shapes.xprism([(p.y + 0.45 * math.cos(a), p.z + 0.45 * math.sin(a)) for a in [math.radians(60 * k) for k in range(6)]], A - 0.36, A - 0.05))
    B.part("cabin.pedals.brake_shaft", shaft)
    B.fasteners("cabin.pedals.brake_shaft.nut", "Brake pedal shaft lock nut", forms.hex_mesh(0.75, 0.4, 0.0, "zinc_plated", 0.48), [((nut_x, p.y, p.z), (1, 0, 0))])
    B.part("cabin.pedals.brake_spacer", _hub(A + 0.06, MID - 0.06, p, 0.31, 0.24))
    B.part("cabin.pedals.brake_bushing_rh", _hub(A + 0.06, A + 0.55, p, 0.36, 0.31).join(_hub(A + 0.06, A + 0.12, p, 0.55, 0.31)))
    B.part("cabin.pedals.brake_bushing_lh", _hub(MID - 0.55, MID - 0.06, p, 0.36, 0.31).join(_hub(MID - 0.14, MID - 0.1, p, 0.55, 0.31)))
    B.part("cabin.pedals.wave_washer", _hub(MID - 0.1, MID - 0.055, p, 0.52, 0.32))

    # the plate the clutch's helper spring hooks to, on the left of the middle plate
    plate = shapes.xprism(fillet_polygon([(19.9, 27.4), (21.0, 28.5), (24.4, 27.1), (24.5, 24.9), (23.4, 24.6), (22.4, 26.0)], 0.4, 3), MID + 0.06, MID + 0.16)
    plate.join(Solid.block(MID + 0.06, MID + 2.4, 20.0, 20.1, 27.4, 28.2))
    B.part("cabin.pedals.assist_bracket", plate)
    B.fasteners("cabin.pedals.assist_bracket.bolt", "Assist spring bracket lower bolt", forms.hex_mesh(0.5, 0.22, 0.5, "zinc_plated", 0.34), [((MID + 0.16, 24.0, 25.0), (1, 0, 0))])


def _clutch(B, L):
    p = Vector(L.row("clutch_pivot"))
    pin = Vector(L.row("clutch_pin"))
    cx, cy, cz, wide, tall = L.row("clutch_pad")
    tail = (p.x, p.y + 0.55, p.z + 1.2)
    path = fillet_path([tail, (p.x, p.y, p.z), (p.x, pin.y, pin.z), (p.x + 0.1, 26.4, 20.5), (cx - 0.1, 27.6, 16.8), (cx, 28.05, 15.1)], 1.2, 3)
    arm = bar(path, 0.3, [1.1 if v.z > 25.5 else 0.95 for v in path])
    arm.join(shapes.xcyl(0.3, MID - 0.3, C + 0.35, p.y, p.z, 18, 0.04), _hub(p.x - 0.35, p.x + 0.35, p, 0.55, 0.28))
    arm.join(shapes.xcyl(0.18, p.x - 0.1, pin.x + 0.45, pin.y, pin.z, 14, 0.03))
    arm.join(shapes.xcyl(0.12, p.x - 0.75, p.x, tail[1] - 0.1, tail[2] - 0.15, 10))
    pad, normal = _pad((cx, cy, cz), wide, tall, 0.5, 32.0, 5)
    arm.join(Solid.rbox(wide - 0.4, tall - 0.3, 0.12, 0.3, 0.0, 0.0, 3).transform(frame_at((cx, cy, cz), normal)).move(*(normal * -0.1)))
    B.part("cabin.pedals.clutch", arm, origin=p)
    B.part("cabin.pedals.clutch.pad", pad, origin=p)
    for name, x, way in (("lh", C, 1), ("rh", MID, -1)):
        b = _hub(x - 0.1, x + 0.1, p, 0.4, 0.3).join(_hub(x + way * 0.1, x + way * 0.16, p, 0.55, 0.3), _hub(x - way * 0.1, x - way * 0.16, p, 0.5, 0.3))
        B.part(f"cabin.pedals.clutch_bushing_{name}", b)

    def clip():
        s = Solid.tube(0.46, 0.28, 0.0, 0.07, 18)
        s.join(Solid.block(0.3, 0.75, -0.16, 0.16, 0.0, 0.07))
        return s

    B.fasteners("cabin.pedals.clutch.clip", "Clutch pedal shaft clip", kit.custom_mesh(("cabin_shaft_clip",), "cabin_shaft_clip", clip, "steel_black_oxide"), [((C + 0.17, p.y, p.z), (1, 0, 0))])
    hook = (p.x - 0.6, tail[1] - 0.1, tail[2] - 0.15)
    B.part("cabin.pedals.assist_spring", kit.extension_spring((hook[0], 20.05, 27.85), hook, 0.32, 0.06, 11, 0.5, 8))
    bump = shapes.ycyl(0.42, 25.95, 26.5, p.x + 0.1, 26.0, 18, 0.1)
    B.part("cabin.pedals.clutch_bumper", bump)


def _gas(B, L):
    p = Vector(L.row("gas_pivot"))
    cx, cy, cz, wide, tall = L.row("gas_pad")
    top = (p.x, 20.2, 28.5)
    path = fillet_path([top, (p.x, 20.35, 24.0), (p.x, p.y, p.z), (p.x + 0.4, 22.6, 17.8), (p.x + 1.2, 24.6, 16.0), (cx, cy - 0.5, cz - 0.1)], 1.0, 3)
    arm = Solid.pipe(path, 0.19, 10)
    arm.join(_hub(p.x - 0.55, p.x + 0.55, p, 0.36, 0.15))
    arm.join(Solid.sphere(0.27, 12, 8).move(*top))
    normal = Vector((0.0, math.cos(math.radians(42)), math.sin(math.radians(42))))
    f = frame_at((cx, cy, cz), normal)
    arm.join(shapes.xcyl(0.16, cx - 0.7, cx + 0.7, cy - 0.45, cz - 0.1, 10))
    B.part("cabin.pedals.gas", arm, origin=p)
    pad = Solid.rbox(wide, tall, 0.4, 0.4, 0.14, 0.08, 4)
    for k in range(7):
        y = -tall / 2.0 + 0.5 + (tall - 1.0) * k / 6.0
        pad.join(Solid.block(-wide / 2.0 + 0.35, wide / 2.0 - 0.35, y - 0.1, y + 0.1, 0.36, 0.46, 0.03))
    B.part("cabin.pedals.gas.pad", pad.transform(f), origin=p)

    wall = L.row("firewall")[0]
    mount = shapes.yprism(rrect(3.4, 3.0, 0.4, 3, (p.x, p.z)), wall - 0.02, wall + 0.08)
    for side in (1, -1):
        x = p.x + side * 0.66
        mount.join(shapes.xprism(fillet_polygon([(wall, p.z - 0.7), (p.y + 0.3, p.z - 0.4), (p.y + 0.3, p.z + 0.4), (wall, p.z + 0.7)], 0.25, 3), x - 0.05, x + 0.05))
    mount.join(shapes.xcyl(0.14, p.x - 0.8, p.x + 0.8, p.y, p.z, 12))
    B.part("cabin.pedals.gas_bracket", mount)
    spots = [(p.x - 1.3, p.z + 1.0), (p.x + 1.3, p.z + 1.0), (p.x, p.z - 1.2)]
    B.fasteners("cabin.pedals.gas_bracket.screw", "Gas pedal mount screw", forms.hex_mesh(0.4375, 0.2, 0.5, "zinc_plated", 0.3), [((x, wall + 0.08, z), (0, 1, 0)) for x, z in spots])


def build(B, L):
    _support(B, L)
    _brake(B, L)
    _clutch(B, L)
    _gas(B, L)
