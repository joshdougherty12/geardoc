"""Factory speed control: the regulator on the right apron, the bellows and crank inside the firewall, and the throttle cable they all pull.

The bellows is drawn along its own Z from its base and the crank on its axis, so both can be moved.
"""

import math

from mathutils import Vector

from f150.shapes import cyl_between, xtube, xcyl, ycyl, yprism
from f150.solid import Solid, circle, rrect

from ...common import kit
from . import forms

WIRE = 0.11


class Cruise:
    def __init__(self, L):
        self.reg = L.point("cruise.layout.regulator")
        self.long, self.wide, self.tall = L.row("cruise.layout.regulator_size")
        self.base = L.point("cruise.layout.bellows")
        self.bellows_d, self.bellows_h = L.row("cruise.layout.bellows_size")
        row = L.row("cruise.layout.crank_axis")
        self.axis_y, self.axis_z = row[-2:]
        self.driven, self.loop = L.row("cruise.layout.crank_arm")
        self.gas = L.point("cruise.layout.gas_arm")
        self.stud = L.point("cruise.layout.cable_carb")
        self.dump = L.point("cruise.layout.dump_valve")
        self.wall = L.cabin_wall
        self.firewall = L.firewall
        # on the regulator's inner face: the two cable fittings at the front, the two hose nipples at the rear
        c, side = self.reg, self.reg.x + self.wide / 2.0
        self.fitting = {"lower": Vector((side, c.y - 1.4, c.z - 0.9)), "upper": Vector((side, c.y - 1.4, c.z + 0.7))}
        self.nipple = {"cruise.hose_supply_2": Vector((side, c.y + 1.4, c.z + 1.4)), "cruise.hose_servo": Vector((side, c.y + 2.1, c.z + 0.5))}
        self.plug = Vector((c.x, c.y - 1.9))  # the wiring's plug (elec.c21) goes in on top, toward the front


def bellows(C):
    """Ribbed rubber, standing on z = 0; steel plate and post on top (material 1)."""
    R, h = C.bellows_d / 2.0, C.bellows_h
    profile = [(0.0, 0.0), (R - 0.15, 0.0), (R - 0.1, 0.16)]
    ribs = 8
    z0, z1 = 0.25, h - 0.3
    for k in range(ribs):
        a, c = z0 + (z1 - z0) * k / ribs, (z1 - z0) / ribs
        profile += [(R - 0.42, a + 0.02), (R - 0.04, a + c * 0.35), (R, a + c * 0.5), (R - 0.04, a + c * 0.65)]
    profile += [(R - 0.42, z1), (R - 0.25, h - 0.16), (R - 0.25, h - 0.06), (0.0, h - 0.06)]
    s = Solid.revolve(profile, 36)
    top = Solid.cyl(R - 0.5, h - 0.08, h, 32, chamfer=0.02)
    top.join(Solid.tube(0.2, 0.1, h - 0.02, h + 0.16, 14))
    return s.join(top, material=1)


def crank(C):
    """A bent wire: one arm back over the bellows, one up to a loop on the front of the gas pedal's arm."""
    x0, x1 = C.base.x, C.gas.x - 0.5
    y, z = C.axis_y, C.axis_z
    path = [(x0, y + C.driven + 0.12, z), (x0, y, z), (x1, y, z), (x1, y, z + C.loop), (C.gas.x + 0.5, y, z + C.loop), (C.gas.x + 0.5, y, z + C.loop - 0.55)]
    return Solid.pipe(forms.smooth(path, 0.32, 22.0), WIRE, 10)


def crank_bracket(C):
    """Plate on the firewall with two ears for the crank, and below them the shelf the bellows stands on."""
    y0, b = C.wall, C.base
    s = Solid.block(4.1, 6.0, y0, y0 + 0.1, 22.4, C.axis_z + 0.9, chamfer=0.02)
    s.join(Solid.block(b.x - 1.7, 4.6, y0, y0 + 0.1, b.z - 0.12, 23.2, chamfer=0.02))
    for x in (4.4, 5.75):
        ear = Solid.prism([(y0 + 0.05, C.axis_z - 0.6), (C.axis_y, C.axis_z - 0.3), (C.axis_y + 0.28, C.axis_z), (C.axis_y, C.axis_z + 0.3), (y0 + 0.05, C.axis_z + 0.6)], 0.0, 0.1)
        ear.transform(forms.frame((0, 1, 0), (0, 0, 1), (1, 0, 0), (x - 0.05, 0, 0)))
        ear.cut(xcyl(WIRE + 0.015, x - 1.0, x + 1.0, C.axis_y, C.axis_z, 12))
        s.join(ear)
    shelf = Solid.cyl(C.bellows_d / 2.0 - 0.05, b.z - 0.12, b.z - 0.005, 32).move(b.x, b.y, 0.0)
    shelf.join(Solid.block(b.x - 1.7, b.x + 1.4, y0, b.y, b.z - 0.12, b.z - 0.005))
    for x in (b.x - 1.65, b.x + 1.35):
        shelf.join(Solid.loft([[(x, y0 + 0.05, b.z), (x + 0.08, y0 + 0.05, b.z), (x + 0.08, y0 + 0.05, b.z + 1.2), (x, y0 + 0.05, b.z + 1.2)], [(x, b.y - 0.6, b.z - 0.05), (x + 0.08, b.y - 0.6, b.z - 0.05), (x + 0.08, b.y - 0.6, b.z + 0.02), (x, b.y - 0.6, b.z + 0.02)]]))
    return s.join(shelf)


def regulator(C):
    c, l, w, t = C.reg, C.long, C.wide, C.tall
    s = Solid.rbox(w, l, t - 0.6, 0.4, rt=0.15, rb=0.15, steps=3).move(c.x, c.y, c.z - t / 2.0)
    s.join(Solid.rbox(w + 0.2, l + 0.2, 0.2, 0.45, steps=3).move(c.x, c.y, c.z + t / 2.0 - 0.95))
    s.join(Solid.rbox(w - 0.1, l - 0.2, 0.8, 0.4, rt=0.2, steps=3).move(c.x, c.y, c.z + t / 2.0 - 0.8))
    # the two cable fittings and two hose nipples on the inner face, the plug's well on top
    for p in C.fitting.values():
        s.join(xcyl(0.42, p.x - 0.1, p.x + 0.3, p.y, p.z, 18))
    for p in C.nipple.values():
        s.join(xcyl(0.26, p.x - 0.1, p.x + 0.12, p.y, p.z, 14), xcyl(0.14, p.x, p.x + 0.75, p.y, p.z, 12))
    s.join(Solid.rbox(1.0, 1.1, 0.5, 0.15, steps=2).move(C.plug.x, C.plug.y, c.z + t / 2.0 - 0.05))
    # ribs and lid screws
    for y in (c.y - 1.2, c.y, c.y + 1.2):
        s.join(Solid.block(c.x - w / 2.0 - 0.06, c.x + w / 2.0 + 0.06, y - 0.06, y + 0.06, c.z - t / 2.0 + 0.3, c.z + 0.9))
    return s


# The right apron's top under the bracket, measured on the body: Y, then Z at the upright (X -20.7) and 1.2 in outboard of it.
APRON = ((8.5, 23.41, 24.15), (8.7, 23.25, 24.05), (9.3, 22.76, 23.44), (11.6, 21.22, 21.55), (12.2, 20.92, 21.10))


def regulator_bracket(C):
    """Upright standing on the apron, the regulator's outer face screwed to it, a foot tab at each end; two small relays
    (material 1) on its outer face. It stops short of the A/C vacuum tank behind it."""
    c, l, w, t = C.reg, C.long, C.wide, C.tall
    x = c.x - w / 2.0 - 0.1  # the regulator's outboard face, right of the car
    top = c.z + 1.2
    (y0, z0, _o0), (y1, z1, _o1) = APRON[0], APRON[-1]
    ring = lambda y, z: [(x - 0.1, y, z), (x, y, z), (x, y, top), (x - 0.1, y, top)]
    s = Solid.loft([ring(y0, z0 + 0.02), ring(y1, z1 + 0.02)])
    for (ya, ia, oa), (yb, ib, ob) in ((APRON[1], APRON[2]), (APRON[3], APRON[4])):
        tab = lambda y, zi, zo: [(x - 0.05, y, zi + 0.01), (x - 1.2, y, zo + 0.01), (x - 1.2, y, zo + 0.09), (x - 0.05, y, zi + 0.09)]
        s.join(Solid.loft([tab(ya, ia, oa), tab(yb, ib, ob)]))
    relays = Solid()
    for z in (23.9, 25.3):
        relays.join(Solid.rbox(1.1, 1.2, 1.3, 0.15, rt=0.1, steps=2).move(x - 0.1 - 0.56, 10.3, z))
    return s.join(relays, material=1)


def build(b, L):
    C = Cruise(L)
    b.assembly("cruise")
    c, t = C.reg, C.tall

    # ---- under the hood
    b.part("cruise.regulator_bracket", regulator_bracket(C), material=["steel_stamped", "plastic_black"])
    b.part("cruise.regulator", regulator(C), origin=tuple(c))
    cap = Solid.cyl(0.85, 0.0, 0.45, 28, chamfer=0.08).join(Solid.cyl(0.55, -0.3, 0.02, 20), Solid.cyl(0.2, 0.4, 0.55, 12))
    b.part("cruise.filter", cap, at=(c.x + 0.4, c.y + 0.7, c.z + t / 2.0 + 0.3), aim=(0, 0, 1))

    for name, knurl in (("lower", False), ("upper", True)):
        route = [p.copy() for p in L.route[f"cruise.speedo_cable_{name}"]]
        end = C.fitting[name] + Vector((0.3, 0.0, 0.0))
        if name == "lower":
            route[-1] = end + Vector((0.75, 0.0, 0.0))
            route.insert(-1, end + Vector((1.3, 0.0, 0.0)))
        else:
            route[0] = end + Vector((0.75, 0.0, 0.0))
            route.insert(1, end + Vector((1.3, 0.0, 0.0)))
        line = forms.smooth(route, 2.5, 15.0)
        s = Solid.pipe(line, 0.2, 10)
        b.part(f"cruise.speedo_cable_{name}", s)

        def cable_nut(knurled=knurl):
            n = Solid.revolve([(0.2, 0.75), (0.34, 0.7), (0.4, 0.5), (0.4, 0.0), (0.2, 0.0)], 18, closed=True)
            if knurled:
                for k in range(16):
                    n.join(Solid.block(0.36, 0.43, -0.03, 0.03, 0.06, 0.46).rot("z", 22.5 * k))
            else:
                from f150 import fasteners

                n.join(fasteners._crowned_hex(0.88, 0.0, 0.42).cut(Solid.cyl(0.2, -0.1, 0.6, 12)))
            return n

        mesh = kit.custom_mesh(("speedo_nut", name), f"speedo_nut_{name}", cable_nut, "zinc_plated")
        b.fasteners(f"cruise.speedo_cable_{name}.nut", "Speedometer cable nut", mesh, [(tuple(end), (1, 0, 0))])

    supply1, supply2 = L.route["cruise.hose_supply_1"], L.route["cruise.hose_supply_2"]
    length, across = L.row("cruise.muffler")
    mid = (supply1[-1] + supply2[0]) / 2.0
    can = xcyl(across / 2.0, mid.x - length / 2.0, mid.x + length / 2.0, mid.y, mid.z, 20, chamfer=0.06)
    can.join(xcyl(0.13, mid.x - length / 2.0 - 0.35, mid.x + length / 2.0 + 0.35, mid.y, mid.z, 12))
    b.part("cruise.vacuum_muffler", can)
    for name, nipple in C.nipple.items():
        route = [p.copy() for p in L.route[name]]
        tip = nipple + Vector((0.2, 0.0, 0.0))
        if name.endswith("servo"):
            route[0] = tip
            route.insert(1, tip + Vector((0.9, 0.0, 0.0)))
        else:
            route[-1] = tip
            route.insert(-1, tip + Vector((0.9, 0.0, 0.0)))
        b.part(name, Solid.pipe(forms.smooth(route, 1.2, 18.0), 0.24, 10))
    # the supply starts at a tee spliced into the booster's vacuum hose, behind the carburetor
    booster = forms.smooth(L.route["brakes.vacuum_hose"][:-2], 1.6)
    p, d = forms.along(booster, 9.75)
    route = [p.copy() for p in L.route["cruise.hose_supply_1"]]
    stem = (route[1] - p)
    stem = (stem - d * stem.dot(d)).normalized()
    route[0] = p + stem * 0.62
    tee = cyl_between(p - d * 0.55, p + d * 0.55, 0.2, 12)
    tee.join(cyl_between(p, p + stem * 0.62, 0.17, 12), cyl_between(p - d * 0.2, p + d * 0.2, 0.25, 12))
    b.part("cruise.hose_supply_1", forms.hose(route, 0.24, 1.2, 10).join(tee, material=1), material=["rubber_black", "brass"])
    b.part("cruise.hose_dump", forms.hose(L.route["cruise.hose_dump"], 0.17, 1.2, 10))  # small bore: it only bleeds the bellows

    # ---- inside, by the gas pedal
    base = C.base
    b.part("cruise.crank_bracket", crank_bracket(C))
    b.part("cruise.servo", bellows(C), at=tuple(base), aim=(0, 0, 1), material=["rubber_black", "steel_machined"])
    b.part("cruise.crank", crank(C), origin=(base.x, C.axis_y, C.axis_z))
    top_z = base.z + C.bellows_h
    y = C.axis_y + C.driven
    rod = Solid.pipe([(base.x, base.y, top_z + 0.02), (base.x, base.y, C.axis_z - 0.3), (base.x, y, C.axis_z - 0.2)], 0.09, 8)
    rod.join(xtube(0.22, WIRE, base.x - 0.12, base.x + 0.12, y, C.axis_z, 14))
    b.part("cruise.servo_rod", rod, origin=(base.x, y, C.axis_z))
    b.fasteners("cruise.servo_rod.clip", "Servo rod clip", forms.hairpin(0.9, "y"), [((base.x, base.y, top_z + 0.14), (0, 1, 0))])

    # ---- throttle cable: the housing, and the two ends of the wire in it
    route = L.route["cruise.throttle_cable"]
    line = forms.smooth(route, 4.0, 10.0)
    s = Solid.pipe(line, 0.17, 10)
    a, d0 = line[0], (line[0] - line[1]).normalized()
    s.join(cyl_between(a - d0 * 1.1, a - d0 * 0.3, 0.27, 14))
    e = line[-1]
    ferrule = cyl_between(e - Vector((0.0, 0.9, 0.0)), e, 0.24, 14)
    ferrule.join(yprism([(e.x + p, e.z + q) for p, q in rrect(2.0, 1.1, 0.3, 3)], C.firewall - 0.1, C.firewall))
    s.join(ferrule)
    b.part("cruise.throttle_cable", s)
    ball = C.stud
    core = cyl_between(a - d0 * 0.6, ball, 0.06, 8)  # only a little of it inside the ferrule: it swings about the housing's end
    core.join(cyl_between(ball + (a - ball).normalized() * 0.9, ball, 0.13, 12))
    core.join(xtube(0.3, 0.16, ball.x - 0.16, ball.x + 0.16, ball.y, ball.z, 16))
    b.part("cruise.throttle_core_carb", core, origin=tuple(ball))
    g = C.gas
    core = cyl_between((e.x, e.y - 2.2, e.z), (g.x, g.y - 0.25, g.z), 0.06, 8)
    core.join(xtube(0.36, 0.29, g.x - 0.14, g.x + 0.14, g.y, g.z, 18))
    b.part("cruise.throttle_core_pedal", core, origin=tuple(g))

    # ---- dump valve: on the pedal bracket, its plunger held in by the brake pedal's arm
    p = C.dump
    valve = ycyl(0.36, p.y - 0.45, p.y + 0.75, p.x, p.z, 20, chamfer=0.04)
    valve.join(ycyl(0.28, p.y - 0.9, p.y - 0.45, p.x, p.z, 16), ycyl(0.13, p.y + 0.7, p.y + 1.1, p.x, p.z, 12))
    # a band round the body, and a strap up and forward to a plate on the pedal support's right side plate
    strap = ycyl(0.42, p.y - 0.1, p.y + 0.1, p.x, p.z, 20)
    strap.join(Solid.pipe([(p.x - 0.1, p.y, p.z + 0.4), (11.2, p.y - 0.35, 25.2), (10.47, p.y - 0.9, 25.5)], 0.07, 8))
    strap.join(Solid.block(10.36, 10.46, p.y - 1.25, p.y - 0.55, 25.2, 25.8, chamfer=0.02))
    b.part("cruise.dump_valve", valve.join(strap, material=1), material=["plastic_black", "steel_stamped"])
    b.part("cruise.dump_plunger", ycyl(0.14, p.y - 1.6, p.y - 0.3, p.x, p.z, 14).join(Solid.sphere(0.17, 12, 8).move(p.x, p.y - 1.62, p.z)))
