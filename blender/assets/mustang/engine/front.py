"""The timing set, its cover and the vibration damper."""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import bolt_circle, gear_outline, ycyl, yprism, yrevolve
from f150.solid import Solid, arc, lugs

from .layout import DRAWN

# --------------------------------------------------------------------------- chain and sprockets


def chain(L):
    """Fifty-eight links, each its own little solid on the pitch line round both sprockets, no slack."""
    d, r1, r2 = L.cam_z, L.sprocket_crank, L.sprocket_cam
    lean = math.acos((r1 - r2) / d)
    run = d * math.sin(lean)
    far, near = 2.0 * lean * r2, (math.tau - 2.0 * lean) * r1
    total = 2.0 * run + far + near
    nx, nz = math.sin(lean), math.cos(lean)  # outward normal of the left-hand run

    def at(s):
        """(x, z), and the outward normal there, ``s`` along the loop."""
        s %= total
        if s < run:
            return r1 * nx - s * nz, r1 * nz + s * nx, nx, nz
        s -= run
        if s < far:
            a = lean - s / r2
            return r2 * math.sin(a), d + r2 * math.cos(a), math.sin(a), math.cos(a)
        s -= far
        if s < run:
            return -r2 * nx - s * nz, d + r2 * nz - s * nx, -nx, nz
        s -= run
        a = -lean - s / r1
        return r1 * math.sin(a), r1 * math.cos(a), math.sin(a), math.cos(a)

    step = total / L.links
    half = L.chain_w / 2.0
    links = Solid()
    for k in range(L.links):
        x0, z0, _, _ = at(step * k)
        x1, z1, _, _ = at(step * (k + 1))
        tx, tz = x1 - x0, z1 - z0
        n = math.hypot(tx, tz)
        tx, tz = tx / n, tz / n
        ends = []
        for px, pz, first in ((x0, z0, 1.0), (x1, z1, -1.0)):
            for a in (90.0, 135.0, 180.0, 225.0, 270.0):
                c, s_ = math.cos(math.radians(a)) * first * 0.115, math.sin(math.radians(a)) * first * 0.115
                ends.append((px + tx * c - tz * s_, pz + tz * c + tx * s_))
        plates = [(-half, -0.2), (0.2, half)] if k % 2 else [(-0.18, 0.18)]
        links.join(*[yprism(ends, L.chain_y + y0, L.chain_y + y1) for y0, y1 in plates])
    return links


def _dot(L, r, up, y):
    return ycyl(0.06, y - 0.02, y + 0.01, 0.0, up * r, 10)


def cam_sprocket(L):
    """Round the camshaft's centre: an aluminium hub and web, a nylon rim cut into teeth."""
    y = L.chain_y
    hub = yrevolve([(0.625, L.front - 0.27), (0.95, L.front - 0.27), (0.95, y - 0.02), (2.12, y + 0.08), (2.12, y - 0.2), (1.1, y - 0.2), (1.1, L.ecc_y + L.ecc_half), (0.625, L.ecc_y + L.ecc_half)], segments=36, closed=True)
    hub.cut(*[ycyl(0.3, y - 1.0, y + 1.0, x, z, 16) for x, z in bolt_circle(6, 1.62, 0.0)])
    rim = yprism(gear_outline(L.teeth_cam, L.sprocket_cam - 0.14, 0.07, 0.08), y - 0.27, y + 0.27)
    rim.cut(ycyl(2.1, y - 1.0, y + 1.0, segments=36))
    hub.join(_dot(L, 2.2, -1.0, y - 0.27))
    return hub.join(rim, material=1)


def crank_sprocket(L):
    y = L.chain_y
    body = yprism(gear_outline(L.teeth_crank, L.sprocket_crank - 0.14, 0.07, 0.08), y - 0.27, y + 0.27)
    body.join(ycyl(0.92, y - 0.3, L.front - 0.12, segments=28))
    body.cut(ycyl(L.snout_r + 0.002, y - 1.0, y + 1.0, segments=28))
    return body.join(_dot(L, 0.86, 1.0, y - 0.3))


def eccentric(L):
    y0, y1 = L.ecc_y - L.ecc_half, L.ecc_y + L.ecc_half
    a = math.radians(160.0)
    disc = ycyl(0.95, y0, y1, L.ecc_throw * math.sin(a), L.ecc_throw * math.cos(a), 36, chamfer=0.02)
    return disc.cut(ycyl(0.44, y0 - 0.1, L.ecc_seat, segments=20), ycyl(0.2, y0 - 0.5, y1 + 0.5, segments=12))


# --------------------------------------------------------------------------- cover


def keyhole(L, arch, waist, foot, lobe):
    """(X, Z) outline: an arch over the cam sprocket, a waist, feet on the pan's rails, a half round under the crank.

    ``waist`` and ``foot`` are the left side's points from the rail up.
    """
    half = arc(lobe, -90.0, 0.0, 16) + list(foot) + list(waist) + arc(arch, -22.0, 90.0, 24, centre=(0.0, L.cam_z))
    return half + [(-x, z) for x, z in reversed(half[1:-1])]


def _arms(L, y0, y1):
    """The wide top the water pump bolts to, round its bolts."""
    return yprism(lugs(L.pump_bolts + [(3.75, 5.3)], 0.46, 8), y0, y1)


def _passages(L, y0, y1, grow=0.0):
    """Coolant, from the pump through the cover into the block, one each side of the chain."""
    return [yprism(lugs([(s * 3.25, z, 0.42 + grow) for z in (5.75, 6.6)], 0.42, 6), y0, y1) for s in (-1.0, 1.0)]


def _bolts(L, r, y0, y1, segments=12):
    return [ycyl(r, y0, y1, x, z, segments) for x, z in L.cover_short + L.cover_long + L.pump_bolts]


def _flange_outline(L):
    h = L.cover_half
    return keyhole(L, 3.4, [(2.95, 1.75), (2.95, 2.5)], [(h, 0.0), (h, 0.85), (3.7, 1.2)], L.lobe_r)


def _inside(L, grow=0.0):
    return keyhole(L, 2.78 + grow, [(2.3 + grow, 1.3), (2.3 + grow, 2.5)], [(2.1 + grow, 0.5)], 2.15)


def cover(L):
    h, face, back = L.cover_half, L.cover_face, L.cover_gasket_y
    body = yprism(keyhole(L, 3.2, [(2.6, 1.6), (2.6, 2.45)], [(h, 0.0), (h, 0.7), (3.3, 1.1)], L.lobe_r), face, back)
    body.bevel(0.07, 55.0)
    # each foot is a low shelf over the pan's rail, so the short bolts can be got at
    body.cut(*[Solid.block(min(sx * 3.75, sx * 5.2), max(sx * 3.75, sx * 5.2), face - 0.1, L.cover_lip_y, 0.3, 1.5) for sx in (-1.0, 1.0)])
    arms = _arms(L, face, back)
    lip = yprism(_flange_outline(L), L.cover_lip_y, back)
    # the fuel pump's pad, on the left level with the camshaft, kept below the water pump where it passes it
    fx, fz, mid = L.fuel_x, L.fuel_z, L.ecc_y
    pad = Solid.block(2.2, fx, face, L.front - 0.06, fz - 0.95, fz + 0.85, chamfer=0.1)
    toe = Solid.block(2.2, fx, 2.0 * mid - L.front + 0.06, face + 0.3, fz - 0.7, fz + 0.28, chamfer=0.1)
    nose = yrevolve([(0.9, face + 0.06), (1.95, face + 0.06), (1.8, L.cover_front), (0.9, L.cover_front)], segments=40, closed=True)
    stick = Solid.cyl(0.32, -0.3, 0.35, 16).aim((0.88, 0.0, 0.47), (4.85, L.dipstick_y, 0.4))
    posts = [ycyl(0.4, face, back, x, z, 20) for x, z in L.cover_long]
    body.fuse(arms, lip, pad, toe, nose, stick, *posts)
    # hollow, open at the back, all but the long bolts' posts
    hollow = yprism(_inside(L), face + 0.13, back + 1.0)
    hollow.cut(*[ycyl(0.4, face - 0.5, back + 1.5, x, z, 20) for x, z in L.cover_long])
    body.cut(hollow)
    body.cut(ycyl(1.4, L.cover_front - 0.1, L.cover_front + 0.45, segments=36))
    body.cut(ycyl(1.06, face - 2.0, face + 0.5, segments=36))
    # the two short bolts at the top sit at the bottom of pockets, behind the water pump
    body.cut(*[ycyl(0.44, face - 0.5, L.cover_lip_y, x, z, 16) for x, z in L.cover_short[2:]])
    body.cut(*_bolts(L, 0.17, face - 1.0, back + 1.0))
    body.cut(*_passages(L, face - 0.5, back + 0.5))
    cuts = [Solid.block(2.0, fx + 0.5, mid - 0.26, mid + 0.26, fz - 0.6, fz + 0.6), ycyl(0.11, face - 0.1, face + 0.1, *L.pointer_at, segments=8)]
    for s in (-1.0, 1.0):
        cuts.append(Solid.cyl(0.16, -0.1, 0.6, 10).move(s * L.corner_x, L.corner_y, 0.0))
    return body.cut(*cuts)


def gasket(L):
    sheet = yprism(_flange_outline(L), L.cover_gasket_y, L.front)
    sheet.fuse(_arms(L, L.cover_gasket_y, L.front))
    return sheet.cut(yprism(_inside(L, 0.03), L.front - 1.0, L.front + 1.0), *_bolts(L, 0.17, L.front - 1.0, L.front + 1.0, 10), *_passages(L, L.front - 1.0, L.front + 1.0))


def pointer(L):
    """A bent strap from its screw on the cover out over the damper's rim."""
    x, z = L.pointer_at
    face = L.cover_face
    n = Vector((x, 0.0, z)).normalized()  # out from the crank
    side = Vector((n.z, 0.0, -n.x))
    r = L.damper_r + 0.16
    foot = yprism([tuple((Vector((x, 0.0, z)) + side * a + n * c).xz) for a, c in ((-0.3, -0.32), (0.3, -0.32), (0.3, 0.3), (-0.3, 0.3))], face - 0.07, face)
    blade = Solid.loft([[Vector((0.0, y, 0.0)) + n * (r + dr) + side * a for a, dr in ((-w, 0.0), (w, 0.0), (w, 0.07), (-w, 0.07))] for y, w in ((face, 0.3), (L.damper_y - 0.2, 0.3), (L.damper_y - 0.75, 0.04))])
    root = (Vector((x, 0.0, z)) + n * 0.25).length
    neck = yprism([tuple((n * c + side * a).xz) for a, c in ((-0.3, root), (0.3, root), (0.3, r + 0.07), (-0.3, r + 0.07))], face - 0.07, face)
    return foot.join(neck, blade).cut(ycyl(0.14, face - 0.5, face + 0.5, x, z, 10))


# --------------------------------------------------------------------------- damper


def damper(L):
    """Iron hub, rubber, inertia ring. The pulley seats on the hub's front face."""
    y0, y1, r = L.damper_y, L.damper_y - L.damper_w, L.damper_r
    seat, rest = L.pulley_seat, L.damper_bolt_y
    hub = yrevolve(
        [(L.snout_r + 0.002, L.chain_y - 0.42), (L.seal_r, L.chain_y - 0.42), (L.seal_r, y0 - 0.2), (2.28, y0 - 0.2), (2.28, y1 + 0.15), (1.9, y1 + 0.15), (1.8, seat), (0.92, seat), (0.92, rest), (L.snout_r + 0.002, rest)],
        segments=40,
        closed=True,
    )
    ring = yrevolve([(2.36, y0), (r - 0.06, y0), (r, y0 - 0.06), (r, y1 + 0.06), (r - 0.06, y1), (2.36, y1)], segments=56, closed=True)
    marks = []
    for k, deg in enumerate((0.0, 10.0, 20.0, 30.0)):
        a = math.radians(L.pointer_deg + deg)
        w = 0.035 if k else 0.06
        marks.append(Solid.block(-w, w, y1 - 0.1, y1 + (0.9 if k else 1.2), r - 0.05, r + 0.1).rot("y", math.degrees(a)))
    ring.cut(*marks)
    hub.cut(*[ycyl(0.15, seat - 0.1, seat + 0.5, x, z, 10) for x, z in bolt_circle(3, 1.5, 90.0)])  # the crank pulley's bolts
    hub.join(ring)
    return hub.join(yrevolve([(2.28, y0 - 0.26), (2.36, y0 - 0.06), (2.36, y1 + 0.06), (2.28, y1 + 0.2)], segments=40, closed=True), material=1)


# --------------------------------------------------------------------------- build


def build(b, L):
    ahead = (0.0, -1.0, 0.0)
    cam = lambda solid: solid.move(0.0, 0.0, L.cam_z)
    b.part("eng.front.chain", chain(L), origin=(0.0, L.chain_y, L.cam_z / 2.0))
    b.part("eng.front.cam_sprocket", cam(cam_sprocket(L)), origin=(0.0, L.chain_y, L.cam_z), material=["aluminum_cast", "plastic_natural"])
    b.part("eng.front.crank_sprocket", crank_sprocket(L), origin=(0.0, L.chain_y, 0.0))
    b.part("eng.front.crank_key", Solid.block(-0.093, 0.093, L.damper_y + 0.2, L.front - 0.3, L.snout_r - 0.12, L.snout_r + 0.1), origin=(0.0, -22.0, 0.0))
    slinger = yrevolve([(L.snout_r + 0.002, -21.56), (1.2, -21.56), (1.5, -21.66), (1.5, -21.7), (1.2, -21.6), (L.snout_r + 0.002, -21.6)], segments=32, closed=True)
    b.part("eng.front.slinger", slinger, origin=(0.0, -21.6, 0.0))

    b.part("eng.front.eccentric", cam(eccentric(L)), origin=(0.0, L.ecc_y, L.cam_z))
    size, length = DRAWN["eccentric_bolt"]
    b.fasteners("eng.front.eccentric.bolt", "Cam sprocket and eccentric bolt", fasteners.bolt_mesh(size, length), [((0.0, L.ecc_seat, L.cam_z), ahead)])

    plate = yprism([(1.6 * math.cos(a) * 1.0, 1.15 * math.sin(a)) for a in (math.tau * k / 36 for k in range(36))], L.front - L.thrust_t, L.front)
    plate.cut(ycyl(0.66, L.front - 1.0, L.front + 1.0, segments=24), *[ycyl(0.13, L.front - 1.0, L.front + 1.0, x, z - L.cam_z, 10) for x, z in L.thrust_bolts])
    b.part("eng.front.thrust_plate", cam(plate), origin=(0.0, L.front, L.cam_z))
    size, length = DRAWN["thrust_bolt"]
    b.fasteners("eng.front.thrust_plate.bolt", "Thrust plate bolt", fasteners.bolt_mesh(size, length), [((x, L.front - L.thrust_t, z), ahead) for x, z in L.thrust_bolts])

    b.part("eng.front.cover", cover(L), origin=(0.0, L.cover_gasket_y, 3.5))
    washer = lambda length: fasteners.bolt_mesh("5/16", length, head="washer", washer_od_in=0.64)
    b.fasteners("eng.front.cover.bolt", "Timing cover bolt", washer(0.875), [((x, L.cover_lip_y, z), ahead) for x, z in L.cover_short])
    b.fasteners("eng.front.cover.long_bolt", "Timing cover bolt, long", washer(2.0), [((x, L.cover_face, z), ahead) for x, z in L.cover_long])
    b.part("eng.front.cover_gasket", gasket(L), origin=(0.0, L.front, 3.5))
    seal = yrevolve([(L.seal_r, L.cover_front + 0.12), (1.06, L.cover_front + 0.02), (1.4, L.cover_front + 0.02), (1.4, L.cover_front + 0.44), (1.2, L.cover_front + 0.44), (1.15, L.cover_front + 0.16), (L.seal_r, L.cover_front + 0.22)], segments=36, closed=True)
    b.part("eng.front.crank_seal", seal, origin=(0.0, L.cover_front + 0.2, 0.0))
    b.part("eng.front.pointer", pointer(L))
    size, length = DRAWN["pointer_screw"]
    x, z = L.pointer_at
    b.fasteners("eng.front.pointer.screw", "Timing pointer screw", fasteners.bolt_mesh(size, length), [((x, L.cover_face - 0.07, z), ahead)])

    b.part("eng.front.damper", damper(L), origin=(0.0, L.damper_y - L.damper_w / 2.0, 0.0), material=["cast_iron", "rubber_black"])
    size, length = DRAWN["damper_bolt"]
    b.fasteners("eng.front.damper.bolt", "Damper bolt", fasteners.bolt_mesh(size, length, head="washer", washer_od_in=1.7), [((0.0, L.damper_bolt_y, 0.0), ahead)])
