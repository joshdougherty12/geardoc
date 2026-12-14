"""Top cover, shift rails and forks, detents and interlock, and the shafts and outside levers that work them."""

import math

from f150.shapes import hex_bar, xcyl, xprism, xtube, ycyl, yprism, zprism
from f150.solid import Solid, fillet_polygon, lugs

from ...common import kit
from . import hardware
from .layout import DRAWN
from .shapes import arc_band

TOOTH_X = (3.18, 3.44)  # the inside arms, and the notched lugs on the forks they push


# --------------------------------------------------------------------------- cover


def cover(L):
    z0, z1 = L.top + L.gasket_t, L.top + L.gasket_t + L.cover_t
    plate = zprism(fillet_polygon(L.cover_outline, 0.28, 3), z0, z1)
    inset = [(-2.0, 8.75), (-1.2, 7.85), (1.5, 7.85), (2.55, 8.95), (2.55, 15.3), (2.2, 15.62), (-1.7, 15.62), (-2.0, 15.3)]
    raised = fillet_polygon(inset, 0.4, 3)
    cx, cy = 0.27, 11.8
    inner = [(cx + (x - cx) * 0.95, cy + (y - cy) * 0.975) for x, y in raised]
    plate.fuse(Solid.stack([(z1 - 0.01, raised), (z1 + 0.07, inner)]))
    dimple = Solid.revolve([(0.26, z1 - 0.01), (0.24, z1 + 0.10), (0.15, z1 + 0.17), (0.0, z1 + 0.18)], 18).move(2.42, 8.45, 0.0)  # vent
    plate.join(dimple)
    plate.cut(*[Solid.cyl(0.17, z0 - 0.2, z1 + 0.3, 12).move(x, y, 0.0) for x, y in L.cover_bolts])
    return plate


def gasket(L):
    z0, z1 = L.top, L.top + L.gasket_t
    plate = zprism(fillet_polygon(L.cover_outline, 0.28, 3), z0, z1)
    cuts = [zprism(fillet_polygon(L.cover_opening, 0.3, 3), z0 - 0.1, z1 + 0.1), Solid.cyl(0.2, z0 - 0.1, z1 + 0.1, 12).move(L.rail_x, L.detent_y, 0.0)]
    cuts += [Solid.cyl(0.17, z0 - 0.1, z1 + 0.1, 12).move(x, y, 0.0) for x, y in L.cover_bolts]
    return plate.cut(*cuts)


# --------------------------------------------------------------------------- rails and forks


def rail(L, kind):
    z, y0, y1 = L.rails[kind]
    x, r = L.rail_x, L.rail_r
    bar = ycyl(r, y0, y1, x, z, 24, chamfer=0.05)
    dy = L.detent_y
    pitch = L.spec.dim("trans.layout.slider_travel") if kind == "rev" else L.spec.dim("trans.layout.sleeve_travel")
    cuts = []
    # detent notches; the rail slides past a plug that stays still
    stations = (0.0, pitch) if kind == "rev" else (-pitch, 0.0, pitch)
    if kind in ("12", "rev"):
        s = 1.0 if kind == "12" else -1.0
        for k in stations:
            cuts.append(Solid.revolve([(0.0, -0.1), (0.2, 0.1)], 12).rot("x", 180 if s < 0 else 0).move(x, dy + k, z + s * (r - 0.02)))
    else:
        for k in stations:
            cuts.append(Solid.revolve([(0.0, -0.1), (0.2, 0.1)], 12).rot("y", 90).move(x + r - 0.02, dy + k, L.detent_bolt_z))
        cuts.append(Solid.cyl(0.115, z - 1.0, z + 1.0, 12).move(x, dy, 0.0))  # the interlock pin's hole
    # shallow seats for the interlock plugs
    for s in (-1.0, 1.0):
        if (kind, s) in (("12", -1.0), ("34", -1.0), ("34", 1.0), ("rev", 1.0)):
            cuts.append(Solid.revolve([(0.0, -0.08), (0.17, 0.09)], 12).rot("x", 180 if s < 0 else 0).move(x, dy, z + s * (r - 0.02)))
    return bar.cut(*cuts)


def _yoke(r_in, r_out, a0, a1, y0, y1, centre=(0.0, 0.0)):
    return yprism(arc_band(r_in, r_out, a0, a1, centre, 20), y0, y1)


SET_SCREW = {"12": (13.75, 100.0), "34": (8.45, 90.0), "rev": (13.62, 200.0)}  # station; direction out of the hub, degrees from +X toward +Z


def _screw_boss(L, kind, r_hub):
    z = L.rails[kind][0]
    y, deg = SET_SCREW[kind]
    a = math.radians(deg)
    d = (math.cos(a), 0.0, math.sin(a))
    at = (L.rail_x + d[0] * (r_hub + 0.06), y, z + d[2] * (r_hub + 0.06))
    return at, d


def _finish_fork(L, kind, body, y0, y1, r_hub):
    z = L.rails[kind][0]
    at, d = _screw_boss(L, kind, r_hub)
    body.fuse(Solid.cyl(0.24, -0.35, 0.0, 16).aim(d, at))
    return body.cut(ycyl(L.rail_r + 0.006, y0 - 0.5, y1 + 0.5, L.rail_x, z, 24), Solid.cyl(0.14, -0.6, 0.2, 12).aim(d, at))


def _notch_lug(y, z, half=0.36, up=0.26):
    """Two ears that the inside arm's end stands between."""
    x0, x1 = 2.75, TOOTH_X[1]
    block = Solid.block(x0, x1, y - half, y + half, z - up - 0.10, z + up, chamfer=0.04)
    return block, Solid.block(TOOTH_X[0] - 0.05, x1 + 0.2, y - 0.205, y + 0.205, z - up - 0.4, z + up + 0.2)


def fork_34(L):
    z, _, _ = L.rails["34"]
    x = L.rail_x
    y = sum(L.y_groove34) / 2.0
    h0, h1 = 8.15, 9.15
    r = 0.46
    body = ycyl(r, h0, h1, x, z, 28, chamfer=0.04)
    notch, gap = _notch_lug(L.lever_y["34"], L.lever_z + L.cam_arm)
    neck = Solid.block(2.75, 3.12, h0 + 0.08, 9.11, z, L.lever_z + L.cam_arm - 0.2, chamfer=0.03)
    web = yprism([(1.75, 0.35), (2.2, 0.15), (x, z + 0.4), (x, z - 0.4), (2.2, -0.95), (1.75, -0.95)], y - 0.20, y + 0.20)
    body.fuse(_yoke(1.64, 2.06, -78.0, 98.0, y - 0.22, y + 0.22), web, neck, notch)
    body.cut(gap, ycyl(1.64, h0 - 0.5, h1 + 0.5, segments=48))
    return _finish_fork(L, "34", body, h0, h1, r)


def fork_12(L):
    z, _, _ = L.rails["12"]
    x = L.rail_x
    y = sum(L.y_groove12) / 2.0
    h0, h1 = 13.26, 14.25
    r = 0.46
    body = ycyl(r, h0, h1, x, z, 28, chamfer=0.04)
    notch, gap = _notch_lug(L.lever_y["12"], L.lever_z + L.cam_arm)
    body.fuse(_yoke(1.92, 2.38, -14.0, 152.0, y - 0.17, y + 0.17), notch)
    body.cut(gap, ycyl(1.92, h0 - 0.5, h1 + 0.5, segments=48))
    return _finish_fork(L, "12", body, h0, h1, r)


def fork_rev(L):
    z, _, _ = L.rails["rev"]
    x = L.rail_x
    g0, g1 = L.y_slider_groove
    y = (g0 + g1) / 2.0
    ix, iz = L.idler
    h0, h1 = 12.95, 13.95
    r = 0.44
    body = ycyl(r, h0, h1, x, z, 28, chamfer=0.04)
    lean = math.radians(L.cam_lean["rev"])
    ay, az = L.lever_y["rev"] + L.cam_arm * math.sin(lean), L.lever_z + L.cam_arm * math.cos(lean)
    notch, gap = _notch_lug(ay, az, 0.36, 0.28)
    neck = Solid.block(2.62, 3.10, 12.75, 13.5, az - 0.1, z, chamfer=0.03)
    arm = yprism([(x - 0.42, z), (x + 0.36, z), (x + 0.30, -2.55), (2.75, -3.2), (2.45, -3.2), (2.3, -2.5), (1.95, -2.35), (1.72, -2.05)], y - 0.14, y + 0.14)
    body.fuse(_yoke(1.02, 1.36, -95.0, 72.0, y - 0.14, y + 0.14, (ix, iz)), arm, neck, notch)
    body.cut(gap, ycyl(1.02, h0 - 1.0, h1 + 1.0, ix, iz, 40))
    return _finish_fork(L, "rev", body, h0, h1, r)


def set_screw_mesh():
    af = DRAWN["set_screw"]

    def build():
        return Solid.block(-af / 2.0, af / 2.0, -af / 2.0, af / 2.0, 0.0, 0.26, chamfer=0.03).join(Solid.cyl(0.155, -0.40, 0.02, 14))

    return kit.custom_mesh(("toploader_set_screw",), "toploader_set_screw", build, "steel_black_oxide")


# --------------------------------------------------------------------------- inside arms and outside levers


def cam(L, kind):
    """Shift shaft through the case wall, with its inside arm: drawn at its neutral lean."""
    y, z = L.lever_y[kind], L.lever_z
    lean = -L.cam_lean[kind]
    x0, x1 = TOOTH_X
    arm = xprism(lugs([(0.0, 0.0, 0.42), (0.0, L.cam_arm - 0.05, 0.17)], 0.2, 6), x0, x1)
    tip = xcyl(0.19, x0, x1, 0.0, L.cam_arm, 16)
    arm.fuse(tip)
    arm.rot("x", lean).move(0.0, y, z)
    shaft = xcyl(0.298, x0 + 0.05, 4.45, y, z, 24)
    # two flats hold the lever; then the thread
    flats = xcyl(0.27, 4.4, 4.72, 0.0, 0.0, 20).cut(Solid.block(4.3, 4.9, 0.19, 1.0, -1.0, 1.0), Solid.block(4.3, 4.9, -1.0, -0.19, -1.0, 1.0))
    flats.rot("x", -L.lever_lean[kind]).move(0.0, y, z)
    thread = xcyl(0.185, 4.6, 5.12, y, z, 16, chamfer=0.03)
    return arm.join(shaft, flats, thread)


def lever(L, kind):
    """Outside lever: a flat steel arm, its hub on the shaft's flats, a bushed eye at the end."""
    y, z = L.lever_y[kind], L.lever_z
    n = L.lever_len[kind]
    x0, x1 = L.lever_x - 0.10, L.lever_x + 0.06
    plate = xprism(lugs([(0.0, 0.0, 0.50), (0.0, n, 0.36)], 0.4, 8), x0, x1)
    hub = xcyl(0.46, 4.40, x1 + 0.02, 0.0, 0.0, 24, chamfer=0.02)
    plate.fuse(hub)
    plate.cut(xcyl(0.27, 4.0, 5.0, segments=20), xcyl(L.rod_r + 0.07, 4.0, 5.0, 0.0, n, 18))
    plate.join(xtube(L.rod_r + 0.07, L.rod_r + 0.006, x0 - 0.03, x1 + 0.03, 0.0, n, 18))
    return plate.rot("x", -L.lever_lean[kind]).move(0.0, y, z)


# --------------------------------------------------------------------------- build


def plug_mesh():
    """Detent or interlock plug: a little bullet, rounded both ends, along Z."""
    return Solid.revolve([(0.0, -0.20), (0.09, -0.16), (0.165, -0.06), (0.165, 0.06), (0.09, 0.16), (0.0, 0.20)], 16).mesh("detent_plug")


def _coil(length, turns=8):
    coil = Solid.helix(0.12, 0.03, 0.16, turns, 7, 4)
    z1 = coil.bounds()[2][1]
    return coil.scale(1.0, 1.0, length / z1)


def build(b, L):
    b.part("trans.top.cover", cover(L))
    z = L.top + L.gasket_t + L.cover_t
    size, short = DRAWN["cover_bolt"]
    bolt = hardware.bolt(size, short, "flange")
    long_ = hardware.bolt(size, DRAWN["cover_bolt_long"][1], "flange")
    placed = [((x, y, z), (0.0, 0.0, 1.0), long_ if i in (6, 7) else bolt) for i, (x, y) in enumerate(L.cover_bolts)]
    b.fasteners("trans.top.cover.bolt", "Top cover bolt", bolt, placed)
    b.part("trans.top.gasket", gasket(L))

    screw = set_screw_mesh()
    names = {"12": "First and second", "34": "Third and fourth", "rev": "Reverse"}
    hubs = {"12": 0.46, "34": 0.46, "rev": 0.44}
    for kind, fork in (("12", fork_12), ("34", fork_34), ("rev", fork_rev)):
        rz, y0, y1 = L.rails[kind]
        b.part(f"trans.top.rail_{kind}", rail(L, kind), origin=(L.rail_x, (y0 + y1) / 2.0, rz))
        b.part(f"trans.top.fork_{kind}", fork(L))
        at, d = _screw_boss(L, kind, hubs[kind])
        b.fasteners(f"trans.top.fork_{kind}.set_screw", f"{names[kind]} fork set screw", screw, [(at, d)])

    nut = hardware.nut(DRAWN["lever_nut"], 0.85)
    for kind in ("34", "rev", "12"):
        pivot = (L.lever_x, L.lever_y[kind], L.lever_z)
        b.part(f"trans.top.cam_{kind}", cam(L, kind), origin=pivot)
        b.part(f"trans.top.cam_seal_{kind}", Solid.torus(0.315, 0.05, 24, 6), at=(4.12, L.lever_y[kind], L.lever_z), aim=(1.0, 0.0, 0.0))
        b.part(f"trans.top.lever_{kind}", lever(L, kind), origin=pivot)
        b.fasteners(f"trans.top.lever_{kind}.nut", f"{names[kind]} outside lever nut", nut, [((L.lever_x + 0.10, L.lever_y[kind], L.lever_z), (1.0, 0.0, 0.0))])

    # ---- detents and interlock, down the bore through the rails
    x, y = L.rail_x, L.detent_y
    r = L.rail_r
    z12, z34, zr = (L.rails[k][0] for k in ("12", "34", "rev"))
    plug = plug_mesh()
    top = z12 + r + 0.11
    b.part("trans.top.detent_plug_top", plug, at=(x, y, top))
    b.part("trans.top.detent_spring_top", _coil(L.top - top - 0.12, 9), at=(x, y, top + 0.10))
    b.part("trans.top.interlock_plug_upper", plug, at=(x, y, (z12 + z34) / 2.0))
    b.part("trans.top.interlock_plug_lower", plug, at=(x, y, (z34 + zr) / 2.0))
    b.part("trans.top.interlock_pin", Solid.cyl(0.105, -r + 0.04, r - 0.04, 14, chamfer=0.03), at=(x, y, z34))
    low = zr - r - 0.11
    b.part("trans.top.detent_plug_bottom", plug, at=(x, y, low))
    b.part("trans.top.detent_spring_bottom", _coil(0.75), at=(x, y, low - 0.85))
    side = x + r + 0.10
    b.part("trans.top.detent_plug_side", plug, at=(side, y, L.detent_bolt_z), aim=(1.0, 0.0, 0.0))
    seat = L.left + 0.05
    b.part("trans.top.detent_spring_side", _coil(seat - 0.42 - side - 0.1, 4), at=(side + 0.12, y, L.detent_bolt_z), aim=(1.0, 0.0, 0.0))
    b.part("trans.top.detent_bolt", hex_bar(0.5, 0.0, 0.22, 30.0).join(Solid.cyl(0.175, -0.36, 0.02, 14)), at=(seat, y, L.detent_bolt_z), aim=(1.0, 0.0, 0.0))
    b.part("trans.top.rail_plug", Solid.revolve([(0.0, 0.0), (0.2, 0.015), (r + 0.03, 0.02), (r + 0.03, 0.10), (r - 0.03, 0.10), (0.2, 0.065), (0.0, 0.05)], 24), at=(x, L.c0 + 0.10, z34), aim=(0.0, -1.0, 0.0))
