"""Crankshaft, main caps and bearings, rods, pistons, flywheel and the parts at the rear of the block."""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import bolt_circle, gear_outline, ycyl, yprism, yrevolve, ytube
from f150.solid import Solid, arc, circle, lugs

from .layout import DRAWN

ROD_BOLT_X = 1.40
ROD_SHOULDER = 0.74


def _spin(x, z, degrees):
    """Rotate a point in the X-Z plane about +Y (positive turns +Z toward +X)."""
    a = math.radians(degrees)
    return x * math.cos(a) + z * math.sin(a), -x * math.sin(a) + z * math.cos(a)


# --------------------------------------------------------------------------- crankshaft


def _cheek(L, throw_deg, weight):
    """Outline (X, Z) of one crank cheek, with or without its counterweight."""
    points = arc(L.cw_r, 208.0, 332.0, 18) if weight else arc(1.75, 208.0, 332.0, 10)
    points.append((1.62, -0.2))
    points += arc(1.5, -8.0, 188.0, 14, centre=(0.0, L.throw))
    points.append((-1.62, -0.2))
    return [_spin(x, z, throw_deg) for x, z in points]


def crankshaft(L):
    crank = None

    def add(solid):
        nonlocal crank
        crank = solid if crank is None else crank.join(solid)

    width = {k: (L.main_w3 if k == 3 else L.main_w) / 2.0 + 0.02 for k in L.main_y}
    for k, y in L.main_y.items():
        add(ycyl(L.main_r, y - width[k] - 0.02, y + width[k] + 0.02, segments=40))
    for t, y in L.throw_y.items():
        tx, _, tz = L.crankpin(t)
        pin = L.crankpin_w / 2.0
        add(ycyl(L.rodj_r, y - pin - 0.02, y + pin + 0.02, tx, tz, 36))
        for toward, main in ((-1.0, t), (1.0, t + 1)):
            weight = (t, toward) not in ((2, 1.0), (3, -1.0))
            inner = y + toward * pin
            outer = max(L.main_y[main] + width[main], inner - L.cheek_t) if toward < 0 else min(L.main_y[main] - width[main], inner + L.cheek_t)
            cheek = yprism(_cheek(L, L.throw_deg[t], weight), inner, outer)
            add(cheek.bevel(0.06, 60.0))
        # oil hole in the pin
        out = Vector((tx, 0.0, tz)).normalized()
        add(Solid.cyl(0.09, 0.0, 0.004, 10).aim(out, Vector((tx, y, tz)) + out * L.rodj_r))

    # Rear: the seal's surface, and the flange with its six threaded holes and the pilot's bore.
    add(ycyl(1.9, L.main_y[5] + L.main_w / 2.0, -0.38, segments=40))
    flange = ycyl(2.05, -0.4, L.flange_y, segments=40, chamfer=0.04)
    holes = [ycyl(0.2, L.flange_y - 0.7, L.flange_y + 0.1, x, z, 12) for x, z in bolt_circle(6, L.fly_bc, 90.0)]
    holes.append(ycyl(0.69, L.flange_y - 0.8, L.flange_y + 0.1, segments=24))
    add(flange.cut(*holes))

    # Front: nose, then the snout the sprocket and damper slide on, drilled and tapped for the damper bolt.
    front_main = L.main_y[1] - width[1]
    add(ycyl(1.05, L.front - 0.1, front_main + 0.02, segments=32))
    snout = ycyl(L.snout_r, L.snout_end, L.front, segments=32, chamfer=0.05)
    snout.cut(ycyl(0.3, L.snout_end - 0.1, L.snout_end + 2.0, segments=14), Solid.block(-0.095, 0.095, L.snout_end - 0.1, -21.0, L.snout_r - 0.13, L.snout_r + 0.2))
    add(snout)
    return crank


# --------------------------------------------------------------------------- main caps and bearings


def main_cap(L, rear=False):
    """Main bearing cap, feet up against z = 0, centred on the journal along Y."""
    half = L.main_w / 2.0
    z = L.cap_foot_z
    if rear:
        # The rear cap is a half round reaching back to the block's rear face: the pan's rear seal wraps it.
        back = -0.15 - L.main_y[5]
        cap = yprism(arc(L.rear_cap_r, 180.0, 360.0, 32), -half, back)
        cuts = [ycyl(L.main_bore_r, -3.0, 3.0, segments=40), ycyl(L.rear_bore_r, -0.85 - L.main_y[5], 3.0, segments=40)]
        cuts += [Solid.cyl(0.55, -4.0, z, 20).move(s * L.cap_bolt_x, 0.0, 0.0) for s in (-1.0, 1.0)]
    else:
        outline = [(-2.2, 0.0), (-2.2, z), (-1.5, z)] + arc(2.05, 226.0, 314.0, 10) + [(1.5, z), (2.2, z), (2.2, 0.0)]
        cap = yprism(outline, -half, half).bevel(0.05, 60.0)
        cuts = [ycyl(L.main_bore_r, -1.0, 1.0, segments=40)]
    cuts += [Solid.cyl(0.26, z - 0.3, 0.2, 14).move(s * L.cap_bolt_x, 0.0, 0.0) for s in (-1.0, 1.0)]
    return cap.cut(*cuts)


def bearing_shells(r_in, wall, width, flange=0.0, flange_t=0.0):
    """Upper and lower shell as one part: a ring split on the horizontal, with thrust faces if it has them."""
    ring = ytube(r_in + wall, r_in, -width / 2.0, width / 2.0, segments=36)
    if flange > 0.0:
        for s in (-1.0, 1.0):
            y0, y1 = sorted((s * (width / 2.0 - 0.01), s * (width / 2.0 + flange_t)))
            ring.fuse(ytube(r_in + wall + flange, r_in + 0.03, y0, y1, segments=36))
    return ring.cut(Solid.block(-3.0, 3.0, -width, width, -0.012, 0.012))


# --------------------------------------------------------------------------- rods


def _big_end(L):
    half = L.rod_w / 2.0
    blank = ycyl(1.45, -half, half, segments=36, chamfer=0.04)
    return blank.fuse(Solid.block(-1.72, 1.72, -half, half, -ROD_SHOULDER, ROD_SHOULDER, chamfer=0.06))


def _bore_big_end(L, solid):
    solid.cut(ycyl(L.rodj_r + 0.06, -1.0, 1.0, segments=36))
    return solid.cut(*[Solid.cyl(0.19, -2.0, 2.0, 12).move(s * ROD_BOLT_X, 0.0, 0.0) for s in (-1.0, 1.0)])


def connecting_rod(L):
    """Rod with its two pressed-in bolts: big end at the origin, small end straight up."""
    n = L.rod_len
    rod = _big_end(L)
    beam = Solid.stack([(1.0, [(-0.62, -0.33), (0.62, -0.33), (0.62, 0.33), (-0.62, 0.33)]), (n - 0.5, [(-0.42, -0.33), (0.42, -0.33), (0.42, 0.33), (-0.42, 0.33)])])
    rod.fuse(beam, ycyl(0.74, -L.rod_w / 2.0, L.rod_w / 2.0, 0.0, n, 28, chamfer=0.04))
    rod.cut(Solid.block(-3.0, 3.0, -2.0, 2.0, -3.0, 0.0))  # below the parting line is the cap
    _bore_big_end(L, rod)
    cuts = [ycyl(L.pin_r, -1.0, 1.0, 0.0, n, 24)]
    for s in (-1.0, 1.0):  # the pockets that make the beam an I
        y0, y1 = sorted((s * 0.16, s * 0.6))
        cuts.append(Solid.stack([(1.62, [(-0.36, y0), (0.36, y0), (0.36, y1), (-0.36, y1)]), (n - 1.0, [(-0.22, y0), (0.22, y0), (0.22, y1), (-0.22, y1)])]))
    rod.cut(*cuts)
    for s in (-1.0, 1.0):
        bolt = Solid.cyl(0.1875, -ROD_SHOULDER - 0.42, ROD_SHOULDER + 0.02, 10)
        bolt.join(Solid.cyl(0.29, ROD_SHOULDER, ROD_SHOULDER + 0.2, 12, chamfer=0.04))
        rod.join(bolt.move(s * ROD_BOLT_X, 0.0, 0.0))
    return rod


def rod_cap(L):
    cap = _big_end(L)
    cap.fuse(Solid.block(-0.4, 0.4, -L.rod_w / 2.0, L.rod_w / 2.0, -1.62, -1.2, chamfer=0.05))  # balance pad
    return _bore_big_end(L, cap.cut(Solid.block(-3.0, 3.0, -2.0, 2.0, 0.0, 3.0)))


# --------------------------------------------------------------------------- pistons


def _grooves(L):
    """(bottom, top) of each ring groove above the pin's centre: oil ring, second, top."""
    return [(0.72, 0.72 + L.oil_ring_w), (1.10, 1.10 + L.ring_w), (1.39, 1.39 + L.ring_w)]


def piston(L):
    """Piston round its pin's centre, crown up, pin along Y. The reliefs match the valves of a shared head."""
    r, top = L.bore_r - 0.004, L.comp_h
    profile = [(r - 0.06, -0.96), (r, -0.9)]
    for z0, z1 in _grooves(L):
        profile += [(r, z0), (r - 0.17, z0), (r - 0.17, z1), (r, z1)]
    profile += [(r, top - 0.04), (r - 0.04, top)]
    body = Solid.revolve(profile, 40)
    body.cut(Solid.cyl(r - 0.28, -2.0, top - 0.3, 32))
    body.fuse(*[ycyl(0.76, s * 0.5, s * 1.72, segments=24) for s in (1.0, -1.0)], Solid.block(-0.55, 0.55, -1.7, 1.7, 0.2, top - 0.2).cut(Solid.block(-1.0, 1.0, -0.5, 0.5, 0.0, top)))
    body.cut(ycyl(L.pin_r, -2.5, 2.5, segments=24))
    cuts = []
    for s in (1.0, -1.0):  # slipper skirt, cut away below the pin's ends
        y0, y1 = sorted((s * 1.25, s * 2.5))
        cuts.append(Solid.block(-2.2, 2.2, y0, y1, -2.0, -0.5))
        y0, y1 = sorted((s * 1.53, s * 2.5))
        cuts.append(Solid.block(-1.3, 1.3, y0, y1, -2.0, 0.55))
    cuts += [Solid.cyl(0.99, top - 0.05, top + 0.5, 28).move(-0.15, -0.87, 0.0), Solid.cyl(0.83, top - 0.05, top + 0.5, 28).move(-0.15, 1.0, 0.0)]
    return body.cut(*cuts)


def piston_rings(L):
    rings = None
    for k, (z0, z1) in enumerate(_grooves(L)):
        ring = Solid.tube(L.bore_r - 0.001, L.bore_r - 0.165, z0 + 0.006, z1 - 0.006, 36)
        ring.cut(Solid.block(-0.02, 0.02, 0.0, 3.0, z0 - 0.1, z1 + 0.1).rot("z", 70.0 + 120.0 * k))
        rings = ring if rings is None else rings.join(ring)
    return rings


# --------------------------------------------------------------------------- flywheel and rear parts


def flywheel(L):
    y0, y1 = L.flange_y, L.flange_y + L.fly_t
    hub = y0 + 0.5
    rim = L.ring_r - 0.33
    body = yrevolve([(0.95, y0), (2.4, y0), (2.7, y0 + 0.2), (5.9, y0 + 0.2), (6.1, y0), (rim, y0), (rim, y1 - 0.1), (rim - 0.1, y1), (2.5, y1), (2.35, hub), (0.95, hub)], segments=64, closed=True)
    holes = [ycyl(0.235, y0 - 0.2, y1 + 0.2, x, z, 12) for x, z in bolt_circle(6, L.fly_bc, 90.0)]
    holes += [ycyl(0.19, y1 - 0.6, y1 + 0.2, x, z, 10) for x, z in bolt_circle(6, 5.9, 60.0)]  # pressure plate's
    body.cut(*holes)
    teeth_out = gear_outline(L.fly_teeth, L.ring_r / (1.0 + 2.0 / L.fly_teeth))
    ring = yprism(teeth_out, y0 + 0.02, y0 + 0.42)
    ring.cut(ycyl(rim - 0.02, y0 - 0.5, y0 + 0.9, segments=64))
    return body.join(ring)


def rear_plate(L):
    """The thin plate between block and bellhousing: round the flange, down the right side to the starter."""
    starter = L.starter
    c = (0.0, 0.7)
    outline = arc(8.15, -14.0, 186.0, 40, centre=c) + arc(2.75, 165.0, 305.0, 16, centre=starter)
    outline += [(-4.4, -4.2), (-3.6, -0.35), (3.6, -0.35)] + arc(6.9, -9.0, -14.0, 3, centre=c)
    plate = yprism(outline, 0.0, L.plate_t)
    return plate.cut(ycyl(2.45, -1.0, 1.0, segments=40), ycyl(2.065, -1.0, 1.0, starter[0], starter[1], 32), *[ycyl(0.23, -1.0, 1.0, x, z, 12) for x, z in L.bell_bolts + [L.starter_ear]], *[ycyl(0.26, -1.0, 1.0, x, z, 14) for x, z in L.dowels])


# --------------------------------------------------------------------------- build


def build(b, L):
    # ---- pistons and rods: one set of meshes, eight placements
    rod_mesh = connecting_rod(L).mesh("connecting_rod")
    cap_mesh = rod_cap(L).mesh("rod_cap")
    shell_mesh = bearing_shells(L.rodj_r, 0.06, L.rod_bearing_w).mesh("rod_bearing")
    piston_mesh = piston(L).mesh("piston")
    rings_mesh = piston_rings(L).mesh("piston_rings")
    pin_mesh = ytube(L.pin_r, 0.3, -L.pin_len / 2.0, L.pin_len / 2.0, segments=24, chamfer=0.02).mesh("piston_pin")
    nut = fasteners.nut_mesh(DRAWN["rod_nut"])
    for n in range(1, 9):
        base = f"eng.rot.cyl_{n}"
        big, small = L.crankpin(n), L.wrist(n)
        way = small - big
        lean = math.degrees(math.atan2(way.x, way.z))
        for part, mesh in (("rod_cap", cap_mesh), ("rod_bearing", shell_mesh), ("rod", rod_mesh)):
            b.part(f"{base}.{part}", mesh, at=big, rot=(0.0, lean, 0.0))
        bank = L.rot(L.side_of(n))
        b.part(f"{base}.pin", pin_mesh, at=small, rot=bank)
        b.part(f"{base}.rings", rings_mesh, at=small, rot=bank)
        b.part(f"{base}.piston", piston_mesh, at=small, rot=bank)
        placements = []
        for s in (-1.0, 1.0):
            px, pz = _spin(s * ROD_BOLT_X, -ROD_SHOULDER, lean)
            placements.append(((big.x + px, big.y, big.z + pz), -way))
        b.fasteners(f"{base}.rod_cap.nut", f"No. {n} rod nut", nut, placements)

    # ---- main caps and bearings
    cap_std, cap_rear = main_cap(L).mesh("main_cap"), main_cap(L, rear=True).mesh("main_cap_rear")
    shell_std = bearing_shells(L.main_r, L.shell_t, L.main_w - 0.02).mesh("main_bearing")
    shell_thrust = bearing_shells(L.main_r, L.shell_t, L.main_w, flange=0.3, flange_t=(L.main_w3 - L.main_w) / 2.0).mesh("main_bearing_thrust")
    size, length = DRAWN["main_bolt"]
    bolt = fasteners.bolt_mesh(size, length)
    for k, y in L.main_y.items():
        b.part(f"eng.rot.main_cap_{k}", cap_rear if k == 5 else cap_std, at=(0.0, y, 0.0))
        b.part(f"eng.rot.main_bearing_{k}", shell_thrust if k == 3 else shell_std, at=(0.0, y, 0.0))
        b.fasteners(
            f"eng.rot.main_cap_{k}.bolt",
            f"No. {k} main cap bolt",
            bolt,
            [((s * L.cap_bolt_x, y, L.cap_foot_z), (0.0, 0.0, -1.0)) for s in (-1.0, 1.0)],
        )

    # ---- rear end
    b.part("eng.rot.flywheel", flywheel(L), origin=(0.0, L.flange_y, 0.0))
    radius, seat = L.fly_bc, L.flange_y + 0.5
    placements = []
    for i in range(6):  # clockwise from the top, seen from behind
        a = math.radians(60.0 * i)
        placements.append(((-radius * math.sin(a), seat, radius * math.cos(a)), (0.0, 1.0, 0.0)))
    b.fasteners("eng.rot.flywheel.bolt", "Flywheel bolt", fasteners.bolt_mesh("7/16", 0.9375), placements)
    b.part("eng.rot.rear_plate", rear_plate(L), origin=(0.0, 0.0, 0.0))
    seal = yrevolve([(1.9, -0.8), (L.rear_bore_r, -0.8), (L.rear_bore_r, -0.46), (2.08, -0.46), (2.0, -0.62), (1.9, -0.56)], segments=40, closed=True)
    b.part("eng.rot.rear_seal", seal, origin=(0.0, -0.6, 0.0))
    pilot = ytube(0.69, DRAWN["pilot_d"] / 2.0 + 0.004, L.flange_y - 0.6, L.flange_y - 0.03, segments=24, chamfer=0.03)
    b.part("eng.rot.pilot_bearing", pilot, origin=(0.0, L.flange_y - 0.3, 0.0))
    b.part("eng.rot.crankshaft", crankshaft(L), origin=(0.0, -10.36, 0.0))
