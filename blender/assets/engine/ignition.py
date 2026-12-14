"""Duraspark II ignition on the engine: distributor, cap, rotor and wires, coil, spark plugs,
and the engine end of the harness wires that run to the module on the fender apron.

The distributor's parts are drawn in the distributor's own frame (origin at its
seat on the block, +Z up the shaft, +Y to the rear of the engine, +X outboard)
and stood on the block afterwards. What is published is the firing order, the
rotation, the large cap on an adapter ring and the hold-down bolt; every size
and every wire route is an estimate.
"""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import cyl_between, gear, gear_outline, hex_bar, zprism
from f150.solid import Solid, fillet_path

from .carburetor import VACUUM_PORT
from .layout import DRAWN, FIRING_ORDER

BOWL_R = 1.62
BOWL_Z0, BOWL_Z1 = 3.00, 4.25
CAP_R = 2.25
CAP_Z0 = 5.20  # top of the adapter ring, where the cap sits
TOWER_R = 1.50  # circle the six plug towers stand on
TOWER_TOP = 7.25
CLAMP_TOP = 0.32
PLUG_TOP = 2.25  # spark plug terminal, from the seat
WIRE_R = 0.14


class Frame:
    """The distributor's frame, for turning its local coordinates into the engine's."""

    def __init__(self, L):
        self.o = L.dist_seat.copy()
        self.ez = L.dist_axis.normalized()
        self.ey = Vector((0.0, 1.0, 0.0))
        self.ex = self.ey.cross(self.ez).normalized()

    def w(self, x, y, z):
        return self.o + self.ex * x + self.ey * y + self.ez * z

    def put(self, solid):
        return solid.aim(self.ez, self.o)


def tower_xy(cylinder):
    """Where a cylinder's tower stands: No. 1 at the rear, then the firing order clockwise seen from above."""
    k = FIRING_ORDER.index(cylinder)
    a = math.radians(60.0 * k)
    return TOWER_R * math.sin(a), TOWER_R * math.cos(a)


# --------------------------------------------------------------------------- distributor


def housing(L, advance=True):
    """Housing and shaft. ``advance`` draws the arm the vacuum advance bolts to."""
    profile = [(0.50, -1.40), (0.50, 0.0), (0.74, 0.0), (0.74, 0.22), (0.56, 0.30), (0.56, 2.45), (1.20, 2.75), (BOWL_R - 0.06, BOWL_Z0)]
    profile += [(BOWL_R, BOWL_Z0 + 0.10), (BOWL_R, BOWL_Z1), (BOWL_R - 0.12, BOWL_Z1), (BOWL_R - 0.12, BOWL_Z0 + 0.20), (1.10, 2.95), (0.30, 2.95), (0.30, -1.40)]
    body = Solid.revolve(profile, 40, closed=True)
    if advance:
        body.join(Solid.block(0.50, 1.25, -1.97, -1.25, 3.12, 3.48))
    shaft = Solid.cyl(0.25, -2.27, 4.80, 16)
    drive = gear(13, L.dist_gear_r, 0.60, helix_deg=-35.0, addendum=0.05, sections=3).move(0.0, 0.0, -2.15)
    body.join(shaft, drive, material=1)
    return body


def clamp():
    plate = Solid.block(-0.40, 0.40, 0.40, 1.42, 0.22, CLAMP_TOP)
    plate.cut(Solid.cyl(0.58, 0.0, 0.5, 20), Solid.cyl(0.17, 0.0, 0.5, 10).move(0.0, 1.02, 0.0))
    heel = Solid.block(-0.40, 0.40, 1.36, 1.42, 0.0, CLAMP_TOP)
    return plate.join(heel)


def armature():
    star = zprism(gear_outline(6, 0.62, 0.17, 0.12), 3.55, 3.80)
    hub = Solid.tube(0.42, 0.25, 3.42, 3.95, 20)
    return star.join(hub)


def stator(F):
    """Pickup plate, coil and grommet, with the pigtail out to its plug. Returned in engine coordinates."""
    plate = Solid.tube(1.45, 0.50, 3.22, 3.34, 32)
    coil = Solid.block(0.78, 1.38, -0.30, 0.30, 3.34, 3.86)
    grommet = Solid.block(1.38, 1.82, -0.22, 0.22, 3.38, 3.82).rot("z", 20.0)
    part = F.put(plate.join(coil, grommet))
    g = (math.cos(math.radians(20.0)), math.sin(math.radians(20.0)))
    # Out of the grommet, a short droop, then up and forward toward the harness.
    path = [F.w(1.74 * g[0], 1.74 * g[1], 3.60), F.w(2.7 * g[0], 2.7 * g[1], 3.45), Vector((10.3, -14.3, 7.9)), Vector((11.0, -15.1, 8.6))]
    route = fillet_path(path, 0.5, 5)
    part.join(Solid.pipe(route, 0.16, 10))
    end = Vector(path[-1])
    along = (Vector(path[-1]) - Vector(path[-2])).normalized()
    part.join(Solid.block(-0.30, 0.30, -0.19, 0.19, -0.10, 0.80).aim(along, end))
    return part, end + along * 0.80, along


def cap_adapter():
    profile = [(BOWL_R - 0.12, BOWL_Z1 - 0.30), (BOWL_R - 0.12, BOWL_Z1), (BOWL_R + 0.10, BOWL_Z1), (CAP_R, 4.80), (CAP_R, CAP_Z0), (CAP_R - 0.10, CAP_Z0), (CAP_R - 0.10, 4.85), (BOWL_R - 0.02, 4.36), (BOWL_R - 0.22, 4.36), (BOWL_R - 0.22, BOWL_Z1 - 0.30)]
    return Solid.revolve(profile, 40, closed=True)


def rotor():
    hub = Solid.cyl(0.46, 4.70, 5.50, 20, chamfer=0.05)
    arm = Solid.block(-0.24, 0.24, 0.0, 1.80, 5.30, 5.46)
    tip = Solid.block(-0.12, 0.12, 1.55, 1.92, 5.46, 5.52)
    spring = Solid.block(-0.10, 0.10, -0.05, 0.60, 5.50, 5.56)
    return hub.join(arm, tip, spring)


def cap():
    shell = [(CAP_R, CAP_Z0), (CAP_R, 5.75), (1.95, 6.35), (0.60, 6.50), (0.02, 6.50), (0.02, 6.40), (0.55, 6.40), (1.88, 6.26), (CAP_R - 0.10, 5.72), (CAP_R - 0.10, CAP_Z0)]
    body = Solid.revolve(shell, 48, closed=True)
    for cylinder in range(1, 7):
        x, y = tower_xy(cylinder)
        body.join(Solid.cyl(0.36, 6.20, TOWER_TOP, 16, chamfer=0.05).move(x, y, 0.0))
    body.join(Solid.cyl(0.38, 6.40, TOWER_TOP + 0.10, 16, chamfer=0.05))
    return body


def vacuum_advance():
    can = Solid.cyl(0.95, 0.0, 0.55, 28, chamfer=0.12).rot("x", 90).move(0.90, -1.95, 3.30)
    dome = Solid.cyl(0.55, 0.0, 0.22, 20, chamfer=0.08).rot("x", 90).move(0.90, -2.50, 3.30)
    nipple = cyl_between((0.90, -2.70, 3.30), (0.90, -3.15, 3.30), 0.10, 10)
    return can.join(dome, nipple)


# --------------------------------------------------------------------------- coil and plugs


def coil_position(L):
    return L.head_left + 1.35, L.main_y[2]


def coil(L):
    x, y = coil_position(L)
    can = Solid.cyl(1.05, 10.30, 14.30, 32, chamfer=0.08)
    top = Solid.revolve([(0.0, 14.25), (1.05, 14.25), (0.98, 14.55), (0.55, 14.70), (0.42, 15.45), (0.30, 15.45), (0.30, 15.0), (0.0, 15.0)], 28)
    can.join(top)
    posts = [Solid.cyl(0.09, 14.60, 14.92, 8).move(0.0, s * 0.62, 0.0) for s in (-1.0, 1.0)]
    can.join(*posts, material=1)
    return can.move(x, y, 0.0)


def coil_bracket(L):
    x, y = coil_position(L)
    band = Solid.tube(1.12, 1.05, 11.60, 12.50, 32).move(x, y, 0.0)
    tab = Solid.block(L.head_left, x - 0.95, y - 0.50, y + 0.50, 11.60, 12.50)
    return band.join(tab)


def coil_connector(L):
    """Horseshoe connector over the coil's two primary posts, open toward the engine."""
    x, y = coil_position(L)
    shoe = Solid.tube(0.98, 0.48, 14.74, 15.02, 28)
    shoe.cut(Solid.block(-1.2, -0.1, -0.40, 0.40, 14.6, 15.2))
    tail = Solid.block(0.90, 1.35, -0.26, 0.26, 14.74, 15.02)
    return shoe.join(tail).move(x, y, 0.0)


def spark_plug():
    shell = Solid.cyl(0.35, -0.50, 0.0, 16, chamfer=0.04)
    shell.join(Solid.cyl(0.50, 0.0, 0.08, 20), hex_bar(DRAWN["plug_hex"], 0.08, 0.42), Solid.cyl(0.36, 0.42, 0.62, 16), Solid.cyl(0.11, 1.88, PLUG_TOP, 10, chamfer=0.03))
    insulator = Solid.revolve([(0.0, 0.60), (0.27, 0.60), (0.27, 0.90), (0.23, 1.00), (0.25, 1.10), (0.22, 1.20), (0.24, 1.30), (0.20, 1.90), (0.0, 1.90)], 16)
    shell.join(insulator, material=1)
    return shell


def lead(points, boots, radius=WIRE_R):
    """High-tension lead along ``points`` with a boot on each ``(start, end)`` pair in ``boots``."""
    wire = Solid.pipe(fillet_path([tuple(p) for p in points], 0.55, 5), radius, 10)
    for start, end in boots:
        wire.join(cyl_between(tuple(start), tuple(end), radius + 0.11, 12, chamfer=0.04))
    return wire


def plug_lead(L, F, cylinder):
    x, y = tower_xy(cylinder)
    top = F.w(x, y, TOWER_TOP)
    a = top + F.ez * 1.0
    seat = L.plug_seat(cylinder)
    out = L.plug_out
    d = seat + out * 3.9
    forward = cylinder <= 3
    rank = {1: 2, 2: 1, 3: 0, 4: 0, 5: 1, 6: 2}[cylinder]
    lane_x = 7.0 if forward else 6.5
    lane_z = 13.70 + 0.36 * rank
    sign = -1.0 if forward else 1.0
    points = [top - F.ez * 0.25, a]
    if cylinder == 3:
        points += [Vector((9.0, -16.7, 12.9)), seat + out * 4.3]
    elif cylinder == 4:
        points += [Vector((7.2, -12.6, 13.2)), seat + out * 4.3]
    else:
        if cylinder == 5:
            points.append(Vector((9.1, -12.2, 12.8)))
        # Rise to its own lane beside the head, run along it, then drop to the plug.
        points.append(Vector((lane_x, a.y + sign * 1.1, lane_z)))
        points.append(Vector((lane_x, seat.y - sign * 0.9, lane_z)))
        points.append(d)
    points.append(seat + out * (PLUG_TOP - 0.4))
    boots = [(top - F.ez * 0.30, top + F.ez * 0.75), (seat + out * 1.5, seat + out * 3.1)]
    return lead(points, boots)


def coil_lead(L, F):
    x, y = coil_position(L)
    centre = F.w(0.0, 0.0, TOWER_TOP + 0.10)
    points = [Vector((x, y, 15.25)), Vector((x, y, 16.5)), Vector((6.6, -22.0, 16.2)), Vector((8.9, -20.6, 15.4)), Vector((8.9, -15.4, 15.2)), centre + F.ez * 1.3, centre - F.ez * 0.25]
    boots = [(Vector((x, y, 15.20)), Vector((x, y, 16.05))), (centre - F.ez * 0.30, centre + F.ez * 0.75)]
    return lead(points, boots)


# --------------------------------------------------------------------------- build


def build(b, L):
    F = Frame(L)

    # ---- wires and plugs
    plug = spark_plug().mesh("spark_plug")
    for cylinder in range(1, 7):
        b.part(f"eng.ign.plug_wire_{cylinder}", plug_lead(L, F, cylinder))
    b.part("eng.ign.coil_wire", coil_lead(L, F))
    for cylinder in range(1, 7):
        b.part(f"eng.ign.plug_{cylinder}", plug, at=tuple(L.plug_seat(cylinder)), aim=tuple(L.plug_out), material=["zinc_plated", "plastic_natural"])

    # ---- distributor, top down
    b.part("eng.ign.cap", F.put(cap()))
    b.part("eng.ign.rotor", F.put(rotor()))
    b.part("eng.ign.cap_adapter", F.put(cap_adapter()))
    b.part("eng.ign.armature", F.put(armature()))
    stator_solid, plug_end, plug_dir = stator(F)
    b.part("eng.ign.stator", stator_solid)
    b.part("eng.ign.vacuum_advance", F.put(vacuum_advance()))
    bx, by, bz = L.carb_base
    port = Vector((bx + VACUUM_PORT[0], by + VACUUM_PORT[1], bz + VACUUM_PORT[2]))
    hose = [F.w(0.90, -2.85, 3.30), F.w(0.90, -3.90, 3.30), Vector((9.6, -18.9, 10.5)), Vector((9.9, -17.9, 15.6)), Vector((4.3, -15.2, port.z)), Vector((port.x + 1.4, port.y, port.z)), port - Vector((0.35, 0.0, 0.0))]
    b.part("eng.ign.vacuum_hose", Solid.pipe(fillet_path([tuple(p) for p in hose], 0.8, 6), 0.15, 10))
    b.part("eng.ign.dist_clamp", F.put(clamp()))
    b.fasteners(
        "eng.ign.dist_clamp.bolt",
        "Distributor hold-down bolt",
        fasteners.bolt_mesh("5/16", 0.875, head="lock"),
        [(tuple(F.w(0.0, 1.02, CLAMP_TOP)), tuple(F.ez))],
    )
    b.part("eng.ign.distributor", F.put(housing(L)), origin=tuple(F.w(0.0, 0.0, 2.0)), material=["aluminum_cast", "steel_machined"])
    b.part("eng.ign.dist_o_ring", F.put(Solid.torus(0.50, 0.06, 24, 8).move(0.0, 0.0, -0.15)))

    # ---- coil
    x, y = coil_position(L)
    b.part("eng.ign.coil_connector", coil_connector(L))
    b.part("eng.ign.coil", coil(L), material=["plastic_black", "brass"])
    b.part("eng.ign.coil_bracket", coil_bracket(L))

    # ---- harness: the engine end of the wires to the module on the fender apron
    loom = L.loom  # where the chassis harness takes over
    side = plug_dir.cross(Vector((0.0, 0.0, 1.0))).normalized()
    for index, node in enumerate(("eng.ign.w144", "eng.ign.w147", "eng.ign.w60")):
        shift = Vector((0.0, 0.0, 0.17 * (index - 1)))
        start = plug_end + side * (0.17 * (index - 1))
        path = [start - plug_dir * 0.1, start + plug_dir * 0.9, Vector((12.5, -17.2, 10.4)) + shift, loom + shift]
        b.wire(node, fillet_path([tuple(p) for p in path], 0.7, 5))
    tail = Vector((x + 1.35, y, 14.88))
    for index, node in enumerate(("eng.ign.w11", "eng.ign.w16")):
        s = -1.0 if index == 0 else 1.0
        shift = Vector((0.0, 0.0, 0.34 + 0.17 * index))
        path = [tail + Vector((-0.1, s * 0.12, 0.0)), tail + Vector((0.8, s * 0.12, 0.25)), Vector((9.3, -22.4, 14.3)) + shift, Vector((11.8, -20.4, 12.4)) + shift, loom + shift]
        b.wire(node, fillet_path([tuple(p) for p in path], 0.7, 5))
