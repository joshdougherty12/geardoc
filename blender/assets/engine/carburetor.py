"""Carter YFA one-barrel carburetor (1981, non-feedback), its mounting stack and its hardware.

Everything is built in the carburetor's own frame and moved to ``L.carb_base``:
origin on the bore axis at the underside of the throttle body, mounting studs
along Y, throttle and choke shafts along X, float bowl toward the front of the
engine (-Y), choke housing outboard (-X), throttle lever toward the valve cover
(+X). The three castings and what each carries follow the reference; every
proportion is an estimate.
"""

from f150 import fasteners
from f150.shapes import cyl_between, hex_bar, xcyl, xprism, ycyl, zprism
from f150.solid import Solid, lugs

from .layout import DRAWN

BORE = 0.845
SHAFT_Z = 0.42  # throttle shaft
BODY_Z0, BODY_Z1 = 0.88, 2.88  # main body
HORN_Z0 = 2.91
CHOKE_Z = 3.45  # choke shaft
SHOULDER_Z = 4.33  # top of the flange the air cleaner sits on
HORN_TOP = 4.85
BODY_SCREWS = [(0.80, 0.80), (-0.80, 0.80), (-0.80, -0.80), (0.80, -0.80)]
PUMP_Y = -2.35
PUMP_SCREWS = [(0.50, PUMP_Y + 0.33), (-0.50, PUMP_Y + 0.33), (-0.50, PUMP_Y - 0.33), (0.50, PUMP_Y - 0.33)]
PULLDOWN_SCREWS = [(0.40, 1.33), (0.95, 1.33)]
DASHPOT = (1.85, 1.10)  # x and z of the dashpot's axis, which runs along Y
VACUUM_PORT = (1.50, -0.30, 2.45)  # tip of the distributor vacuum nipple


def ear_outline(L):
    return lugs([(0.0, -L.carb_stud_dy, 0.50), (0.0, L.carb_stud_dy, 0.50), (0.0, 0.0, 1.40)], 0.5, 10)


def stack_layer(L, z0, z1):
    layer = zprism(ear_outline(L), z0, z1)
    cuts = [Solid.cyl(BORE, z0 - 0.1, z1 + 0.1, 28)]
    cuts += [Solid.cyl(0.21, z0 - 0.1, z1 + 0.1, 12).move(0.0, s * L.carb_stud_dy, 0.0) for s in (-1.0, 1.0)]
    return layer.cut(*cuts)


def throttle_body(L):
    flange = zprism(ear_outline(L), 0.0, 0.35)
    upper = Solid.block(-1.25, 1.25, -1.10, 1.10, 0.30, 0.85, chamfer=0.06)
    boss = xcyl(0.22, -1.42, 1.42, 0.0, SHAFT_Z, 16)
    body = flange.fuse(upper, boss)
    cuts = [Solid.cyl(BORE, -0.1, 1.0, 32), xcyl(0.085, -1.6, 1.6, 0.0, SHAFT_Z, 10)]
    cuts += [Solid.cyl(0.21, -0.1, 0.5, 12).move(0.0, s * L.carb_stud_dy, 0.0) for s in (-1.0, 1.0)]
    for x, y in BODY_SCREWS:
        cuts.append(Solid.cyl(0.11, -0.1, 1.0, 8).move(x, y, 0.0))
        cuts.append(Solid.cyl(0.21, -0.1, 0.20, 12).move(x, y, 0.0))  # counterbore for the screw head
    return body.cut(*cuts)


def main_body():
    barrel = Solid.cyl(1.20, BODY_Z0, BODY_Z1, 36)
    base = Solid.block(-1.25, 1.25, -1.25, 1.25, BODY_Z0, 1.30, chamfer=0.05)
    bowl = Solid.block(-1.30, 1.30, -2.90, -0.60, BODY_Z0, BODY_Z1, chamfer=0.10)
    cam_boss = xcyl(0.24, 1.0, 1.30, 0.45, 1.60, 14)
    body = barrel.fuse(base, bowl, cam_boss)
    body.cut(Solid.cyl(BORE, BODY_Z0 - 0.2, BODY_Z1 + 0.2, 32), Solid.block(-1.15, 1.15, -2.75, -1.00, 1.08, BODY_Z1 + 0.2))
    venturi = Solid.revolve([(BORE + 0.02, 1.35), (0.655, 1.85), (0.655, 2.05), (BORE + 0.02, 2.75)], 32, closed=True)
    port = xcyl(0.075, 1.05, VACUUM_PORT[0], VACUUM_PORT[1], VACUUM_PORT[2], 8)  # distributor vacuum
    return body.join(venturi, port)


def air_horn():
    cover = Solid.cyl(1.25, HORN_Z0, 3.21, 36)
    bowl_cover = Solid.block(-1.30, 1.30, -2.90, -0.60, HORN_Z0, 3.21, chamfer=0.05)
    pad = Solid.block(-0.2, 1.25, 0.6, 1.55, HORN_Z0, 3.21)  # the choke pulldown bracket bolts here
    horn = Solid.cyl(1.155, 3.15, HORN_TOP, 36)
    shoulder = Solid.cyl(1.45, SHOULDER_Z - 0.08, SHOULDER_Z, 36)
    bosses = xcyl(0.20, -1.32, 1.36, 0.0, CHOKE_Z, 14)
    inlet_boss = ycyl(0.30, -3.0, -2.6, -0.75, 3.06, 14)
    body = cover.fuse(bowl_cover, pad, horn, shoulder, bosses, inlet_boss)
    cuts = [Solid.cyl(0.945, HORN_Z0 - 0.2, HORN_TOP + 0.2, 32), xcyl(0.07, -1.5, 1.5, 0.0, CHOKE_Z, 10)]
    rim = Solid.torus(1.10, 0.06, 36, 8).move(0.0, 0.0, HORN_TOP - 0.05)
    return body.cut(*cuts).join(rim)


def horn_gasket():
    gasket = Solid.cyl(1.22, BODY_Z1, HORN_Z0, 32).fuse(Solid.block(-1.28, 1.28, -2.88, -0.60, BODY_Z1, HORN_Z0))
    return gasket.cut(Solid.cyl(BORE, BODY_Z1 - 0.1, HORN_Z0 + 0.1, 28), Solid.block(-1.15, 1.15, -2.75, -1.00, BODY_Z1 - 0.1, HORN_Z0 + 0.1))


def flange_gasket():
    gasket = Solid.block(-1.25, 1.25, -1.25, 1.25, 0.85, BODY_Z0)
    cuts = [Solid.cyl(BORE, 0.7, 1.0, 28)] + [Solid.cyl(0.11, 0.7, 1.0, 8).move(x, y, 0.0) for x, y in BODY_SCREWS]
    return gasket.cut(*cuts)


def pump_housing():
    housing = Solid.rbox(1.5, 1.0, 0.54, 0.28, rb=0.08, steps=3).move(0.0, PUMP_Y, 0.30)
    housing.cut(*[Solid.cyl(0.09, 0.2, 0.9, 8).move(x, y, 0.0) for x, y in PUMP_SCREWS])
    return housing


def pump_diaphragm():
    disc = Solid.rbox(1.5, 1.0, 0.04, 0.28, steps=3).move(0.0, PUMP_Y, 0.84)
    shaft = Solid.cyl(0.06, BODY_Z0, 2.72, 10).move(0.0, PUMP_Y, 0.0)
    spring = Solid.helix(0.15, 0.02, 0.14, 7.0).move(0.0, PUMP_Y, 1.10)
    disc.join(shaft, spring, material=1)
    return disc


def pump_link():
    """Connector link up the outboard side from the throttle shaft arm, and the lifter link across the cover."""
    arm = xprism(lugs([(0.0, SHAFT_Z, 0.16), (-0.45, 0.35, 0.09)], 0.09, 6), -1.56, -1.50)
    connector = cyl_between((-1.53, -0.45, 0.35), (-1.53, -1.90, 3.30), 0.04, 8)
    lifter = Solid.pipe([(-1.53, -1.90, 3.30), (0.0, PUMP_Y, 3.30), (0.0, PUMP_Y, 3.15)], 0.04, 8)
    return arm.join(connector, lifter)


def metering_rod():
    rod = Solid.cyl(0.035, 1.20, 2.72, 8).move(-0.60, -1.30, 0.0)
    arm = cyl_between((0.0, PUMP_Y, 2.70), (-0.60, -1.30, 2.70), 0.045, 8)
    return rod.join(arm)


def float_assembly():
    body = Solid.rbox(1.30, 0.92, 0.55, 0.25, rt=0.15, rb=0.15, steps=3).move(0.30, -1.58, 1.95)  # clear of the pump shaft behind it
    lever = cyl_between((0.0, -2.0, 2.45), (-0.75, -2.15, 2.62), 0.05, 8)
    tab = Solid.block(-0.95, -0.55, -2.35, -2.10, 2.56, 2.62)
    return body.join(lever, tab)


def choke_housing():
    housing = xcyl(0.72, -2.05, -1.30, 0.0, CHOKE_Z, 28, chamfer=0.04)
    neck = Solid.block(-1.34, -1.05, -0.35, 0.35, CHOKE_Z - 0.35, CHOKE_Z + 0.35)
    heat = cyl_between((-1.65, 0.55, CHOKE_Z - 0.30), (-1.65, 1.15, CHOKE_Z - 0.75), 0.13, 10)
    return housing.fuse(neck, heat).cut(xcyl(0.60, -2.2, -1.45, 0.0, CHOKE_Z, 24))


def choke_cap():
    cap = xcyl(0.72, -2.40, -2.05, 0.0, CHOKE_Z, 28, chamfer=0.06)
    ring = xcyl(0.78, -2.13, -2.05, 0.0, CHOKE_Z, 28)
    hub = xcyl(0.22, -2.50, -2.40, 0.0, CHOKE_Z, 12)
    terminal = Solid.block(-2.75, -2.40, 0.36, 0.40, CHOKE_Z - 0.12, CHOKE_Z + 0.12)
    return cap.join(ring, hub, terminal)


def choke_shaft():
    shaft = xcyl(0.06, -1.95, 1.45, 0.0, CHOKE_Z, 8)
    lever = xprism(lugs([(0.0, CHOKE_Z, 0.14), (0.55, CHOKE_Z + 0.10, 0.09)], 0.09, 6), 1.36, 1.42)
    inner = xprism(lugs([(0.0, CHOKE_Z, 0.12), (-0.35, CHOKE_Z + 0.30, 0.07)], 0.07, 6), -1.85, -1.80)
    return shaft.join(lever, inner)


def pulldown():
    """Vacuum diaphragm on its bracket, with the link to the choke lever."""
    base = Solid.block(0.15, 1.20, 1.17, 1.50, 3.21, 3.27)
    base.cut(*[Solid.cyl(0.09, 3.1, 3.4, 8).move(x, y, 0.0) for x, y in PULLDOWN_SCREWS])
    upright = Solid.block(0.15, 1.20, 1.44, 1.50, 3.21, 4.15)
    can = ycyl(0.50, 1.50, 2.05, 0.65, 3.70, 24, chamfer=0.08)
    nipple = cyl_between((0.65, 2.05, 3.70), (0.65, 2.40, 3.70), 0.09, 8)
    link = Solid.pipe([(0.65, 1.46, 3.70), (1.20, 1.00, 3.62), (1.39, 0.58, 3.55)], 0.035, 8)
    return base.join(upright, can, nipple, link)


def dashpot():
    """Anti-stall dashpot on its bracket, hung from the bowl cover beside the throttle lever."""
    x, z = DASHPOT
    tab = Solid.block(0.85, 1.45, -1.90, -1.30, 3.21, 3.27)
    drop = Solid.block(1.39, 1.45, -1.90, -1.30, 0.70, 3.27)
    foot = Solid.block(1.39, 2.30, -1.62, -1.56, 0.70, 1.50)
    foot.cut(ycyl(0.20, -1.7, -1.5, x, z, 12))
    can = ycyl(0.50, -2.80, -2.00, x, z, 24, chamfer=0.08)
    hexagon = hex_bar(0.62, 0.0, 0.22).rot("x", 90).move(x, -1.62, z)
    stem = ycyl(0.185, -2.00, -0.80, x, z, 12)
    plunger = ycyl(0.07, -0.80, -0.52, x, z, 8)
    return tab.join(drop, foot, can, hexagon, stem, plunger)


def throttle_shaft():
    shaft = xcyl(0.08, -1.56, 1.60, 0.0, SHAFT_Z, 10)
    lever = xprism(lugs([(0.0, SHAFT_Z, 0.22), (0.30, 1.15, 0.15)], 0.15, 6), 1.50, 1.56)
    lever.join(xprism(lugs([(0.0, SHAFT_Z, 0.22), (-0.47, 1.10, 0.13)], 0.13, 6), 1.50, 1.56))
    tang = Solid.block(1.50, 1.95, -0.52, -0.46, 0.98, 1.22)  # the dashpot's plunger bears on this
    ball = xcyl(0.07, 1.56, 1.84, 0.30, 1.15, 8)
    ball.join(Solid.sphere(0.12, 12, 8).move(1.88, 0.30, 1.15))
    spring = Solid.helix(0.16, 0.022, 0.055, 4.0).rot("y", 90).move(1.26, 0.0, SHAFT_Z)
    return shaft.join(lever, tang, ball, spring)


def stud_bracket():
    """Bridge across the top of the air horn with the stud the air cleaner cover's wing nut screws onto."""
    bar = Solid.block(-0.14, 0.14, -1.20, 1.20, HORN_TOP, HORN_TOP + 0.07)
    hooks = [Solid.block(-0.14, 0.14, s * 1.20 - 0.035, s * 1.20 + 0.035, HORN_TOP - 0.25, HORN_TOP + 0.07) for s in (-1.0, 1.0)]
    stud = fasteners.stud(DRAWN["air_cleaner_stud"], 2.30).move(0.0, 0.0, HORN_TOP + 0.05)
    return bar.join(*hooks, stud)


def build(b, L):
    bx, by, bz = L.carb_base

    def put(solid):
        return solid.move(bx, by, bz)

    def at(x, y, z):
        return (bx + x, by + y, bz + z)

    # ---- air horn and what it carries
    b.part("eng.carb.air_cleaner_bracket", put(stud_bracket()))
    b.part("eng.carb.choke_cap", put(choke_cap()))
    b.part("eng.carb.choke_housing", put(choke_housing()))
    b.part("eng.carb.pulldown", put(pulldown()))
    screw = fasteners.machine_screw_mesh("8", 0.3125, head="fillister")
    b.fasteners("eng.carb.pulldown.screw", "Choke pulldown bracket screw", screw, [(at(x, y, 3.27), (0.0, 0.0, 1.0)) for x, y in PULLDOWN_SCREWS])
    b.part("eng.carb.dashpot", put(dashpot()))
    x, z = DASHPOT
    b.fasteners("eng.carb.dashpot.nut", "Dashpot locknut", fasteners.nut_mesh(DRAWN["dashpot_nut"], style="jam"), [(at(x, -1.56, z), (0.0, 1.0, 0.0))])
    plate = Solid.cyl(0.92, -0.015, 0.015, 28).rot("x", 90).move(0.0, 0.0, CHOKE_Z)
    b.part("eng.carb.choke_plate", put(plate))
    b.part("eng.carb.choke_shaft", put(choke_shaft()))
    fitting = hex_bar(0.56, 0.0, 0.32).rot("x", 90).move(-0.75, -3.0, 3.06)
    fitting.join(ycyl(0.16, -3.75, -3.30, -0.75, 3.06, 10), ycyl(0.19, -3.80, -3.72, -0.75, 3.06, 10))
    b.part("eng.carb.inlet_fitting", put(fitting))
    seat = Solid.cyl(0.13, 2.45, HORN_Z0, 10).move(-0.75, -2.50, 0.0)
    seat.join(Solid.cyl(0.05, 2.25, 2.45, 8, top_radius=0.05).move(-0.75, -2.50, 0.0))
    b.part("eng.carb.needle_seat", put(seat))
    b.part("eng.carb.float", put(float_assembly()))
    b.part("eng.carb.float_pin", put(xcyl(0.035, -1.05, -0.45, -2.22, 2.59, 8)))
    b.part("eng.carb.air_horn", put(air_horn()))
    b.part("eng.carb.air_horn_gasket", put(horn_gasket()))

    # ---- main body
    b.part("eng.carb.fast_idle_link", put(Solid.pipe([(1.33, 0.95, 1.95), (1.44, 0.75, 2.90), (1.39, 0.55, CHOKE_Z + 0.10)], 0.035, 8)))
    cam = xprism(lugs([(0.45, 1.60, 0.22), (0.95, 1.95, 0.14), (0.25, 2.10, 0.12)], 0.12, 6), 1.30, 1.36)
    b.part("eng.carb.fast_idle_cam", put(cam))
    b.fasteners(
        "eng.carb.fast_idle_cam.screw",
        "Fast idle cam shoulder screw",
        fasteners.machine_screw_mesh("12", 0.375, head="round"),
        [(at(1.36, 0.45, 1.60), (1.0, 0.0, 0.0))],
    )
    b.part("eng.carb.pump_link", put(pump_link()))
    b.part("eng.carb.metering_rod", put(metering_rod()))
    b.part("eng.carb.main_jet", put(hex_bar(0.25, 1.08, 1.22).move(-0.60, -1.30, 0.0)))
    b.part("eng.carb.low_speed_jet", put(Solid.cyl(0.05, 1.12, 2.86, 8).move(0.78, -1.06, 0.0)))
    tube = cyl_between((0.35, -1.04, 2.62), (0.20, -0.35, 2.40), 0.05, 8)
    tube.join(Solid.cyl(0.07, 2.20, 2.62, 8).move(0.35, -1.08, 0.0), Solid.sphere(0.06, 10, 6).move(0.35, -1.08, 2.12))
    b.part("eng.carb.discharge_tube", put(tube))
    b.part("eng.carb.pump_diaphragm", put(pump_diaphragm()), material=["rubber_black", "steel_machined"])
    b.part("eng.carb.pump_housing", put(pump_housing()))
    b.fasteners(
        "eng.carb.pump_housing.screw",
        "Pump diaphragm housing screw",
        fasteners.machine_screw_mesh("8", 0.625, head="fillister"),
        [(at(x, y, 0.30), (0.0, 0.0, -1.0)) for x, y in PUMP_SCREWS],
    )
    b.part("eng.carb.main_body", put(main_body()))
    b.part("eng.carb.flange_gasket", put(flange_gasket()))

    # ---- throttle body
    b.part("eng.carb.throttle_shaft", put(throttle_shaft()))
    b.part("eng.carb.throttle_plate", put(Solid.cyl(0.83, -0.015, 0.015, 28).rot("x", 12.0).move(0.0, 0.0, SHAFT_Z)))
    mixture = xcyl(0.07, -1.72, -1.20, 0.70, 0.60, 8)
    mixture.join(xcyl(0.13, -1.84, -1.72, 0.70, 0.60, 12), Solid.helix(0.10, 0.018, 0.06, 6.0).rot("y", -90).move(-1.28, 0.70, 0.60))
    b.part("eng.carb.mixture_screw", put(mixture))
    b.part("eng.carb.throttle_body", put(throttle_body(L)))
    b.fasteners(
        "eng.carb.throttle_body.screw",
        "Main body to throttle body screw",
        fasteners.machine_screw_mesh(DRAWN["throttle_body_screw"], 0.75, head="fillister"),
        [(at(x, y, 0.20), (0.0, 0.0, -1.0)) for x, y in BODY_SCREWS],
    )
    b.fasteners(
        "eng.carb.mount_nut",
        "Carburetor mounting nut",
        fasteners.nut_mesh("3/8", style="jam"),
        [(at(0.0, s * L.carb_stud_dy, 0.35), (0.0, 0.0, 1.0)) for s in (-1.0, 1.0)],
    )

    # ---- mounting stack
    b.part("eng.carb_stack.upper_gasket", put(stack_layer(L, -0.03, 0.0)))
    b.part("eng.carb_stack.spacer", put(stack_layer(L, -0.78, -0.03)))
    b.part("eng.carb_stack.lower_gasket", put(stack_layer(L, -0.81, -0.78)))
