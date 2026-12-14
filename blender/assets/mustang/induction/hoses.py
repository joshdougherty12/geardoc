"""Vacuum and crankcase hoses, the choke's tubes and the distributor's vacuum control valve."""

import math

from mathutils import Vector

from f150.shapes import cyl_between, hex_bar
from f150.solid import Solid, fillet_path

from . import hardware
from .cleaner import motor_nipple, nipple_at
from .distributor import can_nipple

VALVE = Vector((-2.6, -20.5, 13.3))  # the thermostat housing's boss: the valve screws in here
PORTS = {"bottom": 0.75, "middle": 1.45, "top": 2.15}
VAC_R = 0.18


def valve():
    """Brass body with three nipples one above another; z = 0 on the boss."""
    body = hex_bar(0.625, 0.0, 0.3).join(Solid.cyl(0.22, -0.45, 0.0, 12), Solid.cyl(0.3, 0.3, 2.5, 16, chamfer=0.05))
    for name, z in PORTS.items():
        d = port_dir(name)
        body.join(cyl_between((0.0, 0.0, z), tuple(Vector((0.0, 0.0, z)) + d * 0.75), 0.1, 10))
        body.join(cyl_between(tuple(Vector((0.0, 0.0, z)) + d * 0.62), tuple(Vector((0.0, 0.0, z)) + d * 0.7), 0.13, 10))
    return body


def port_dir(name):
    return Vector((0.5, -0.86, 0.0)).normalized() if name == "middle" else Vector((0.15, 1.0, 0.0)).normalized()


def port(name):
    return VALVE + Vector((0.0, 0.0, PORTS[name])) + port_dir(name) * 0.75, port_dir(name)


def hose(start, start_dir, end, end_dir, middle, radius=VAC_R, bend=0.7, depth=0.4):
    """From one nipple's end to another's, pushed over each by ``depth``."""
    s, e = Vector(start), Vector(end)
    sd, ed = Vector(start_dir).normalized(), Vector(end_dir).normalized()
    pts = [s - sd * depth, s + sd * 0.35] + [Vector(p) for p in middle] + [e + ed * 0.35, e - ed * depth]
    return Solid.pipe(fillet_path([tuple(p) for p in pts], bend, 4), radius, 10)


def fitting(L, deg, height):
    """A nipple on the manifold's vacuum tree: its end and direction."""
    a = math.radians(deg)
    out = Vector((math.cos(a), math.sin(a), 0.12))
    base = L.vacuum_fitting + Vector((0.0, 0.0, height - 0.75))
    return base + out * 0.85, out


def build(b, L):
    c = L.carb
    up = Vector((0.0, 0.0, 1.0))
    b.part("eng.vac.control_valve", valve(), at=tuple(VALVE))
    # carburetor's spark port, at its front, to the top of the valve
    spark, sdir = c.p(c.spark), c.d(0.0, -1.0, 0.0)
    top, tdir = port("top")
    b.part("eng.vac.carb_port_hose", hose(spark, sdir, top, tdir, [(-0.3, -15.8, 13.55), (-1.9, -17.4, 14.6)]))
    mid, mdir = port("middle")
    nip, ndir = can_nipple(L)
    b.part("eng.ign.vacuum_hose", hose(mid, mdir, L.dist(*nip), L.dist_d(*ndir), [(-1.0, -22.1, 14.2), (0.9, -23.9, 12.6)], bend=0.6))
    low, ldir = port("bottom")
    f, fdir = fitting(L, 150.0, 0.5)
    b.part("eng.vac.manifold_hose", hose(f, fdir, low, ldir, [(-1.6, -3.4, 13.0), (-3.7, -5.6, 13.0), (-4.0, -10.5, 13.0), (-3.7, -15.0, 13.4), (-3.1, -18.0, 13.9)], bend=1.0))
    f, fdir = fitting(L, 210.0, 0.78)
    m = c.p(motor_nipple(L))
    mdir = c.d(Vector((math.cos(math.radians(-90.0 - L.snorkel_deg)), math.sin(math.radians(-90.0 - L.snorkel_deg)), 0.0)) * -1.0)
    b.part("eng.vac.air_cleaner_hose", hose(f, fdir, m, mdir, [(-1.4, -5.1, 13.0), (-3.0, -6.4, 13.2), (-5.4, -7.1, 14.3), (-7.4, -7.2, 15.8), (-8.0, -9.4, 16.9), (-7.9, -12.6, 17.9)], bend=1.0))

    # PCV: from the valve in the right cover to the spacer's nipple
    pcv_tip, pcv_dir = Vector((-9.546, -4.78, 13.576)), Vector((0.566, 0.0, 0.849))
    spacer_tip, spacer_dir = L.pcv_nipple, c.d(0.0, 1.0, 0.0)
    b.part("eng.vac.pcv_hose", hose(pcv_tip, pcv_dir, spacer_tip, spacer_dir, [(-8.0, -4.7, 15.0), (-4.6, -5.0, 14.5), (-1.6, -5.4, 13.3)], radius=0.375, bend=0.9, depth=0.6))
    # breather: oil filler cap to the air cleaner's nipple
    cap_top, cap_dir = Vector((10.33, -15.94, 13.02)), Vector((0.7071, 0.0, 0.7071))
    tip, out = nipple_at(L)
    stub = cyl_between(tuple(cap_top - cap_dir * 0.05), tuple(cap_top + cap_dir * 0.5), 0.3, 14)
    breather = hose(cap_top + cap_dir * 0.5, cap_dir, c.p(tip), c.d(out), [(10.9, -16.2, 14.6), (9.0, -16.9, 15.8), (7.0, -17.0, 16.3)], radius=0.43, bend=0.9, depth=0.0)
    b.part("eng.vac.breather_hose", breather.join(stub))

    # choke: clean air from the carburetor's rear tube down to the manifold's chamber, hot air back up to the cap
    h = L.heat
    air, adir = c.p(c.clean_air), c.d(0.0, 1.0, 0.0)
    chamber_side = h + Vector((-0.45, 0.0, -0.05))
    tube = [tuple(air), (0.9, -6.4, 16.25), (0.3, -4.6, 15.6), (-2.0, -3.9, 15.0), (-6.0, -3.6, 14.7), (-9.2, -3.4, 14.2), (-11.6, -3.7, 11.2), (-12.5, -4.8, 7.6), (-12.4, -5.6, 5.5), tuple(chamber_side + Vector((-0.5, 0.0, 0.0))), tuple(chamber_side)]
    b.part("eng.vac.choke_air_tube", Solid.pipe(fillet_path(tube, 0.6, 4), 0.09, 8).join(cyl_between(tuple(air - adir * 0.1), tuple(air + adir * 0.5), 0.15, 8)))
    nut_at = c.p(-4.93, c.cap_y, c.cap_z)
    left = c.d(1.0, 0.0, 0.0)
    heat = [tuple(h + up * 0.3), tuple(h + up * 1.2), (-11.9, -6.3, 8.0), (-11.5, -7.6, 12.0), (-9.7, -8.2, 14.2), (-7.4, -8.7, 15.0), (-6.0, -10.6, 15.1), tuple(nut_at - left * 0.6), tuple(nut_at + left * 0.05)]
    b.part("eng.vac.choke_heat_tube", Solid.pipe(fillet_path(heat, 0.6, 4), 0.225, 10))
    b.fasteners("eng.vac.choke_heat_tube.nut", "Choke heat tube nut", hardware.nut(0.5, 0.3, 0.25, "brass"), [(tuple(nut_at - left * 0.32), tuple(-left))])
