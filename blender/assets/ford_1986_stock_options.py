"""What the 4.9L had from the factory in 1986 and this truck no longer has: asset ``ford_1986_stock_options``.

The TFI-IV ignition, the Thermactor air pump and the feedback carburetor's
controls, drawn in the engine's own frame so the app can hang them on the
engine when the matching mod is switched off.

Which parts there are, which side they sit on and how many fasteners hold them
come from docs/VEHICLE_SPEC.md ("Factory equipment the build replaces"). Every
position, size and hose route here is an estimate: no source prints them.
"""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import cyl_between, hex_bar, xprism, ycyl, yprism, yrevolve
from f150.solid import Solid, fillet_path, lugs
from f150.tree import Builder

from .common.truck import Truck
from .engine import ignition
from .engine.accessories import belt
from .engine.layout import Layout

PUMP = (-6.2, 12.8)  # x and z of the air pump's shaft, above the alternator and clear of the lower hose
PUMP_R = 1.75
PULLEY_R = 1.35
PIVOT = (-5.3, 10.95)
ADJUST = (-5.9, 15.0)  # the pump's ear, on the arm's slot
ARM_FOOT = (-4.15, 14.4)
VALVE = (-9.5, -25.4)  # x and y of the air valve, behind and below the pump
HOSE_R = 0.48


def path_of(points, radius=0.7, steps=5):
    return fillet_path([tuple(p) for p in points], radius, steps)


# --------------------------------------------------------------------------- TFI-IV ignition


def tfi(b, L, spec):
    F = ignition.Frame(L)
    body = ignition.housing(L, advance=False)
    body.join(Solid.block(1.20, 1.95, -1.15, 1.00, 2.95, 4.25))  # flange the module bolts to
    b.part("eng.tfi.distributor", F.put(body), origin=tuple(F.w(0.0, 0.0, 2.0)), material=["aluminum_cast", "steel_machined"])

    plate = Solid.tube(1.45, 0.50, 3.22, 3.34, 32)
    sensor = Solid.block(0.60, 1.40, -0.45, 0.45, 3.34, 3.95)
    sensor.cut(Solid.tube(1.02, 0.94, 3.5, 4.1, 32))  # the slot the rotary vane cup turns in
    b.part("eng.tfi.stator", F.put(plate.join(sensor)))

    module = Solid.block(1.95, 2.50, -1.25, 1.05, 2.80, 4.35, chamfer=0.06)
    module.join(Solid.block(2.02, 2.46, 1.05, 1.40, 3.00, 4.15))
    b.part("eng.tfi.module", F.put(module))
    b.fasteners(
        "eng.tfi.module.screw",
        "TFI module screw",
        fasteners.machine_screw_mesh("10", 0.75, head="pan"),
        [(tuple(F.w(2.50, y, 3.58)), tuple(F.ex)) for y in (-0.95, 0.75)],
    )
    plug = Solid.block(1.92, 2.56, 1.22, 2.05, 2.92, 4.23, chamfer=0.05)
    b.part("eng.tfi.module_plug", F.put(plug))

    # Coil: ahead of the distributor on the left, above the fuel pump.
    x, y = ignition.coil_position(L)
    core = Solid.block(x - 1.25, x + 1.25, y - 0.45, y + 0.45, 12.0, 14.3)
    potting = Solid.rbox(2.0, 2.1, 1.75, 0.3, rt=0.15, rb=0.15).move(x, y, 12.3)
    tower = Solid.revolve([(0.0, 14.0), (0.75, 14.0), (0.62, 14.4), (0.42, 15.45), (0.30, 15.45), (0.30, 15.0), (0.0, 15.0)], 24).move(x, y, 0.0)
    potting.join(tower)
    potting.join(core, material=1)
    b.part("eng.tfi.coil", potting, material=["plastic_black", "steel_stamped"])
    strap = Solid.block(L.head_left, x - 0.9, y - 0.95, y - 0.45, 12.1, 12.22).join(Solid.block(L.head_left, L.head_left + 0.12, y - 0.95, y + 0.95, 12.1, 13.4))
    strap.join(Solid.block(x - 1.25, x + 1.25, y - 0.57, y - 0.45, 12.1, 13.2))
    b.part("eng.tfi.coil_bracket", strap)
    b.part("eng.tfi.coil_plug", Solid.block(x + 0.55, x + 1.55, y - 0.42, y + 0.42, 14.3, 14.75, chamfer=0.05))

    # Module wires: a bundle out of the plug, up and forward to where the chassis harness takes over.
    start = F.w(2.24, 2.05, 3.58)
    loom = L.loom
    out = F.ey
    names = ("w20", "w32", "w57", "w324", "w349", "w11")
    middle = Vector((10.9, -11.9, 9.4))
    # In the truck: the harness branch on the left apron, and the forward face of connector C321 on it.
    apron = Truck(spec).local("300_i6", (21.7, 3.2, 40.35))
    c321 = Vector((25.5, -21.35, 14.95))
    for index, name in enumerate(names):
        shift = F.ez * (0.36 - 0.36 * (index // 2)) + F.ex * (0.12 if index % 2 else -0.12)
        up = Vector((0.0, 0.0, 0.17 * (index - 2.5)))
        points = [start + shift - out * 0.1, start + shift + out * 0.7, middle + up, Vector((12.6, -15.2, 11.1)) + up]
        if name == "w11":  # leaves the bundle and runs forward to the coil
            points[-1:] = [Vector((9.4, -16.6, 11.6)), Vector((8.4, -21.8, 13.9)), Vector((x + 1.5, y + 0.15, 14.52))]
        elif name in ("w20", "w32"):  # to C321
            side = Vector((0.08 if name == "w20" else -0.08, 0.0, 0.0))
            points += [loom + up, Vector((18.6, -19.4, 12.6)) + up, Vector((23.4, -22.6, 14.6)) + up * 0.6, c321 + side + Vector((0.0, -0.8, 0.0)), c321 + side]
        else:  # into the apron branch, on their way to the computer in the cab
            points += [loom + up, Vector((18.6, -19.0, 13.4)) + up, apron + Vector((-1.4, -0.6, -1.6)) + up * 0.6, apron + up * 0.4, apron + Vector((0.2, 1.6, 0.2)) + up * 0.4]
        b.wire(f"eng.tfi.{name}", path_of(points))
    at = middle + Vector((0.0, 0.0, 0.17 * 0.5)) + Vector((0.55, -1.05, 0.55))
    b.part("eng.tfi.spout", Solid.block(-0.16, 0.16, -0.32, 0.32, -0.16, 0.16, chamfer=0.03).aim((0.4, 0.0, 1.0)).move(*at))
    feed = [Vector((x + 1.5, y - 0.15, 14.52)), Vector((8.6, -22.6, 14.2)), Vector((11.6, -20.6, 12.9)), loom + Vector((0.0, 0.0, 0.75)), Vector((18.6, -19.0, 14.2)), apron + Vector((-1.4, -0.8, -1.1)), apron + Vector((0.0, 0.0, 0.2)), apron + Vector((0.2, 1.6, 0.4))]
    b.wire("eng.tfi.w20_coil", path_of(feed))


# --------------------------------------------------------------------------- Thermactor


def air_pump(L):
    """Pump body round its own shaft, pulley hub forward, outlet elbow on the rear cover."""
    px, pz = PUMP
    y0, y1 = -31.3, -28.62
    body = yrevolve([(0.0, y0), (0.8, y0), (1.1, y0 + 0.25), (PUMP_R, y0 + 0.35), (PUMP_R, y1), (1.05, y1 + 0.1), (1.0, -27.95), (0.0, -27.95)], px, pz, 36)
    ear = ycyl(0.40, -31.0, y1, PIVOT[0], PIVOT[1], 16)
    lug = yprism(lugs([(px, pz, 0.8), (PIVOT[0], PIVOT[1], 0.36)], 0.36, 8), -30.6, y1 - 0.1)
    top = yprism(lugs([(px, pz, 0.8), (ADJUST[0], ADJUST[1], 0.36)], 0.36, 8), -29.2, y1)
    body.fuse(ear, lug, top)
    body.cut(ycyl(0.19, -31.2, y1 + 0.2, PIVOT[0], PIVOT[1], 12), ycyl(0.17, -29.4, y1 + 0.2, ADJUST[0], ADJUST[1], 10))
    body.join(Solid.pipe(path_of([(px - 0.5, -28.3, pz + 0.45), (px - 0.5, -27.4, pz + 0.75)], 0.1), 0.40, 14))
    body.join(ycyl(0.3, -32.0, y0, px, pz, 14), ycyl(0.95, -31.75, -31.6, px, pz, 24), material=1)
    return body


def pulley(L):
    b_ = L.belt_b
    r = PULLEY_R
    profile = [(0.28, b_ + 0.45), (0.85, b_ + 0.45), (0.95, b_ + 0.2), (r, b_ + 0.30), (r, b_ + 0.25), (r - 0.36, b_ + 0.05), (r - 0.36, b_ - 0.05), (r, b_ - 0.25), (r, b_ - 0.30), (0.95, b_ - 0.2), (0.28, b_ - 0.1)]
    return yrevolve(profile, PUMP[0], PUMP[1], 40, closed=True)


def check_valve(length=1.6):
    """Check valve along +Z: threaded nose, hex, the round body and the hose neck."""
    body = Solid.revolve([(0.0, -0.45), (0.36, -0.45), (0.36, 0.0), (0.42, 0.45), (0.85, 0.62), (0.85, 0.95), (0.46, 1.15), (0.44, length + 0.5), (0.0, length + 0.5)], 28)
    return body.join(hex_bar(0.95, 0.0, 0.40))


def thermactor(b, L):
    px, pz = PUMP
    vx, vy = VALVE
    b.part("eng.smog.belt", belt([(0.0, 0.0, L.crank_pulley_r - 0.2), (px, pz, PULLEY_R - 0.15)], L.belt_b))

    # ---- bracket on the block, with the pivot for the pump and the foot of its adjusting arm
    wall = L.block_right_top
    plate_y0, plate_y1 = -28.50, -28.38
    bracket = Solid.block(wall - 0.12, wall, plate_y0, -27.50, 6.8, 11.0)
    bracket.join(Solid.block(wall - 0.12, wall, plate_y0, -28.18, 11.0, 14.9))
    ears = yprism(lugs([(wall - 0.1, 11.2, 0.5), PIVOT + (0.45,)], 0.45, 8), plate_y0, plate_y1)
    ears.cut(ycyl(0.19, plate_y0 - 0.1, plate_y1 + 0.1, PIVOT[0], PIVOT[1], 12))
    tab = yprism(lugs([(wall - 0.1, ARM_FOOT[1], 0.4), ARM_FOOT + (0.4,)], 0.4, 8), plate_y0, plate_y1)
    tab.cut(ycyl(0.17, plate_y0 - 0.1, plate_y1 + 0.1, ARM_FOOT[0], ARM_FOOT[1], 10))
    b.part("eng.smog.bracket", bracket.join(ears, tab))
    bolt = fasteners.bolt_mesh("3/8", 1.75)
    b.fasteners("eng.smog.bracket.bolt", "Air pump bracket bolt", bolt, [((wall - 0.12, -27.85, z), (-1.0, 0.0, 0.0)) for z in (7.2, 8.4, 9.5)])

    b.part("eng.smog.pump", air_pump(L), origin=(px, -29.8, pz), material=["aluminum_cast", "steel_machined"])
    b.fasteners("eng.smog.pump.pivot_bolt", "Air pump pivot bolt", fasteners.bolt_mesh("3/8", 2.9), [((PIVOT[0], -31.0, PIVOT[1]), (0.0, -1.0, 0.0))])
    b.part("eng.smog.pulley", pulley(L), origin=(px, L.belt_b, pz))

    arm = yprism(lugs([ARM_FOOT + (0.36,), ((ARM_FOOT[0] + ADJUST[0]) / 2.0, 14.95, 0.36), (ADJUST[0] - 0.7, ADJUST[1] - 0.12, 0.36)], 0.36, 8), plate_y0 - 0.12, plate_y0)
    arm.cut(ycyl(0.17, plate_y0 - 0.2, plate_y0 + 0.1, ARM_FOOT[0], ARM_FOOT[1], 10))
    arm.cut(yprism(lugs([(ADJUST[0] + 0.55, ADJUST[1] - 0.03, 0.17), (ADJUST[0] - 0.65, ADJUST[1] - 0.1, 0.17)], 0.17, 6), plate_y0 - 0.2, plate_y0 + 0.1))
    b.part("eng.smog.arm", arm)
    b.fasteners(
        "eng.smog.arm.bolt",
        "Air pump arm bolt",
        fasteners.bolt_mesh("5/16", 1.0),
        [((ADJUST[0], -29.2, ADJUST[1]), (0.0, -1.0, 0.0)), ((ARM_FOOT[0], plate_y0 - 0.12, ARM_FOOT[1]), (0.0, -1.0, 0.0))],
    )

    # ---- air valve on its bracket, behind and below the pump
    z0 = 8.35
    shelf = Solid.block(vx - 0.9, vx + 1.1, vy - 0.8, vy + 0.8, z0 - 0.12, z0)
    strap = yprism([(vx + 1.1, z0), (vx + 1.1, z0 - 0.12), (-7.3, 6.25), (-4.0, 4.75), (-3.95, 4.9), (-7.2, 6.38)], vy + 0.1, vy + 0.8)
    b.part("eng.smog.valve_bracket", shelf.join(strap, Solid.block(-4.26, -4.0, vy + 0.1, vy + 0.8, 4.2, 5.0)))
    b.fasteners("eng.smog.valve_bracket.bolt", "Air valve bracket bolt", bolt, [((-4.26, vy + 0.45, 4.55), (-1.0, 0.0, 0.0))])
    valve = Solid.revolve([(0.0, z0), (0.85, z0), (0.85, z0 + 0.15), (0.66, z0 + 0.25), (0.66, 10.2), (0.5, 10.45), (0.5, 11.1), (0.0, 11.1)], 28).move(vx, vy, 0.0)
    valve.join(cyl_between((vx, vy, 9.0), (vx, vy + 1.25, 9.0), 0.42, 16), cyl_between((vx, vy, 9.0), (vx - 1.25, vy, 9.0), 0.42, 16))
    valve.join(*[cyl_between((vx, vy, z), (vx + dx, vy + dy, z), 0.62, 22, chamfer=0.1) for z, dx, dy in ((9.5, 1.05, 0.0), (9.75, 0.0, -1.05))], material=1)
    b.part("eng.smog.valve", valve, material=["aluminum_cast", "zinc_dichromate"])
    spots = [(vx + 0.7 * math.cos(math.radians(a)), vy + 0.7 * math.sin(math.radians(a))) for a in (40.0, 160.0, 280.0)]
    b.fasteners("eng.smog.valve.bolt", "Air valve bolt", fasteners.bolt_mesh("1/4", 0.6), [((x, y, z0 - 0.12), (0.0, 0.0, -1.0)) for x, y in spots])

    def hose(node, points, bend=1.0):
        b.part(node, Solid.pipe(path_of(points, bend, 6), HOSE_R, 14))

    hose("eng.smog.hose_pump", [(px - 0.5, -27.9, pz + 0.58), (px - 0.8, -27.1, pz + 1.0), (vx + 1.2, vy - 0.4, pz + 1.0), (vx, vy, pz + 0.1), (vx, vy, 10.7)])
    hose("eng.smog.hose_lower", [(vx, vy + 0.8, 9.0), (vx, -22.75, 9.0)])
    lower = check_valve().aim((0.0, -1.0, 0.0), (vx, -20.85, 9.0))
    lower.join(Solid.pipe(path_of([(vx, -20.6, 9.0), (vx, -18.6, 8.8), (vx + 0.3, -14.0, 6.6), (vx + 0.4, -10.5, 5.4)], 1.0), 0.36, 12))
    b.part("eng.smog.check_lower", lower)
    ux, uy, uz = -11.4, -27.0, 18.2
    upper = check_valve().aim((0.0, 0.0, -1.0), (ux, uy, uz))
    upper.join(Solid.pipe(path_of([(ux, uy, uz), (ux, uy, uz + 0.75), (ux + 1.6, uy, uz + 0.75)], 0.6), 0.30, 12))
    b.part("eng.smog.check_upper", upper)
    hose("eng.smog.hose_upper", [(vx - 0.8, vy, 9.0), (-11.6, vy, 9.0), (-11.7, vy, 6.6), (-11.7, uy, 6.4), (ux, uy, 8.4), (ux, uy, uz - 1.7)], 0.7)


# --------------------------------------------------------------------------- feedback carburetor controls


def feedback(b, L):
    bx, by, bz = L.carb_base

    def put(solid):
        return solid.move(bx, by, bz)

    def p(x, y, z):
        return Vector((bx + x, by + y, bz + z))

    can = Solid.cyl(0.44, 3.21, 4.05, 24, chamfer=0.06).move(0.95, -2.30, 0.0)
    can.join(Solid.block(0.70, 1.20, -2.62, -1.98, 4.05, 4.22, chamfer=0.04))
    b.part("eng.carb.feedback.solenoid", put(can))
    sensor = Solid.block(-2.12, -1.62, -0.55, 0.50, 0.10, 0.92, chamfer=0.06)
    sensor.join(Solid.block(-2.05, -1.70, -0.95, -0.55, 0.28, 0.72))
    b.part("eng.carb.feedback.tps", put(sensor))
    motor = ycyl(0.46, -3.05, -1.35, 1.85, 1.10, 24, chamfer=0.06)
    motor.join(ycyl(0.16, -1.35, -0.75, 1.85, 1.10, 12), ycyl(0.07, -0.75, -0.52, 1.85, 1.10, 8), Solid.block(1.28, 1.50, -2.30, -1.50, 0.75, 1.45), Solid.block(1.60, 2.10, -3.35, -3.0, 0.85, 1.35))
    b.part("eng.carb.feedback.isc", put(motor))

    # Wires: each from its part, back under the air cleaner to a common bundle above the rear of the valve cover.
    bundle = Vector((-3.6, -7.5, 18.0))
    end = Vector((-3.4, -0.8, 17.6))
    runs = [
        ("w361", [p(0.85, -2.30, 4.15), p(0.85, -2.95, 4.18), p(1.9, -2.9, 4.0), p(2.3, 0.4, 3.6)]),
        ("w97", [p(1.05, -2.30, 4.15), p(1.05, -2.85, 4.18), p(2.0, -2.7, 4.0), p(2.4, 0.4, 3.6)]),
        ("w351", [p(-1.9, -0.95, 0.60), p(-2.2, -1.5, 0.9), p(-2.4, -0.8, 1.6), p(-2.3, 1.2, 2.6)]),
        ("w355", [p(-1.9, -0.95, 0.45), p(-2.35, -1.5, 0.75), p(-2.55, -0.8, 1.5), p(-2.4, 1.3, 2.6)]),
        ("w359", [p(-1.8, -0.95, 0.45), p(-2.25, -1.65, 0.6), p(-2.7, -0.8, 1.4), p(-2.5, 1.4, 2.6)]),
        ("w95", [p(1.75, -3.35, 1.20), p(1.9, -3.9, 1.5), p(2.6, -3.2, 2.4), p(2.6, 0.4, 3.2)]),
        ("w96", [p(1.95, -3.35, 1.20), p(2.1, -3.8, 1.5), p(2.75, -3.1, 2.4), p(2.7, 0.5, 3.2)]),
        ("w98", [p(1.85, -3.35, 1.0), p(2.0, -4.0, 1.3), p(2.9, -3.1, 2.3), p(2.8, 0.6, 3.2)]),
    ]
    for index, (name, points) in enumerate(runs):
        shift = Vector((0.16 * (index % 4), 0.0, 0.16 * (index // 4)))
        b.wire(f"eng.carb.feedback.{name}", path_of(points + [bundle + shift, end + shift], 0.5, 4), radius=0.06)


def build(spec):
    builder = Builder(spec, "ford_1986_stock_options", ["eng.tfi", "eng.smog", "eng.carb.feedback"])
    layout = Layout(spec)
    tfi(builder, layout, spec)
    thermactor(builder, layout)
    feedback(builder, layout)
    builder.check()
