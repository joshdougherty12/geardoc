"""Front of the engine: timing gears, front cover, damper and crankshaft pulley."""

import math

from f150 import fasteners
from f150.shapes import bolt_circle, gear, ycyl, yprism, yrevolve, ytube
from f150.solid import Solid, lugs

from .block import front_flange_outline, front_lower_outline, gear_housing

HELIX = 20.0


def front_cover(L):
    y_face = L.front - 0.03  # behind it: the gasket
    flange = gear_housing(L, y_face - 0.30, y_face)
    # The housing proper: a shell standing forward of the flange, a little inside its outline.
    # (No bolt holes: the reference has no verified count for the cover bolts yet.)
    shell = gear_housing(L, L.cover_front, y_face - 0.25, -0.34).bevel(0.22, 50.0, 2)
    # Below the pan rail the wall stays full size for the depth of the pan's front seal.
    skirt = yprism(front_lower_outline(L), L.front - 0.85, y_face - 0.25)
    skirt.common(Solid.block(-12.0, 12.0, L.front - 2.0, L.front + 1.0, -20.0, L.rail_z))
    cover = flange.fuse(shell, skirt)
    # Stiffening ribs radiating from the cam gear bulge, as on the casting.
    ribs = []
    for a in (150.0, 105.0, 60.0, 15.0, -30.0):
        rib = Solid.block(0.9, L.cam_gear_r + 0.10, -0.07, 0.07, -0.02, 0.12).rot("z", a)
        ribs.append(rib.rot("x", 90).move(L.cam_x, L.cover_front, L.cam_z))
    # Crankshaft seal boss.
    boss = ycyl(1.78, L.cover_front - 0.55, L.cover_front + 0.1, segments=40, chamfer=0.06)
    cover.fuse(boss, *ribs)
    cuts = [gear_housing(L, L.cover_front + 0.12, y_face + 0.2, -0.44)]
    cuts.append(ycyl(1.44, L.cover_front - 0.50, L.cover_front + 0.3, segments=40))  # seal seat
    cuts.append(ycyl(1.20, L.cover_front - 0.8, L.cover_front + 0.3, segments=32))
    # Three tapped holes in the lower arc for the oil pan's front screws.
    for a in L.pan_arch_deg:
        r0 = L.crank_gear_r + 1.05
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        hole = Solid.cyl(0.135, -0.4, 0.1, 10).aim((c, 0.0, s), (c * r0, L.pan_arch_y, s * r0))
        cuts.append(hole)
    return cover.cut(*cuts)


def cover_gasket(L):
    """Horseshoe gasket: the flange outline above the pan rail."""
    ring = yprism(front_flange_outline(L), L.front - 0.03, L.front)
    cuts = [gear_housing(L, L.front - 0.2, L.front + 0.2, -0.44)]
    cuts.append(Solid.block(-12.0, 12.0, L.front - 1.0, L.front + 1.0, -8.0, L.rail_z))
    return ring.cut(*cuts)


def timing_gear(teeth, pitch_radius, width, helix, phase, hub_r, bore_r, lightening=0, hole_phase=0.0):
    body = gear(teeth, pitch_radius, width, helix_deg=helix, phase=phase, sections=4)
    cuts = [Solid.cyl(bore_r, -1.0, width + 1.0, 28)]
    if lightening:
        # Recess both faces between hub and rim, and core the web.
        rim = pitch_radius - 0.42
        cuts.append(Solid.tube(rim, hub_r, width - 0.22, width + 0.5, 40))
        cuts.append(Solid.tube(rim, hub_r, -0.5, 0.22, 40))
        for x, y in bolt_circle(lightening, (rim + hub_r) / 2.0, hole_phase):
            cuts.append(Solid.cyl(0.42, -1.0, width + 1.0, 16).move(x, y, 0.0))
    return body.cut(*cuts)


def damper(L):
    """Vibration damper: hub, rubber ring and inertia ring (three materials), around the crank axis."""
    y_back, y_front = L.front - 1.27, L.snout_end - 0.06
    hub = ytube(1.10, 0.72, y_front, y_back, segments=40, chamfer=0.03)
    web = ytube(2.62, 1.05, L.damper_y0 - 0.80, L.damper_y0 - 0.35, segments=48)
    hub.join(web)
    rubber = ytube(2.78, 2.62, L.damper_y0 - 0.86, L.damper_y0 - 0.04, segments=48)
    ring = ytube(L.damper_r, 2.78, L.damper_y0 - 0.90, L.damper_y0, segments=64, chamfer=0.05)
    # Timing notch on the rim.
    ring.cut(Solid.block(-0.04, 0.04, L.damper_y0 - 1.0, L.damper_y0 + 0.1, L.damper_r - 0.06, L.damper_r + 0.1))
    # The damper carries its own belt groove ("damper assembly, includes pulley" in the factory key).
    r, a = L.crank_pulley_r, L.belt_a
    sheave = [(r, a + 0.52), (r, a + 0.25), (r - 0.42, a + 0.06), (r - 0.42, a - 0.06), (r, a - 0.25), (r, a - 0.30)]
    sheave += [(1.95, a - 0.30), (1.95, a - 0.22), (r - 0.60, a - 0.22), (r - 0.60, a + 0.32), (2.80, a + 0.38), (2.80, a + 0.52)]
    ring.join(yrevolve(sheave, segments=64, closed=True))
    hub.join(ring, material=0)
    hub.join(rubber, material=1)
    return hub


def crank_pulley(L):
    """Add-on single-groove pulley for the power steering belt, on the front of the damper's own groove."""
    r, a, b_ = L.crank_pulley_r, L.belt_a, L.belt_b
    profile = [(1.30, a - 0.30), (r, a - 0.30), (r, b_ + 0.25), (r - 0.42, b_ + 0.06), (r - 0.42, b_ - 0.06), (r, b_ - 0.25), (r, b_ - 0.30)]
    profile += [(r - 0.60, b_ - 0.30), (r - 0.60, a - 0.38), (1.30, a - 0.38)]
    # (Its bolts to the damper are not drawn: the reference has no verified count for them.)
    return yrevolve(profile, segments=64, closed=True)


def build(b, L):
    y_hub = L.snout_end - 0.06
    b.part("eng.front.pulley", crank_pulley(L), origin=(0.0, L.belt_b, 0.0))
    b.part("eng.front.damper", damper(L), origin=(0.0, L.damper_y0 - 0.45, 0.0), material=["cast_iron", "rubber_black"])
    bolt = fasteners.bolt_mesh("5/8", 2.0, head="washer", washer_od_in=1.75)
    b.fasteners("eng.front.damper.bolt", "Damper bolt and washer", bolt, [((0.0, y_hub, 0.0), (0.0, -1.0, 0.0))])

    b.part("eng.front.cover", front_cover(L), origin=(L.cam_x / 2.0, L.front - 0.7, L.cam_z / 2.0))
    b.part("eng.front.cover_gasket", cover_gasket(L))
    seal = yrevolve([(1.12, 0.0), (1.44, 0.0), (1.44, 0.42), (1.30, 0.42), (1.24, 0.2), (1.12, 0.3)], segments=40, closed=True)
    b.part("eng.front.crank_seal", seal.move(0.0, L.cover_front - 0.47, 0.0))
    slinger = yrevolve([(0.875, 0.0), (1.05, 0.0), (1.55, 0.16), (1.55, 0.19), (1.05, 0.04), (0.875, 0.04)], segments=36, closed=True)
    b.part("eng.front.slinger", slinger.move(0.0, L.gear_y0 - L.gear_w - 0.21, 0.0))

    # Timing gears, in mesh on the line between the two shafts.
    line = math.atan2(L.cam_z, L.cam_x)
    step_c = math.tau / L.crank_teeth
    cam = timing_gear(L.cam_teeth, L.cam_gear_r, L.gear_w, -HELIX, line + math.pi, L.cam_gear_hub_r, 0.56, lightening=2)
    b.part("eng.front.cam_gear", cam.rot("x", 90).move(L.cam_x, L.gear_y0, L.cam_z), origin=(L.cam_x, L.gear_y0 - L.gear_w / 2.0, L.cam_z), material=["phenolic"])
    crank = timing_gear(L.crank_teeth, L.crank_gear_r, L.gear_w, HELIX, line - step_c / 2.0, 1.2, 0.875)

    y_plate = L.front - L.thrust_plate_t
    plate = yprism(lugs([(x, z, 0.36) for x, z in L.thrust_screws] + [(L.cam_x, L.cam_z, 1.45)], 0.36, 8), y_plate, L.front)
    plate.cut(ycyl(0.83, y_plate - 0.1, L.front + 0.1, L.cam_x, L.cam_z, 28), *[ycyl(0.17, y_plate - 0.1, L.front + 0.1, x, z, 10) for x, z in L.thrust_screws])
    b.part("eng.front.thrust_plate", plate)
    b.fasteners(
        "eng.front.thrust_plate.bolt",
        "Camshaft thrust plate bolt and lock washer",
        fasteners.bolt_mesh("5/16", 1.0, head="lock"),
        [((x, y_plate, z), (0.0, -1.0, 0.0)) for x, z in L.thrust_screws],
    )
    spacer = ytube(0.80, 0.56, L.gear_y0, L.front + 0.02, L.cam_x, L.cam_z, 28)
    b.part("eng.front.cam_spacer", spacer)
    b.part("eng.front.crank_gear", crank.rot("x", 90).move(0.0, L.gear_y0, 0.0), origin=(0.0, L.gear_y0 - L.gear_w / 2.0, 0.0))
