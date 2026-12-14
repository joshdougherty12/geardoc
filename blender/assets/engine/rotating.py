"""Crankshaft, main caps and bearings, rods, pistons, flywheel and the parts at the rear of the block."""

import math

from f150 import fasteners
from f150.shapes import bolt_circle, gear_outline, ycyl, yprism, yrevolve, ytube
from f150.solid import Solid, arc, circle, lugs

from .block import REAR_PLATE
from .layout import DRAWN

CAP_FOOT_Z = -1.20  # underside of a main cap's feet, where the bolt heads sit
CAP_BOLT_X = 1.90
ROD_BOLT_X = 1.50
ROD_SHOULDER = 0.80
CW_RADIUS = 2.62  # counterweights have to pass under the piston skirts


def _spin(x, z, degrees):
    """Rotate a point in the X-Z plane about +Y (positive turns +Z toward +X)."""
    a = math.radians(degrees)
    return x * math.cos(a) + z * math.sin(a), -x * math.sin(a) + z * math.cos(a)


# --------------------------------------------------------------------------- crankshaft


def _cheek(L, throw_deg):
    """Outline (X, Z) of one crank cheek with its counterweight, for a throw at ``throw_deg``."""
    points = arc(CW_RADIUS, 198.0, 342.0, 16)
    points.append((1.68, -0.30))
    points += arc(1.42, -12.0, 192.0, 14, centre=(0.0, L.throw))
    points.append((-1.68, -0.30))
    return [_spin(x, z, throw_deg) for x, z in points]


def crankshaft(L):
    crank = None

    def add(solid):
        nonlocal crank
        crank = solid if crank is None else crank.join(solid)

    for k in range(1, 8):
        y, w = L.main_y[k], L.main_w[k]
        add(ycyl(L.main_d / 2.0, y - w / 2.0 - 0.02, y + w / 2.0 + 0.02, segments=40))
    for n in range(1, 7):
        tx, tz = L.throw_xz(n)
        y = L.cyl_y[n]
        add(ycyl(L.rodj_d / 2.0, y - L.rodj_w / 2.0 - 0.02, y + L.rodj_w / 2.0 + 0.02, tx, tz, 40))
        outline = _cheek(L, L.throw_deg[n])
        add(yprism(outline, L.main_y[n] + L.main_w[n] / 2.0, y - L.rodj_w / 2.0))
        add(yprism(outline, y + L.rodj_w / 2.0, L.main_y[n + 1] - L.main_w[n + 1] / 2.0))

    # Rear: seal surface and flywheel flange with its six threaded holes and the pilot bore.
    rear_main = L.main_y[7] + L.main_w[7] / 2.0
    flange = ycyl(1.80, rear_main - 0.02, L.flange_y, segments=48, chamfer=0.04)
    holes = [ycyl(0.20, L.flange_y - 0.75, L.flange_y + 0.1, x, z, 12) for x, z in bolt_circle(6, L.fw_bolt_circle / 2.0, 90.0)]
    holes.append(ycyl(0.69, L.flange_y - 0.82, L.flange_y + 0.1, segments=24))
    add(flange.cut(*holes))

    # Front: gear seat, then the damper seat, drilled and tapped for the damper bolt.
    front_main = L.main_y[1] - L.main_w[1] / 2.0
    step = L.front - 1.25
    add(ycyl(0.875, step, front_main + 0.02, segments=32))
    snout = ycyl(0.72, L.snout_end, step + 0.02, segments=32, chamfer=0.05)
    snout.cut(ycyl(0.32, L.snout_end - 0.1, L.snout_end + 2.2, segments=14))
    add(snout)
    # Keys for the gear and for the damper.
    add(Solid.block(-0.095, 0.095, step + 0.05, L.front - 0.2, 0.70, 0.93))
    add(Solid.block(-0.095, 0.095, L.snout_end + 0.15, step - 0.1, 0.55, 0.78))
    return crank


# --------------------------------------------------------------------------- main caps and bearings


def main_cap(L, width, rear=False):
    """Main bearing cap centred on the journal, drawn around the origin (feet up against z = 0)."""
    if rear:
        # The rear cap is a half round: the oil pan's rear seal wraps it.
        outline = arc(L.rear_cap_r, 180.0, 360.0, 28)
    else:
        outline = [(-2.55, 0.0), (-2.55, CAP_FOOT_Z), (-1.55, CAP_FOOT_Z)]
        outline += arc(2.15, 232.0, 308.0, 10)
        outline += [(1.55, CAP_FOOT_Z), (2.55, CAP_FOOT_Z), (2.55, 0.0)]
    cap = yprism(outline, -width / 2.0, width / 2.0)
    cuts = [ycyl(L.main_d / 2.0 + 0.085, -width, width, segments=40)]
    for x in (-CAP_BOLT_X, CAP_BOLT_X):
        cuts.append(Solid.cyl(0.27, CAP_FOOT_Z - 0.2, 0.2, 14).move(x, 0.0, 0.0))
    if rear:
        # The rear cap carries the lower half of the seal bore, and spot faces for its bolt heads.
        cuts.append(ycyl(2.26, width / 2.0 - 0.34, width, segments=40))
        for x in (-CAP_BOLT_X, CAP_BOLT_X):
            cuts.append(Solid.cyl(0.56, -3.0, CAP_FOOT_Z, 20).move(x, 0.0, 0.0))
        return cap.cut(*cuts)
    cap.cut(*cuts)
    return cap.bevel(0.04, 60.0)


def bearing_shells(journal_d, wall, width, flange=0.0, flange_t=0.085):
    """Upper and lower shell as one part: a ring split on the horizontal.

    ``flange`` adds thrust faces of that radial height on both ends.
    """
    r_in = journal_d / 2.0 + 0.001
    ring = ytube(r_in + wall, r_in, -width / 2.0, width / 2.0, segments=40)
    if flange > 0.0:
        for side in (-1.0, 1.0):
            y0 = side * (width / 2.0 - 0.01)
            y1 = side * (width / 2.0 + flange_t)
            ring.fuse(ytube(r_in + wall + flange, r_in + 0.04, min(y0, y1), max(y0, y1), segments=40))
    ring.cut(Solid.block(-3.0, 3.0, -width, width, -0.012, 0.012))
    return ring


# --------------------------------------------------------------------------- rods


def _big_end_blank(L):
    blank = ycyl(1.50, -L.rod_w / 2.0, L.rod_w / 2.0, segments=40)
    blank.fuse(Solid.block(-1.80, 1.80, -L.rod_w / 2.0, L.rod_w / 2.0, -ROD_SHOULDER, ROD_SHOULDER, chamfer=0.05))
    return blank


def _big_end_cuts(L):
    cuts = [ycyl(L.rodj_d / 2.0 + 0.066, -1.0, 1.0, segments=40)]
    for x in (-ROD_BOLT_X, ROD_BOLT_X):
        cuts.append(Solid.cyl(0.19, -2.0, 2.0, 12).move(x, 0.0, 0.0))
    return cuts


def connecting_rod(L):
    """Rod with its two pressed-in bolts. Big end at the origin, small end straight up."""
    rod = _big_end_blank(L)
    beam_w = 0.74
    beam = Solid.loft(
        [
            [(-0.62, -beam_w / 2, 1.05), (0.62, -beam_w / 2, 1.05), (0.62, beam_w / 2, 1.05), (-0.62, beam_w / 2, 1.05)],
            [(-0.42, -beam_w / 2, L.rod_len - 0.55), (0.42, -beam_w / 2, L.rod_len - 0.55), (0.42, beam_w / 2, L.rod_len - 0.55), (-0.42, beam_w / 2, L.rod_len - 0.55)],
        ]
    )
    small = ycyl(0.80, -0.56, 0.56, 0.0, L.rod_len, 32)
    rod.fuse(beam, small)
    cuts = _big_end_cuts(L)
    cuts.append(Solid.block(-3.0, 3.0, -2.0, 2.0, -3.0, 0.0))  # everything below the parting line is the cap
    cuts.append(ycyl(L.pin_d / 2.0, -1.0, 1.0, 0.0, L.rod_len, 24))
    # I-beam pockets on both faces of the beam.
    for side in (-1.0, 1.0):
        pocket = Solid.loft(
            [
                [(-0.36, 0.0, 1.55), (0.36, 0.0, 1.55), (0.36, 0.4, 1.55), (-0.36, 0.4, 1.55)],
                [(-0.20, 0.0, L.rod_len - 1.15), (0.20, 0.0, L.rod_len - 1.15), (0.20, 0.4, L.rod_len - 1.15), (-0.20, 0.4, L.rod_len - 1.15)],
            ]
        )
        pocket.move(0.0, side * 0.21 - (0.0 if side > 0 else 0.4), 0.0)
        cuts.append(pocket)
    # Oil squirt hole in the big end.
    cuts.append(Solid.cyl(0.05, 0.0, 2.2, 8).rot("y", 35.0))
    rod.cut(*cuts)
    # Rod bolts: head on the rod's shoulder, thread through the cap.
    for x in (-ROD_BOLT_X, ROD_BOLT_X):
        bolt = Solid.cyl(0.1875, -ROD_SHOULDER - 0.42, ROD_SHOULDER, 12)
        bolt.join(Solid.cyl(0.30, ROD_SHOULDER, ROD_SHOULDER + 0.2, 12, chamfer=0.04))
        rod.join(bolt.move(x, 0.0, 0.0))
    return rod


def rod_cap(L):
    cap = _big_end_blank(L)
    cuts = _big_end_cuts(L)
    cuts.append(Solid.block(-3.0, 3.0, -2.0, 2.0, 0.0, 3.0))
    return cap.cut(*cuts)


# --------------------------------------------------------------------------- pistons

RING_GROOVES = [(0.78, 0.97), (1.14, 1.22), (1.38, 1.46)]  # heights above the pin centre: oil, second, top


def piston(L):
    """Piston drawn around its pin centre, crown up, pin along Y, notch toward the front."""
    r = L.bore / 2.0 - 0.005
    top = L.comp_h
    profile = [(r - 0.07, -1.49), (r, -1.43)]
    for z0, z1 in RING_GROOVES:
        profile += [(r, z0), (r - 0.18, z0), (r - 0.18, z1), (r, z1)]
    profile += [(r - 0.01, top - 0.04), (r - 0.05, top)]
    body = Solid.revolve(profile, 48)
    body.cut(Solid.cyl(1.66, -2.0, top - 0.46, 40))
    bosses = [ycyl(0.80, s * 0.62 if s > 0 else -1.86, 1.86 if s > 0 else -0.62, segments=28) for s in (1.0, -1.0)]
    body.fuse(*bosses)
    cuts = [ycyl(L.pin_d / 2.0, -2.5, 2.5, segments=24)]
    for s in (1.0, -1.0):
        y0, y1 = (1.62, 2.4) if s > 0 else (-2.4, -1.62)
        cuts.append(Solid.block(-1.45, 1.45, y0, y1, -1.7, 0.62))
    cuts.append(Solid.block(-0.11, 0.11, -r - 0.1, -r + 0.2, top - 0.07, top + 0.1))  # the "front" notch
    body.cut(*cuts)
    return body


def piston_rings(L):
    r = L.bore / 2.0
    rings = None
    for index, (z0, z1) in enumerate(RING_GROOVES):
        ring = Solid.tube(r, r - 0.17, z0 + 0.008, z1 - 0.008, 48)
        ring.cut(Solid.block(-0.02, 0.02, 0.0, 3.0, z0 - 0.1, z1 + 0.1).rot("z", 120.0 * index))
        rings = ring if rings is None else rings.join(ring)
    return rings


# --------------------------------------------------------------------------- flywheel and rear parts


def flywheel(L):
    y0, y1 = L.fw_y0, L.fw_y1
    hub_face = y1 - 0.35
    body = yrevolve(
        [(0.95, y0), (5.60, y0), (5.75, y0 - 0.33), (6.95, y0 - 0.33), (6.95, y1), (2.90, y1), (2.75, hub_face), (0.95, hub_face)],
        segments=72,
        closed=True,
    )
    holes = [ycyl(0.235, y0 - 0.2, y1 + 0.2, x, z, 14) for x, z in bolt_circle(6, L.fw_bolt_circle / 2.0, 90.0)]
    body.cut(*holes)
    tip = L.ring_gear_od / 2.0
    pitch = tip / (1.0 + 2.0 / L.ring_teeth)
    teeth = yprism(gear_outline(L.ring_teeth, pitch), y0 - 0.28, y0 + 0.17)
    teeth.cut(ycyl(6.80, y0 - 0.5, y0 + 0.4, segments=72))  # a ring shrunk on to the rim, not a disc
    return body.join(teeth)


def rear_plate(L):
    outline = lugs([(x, z, 0.95) for x, z in REAR_PLATE] + [(0.0, 7.6, 2.3), (L.starter_x, L.starter_z, 2.9)], 0.95, steps=8)
    plate = yprism(outline, L.rear, L.rear + L.plate_t)
    cuts = [ycyl(2.55, -0.5, 0.5, segments=40)]
    cuts.append(ycyl(1.95, -0.5, 0.5, L.starter_x, L.starter_z, 32))
    return plate.cut(*cuts)


# --------------------------------------------------------------------------- build


def build(b, L):
    # Pistons, rods and their hardware: one set of meshes, six placements.
    rod_mesh = connecting_rod(L).mesh("connecting_rod")
    cap_mesh = rod_cap(L).mesh("rod_cap")
    rod_bearing_mesh = bearing_shells(L.rodj_d, 0.065, 1.0).mesh("rod_bearing")
    piston_mesh = piston(L).mesh("piston")
    rings_mesh = piston_rings(L).mesh("piston_rings")
    pin_mesh = ytube(L.pin_d / 2.0, 0.31, -L.pin_len / 2.0, L.pin_len / 2.0, segments=24, chamfer=0.02).mesh("piston_pin")
    rod_nut = fasteners.nut_mesh(DRAWN["rod_nut"])

    for n in range(1, 7):
        base = f"eng.rot.cyl_{n}"
        y = L.cyl_y[n]
        tx, tz = L.throw_xz(n)
        lean = -L.rod_angle(n)  # rotation about +Y that points the rod's own +Z at the pin
        pin_z = L.pin_z(n)
        b.part(f"{base}.rod_cap", cap_mesh, at=(tx, y, tz), rot=(0.0, lean, 0.0))
        b.part(f"{base}.rod_bearing", rod_bearing_mesh, at=(tx, y, tz), rot=(0.0, lean, 0.0))
        b.part(f"{base}.rod", rod_mesh, at=(tx, y, tz), rot=(0.0, lean, 0.0))
        b.part(f"{base}.pin", pin_mesh, at=(0.0, y, pin_z))
        b.part(f"{base}.rings", rings_mesh, at=(0.0, y, pin_z))
        b.part(f"{base}.piston", piston_mesh, at=(0.0, y, pin_z))
        down = _spin(0.0, -1.0, lean)
        placements = []
        for x in (ROD_BOLT_X, -ROD_BOLT_X):
            px, pz = _spin(x, -ROD_SHOULDER, lean)
            placements.append(((tx + px, y, tz + pz), (down[0], 0.0, down[1])))
        b.fasteners(f"{base}.rod_cap.nut", f"No. {n} rod nut", rod_nut, placements)

    # Main caps and bearings.
    cap_mesh_std = main_cap(L, L.main_w[1]).mesh("main_cap")
    cap_mesh_rear = main_cap(L, L.main_w[7], rear=True).mesh("main_cap_rear")
    shell_std = bearing_shells(L.main_d, 0.084, 0.92).mesh("main_bearing")
    # No. 5 takes thrust: its cap is narrower and the flanged shells fill the difference.
    thrust_w = L.main_w[5] - 0.18
    cap_mesh_thrust = main_cap(L, thrust_w).mesh("main_cap_thrust")
    shell_thrust = bearing_shells(L.main_d, 0.084, thrust_w, flange=0.34).mesh("main_bearing_thrust")
    shell_rear = bearing_shells(L.main_d, 0.084, 1.10).mesh("main_bearing_rear")
    size, length = DRAWN["main_bolt"]
    main_bolt = fasteners.bolt_mesh(size, length, head="flange")
    # One bolt has a stud on its head: the oil inlet tube's brace is nutted to it.
    stud_bolt = fasteners.bolt_mesh(size, length, head="flange", top_stud=(DRAWN["pickup_nut"], 0.85))
    for k in range(1, 8):
        y = L.main_y[k]
        b.part(f"eng.rot.main_cap_{k}", cap_mesh_rear if k == 7 else cap_mesh_thrust if k == 5 else cap_mesh_std, at=(0.0, y, 0.0))
        b.fasteners(
            f"eng.rot.main_cap_{k}.bolt",
            f"No. {k} main cap bolt",
            main_bolt,
            [
                ((CAP_BOLT_X, y, CAP_FOOT_Z), (0.0, 0.0, -1.0), stud_bolt if k == L.pickup_brace_main else main_bolt),
                ((-CAP_BOLT_X, y, CAP_FOOT_Z), (0.0, 0.0, -1.0)),
            ],
        )
    for k in range(1, 8):
        mesh = shell_thrust if k == 5 else shell_rear if k == 7 else shell_std
        b.part(f"eng.rot.main_bearing_{k}", mesh, at=(0.0, L.main_y[k], 0.0))

    # Flywheel and its bolts, numbered clockwise from the top as seen from behind the engine.
    b.part("eng.rot.flywheel", flywheel(L), origin=(0.0, L.fw_y0, 0.0), material="cast_iron_machined")
    size, length = DRAWN["flywheel_bolt"]
    bolt = fasteners.bolt_mesh(size, length)
    hub_face = L.fw_y1 - 0.35
    radius = L.fw_bolt_circle / 2.0
    placements = []
    for i in range(6):
        a = math.radians(60.0 * i)
        placements.append(((-radius * math.sin(a), hub_face, radius * math.cos(a)), (0.0, 1.0, 0.0)))
    b.fasteners("eng.rot.flywheel.bolt", "Flywheel bolt", bolt, placements)

    b.part("eng.rot.rear_plate", rear_plate(L), origin=(0.0, L.rear, 0.0))
    b.part("eng.rot.rear_seal", yrevolve([(1.80, -0.47), (2.25, -0.47), (2.25, -0.03), (2.05, -0.03), (1.98, -0.2), (1.80, -0.12)], segments=48, closed=True), origin=(0.0, -0.25, 0.0))
    b.part("eng.rot.pilot_bearing", ytube(0.69, L.pilot_d / 2.0 + 0.004, L.flange_y - 0.58, L.flange_y - 0.03, segments=24, chamfer=0.03), origin=(0.0, L.flange_y - 0.3, 0.0))
    b.part("eng.rot.crankshaft", crankshaft(L), origin=(0.0, L.mid_y, 0.0))
