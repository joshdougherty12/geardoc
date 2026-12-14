"""Exhaust manifolds, their studs and the hot-air shroud on the right one."""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import cyl_between, yprism, zprism
from f150.solid import Solid, circle, lugs, rrect

from . import hardware
from .layout import SIDES, sign
from .manifold import ring

BANK = {"rh": (1, 2, 3, 4), "lh": (5, 6, 7, 8)}


def bolt_spots(L, side):
    """Where the bolt heads sit, front to rear."""
    v = L.head_out - L.ex_flange
    u = L.ex_u - L.ex_drop
    return [L.p(side, u, v, L.ex_y[c] + s * L.ex_bolt) for c in BANK[side] for s in (-1.0, 1.0)]


def neck(L, side, cylinder):
    s, y = sign(side), L.ex_y[cylinder]
    along = Vector((0.0, 1.0, 0.0))
    lx, lz = L.log
    rings = []
    stops = [
        (L.p(side, L.ex_u, L.head_out - L.ex_flange + 0.1), L.d(side, 1.0), 1.38, 1.22, 0.3),
        (L.p(side, L.ex_u - 0.02, L.head_out - L.ex_flange - 0.2), L.d(side, 1.0), 1.36, 1.2, 0.35),
        (Vector((s * 10.75, 0.0, 4.55)), Vector((s * 0.55, 0.0, 0.83)), 1.35, 1.15, 0.45),
        (Vector((s * (lx - 0.12), 0.0, lz + 0.25)), Vector((s * 0.9, 0.0, 0.45)).normalized(), 1.5, 1.2, 0.5),
    ]
    for centre, tall, w, h, r in stops:
        rings.append(ring(centre + Vector((0.0, y, 0.0)), along, tall, w, h, r, 3))
    return Solid.loft(rings)


def manifold(L, side):
    s = sign(side)
    lx, lz = L.log
    ys = sorted(L.ex_y[c] for c in BANK[side])
    front, rear = ys[0] - 0.55, ys[-1] + 0.55
    spine = [front - 0.35, front - 0.25, front, front + 0.4] + [y + k for y in ys[1:] for k in (-1.2, 0.0)] + [rear - 0.4, rear, rear + 0.25, rear + 0.35]
    spine = sorted(spine)
    r = L.log_r
    radii = [0.25, 0.55, 0.8, r] + [r] * (len(spine) - 8) + [r, 0.8, 0.55, 0.25]
    body = Solid.pipe([(s * lx, y, lz) for y in spine], r, 20, radii=radii)
    parts = []
    frame = L.face_frame(side, -1.0)
    e = lambda y: L.along(side, -1.0, y)
    z0, z1 = -L.head_out, -L.head_out + L.ex_flange
    u = L.ex_u - L.ex_drop
    for c in BANK[side]:
        x = e(L.ex_y[c])
        flange = Solid.prism(lugs([(x, L.ex_u + 0.02, 0.8), (x - L.ex_bolt, u, 0.31), (x + L.ex_bolt, u, 0.31)], 0.4, 6), z0, z1)
        ears = [Solid.cyl(0.3, z0 - 0.42, z1, 14).move(x + k * L.ex_bolt, u, 0.0) for k in (-1.0, 1.0)]
        parts.append(flange.fuse(*ears).transform(frame))
        parts.append(neck(L, side, c))
    # down to the pipe, under the rear half
    o = L.outlet[side]
    down = [(lz + 0.1, lx * s, 0.98), (lz - 0.9, (lx * 0.55 + abs(o.x) * 0.45) * s, 1.02), (o.z + 0.75, o.x, 1.12), (o.z + 0.2, o.x, 1.22)]
    parts.append(Solid.loft([[(x + a, o.y + b, z) for a, b in circle(rr, 24)] for z, x, rr in down]))
    parts.append(zprism(lugs([(o.x, o.y, 1.38), (o.x, o.y - L.outlet_stud, 0.46), (o.x, o.y + L.outlet_stud, 0.46)], 0.6, 8), o.z, o.z + 0.5))
    if side == "rh":
        h = L.heat
        parts.append(Solid.cyl(0.62, lz + 0.5, h.z + 0.02, 20, chamfer=0.06).move(h.x, h.y, 0.0))
        parts.append(Solid.cyl(0.42, h.z, h.z + 0.16, 16, chamfer=0.04).move(h.x, h.y, 0.0))
    body.fuse(*parts)
    cuts = []
    for c in BANK[side]:
        x = e(L.ex_y[c])
        cuts.append(Solid.prism(rrect(L.ex_w, L.ex_h, 0.25, 3, centre=(x, L.ex_u)), z0 - 0.2, z1 + 0.35).transform(frame))
        cuts += [Solid.cyl(0.21, z0 - 0.6, z1 + 0.1, 12).move(x + k * L.ex_bolt, u, 0.0).transform(frame) for k in (-1.0, 1.0)]
    cuts.append(Solid.cyl(L.outlet_r, o.z - 0.2, o.z + 1.4, 28).move(o.x, o.y, 0.0))
    return body.cut(*cuts)


def shroud(L):
    """Sheet hood round the outboard side of the right manifold, with a collar for the tube to the air cleaner."""
    lx, lz = L.log
    y0, y1 = L.shroud
    t, r = 0.05, L.log_r + 0.22
    pts = lambda rr, a0, a1, k: [(-(lx + rr * math.cos(math.radians(a0 + (a1 - a0) * i / k))), lz + rr * math.sin(math.radians(a0 + (a1 - a0) * i / k))) for i in range(k + 1)]
    outline = pts(r, 84.0, -80.0, 14) + pts(r - t, -80.0, 84.0, 14)
    hood = yprism(outline, y0, y1)
    # raised ribs at the two ends
    for y in (y0 + 0.3, y1 - 0.3):
        hood.fuse(yprism(pts(r + 0.05, 70.0, -60.0, 12) + pts(r - 0.02, -60.0, 70.0, 12), y - 0.1, y + 0.1))
    # legs in to the two stud-headed bolts
    seat = L.p("rh", L.ex_u - L.ex_drop, L.head_out - L.ex_flange)
    out = L.d("rh", 0.0, -1.0)
    over = L.d("rh", 1.0)
    for k in (3, 4):
        y = bolt_spots(L, "rh")[k].y
        mid = seat + out * STUD_UP
        legs = [tuple(mid - over * 0.28), tuple(mid + over * 0.32), (-10.95, 0.0, 4.78), (-(lx + 0.1), 0.0, lz + r - 0.03)]
        path = [(x, z) for x, _y, z in legs]
        w0, w1 = (y - 0.3, y + 0.3)
        strip = [(x, w, z) for x, z in path for w in (w0,)]
        rings = []
        for (x, z), (nx, nz) in zip(path, _normals(path)):
            rings.append([(x, w0, z), (x, w1, z), (x + nx * t, w1, z + nz * t), (x + nx * t, w0, z + nz * t)])
        leg = Solid.loft(rings)
        leg.cut(cyl_between(tuple(Vector((seat.x, y, seat.z))), tuple(Vector((seat.x, y, seat.z)) + out * 1.2), 0.17, 10))
        hood.join(leg)
    at = Vector((-12.0, -11.0, 0.0))
    hood.join(Solid.tube(0.96, 0.9, lz + 0.55, lz + 1.15, 24).move(at.x, at.y, 0.0))
    hood.join(zprism(rrect(1.9, 2.1, 0.5, 3, centre=(at.x, at.y)), lz + 0.5, lz + 0.56))
    return hood


STUD_UP = 0.27  # shroud's legs, out from the bolts' seats: on top of the hex heads


def _normals(path):
    out = []
    for k in range(len(path)):
        a, b = path[max(k - 1, 0)], path[min(k + 1, len(path) - 1)]
        dx, dz = b[0] - a[0], b[1] - a[1]
        n = math.hypot(dx, dz)
        out.append((-dz / n, dx / n))
    return out


def build(b, L):
    bolt = hardware.bolt(0.5625, 0.26, 0.375, 1.25)
    studded = hardware.bolt(0.5625, 0.26, 0.375, 1.25, stud=(0.25, 0.6))
    for side in SIDES:
        b.part(f"eng.exh.manifold_{side}", manifold(L, side))
        out = L.d(side, 0.0, -1.0)
        spots = [(p, out, studded if side == "rh" and k in (3, 4) else bolt) for k, p in enumerate(bolt_spots(L, side))]
        name = "Right" if side == "rh" else "Left"
        b.fasteners(f"eng.exh.manifold_{side}.bolt", f"{name} exhaust manifold bolt", bolt, spots)
    b.part("eng.exh.shroud", shroud(L))
    nut = hardware.nut(0.4375, 0.22, 0.25)
    out = L.d("rh", 0.0, -1.0)
    b.fasteners("eng.exh.shroud.nut", "Hot-air shroud nut", nut, [(p + out * (STUD_UP + 0.05), out) for p in bolt_spots(L, "rh")[3:5]])
    stud = fasteners.stud("7/16", L.pipe_stud).move(0.0, 0.0, -0.6).mesh("exhaust_pipe_stud")
    k = 1
    for side in SIDES:
        o = L.outlet[side]
        for fore in (-1.0, 1.0):
            b.part(f"eng.exh.pipe_stud_{k}", stud, at=(o.x, o.y + fore * L.outlet_stud, o.z), aim=(0.0, 0.0, -1.0))
            k += 1
