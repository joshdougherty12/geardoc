"""Steering gear: housing, recirculating-ball worm and nut, sector shaft, and the flexible coupling on its input.

Drawn in the gear's own frame (``Layout.gear``): X out from the sector shaft, Y up along the worm
toward the driver, Z up the sector shaft, origin on the sector shaft abeam of the worm.
"""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import xcyl, xprism, ycyl, yprism, ytube
from f150.solid import Solid, lugs

from ...common import bearings, kit
from . import forms

# Sizes the sources do not print, drawn at these sizes.
DRAWN = {
    "gear_bolt": ("7/16", 3.9),
    "cover_bolt": ("3/8", 0.75),
    "mesh_nut": "7/16",
    "clamp_screw": ("8", 0.3),
    "coupling_bolt": ("5/16", 1.0),
}

COVER_T = 0.35
COVER_BOLTS = [(1.3 * math.cos(math.radians(a)), 1.3 * math.sin(math.radians(a))) for a in (90.0, 210.0, 330.0)]
CHAMBER = 1.12  # the sector's chamber, outside


def neck(L):
    """Bottom of the housing, down the sector shaft: just above the Pitman arm's hub."""
    return L.arm_c + 0.45
TEETH_A = 40.0  # degrees of sector from tooth to tooth


def _feet(L):
    """Gear bolts in the gear's own frame, (along the worm, up the sector shaft)."""
    back = L.gear.inverted()
    out = []
    for y, z in L.gear_bolts:
        p = back @ Vector((L.sector_at.x, y, z))
        out.append((p.y, p.z))
    return out


def _cover_outline(grow=0.0):
    return lugs([(0.0, 0.0, CHAMBER + 0.05 + grow)] + [(x, y, 0.38 + grow) for x, y in COVER_BOLTS], 0.4, 9)


def _housing(L):
    a, r, h = L.worm_a, L.barrel_r, L.barrel_half
    top = L.cover_c - COVER_T - 0.03
    face = L.gear_face - L.sector_at.x
    body = Solid.cyl(CHAMBER, -1.15, top, 36, chamfer=0.05)
    feet = _feet(L)
    parts = [
        ycyl(r, -h - 0.10, h, a, 0.0, 36, chamfer=0.06),
        Solid.cyl(0.86, neck(L), -1.0, 30, chamfer=0.05),
        Solid.prism(_cover_outline(), top - 0.28, top),
        xprism(lugs([(b, c, 0.50) for b, c in feet], 0.5, 8), face - 0.30, face),
    ]
    starts = (a, a, 0.2)
    for (b, c), x0 in zip(feet, starts):
        parts.append(xcyl(0.46, x0, face - 0.05, b, c, 22))
    body.fuse(*parts)
    cuts = [Solid.cyl(CHAMBER - 0.2, -0.95, top + 1.0, 32), ycyl(r - 0.14, -h + 0.1, h + 1.0, a, 0.0, 32), Solid.cyl(0.70, neck(L) - 0.5, -0.9, 28)]
    cuts += [xcyl(0.23, 0.5, face + 0.5, b, c, 12) for b, c in feet]
    return body.cut(*cuts)


def _worm(L):
    a = L.worm_a
    shaft = ycyl(0.30, -2.35, L.input_b, a, 0.0, 20, chamfer=0.03)
    shaft.join(ycyl(0.36, -1.85, 1.9, a, 0.0, 20), ycyl(0.33, 1.9, 3.0, a, 0.0, 20))
    turns = 3.4 / L.worm_lead
    thread = Solid.helix(0.35, 0.085, L.worm_lead, turns, 10, 5, flat_ends=False)
    return shaft.join(thread.move(0.0, 0.0, -1.8).rot("x", -90).move(a, 0.0, 0.0))


def _ball_nut(L):
    """Nut with the rack that turns the sector cut in its inboard side."""
    a, rp = L.worm_a, L.sector_r
    pitch = rp * math.radians(TEETH_A)
    nut = ytube(0.58, 0.46, -1.25, 1.25, a, 0.0, 26)
    nut.join(Solid.block(rp + 0.12, a - 0.40, -1.25, 1.25, -0.5, 0.5, chamfer=0.02))
    for k in range(-2, 3):
        b = k * pitch
        nut.join(Solid.prism([(rp + 0.14, b - 0.20), (rp + 0.14, b + 0.20), (rp - 0.11, b + 0.09), (rp - 0.11, b - 0.09)][::-1], -0.5, 0.5))
    return nut


def _sector(L):
    rp, r = L.sector_r, L.sector_shaft_r
    NECK = neck(L)
    shaft = Solid.revolve([(0.0, NECK - 1.65), (0.36, NECK - 1.65), (0.40, NECK - 1.58), (0.40, NECK - 0.85), (r - 0.04, NECK - 0.80), (r - 0.02, NECK - 0.15), (r, NECK - 0.10), (r, 0.80), (0.46, 0.88), (0.0, 0.88)], 28)
    shaft.join(Solid.cyl(rp - 0.13, -0.5, 0.5, 28))
    for k in range(4):
        tooth = Solid.prism([(0.4, -0.22), (rp - 0.13, -0.17), (rp + 0.10, -0.07), (rp + 0.10, 0.07), (rp - 0.13, 0.17), (0.4, 0.22)], -0.5, 0.5)
        shaft.join(tooth.rot("z", TEETH_A * (k - 1.5)))
    for k in range(20):  # the splines the Pitman arm sits on
        shaft.join(Solid.block(r - 0.06, r + 0.02, -0.04, 0.04, NECK - 0.82, NECK - 0.12).rot("z", 18.0 * k))
    return shaft


def _race(bore, od, width, balls):
    """Ball thrust bearing with its cup, along Z."""
    ri, ro, h = bore / 2.0, od / 2.0, width / 2.0
    solid = Solid.revolve([(ri, -h), (ri + 0.12, -h), (ri + 0.20, h * 0.2), (ri, h * 0.6)], 22, closed=True)
    solid.join(Solid.revolve([(ro, -h), (ro, h), (ro - 0.28, h), (ro - 0.12, -h * 0.2), (ro - 0.12, -h)], 24, closed=True))
    mid = (ri + ro) / 2.0 + 0.02
    for k in range(balls):
        t = math.tau * k / balls
        solid.join(Solid.sphere(0.13, 7, 4).move(mid * math.cos(t), mid * math.sin(t), 0.0))
    return solid


def _coupling(L):
    """Rubber disc (slot 0) between two steel flanges (slot 1), a clamp collar on each."""
    a, m = L.worm_a, L.coupling_b
    disc = ycyl(L.coupling_r, m - 0.11, m + 0.11, a, 0.0, 36, chamfer=0.03)
    across = [(a - 1.02, 0.0, 0.40), (a, 0.0, 0.62), (a + 1.02, 0.0, 0.40)]
    upright = [(a, -1.02, 0.40), (a, 0.0, 0.62), (a, 1.02, 0.40)]
    steel = yprism(lugs(across, 0.4, 7), m - 0.25, m - 0.11)
    steel.join(yprism(lugs(upright, 0.4, 7), m + 0.11, m + 0.25))
    steel.join(ytube(0.52, 0.29, m - 0.72, m - 0.2, a, 0.0, 24), ytube(0.54, 0.36, m + 0.2, m + 0.80, a, 0.0, 24))
    for x, z, _r in (across[0], across[2], upright[0], upright[2]):
        steel.join(ycyl(0.19, m - 0.34, m + 0.34, x, z, 12, chamfer=0.03))
    for y0, y1 in ((m - 0.68, m - 0.30), (m + 0.34, m + 0.72)):
        steel.join(Solid.block(a + 0.30, a + 0.86, y0, y1, -0.26, -0.04, chamfer=0.03), Solid.block(a + 0.30, a + 0.86, y0, y1, 0.04, 0.26, chamfer=0.03))
    return disc.join(steel, material=1)


def build(b, L):
    a = L.worm_a
    up, col = tuple(L.up_sec), tuple(L.up_col)
    down = tuple(-L.up_sec)
    at = lambda x, y, z: tuple(L.in_gear(x, y, z))
    g = lambda solid: solid.transform(L.gear)
    worm_at, sector_at = at(a, 0.0, 0.0), at(0.0, 0.0, 0.0)
    top = L.cover_c - COVER_T

    b.part("steering.gear.housing", g(_housing(L)), origin=sector_at)
    b.fasteners("steering.gear.bolt", "Steering gear bolt", fasteners.bolt_mesh(*DRAWN["gear_bolt"], head="washer"), [((L.rail_out, y, z), (1.0, 0.0, 0.0)) for y, z in L.gear_bolts])
    gasket = Solid.prism(_cover_outline(), top - 0.03, top).cut(Solid.cyl(CHAMBER - 0.2, top - 1.0, top + 1.0, 28))
    b.part("steering.gear.cover_gasket", g(gasket))
    cover = Solid.prism(_cover_outline(), top, top + 0.18)
    cover.join(Solid.cyl(0.85, top + 0.17, L.cover_c, 30, chamfer=0.10))
    b.part("steering.gear.sector_cover", g(cover))
    b.fasteners("steering.gear.sector_cover.bolt", "Sector cover bolt", fasteners.bolt_mesh(*DRAWN["cover_bolt"]), [(at(x, y, top + 0.18), up) for x, y in COVER_BOLTS])
    screw = Solid.cyl(0.215, 1.0, L.cover_c + 0.62, 14, chamfer=0.03).join(Solid.cyl(0.32, 0.90, 1.0, 16))
    b.part("steering.gear.mesh_screw", g(screw), origin=at(0.0, 0.0, L.cover_c))
    b.fasteners("steering.gear.mesh_screw.lock_nut", "Sector adjusting screw locknut", fasteners.nut_mesh(DRAWN["mesh_nut"]), [(at(0.0, 0.0, L.cover_c), up)])

    b.part("steering.gear.sector_shaft", g(_sector(L)), origin=sector_at)
    r = L.sector_shaft_r
    for part, c in (("upper", -1.45), ("lower", neck(L) + 0.75)):
        b.part(f"steering.gear.sector_bearing_{part}", g(Solid.tube(0.69, r + 0.005, c - 0.30, c + 0.30, 26, chamfer=0.03)), origin=at(0.0, 0.0, c))
    c = neck(L) + 0.14
    seal = bearings.seal(1.40, 2.0 * r, 0.24).move(0.0, 0.0, c)
    b.part("steering.gear.sector_seal", g(seal), origin=at(0.0, 0.0, c))

    b.part("steering.gear.worm", g(_worm(L)), origin=worm_at)
    b.part("steering.gear.ball_nut", g(_ball_nut(L)), origin=worm_at)
    balls = Solid()
    for k in range(14):
        t = 2.0 * math.pi * k / 7.0
        balls.join(Solid.sphere(0.075, 6, 4).move(a + 0.42 * math.cos(t), -0.55 + 0.085 * k, 0.42 * math.sin(t)))
    b.part("steering.gear.balls", g(balls), origin=worm_at)
    for k, y in enumerate((-0.62, 0.62), start=1):
        loop = forms.torsion_free([(a + 0.30, y - 0.34, 0.42), (a + 0.22, y - 0.28, 0.64), (a, y, 0.68), (a - 0.22, y + 0.28, 0.64), (a - 0.30, y + 0.34, 0.42)], 4)
        b.part("steering.gear.ball_guide", g(Solid.pipe(loop, 0.09, 8)), index=k)
    clamp = Solid.block(a - 0.16, a + 0.16, -0.85, 0.85, 0.755, 0.79)
    b.part("steering.gear.ball_guide_clamp", g(clamp))
    b.fasteners("steering.gear.ball_guide_clamp.screw", "Ball guide clamp screw", fasteners.machine_screw_mesh(*DRAWN["clamp_screw"], head="pan"), [(at(a, 0.0, 0.79), up)])
    race = _race(0.62, 2.0 * (L.barrel_r - 0.15), 0.36, 9)
    b.part("steering.gear.worm_bearing_upper", g(race.copy().rot("x", -90).move(a, 2.08, 0.0)), origin=at(a, 2.08, 0.0))
    b.part("steering.gear.worm_bearing_lower", g(race.rot("x", 90).move(a, -2.05, 0.0)), origin=at(a, -2.05, 0.0))
    h = L.barrel_half
    adjuster = ytube(L.barrel_r - 0.15, 0.36, 2.28, h + 0.50, a, 0.0, 30, chamfer=0.03)
    adjuster.join(ytube(0.48, 0.34, h + 0.48, h + 0.56, a, 0.0, 22), material=0)
    b.part("steering.gear.worm_adjuster", g(adjuster), origin=at(a, h, 0.0))

    def ring_nut():
        r0 = L.barrel_r - 0.15
        flats = 2.05
        return fasteners._crowned_hex(flats, 0.0, 0.30).cut(Solid.cyl(r0, -0.5, 0.5, 30))

    nut = kit.custom_mesh(("fe_gear_ring_nut",), "fe_gear_ring_nut", ring_nut, fasteners.DEFAULT_FINISH)
    b.fasteners("steering.gear.worm_adjuster.lock_nut", "Worm adjuster locknut", nut, [(at(a, h, 0.0), col)])
    plug = kit.plug_mesh_solid(0.5, 0.35, drive="hex", head_h=0.22, hex_af=0.5625)
    b.part("steering.gear.filler_plug", plug, at=at(a, -1.75, L.barrel_r), aim=up)

    b.part("steering.flex_coupling", g(_coupling(L)), origin=at(a, L.coupling_b, 0.0), material=["rubber_black", "steel_stamped"])
    bolt = kit.bolt_nut_mesh(*DRAWN["coupling_bolt"], 0.52)
    m = L.coupling_b
    b.fasteners("steering.flex_coupling.shaft_bolt", "Coupling to steering shaft bolt", bolt, [(at(a + 0.62, m + 0.53, 0.26), up)])
    b.fasteners("steering.flex_coupling.gear_bolt", "Coupling to steering gear bolt", bolt, [(at(a + 0.62, m - 0.49, 0.26), up)])
