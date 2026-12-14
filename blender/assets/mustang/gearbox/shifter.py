"""The floor shifter on the tailhousing's left side: bracket, cross-shaft, selector levers, rods, shift lever."""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import cyl_between, xcyl, xprism, xtube, ycyl
from f150.solid import Solid, fillet_path, fillet_polygon, lugs, obround

from ...common import kit
from . import hardware
from .layout import DRAWN
from .shapes import polygon_x

BRACKET_X = (2.15, 2.29)
SPACERS = [(-1.15, 0.45), (1.15, 0.45)]  # from the cross-shaft, (y, z): carry the neutral plate and the retainer
SHAFT_X = (1.80, 4.30)  # its left end is held in the trunnion's right cheek
TRUNNION_X = 1.55
T_HANDLE = 2.2  # knob to T-handle, down the lever: room under the knob's nut to lift it
ROD_END_T = 0.13


def bracket(L):
    """Pressed plate on the three bosses, reaching back and up to the cross-shaft."""
    py, pz = L.pivot
    x0, x1 = BRACKET_X
    (y1, z1), (y2, z2), (y3, z3) = L.bosses
    outline = [(y1 - 0.62, z1 - 0.55), (y1 - 0.62, z1 + 0.45), (y1 + 0.1, z1 + 0.62), (y2 - 0.9, z2 + 0.55), (py - 1.75, pz + 0.55), (py - 1.45, pz + 0.88), (py + 1.5, pz + 0.88), (py + 1.65, pz + 0.2), (py + 0.75, pz - 0.75), (y2 + 1.05, z2 - 0.1), (y3 + 0.62, z3 + 0.2), (y3 + 0.5, z3 - 0.6), (y3 - 0.5, z3 - 0.6), (y3 - 0.7, z3 + 0.25), (y2 - 0.85, z2 - 0.5)]
    plate = polygon_x(fillet_polygon(outline, 0.35, 4), x0, x1)
    # turned-out flange along the top, and a stiffening bead
    top = [(y1 + 0.1, z1 + 0.62), (y2 - 0.9, z2 + 0.55), (py - 1.75, pz + 0.55), (py - 1.45, pz + 0.88)]
    strip = []
    for (a0, b0), (a1, b1) in zip(top, top[1:]):
        n = Vector((0.0, -(b1 - b0), a1 - a0)).normalized()
        strip.append(Solid.loft([[(x, y, z), (x, y - n.y * 0.12, z - n.z * 0.12), (xx, y - n.y * 0.12, z - n.z * 0.12), (xx, y, z)] for (y, z), x, xx in (((a0, b0), x0, x1 + 0.42), ((a1, b1), x0, x1 + 0.42))]))
    bush = xcyl(0.52, x0 - 0.08, x1 + 0.16, py, pz, 28, chamfer=0.03)
    posts = [xcyl(0.19, x1 - 0.02, L.selector_x["plate"][0], py + dy, pz + dz, 14) for dy, dz in SPACERS]
    plate.fuse(bush, *posts, *strip)
    cuts = [xcyl(0.345, 1.5, 3.0, py, pz, 24)]
    cuts += [xcyl(0.2, 1.8, 2.8, y, z, 14) for y, z in L.bosses]
    cuts.append(Solid.block(1.8, 2.5, py - 0.62, py + 0.62, pz + 0.56, pz + 1.3))  # the tongue's way through
    cuts.append(xprism(obround(1.0, 0.3, 6, ((y1 + y2) / 2.0 - 0.3, z1 + 0.05)), 1.8, 2.8))
    return plate.cut(*cuts)


def brace(L):
    """Thin rod from the bracket's front corner up to its front post, its ends flattened against the plate."""
    py, pz = L.pivot
    x = BRACKET_X[1]
    a = (L.bosses[0][0] + 0.62, L.bosses[0][1] + 0.02)
    c = (py + SPACERS[0][0] - 0.05, pz + SPACERS[0][1] - 0.38)
    path = fillet_path([(x + 0.09, *a), (x + 0.30, a[0] + 0.5, a[1] + 0.02), (x + 0.30, c[0] - 0.45, c[1] - 0.35), (x + 0.09, *c)], 0.3, 4)
    rod_ = Solid.pipe(path, 0.085, 8)
    for y, z in (a, c):
        rod_.join(xcyl(0.2, x, x + 0.11, y, z, 14))
    return rod_


def backup_bracket(L):
    """Little angle bracket that holds the back-up lamp switch beside the reverse lever."""
    py, pz = L.pivot
    x = BRACKET_X[1]
    foot = polygon_x(fillet_polygon([(py + 0.95, pz - 0.2), (py + 1.5, pz - 0.2), (py + 2.1, pz - 1.1), (py + 2.1, pz - 1.75), (py + 1.5, pz - 1.75), (py + 1.2, pz - 1.0)], 0.15, 2), x + 0.005, x + 0.09)
    lip = Solid.block(x, x + 0.75, py + 2.01, py + 2.1, pz - 1.75, pz - 1.1, chamfer=0.03)
    lip.cut(ycyl(0.17, py + 1.0, py + 3.0, x + 0.42, pz - 1.42, 12))
    return foot.join(lip)


# --------------------------------------------------------------------------- cross-shaft and selectors


def selector_shaft(L):
    py, pz = L.pivot
    bar = xcyl(0.335, SHAFT_X[0], SHAFT_X[1], py, pz, 24, chamfer=0.03)
    bar.cut(xtube(0.5, 0.29, SHAFT_X[1] - 0.14, SHAFT_X[1] - 0.06, py, pz, 24))
    return bar


def selector(L, kind):
    """Selector lever: an eye on the cross-shaft, the arm hanging from it and stepping out to its rod's plane."""
    py, pz = L.pivot
    x0, x1 = L.selector_x[kind]
    end_x1 = L.rod_rear_x[kind] - ROD_END_T / 2.0
    t = x1 - x0
    sy, sz = L.stud[kind]
    drop = math.hypot(sy - py, sz - pz)
    lean = math.degrees(math.atan2(sy - py, pz - sz))
    eye = xcyl(0.62, x0, x1, 0.0, 0.0, 28)
    step_top, step_low = -0.95, -1.35
    half = [(0.0, 0.46), (step_top, 0.40), (step_low, 0.36), (-drop, 0.30)]
    shift = [0.0, 0.0, end_x1 - x1, end_x1 - x1]
    rings = []
    for (z, w), s in zip(half, shift):
        rings.append([(x0 + s, -w, z), (x1 + s, -w, z), (x1 + s, w, z), (x0 + s, w, z)])
    arm = Solid.loft(rings)
    foot = xcyl(0.36, end_x1 - t, end_x1, 0.0, -drop, 20)
    eye.fuse(arm, foot)
    # the slotted ear the shift lever's tongue picks up
    ear = polygon_x([(-0.42, 0.3), (-0.42, 0.92), (-0.17, 0.92), (-0.17, 0.62), (0.17, 0.62), (0.17, 0.92), (0.42, 0.92), (0.42, 0.3)], x0, x1)
    eye.fuse(ear)
    eye.cut(xcyl(0.342, 0.0, 6.0, segments=24), xcyl(0.16, end_x1 - 0.4, end_x1 + 0.2, 0.0, -drop, 12))
    return eye.rot("x", lean).move(0.0, py, pz)


def neutral_plate(L):
    py, pz = L.pivot
    x0, x1 = L.selector_x["plate"]
    plate = polygon_x(lugs([(py + dy, pz + dz, 0.32) for dy, dz in SPACERS] + [(py, pz, 0.62)], 0.3, 6), x0, x1)
    cuts = [xcyl(0.37, 2.0, 4.5, py, pz, 24), xprism([(py - 0.16, pz + 0.3), (py + 0.16, pz + 0.3), (py + 0.16, pz + 0.95), (py - 0.16, pz + 0.95)], 2.0, 4.5)]
    cuts += [xcyl(0.14, 2.0, 4.5, py + dy, pz + dz, 10) for dy, dz in SPACERS]
    return plate.cut(*cuts)


def selector_retainer(L):
    """Cover outside the levers, held off the neutral plate by its two drawn feet."""
    py, pz = L.pivot
    x0 = L.selector_x["34"][1] + 0.05
    plate = polygon_x(lugs([(py + dy, pz + dz, 0.30) for dy, dz in SPACERS] + [(py, pz, 0.55)], 0.3, 6), x0, x0 + 0.08)
    feet = [xcyl(0.20, L.selector_x["plate"][1], x0 + 0.04, py + dy, pz + dz, 14) for dy, dz in SPACERS]
    plate.fuse(*feet)
    cuts = [xcyl(0.37, 2.0, 4.5, py, pz, 24)] + [xcyl(0.13, 2.0, 4.5, py + dy, pz + dz, 10) for dy, dz in SPACERS]
    cuts.append(xprism([(py - 0.3, pz + 0.45), (py + 0.3, pz + 0.45), (py + 0.3, pz + 1.2), (py - 0.3, pz + 1.2)], 2.0, 4.5))
    return plate.cut(*cuts)


# --------------------------------------------------------------------------- rods


def rod_path(L, kind):
    """Centre line from the pin's inner end to the flat at the shifter."""
    (fy, fz), (sy, sz) = L.lever_pin[kind], L.stud[kind]
    xf, xr = L.rod_front_x[kind], L.rod_rear_x[kind]
    pin = (L.lever_x - 0.42, fy, fz)
    if kind == "34":  # arched over the 1-2 lever's pin
        mid = [(xf, fy + 1.3, fz + 0.70), (xf - 0.35, fy + 2.9, fz + 0.95), (xf - 0.60, fy + 5.2, fz + 1.15), (xf - 0.60, fy + 8.0, fz + 0.55), (xf - 0.65, fy + 11.0, fz - 0.30)]  # high over it in third gear, and in under the tunnel's slope
    elif kind == "12":
        mid = []
    else:  # low along the side, then cranked up
        mid = [(xf - 0.1, fy + 2.0, fz - 0.05), (xf - 0.9, sy - 5.6, fz + 0.15), (xr + 0.35, sy - 3.4, sz - 0.5)]
    last = (xr, sy - 1.5, sz) if kind != "12" else (xr, sy - 1.5, sz + (fz - sz) * 0.12)
    return [pin, (xf, fy, fz)] + mid + [last, (xr, sy - 0.45, sz)]


def rod(L, kind):
    sy, sz = L.stud[kind]
    xr = L.rod_rear_x[kind]
    bar = Solid.pipe(fillet_path(rod_path(L, kind), 0.55, 5), L.rod_r, 12)
    t = ROD_END_T
    flat = xprism(obround(1.05, 0.33, 6, (sy, sz)), xr - t / 2.0, xr + t / 2.0)
    blend = Solid.loft([[(xr + a * 0.16, sy - 1.0, sz + c * 0.16) for a, c in ((-1, -1), (1, -1), (1, 1), (-1, 1))], [(xr + a * t / 2.0, sy - 0.45, sz + c * 0.30) for a, c in ((-1, -1), (1, -1), (1, 1), (-1, 1))]])
    flat.cut(xprism(obround(0.5, 0.17, 6, (sy, sz)), xr - 1.0, xr + 1.0))
    return bar.join(flat, blend)


def rod_clip(L, kind):
    """Flat washer, wave washer and hairpin on the pin's inner end, behind the lever."""
    fy, fz = L.lever_pin[kind]
    x = L.lever_x - 0.13
    solid = xtube(0.34, L.rod_r, x - 0.05, x - 0.0, fy, fz, 18)
    solid.join(xtube(0.31, L.rod_r, x - 0.10, x - 0.065, fy, fz, 18))
    wire = [(x - 0.15, fy - 0.55, fz + 0.12), (x - 0.15, fy - 0.1, fz + 0.2), (x - 0.15, fy + 0.35, fz + 0.12), (x - 0.15, fy + 0.5, fz), (x - 0.15, fy + 0.35, fz - 0.1), (x - 0.15, fy - 0.5, fz - 0.02)]
    return solid.join(Solid.pipe(wire, 0.035, 6))


def rod_stud(L, kind):
    sy, sz = L.stud[kind]
    xr = L.rod_rear_x[kind]
    inner = xr - ROD_END_T / 2.0
    t = L.selector_x[kind][1] - L.selector_x[kind][0]
    return xcyl(0.155, inner - t - 0.03, xr + ROD_END_T / 2.0 + 0.36, sy, sz, 14, chamfer=0.02).join(xcyl(0.24, inner - t - 0.06, inner - t, sy, sz, 16))


# --------------------------------------------------------------------------- lever, handle, knob


def lever_path(L):
    """Off the top of the handle, back, then up to the knob."""
    hx = L.handle_x
    y, z = L.up_handle(L.handle_bolts[1] + 0.30)
    return [(hx + 0.02, y, z), (hx - 0.38, y + 2.35, z + 2.25), L.knob]


def upper_direction(L):
    path = lever_path(L)
    return (Vector(path[2]) - Vector(path[1])).normalized()


def up_prism(L, outline, x0, x1):
    """Plate whose outline is given as (behind the handle's line, up it)."""
    return polygon_x([L.up_handle(along, back) for back, along in outline], x0, x1)


def shift_lever(L):
    """The lever, bolted to its own plate: the plate hangs on the trunnion's pin, and carries the lockout plunger's guide."""
    face = L.handle_x - 0.12
    x0, x1 = face, face + 0.20
    d0, d1 = L.handle_bolts[0] - 0.45, L.handle_bolts[1] + 0.42
    foot = up_prism(L, fillet_polygon([(-0.42, d0), (0.42, d0), (0.46, d1 - 0.5), (0.75, d1), (-0.05, d1), (-0.42, d1 - 0.4)], 0.2, 3), x0, x1)
    top = L.handle_bolts[1] + 0.40
    plate = up_prism(L, fillet_polygon([(-0.40, -0.36), (0.40, -0.36), (0.42, top), (-0.42, top)], [0.3, 0.3, 0.3, 0.3], 4), face - 0.18, face)
    ear = up_prism(L, fillet_polygon([(-0.41, 0.95), (0.11, 0.95), (0.11, 1.35), (-0.41, 1.35)], 0.08, 2), face - 0.60, face - 0.175)  # the plunger's guide, on the plate's inboard face
    foot.fuse(plate, ear)
    foot.cut(*[xcyl(0.17, 1.0, 4.0, *L.up_handle(d), 14) for d in L.handle_bolts])
    foot.cut(ycyl(0.13, L.pivot[0] - 1.0, L.pivot[0] + 1.0, TRUNNION_X, L.pivot[1], 14), Solid.cyl(0.11, -1.2, 0.4, 12).aim(handle_up(L), plunger_top(L)))
    path = [Vector(p) for p in lever_path(L)]
    start = path[0] + Vector((-0.02, -0.15, -0.25))
    line = fillet_path([start, path[1], path[2] - upper_direction(L) * 0.2], 1.6, 8)
    count = len(line)
    radii = [0.30 - 0.10 * min(1.0, i / (count * 0.6)) for i in range(count)]
    return foot.join(Solid.pipe(line, 0.2, 14, radii=radii))


def knob(L):
    """Round wood-look knob with the pattern inlaid on top (slots: wood, black, white)."""
    u = upper_direction(L)
    ball = Solid.revolve([(0.0, -0.66), (0.30, -0.64), (0.42, -0.60), (0.80, -0.32), (0.95, 0.0), (0.92, 0.28), (0.78, 0.56), (0.62, 0.70), (0.0, 0.70)], 32)
    disc = Solid.cyl(0.60, 0.69, 0.735, 28)
    ball.join(disc, material=1)
    marks = []
    # three slots side by side joined by one across: 1 and 3 ahead, R, 2 and 4 behind; R is farthest left (+X)
    for x, y0, y1 in ((0.26, 0.0, 0.26), (0.0, -0.26, 0.26), (-0.26, -0.26, 0.26)):
        marks.append(Solid.block(x - 0.022, x + 0.022, y0, y1, 0.73, 0.75))
    marks.append(Solid.block(-0.26, 0.26, -0.022, 0.022, 0.73, 0.75))
    ball.join(*marks, material=2)
    return ball.aim(u, L.knob)


def t_handle(L):
    u = upper_direction(L)
    at = Vector(L.knob) - u * T_HANDLE
    sleeve = Solid.tube(0.36, 0.22, -0.42, 0.32, 24, chamfer=0.03).aim(u, at)
    half = 1.3
    bar = xcyl(0.17, at.x - half, at.x + half, at.y, at.z, 14, chamfer=0.06)
    ends = [Solid.sphere(0.21, 12, 8).move(at.x + s * half, at.y, at.z) for s in (-1.0, 1.0)]
    bar.cut(cyl_between(at - u, at + u, 0.22, 20))
    return sleeve.join(bar, *ends)


def lockout_rod(L):
    """From the T-handle down the lever's inboard side to the plunger: beside the lever it adds nothing to what the console's opening has to clear fore and aft."""
    u = upper_direction(L)
    path = [Vector(p) for p in lever_path(L)]
    side = Vector((-1.0, 0.0, 0.0))
    along = (path[1] - path[0]).normalized()
    top = Vector(L.knob) - u * (T_HANDLE + 0.35) + side * 0.30
    above = Vector((plunger_top(L).x, *L.up_handle(L.handle_bolts[1] + 0.9, -0.15)))  # over the foot, straight above the plunger
    line = [top, path[1] + side * 0.40 + u * 0.4, path[1] + side * 0.48 - along * 0.4, above, plunger_top(L)]
    return Solid.pipe(fillet_path(line, 0.45, 5), 0.085, 8)


def plunger_top(L):
    return Vector((L.handle_x - 0.55, *L.up_handle(1.9, -0.15)))


def handle_up(L):
    return Vector((0.0, math.sin(L.handle_lean), math.cos(L.handle_lean)))


def lockout_plunger(L):
    pin = Solid.cyl(0.10, -1.05, 0.0, 12, chamfer=0.03).join(Solid.cyl(0.17, -0.5, -0.4, 14))
    coil = Solid.helix(0.15, 0.03, 0.1, 5, 8, 5)
    coil.scale(1.0, 1.0, 0.42 / coil.bounds()[2][1]).move(0.0, 0.0, -0.4)
    return pin.join(coil).aim(handle_up(L), plunger_top(L))


def trunnion(L):
    """Forged yoke on the cross-shaft's end: the lever's plate rocks sideways between its cheeks on the long pin; the tongue reaches over to the selectors."""
    py, pz = L.pivot
    x = TRUNNION_X
    body = Solid.block(x - 0.40, x + 0.40, py - 0.60, py + 0.60, pz - 0.58, pz + 0.75, chamfer=0.10)
    tongue = Solid.block(x + 0.3, L.selector_x["rev"][0] - 0.06, py - 0.13, py + 0.13, pz + 0.70, pz + 0.96, chamfer=0.04)
    body.fuse(tongue)
    slot = Solid.block(x - 0.22, x + 0.21, py - 1.0, py + 1.0, pz - 0.40, pz + 1.0)
    return body.cut(slot, xcyl(0.345, x + 0.24, 2.1, py, pz, 24), ycyl(0.13, py - 1.0, py + 1.0, x, pz, 14))


def handle_bolt_mesh():
    """Shoulder bolt with its washer."""
    size, length = DRAWN["handle_bolt"]

    def build():
        head = fasteners._crowned_hex(0.5, 0.06, 0.26)
        return head.join(Solid.cyl(0.33, 0.0, 0.06, 20, chamfer=0.015), Solid.cyl(0.165, -length, 0.02, 14))

    return kit.custom_mesh(("toploader_handle_bolt", length), "toploader_handle_bolt", build, "zinc_plated")


# --------------------------------------------------------------------------- build


def build(b, L):
    py, pz = L.pivot
    names = {"34": "Third and fourth", "12": "First and second", "rev": "Reverse"}
    out = (1.0, 0.0, 0.0)

    b.part("trans.shifter.bracket", bracket(L))
    size, length = DRAWN["bracket_bolt"]
    b.fasteners("trans.shifter.bracket.bolt", "Shifter bracket bolt", hardware.bolt(size, length, "flange"), [((BRACKET_X[1], y, z), out) for y, z in L.bosses])
    b.part("trans.shifter.brace", brace(L))
    b.part("trans.shifter.backup_bracket", backup_bracket(L))

    b.part("trans.shifter.selector_shaft", selector_shaft(L), origin=(SHAFT_X[0], py, pz))
    b.part("trans.shifter.neutral_plate", neutral_plate(L))
    nut = hardware.nut(DRAWN["rod_nut"], 0.66)
    for kind in ("34", "12", "rev"):
        b.part(f"trans.shifter.selector_{kind}", selector(L, kind), origin=(L.selector_x[kind][0], py, pz))
        (fy, fz), (sy, sz) = L.lever_pin[kind], L.stud[kind]
        pivot = (L.lever_x, fy, fz)
        b.part(f"trans.shifter.rod_{kind}", rod(L, kind), origin=pivot)
        b.part(f"trans.shifter.rod_clip_{kind}", rod_clip(L, kind), origin=pivot)
        b.part(f"trans.shifter.rod_stud_{kind}", rod_stud(L, kind), origin=(L.rod_rear_x[kind], sy, sz))
        b.fasteners(f"trans.shifter.rod_{kind}.nut", f"{names[kind]} shift rod nut", nut, [((L.rod_rear_x[kind] + ROD_END_T / 2.0, sy, sz), out)])
    b.part("trans.shifter.selector_retainer", selector_retainer(L))
    x0 = L.selector_x["34"][1] + 0.05 + 0.08
    size, length = DRAWN["selector_bolt"]
    b.fasteners("trans.shifter.selector_retainer.bolt", "Selector lever retainer bolt", hardware.bolt(size, length), [((x0, py + dy, pz + dz), out) for dy, dz in SPACERS])
    x1 = SHAFT_X[1] - 0.14
    coil = Solid.helix(0.43, 0.05, 0.2, 4, 12, 5)
    coil.scale(1.0, 1.0, (x1 - 0.07 - x0 - 0.01) / coil.bounds()[2][1])
    b.part("trans.shifter.selector_spring", coil, at=(x0 + 0.005, py, pz), aim=out)
    b.part("trans.shifter.selector_washer", xtube(0.56, 0.345, x1 - 0.065, x1, py, pz, 24), origin=(x1, py, pz))
    ring = Solid.torus(0.34, 0.04, 20, 6)
    b.part("trans.shifter.selector_snap_ring", ring.cut(Solid.block(0.0, 1.0, -0.1, 0.1, -0.2, 0.2)), at=(x1 + 0.04, py, pz), aim=out)

    b.part("trans.shifter.trunnion", trunnion(L), origin=(TRUNNION_X, py, pz))
    b.part("trans.shifter.pivot_pin_long", ycyl(0.125, py - 0.68, py + 0.68, TRUNNION_X, pz, 14, chamfer=0.02), origin=(TRUNNION_X, py, pz))
    b.part("trans.shifter.pivot_pin_short", Solid.cyl(0.07, -0.42, 0.42, 10).move(2.43, py, pz), origin=(2.43, py, pz))
    b.part("trans.shifter.lever", shift_lever(L), origin=(TRUNNION_X, py, pz))
    b.fasteners("trans.shifter.lever.bolt", "Shift lever bolt", handle_bolt_mesh(), [((L.handle_x + 0.08, *L.up_handle(d)), out) for d in L.handle_bolts])
    b.part("trans.shifter.lockout_plunger", lockout_plunger(L), origin=tuple(plunger_top(L)))
    b.part("trans.shifter.lockout_rod", lockout_rod(L), origin=tuple(Vector(L.knob) - upper_direction(L) * (T_HANDLE + 0.35)))
    b.part("trans.shifter.t_handle", t_handle(L), origin=tuple(Vector(L.knob) - upper_direction(L) * T_HANDLE))
    b.part("trans.shifter.knob", knob(L), origin=L.knob, material=["woodgrain", "plastic_black", "lens_white"])
    u = upper_direction(L)
    chrome_nut = fasteners.hex_nut_mesh("1/2", finish="chrome")
    b.fasteners("trans.shifter.knob.nut", "Shift knob lock nut", chrome_nut, [(tuple(Vector(L.knob) - u * 1.05), tuple(u))])
