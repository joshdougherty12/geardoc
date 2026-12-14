"""Where hoses, tubes, cables and wires from the rest of the truck meet the engine.

Each function returns ``(point, direction)`` in the engine's own frame: the
open end of a fitting and the way a hose or cable leaves it. The chassis model
places them in the truck with its own ``Layout.eng`` / ``Layout.eng_dir``.
The numbers repeat the shapes drawn in this package's modules (named in each
function); change them together.
"""

from mathutils import Vector

from . import cooling


def _pd(point, toward):
    point, toward = Vector(point), Vector(toward)
    return point, (toward - point).normalized()


def lower_hose(L):
    """Water pump inlet neck (``cooling.water_pump``): 1.76 in, 1.9 in over the bead, pointing right and a little up."""
    path = [Vector(p) for p in cooling.lower_neck_path(L)]
    base = Vector((L.wp_x, L.front, L.wp_z))
    return base + path[2], (path[2] - path[1]).normalized()


def upper_hose(L):
    """Water outlet housing neck (``cooling.thermostat_housing``): 1.6 in, pointing up and forward."""
    t = L.thermostat
    y1 = L.front - 0.03
    end = Vector((t.x - 0.35, y1 - 2.3, t.z + 1.7))
    return end, (end - Vector((t.x, y1 - 1.35, t.z))).normalized()


def heater_pump(L):
    """Heater nipple on top of the water pump (``cooling.water_pump``), 0.66 in."""
    y = L.wp_face_y
    root, tip = Vector((L.wp_x + 0.55, y - 0.62, L.wp_z + 0.9)), Vector((L.wp_x + 1.0, y - 0.72, L.wp_z + 2.3))
    return tip, (tip - root).normalized()


def heater_outlet(L):
    """Heater nipple on the water outlet housing (``cooling.heater_nipple``), 0.66 in."""
    root, tip = cooling.heater_nipple(L)
    return tip, (tip - root).normalized()


def ps_pressure(L):
    """Power steering pump pressure outlet (``accessories.ps_pump``), pointing rearward."""
    fp = L.belt_b + 4.60
    return Vector((L.ps_x - 0.9, fp + 3.0, L.ps_z - 0.5)), Vector((0.0, 1.0, 0.0))


def ps_return(L):
    """Power steering pump return nipple (``accessories.ps_pump``), pointing down and to the left."""
    fp = L.belt_b + 4.60
    return _pd((L.ps_x + 1.9, fp + 0.4, L.ps_z - 2.1), (L.ps_x + 1.9 + 0.9, fp + 0.4, L.ps_z - 2.1 - 1.2))


def booster_vacuum(L):
    """Brake booster vacuum fitting on the rear of the intake manifold (``manifolds.intake_manifold``), pointing up."""
    lx, lz, lr = L.intake_log
    return Vector((lx, L.int_y[6] - 0.9, lz + lr + 0.25)), Vector((0.0, 0.0, 1.0))


def starter_terminal(L):
    """Cable terminal on the starter motor (``accessories.starter``)."""
    return _pd((L.starter_x - 1.6, L.rear - 6.2, L.starter_z + 2.5), (L.starter_x - 2.0, L.rear - 6.2, L.starter_z + 3.2))


def alternator_output(L):
    """Output stud on the back of the alternator (``accessories.alternator``), pointing rearward."""
    fa = L.belt_a + 3.95
    return Vector((L.alt_x + 1.1, fa + 2.35, L.alt_z + 0.9)), Vector((0.0, 1.0, 0.0))


def loom(L):
    """Where the chassis harness takes over the five ignition wires (``ignition.build``); they arrive stacked 0.17 in apart."""
    return L.loom, Vector((1.0, 0.0, 0.0))
