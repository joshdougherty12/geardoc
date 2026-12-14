"""The evaporator and heater case behind the dash, what is inside it, and what hangs on it at the firewall;
the vacuum reservoir and its hoses."""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import cyl_between, hex_bar, xcyl, xtube, ycyl, yprism, yrevolve, ytube, zprism
from f150.solid import Solid, fillet_path, fillet_polygon, lugs, rrect

from ...common import kit
from ..accessories import hoses
from . import coolant_hoses

WALL = 0.12
FIREWALL_T = 0.1


def plan(L, inset=0.0, radius=0.7):
    """(x, y) outline of the case: deep behind the blower, shallow behind the heater core."""
    x0, x1 = L.case_low.x + inset, L.case_high.x - inset
    y0, y1, ys = L.case_low.y + inset, L.case_high.y - inset, L.case_shallow - inset
    xs = L.case_step_x - inset
    return fillet_polygon([(x0, y0), (x1, y0), (x1, ys), (xs, ys), (xs, y1), (x0, y1)], radius - inset * 0.6, 4)


def shell(L, z0, z1, open_top):
    """One half of the case: walls, and a floor or a roof."""
    if open_top:
        solid = zprism(plan(L), z0 + 0.35, z1).fuse(zprism(plan(L, 0.22), z0, z0 + 0.4))
        hollow = zprism(plan(L, WALL), z0 + 0.47, z1 + 0.1)
        # the shallow end stops short of the tunnel: its floor is higher
        x, y = L.case_step_x + 0.4, L.case_low.y - 1.0
        step = z0 + 2.35
        solid.cut(Solid.block(x, x + 10.0, y, y + 12.0, z0 - 1.0, step))
        hollow.cut(Solid.block(x - WALL, x + 10.0, y, y + 12.0, z0 - 1.0, step + WALL))
        solid.cut(hollow)
    else:
        solid = zprism(plan(L), z0, z1 - 0.35).fuse(zprism(plan(L, 0.22), z1 - 0.4, z1))
        solid.cut(zprism(plan(L, WALL), z0 - 0.1, z1 - 0.47))
    return solid


def lip(L, z0, z1):
    """The flange the halves meet on."""
    ring = zprism(plan(L, -0.28, 0.9), z0, z1)
    return ring.cut(zprism(plan(L, WALL), z0 - 0.5, z1 + 0.5))


def upper(L):
    z0, z1 = L.case_split, L.case_high.z
    body = shell(L, z0, z1, False)
    body.fuse(lip(L, z0, z0 + 0.12))
    # the outlets: a duct to the dash's louver from the shallow end, a collar for the defroster on top
    sx = (L.case_step_x + L.case_high.x) / 2.0
    duct = Solid.loft([
        [(x, L.case_shallow - 0.1, z) for x, z in rrect(4.4, 3.2, 0.4, 3, (sx, 27.8))],
        [(x, L.case_shallow + 1.6, z) for x, z in rrect(4.4, 3.0, 0.4, 3, (sx, 27.9))],
        [(x, L.case_shallow + 3.2, z) for x, z in rrect(4.4, 2.6, 0.4, 3, (sx, 28.4))],
    ])
    bore = Solid.loft([
        [(x, L.case_shallow - 0.4, z) for x, z in rrect(4.16, 2.96, 0.3, 3, (sx, 27.8))],
        [(x, L.case_shallow + 1.6, z) for x, z in rrect(4.16, 2.76, 0.3, 3, (sx, 27.9))],
        [(x, L.case_shallow + 3.4, z) for x, z in rrect(4.16, 2.36, 0.3, 3, (sx, 28.45))],
    ])
    body.fuse(duct)
    cuts = [bore]
    # front wall: the refrigerant tubes' opening, the heater core's two tubes
    cuts.append(Solid.block(L.suction_end.x - 0.7, L.liquid_end.x + 0.6, L.case_low.y - 0.5, L.case_low.y + 0.4, L.liquid_end.z - 0.6, z1 - 0.5))
    cuts += [ycyl(0.42, L.case_low.y - 0.5, L.case_low.y + 0.5, L.tube_feed.x, t.z, 16) for t in (L.tube_feed, L.tube_return)]
    cuts.append(ycyl(0.9, L.case_low.y - 0.5, L.case_low.y + 0.5, L.blower.x, L.blower.z, 24))
    r = L.resistor
    cuts.append(Solid.block(r.x - 0.62, r.x + 0.62, L.case_shallow - 0.5, L.case_shallow + 0.5, r.z - 0.4, r.z + 0.4))
    # air comes in round the blower's end, through a grille
    for k in range(5):
        cuts.append(Solid.block(L.case_low.x - 0.5, L.case_low.x + 0.5, L.case_low.y + 1.2, L.case_low.y + 4.6, 23.6 + k * 0.75, 23.95 + k * 0.75))
    body.cut(*cuts)
    # strengthening ribs on the rear wall and roof
    for k in range(5):
        x = L.case_low.x + 1.6 + k * 1.9
        body.join(Solid.block(x - 0.06, x + 0.06, L.case_high.y - 0.02, L.case_high.y + 0.2, z0 + 0.1, z1 - 0.7))
    for k in range(3):
        y = L.case_low.y + 2.0 + k * 2.6
        body.join(Solid.block(L.case_low.x + 1.0, L.case_step_x - 0.8, y - 0.06, y + 0.06, z1 - 0.02, z1 + 0.14))
    # studs through the firewall
    studs = None
    for x, z in L.case_studs:
        stud = ycyl(0.125, L.firewall - 0.75, L.case_low.y + 0.3, x, z, 12)
        pad = ycyl(0.6, L.firewall + FIREWALL_T, L.case_low.y + 0.05, x, z, 20)
        studs = stud if studs is None else studs.join(stud)
        body.join(pad)
    return body.join(studs, material=1)


def lower(L):
    z0, z1 = L.case_low.z, L.case_split
    body = shell(L, z0, z1, True)
    body.fuse(lip(L, z1 - 0.12, z1))
    dx, dy = drain_spigot(L)
    spigot = Solid.cyl(0.34, z0 - 0.7, z0 + 0.1, 16).move(dx, dy, 0.0)
    body.fuse(spigot).cut(Solid.cyl(0.26, z0 - 1.0, z0 + 0.6, 14).move(dx, dy, 0.0))
    for k in range(5):
        x = L.case_low.x + 1.6 + k * 1.9
        body.join(Solid.block(x - 0.06, x + 0.06, L.case_high.y - 0.02, L.case_high.y + 0.2, z0 + 0.7, z1 - 0.1))
    return body


def drain_spigot(L):
    return -11.6, L.case_low.y + 1.8


# --------------------------------------------------------------------------- evaporator, expansion valve


def evaporator(L):
    """Finned core (material 0) standing behind the blower; its suction tube runs forward through the firewall."""
    x0 = L.case_low.x + 0.5
    x1 = x0 + L.evap_w
    z0, z1 = L.case_low.z + 1.4, L.case_low.z + 1.4 + L.evap_h
    y1 = L.case_high.y - 0.7
    y0 = y1 - L.evap_t
    core = Solid.block(x0 + 0.3, x1 - 0.3, y0 + 0.06, y1 - 0.06, z0, z1)
    for k in range(46):
        x = x0 + 0.35 + (L.evap_w - 0.7) * k / 45.0
        core.join(Solid.block(x - 0.035, x + 0.035, y0, y1, z0, z1))
    for x in (x0 + 0.25, x1 - 0.33):
        core.join(Solid.block(x, x + 0.08, y0 - 0.1, y1 + 0.1, z0 - 0.1, z1 + 0.1))
    for k in range(5):  # return bends at the ends
        z = z0 + 0.6 + k * 1.2
        for y in (y0 + 0.75, y1 - 0.75):
            for s, x in ((-1.0, x0 + 0.28), (1.0, x1 - 0.28)):
                zz = z + (0.6 if s > 0 else 0.0)
                core.join(Solid.pipe([(x, y, zz), (x + s * 0.2, y, zz + 0.02), (x + s * 0.3, y, zz + 0.3), (x + s * 0.2, y, zz + 0.58), (x, y, zz + 0.6)], 0.18, 8))
    e = L.suction_end
    y = (y0 + y1) / 2.0
    tube = Solid.pipe(fillet_path([(e.x, y, z1 - 0.1), (e.x, y, e.z), (e.x, e.y, e.z)], 1.0, 6), L.suction_tube, 14)
    tube.join(end_fitting(e, L.suction_tube, 0.46))
    return core.join(tube)


def end_fitting(end, tube_r, seat_r):
    """The collar on a tube's forward end that a tube nut draws against."""
    solid = ycyl(seat_r, end.y, end.y + 0.3, end.x, end.z, 18, chamfer=0.04)
    return solid.join(ycyl(seat_r * 0.84, end.y + 0.28, end.y + 0.45, end.x, end.z, 18))


def expansion_valve(L):
    """Brass body on the evaporator's inlet, its liquid tube forward through the firewall, its capillary to the suction tube."""
    e = L.liquid_end
    y1 = L.case_high.y - 0.7
    y = y1 - L.evap_t / 2.0 - 0.6
    z1 = L.case_low.z + 1.4 + L.evap_h
    body = Solid.block(e.x - 0.42, e.x + 0.42, y - 0.42, y + 0.42, e.z - 0.5, e.z + 0.35, chamfer=0.06)
    body.join(
        Solid.cyl(0.34, e.z + 0.3, e.z + 0.5, 16).move(e.x, y, 0.0),
        Solid.revolve([(0.0, e.z + 0.48), (0.55, e.z + 0.5), (0.62, e.z + 0.58), (0.5, e.z + 0.68), (0.0, e.z + 0.72)], 22).move(e.x, y, 0.0),
        Solid.cyl(0.2, z1 - 0.2, e.z - 0.45, 12).move(e.x, y, 0.0),
        hex_bar(0.7, e.z - 0.85, e.z - 0.5).move(e.x, y, 0.0),
        cyl_between((e.x, y - 0.2, e.z), tuple(e), L.liquid_tube, 12),
        ycyl(0.34, y - 0.85, y - 0.4, e.x, e.z, 6),
        end_fitting(e, L.liquid_tube, 0.32),
    )
    s = L.suction_end
    body.join(Solid.pipe(fillet_path([(e.x - 0.5, y, e.z + 0.58), (e.x - 0.75, y - 0.2, e.z + 0.55), (s.x + 0.46, y - 0.8, s.z + 0.3), (s.x + 0.46, y - 1.3, s.z)], 0.3, 3), 0.05, 6))
    body.join(ycyl(0.13, y - 3.2, y - 1.2, s.x + 0.46, s.z, 10))
    return body


# --------------------------------------------------------------------------- blower


def blower_motor(L):
    """Motor can on the engine side of the firewall, its mounting plate and its shaft into the case."""
    c = L.blower
    f = L.firewall
    body = yrevolve([(0.0, f - 3.75), (0.6, f - 3.75), (0.62, f - 3.6), (1.45, f - 3.5), (1.8, f - 3.2), (1.8, f - 0.3), (1.95, f - 0.12), (1.95, f - 0.1), (0.0, f - 0.1)], c.x, c.z, 40)
    plate = yprism(lugs([(0.0, 0.0, 2.35)] + [(2.35 * math.cos(math.radians(a)), 2.35 * math.sin(math.radians(a)), 0.36) for a in (90.0, 210.0, 330.0)], 0.4, 10), f - 0.1, f - 0.01).move(c.x, 0.0, c.z)
    body.join(plate, ytube(1.86, 1.78, f - 2.3, f - 2.1, c.x, c.z, 40))
    # cooling tube from the can to the plate, and the wires' grommet
    body.join(Solid.pipe(fillet_path([(c.x + 1.5, f - 2.8, c.z - 0.8), (c.x + 2.15, f - 2.6, c.z - 1.1), (c.x + 2.15, f - 0.05, c.z - 1.1)], 0.5, 4), 0.2, 10))
    body.join(ycyl(0.25, f - 3.9, f - 3.5, c.x - 0.9, c.z + 0.4, 12))
    return body.join(ycyl(0.16, f - 0.05, L.case_low.y + 2.6, c.x, c.z, 12), material=1)


def blower_wheel(L):
    """Squirrel cage on the motor's shaft."""
    c, r = L.blower, L.wheel_d / 2.0
    y0 = L.case_low.y + 0.25
    y1 = y0 + L.wheel_w
    wheel = yrevolve([(0.17, y1 - 0.7), (0.4, y1 - 0.7), (0.45, y1 - 0.12), (r, y1 - 0.1), (r, y1), (0.17, y1)], c.x, c.z, 40, closed=True)
    wheel.join(ytube(r, r - 0.35, y0, y0 + 0.12, c.x, c.z, 40))
    for k in range(28):
        blade = Solid.block(r - 0.36, r - 0.03, y0 + 0.05, y1 - 0.05, -0.035, 0.035).rot("y", 28.0, about=(r - 0.2, 0.0, 0.0))
        wheel.join(blade.rot("y", 360.0 * k / 28).move(c.x, 0.0, c.z))
    return wheel


def resistor(L):
    """Phenolic plate with three terminals outside and three coils inside, in the case's air."""
    p, y = L.resistor, L.case_shallow
    plate = yprism(rrect(1.9, 1.3, 0.15, 3, (p.x, p.z)), y, y + 0.14)
    metal = None
    for k in (-1.0, 0.0, 1.0):
        x = p.x + k * 0.42
        bit = Solid.block(x - 0.12, x + 0.12, y + 0.12, y + 0.5, p.z - 0.02, p.z + 0.02)
        bit.join(Solid.block(x - 0.04, x + 0.04, y - 0.6, y + 0.02, p.z - 0.04, p.z + 0.04))
        metal = bit if metal is None else metal.join(bit)
    for k, z in ((-0.5, 0.24), (0.5, 0.24), (0.0, -0.28)):
        metal.join(Solid.helix(0.15, 0.035, 0.12, 6.0, 8, 5).rot("x", 90).move(p.x + k * 0.5, y - 0.15, p.z + z))
    for s in (-1.0, 1.0):
        metal.join(ycyl(0.11, y + 0.13, y + 0.2, p.x + s * 0.78, p.z + 0.48 * s, 10))
    return plate.join(metal, material=1)


# --------------------------------------------------------------------------- drain and vacuum


def drain_hose(L):
    dx, dy = drain_spigot(L)
    z0 = L.case_low.z
    f = L.firewall
    points = [(dx, dy, z0 - 0.15), (dx, dy, z0 - 1.3), (dx, f + 0.9, z0 - 1.9), (dx, f - 0.9, z0 - 2.2), (dx, f - 1.2, z0 - 4.6)]
    up = Vector((0.0, 0.0, -1.0))  # the spigot points down
    return hoses.hose(points, 0.44, 0.9, [((dx, dy, z0 - 0.7), up, 0.34, 0.5)], 12, 4)


def vacuum_tank(L):
    """A pressed-steel can lying along the apron, with a tab above and below."""
    c, r, h = L.vac_tank, L.vac_tank_r, L.vac_tank_half
    can = yrevolve([(0.0, c.y - h), (r - 0.4, c.y - h), (r - 0.1, c.y - h + 0.15), (r, c.y - h + 0.4), (r, c.y - 0.12), (r + 0.06, c.y - 0.08), (r + 0.06, c.y + 0.08), (r, c.y + 0.12), (r, c.y + h - 0.4), (r - 0.1, c.y + h - 0.15), (r - 0.4, c.y + h), (0.0, c.y + h)], c.x, c.z, 36)
    wx = -24.16  # just inside the apron's wall
    outline = lugs([(c.y, c.z + r + 0.55, 0.4), (c.y, c.z - r - 0.55, 0.4)], 0.4, 6)
    from f150.shapes import xprism

    strap = xprism(outline, wx, wx + 0.09)
    strap.join(Solid.block(wx, c.x - r * 0.75, c.y - 0.4, c.y + 0.4, c.z - 0.9, c.z + 0.9))
    strap.cut(*[xcyl(0.12, wx - 0.2, wx + 0.3, c.y, z, 10) for z in tank_screws(L)])
    can.join(strap, cyl_between(tank_nipple(L) + Vector((0.0, 0.6, 0.0)), tank_nipple(L), 0.1, 8))
    return can


def tank_screws(L):
    c, r = L.vac_tank, L.vac_tank_r
    return [c.z + r + 0.55, c.z - r - 0.55]


def tank_nipple(L):
    c = L.vac_tank
    return Vector((c.x + 0.5, c.y - L.vac_tank_half - 0.45, c.z - 0.6))


def vacuum_line(points):
    return Solid.pipe(hoses.run(points, 2.5, 6), 0.16, 10)


def build(b, L):
    b.part("ac.case", upper(L), origin=(-12.0, L.case_low.y, L.case_split), material=["plastic_black", "steel_machined"])
    f = L.firewall
    ahead = (0.0, -1.0, 0.0)
    b.part("ac.case_lower", lower(L))
    washers = []
    for k, (x, z) in enumerate(L.case_studs[:2], start=1):
        washer = ytube(L.washer_r, 0.14, f - 0.07, f, x, z, 32)
        b.part(f"ac.case_washer_{k}", washer, origin=(x, f, z))
    nut = fasteners.nut_mesh("1/4", style="washer", washer_od_in=0.75)
    b.fasteners("ac.case.nut", "Evaporator case nut", nut, [((x, f - (0.07 if k < 2 else 0.0), z), ahead) for k, (x, z) in enumerate(L.case_studs)])

    b.part("ac.evaporator", evaporator(L))
    b.part("ac.expansion_valve", expansion_valve(L))
    b.part("ac.blower_motor", blower_motor(L), origin=(L.blower.x, f, L.blower.z), material=["paint_satin_black", "steel_machined"])
    b.part("ac.blower_wheel", blower_wheel(L), origin=(L.blower.x, L.case_low.y + 1.5, L.blower.z))
    b.part("ac.blower_resistor", resistor(L), material=["phenolic", "zinc_plated"])
    b.part("ac.drain_hose", drain_hose(L))

    b.part("ac.vacuum_tank", vacuum_tank(L))
    b.fasteners("ac.vacuum_tank.screw", "Vacuum reservoir screw", fasteners.bolt_mesh("1/4", 0.5, head="flange"), [((-24.07, L.vac_tank.y, z), (1.0, 0.0, 0.0)) for z in tank_screws(L)])
    fitting = L.car.place("351w_v8", hoses_fitting(L))
    n = tank_nipple(L)
    b.part("ac.vacuum_hose_tank", vacuum_line([tuple(fitting), (fitting.x - 0.2, fitting.y + 1.2, fitting.z + 0.5), (-1.6, 12.6, 29.2), (-2.6, 17.3, 28.2), (-3.2, 17.7, 24.4), (-10.5, 17.7, 23.6), (-13.2, 17.6, 21.8), (-20.4, 17.4, 21.6), (n.x, n.y - 1.2, 22.6), (n.x, n.y - 1.5, n.z), (n.x, n.y + 0.35, n.z)]))
    v = coolant_hoses.nipple(L)
    b.part("ac.vacuum_hose_valve", vacuum_line([(-1.5, 37.5, 26.6), (-2.1, 32.0, 26.9), (-2.1, 22.5, 28.6), (-2.6, 19.2, 29.6), (-4.0, 16.4, 29.75), (v.x + 1.6, v.y + 0.2, v.z), (v.x - 0.35, v.y, v.z)]))


def hoses_fitting(L):
    from ..accessories.layout import numbers

    x, y, z = numbers(L.spec, "eng.intake.layout.vacuum_fitting")
    return (x - 0.2, y, z + 0.2)
