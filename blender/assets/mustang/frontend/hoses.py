"""Power steering hoses: two short ones from valve to cylinder, two long ones to the pump."""

from mathutils import Vector

from f150 import fasteners
from f150.shapes import cyl_between, tube_between
from f150.solid import Solid

from . import forms
from .assist import cylinder_port, port

NUT = (0.31, 0.6875, 0.42)  # tube nut: thread, across the flats, length
BIG = (0.34, 0.75, 0.45)
CLIP_Y, CLAMP_Y = 3.9, 6.4

# The run of the two pump hoses between valve and pump. Ahead of y = 1.5 they are tied to the rail and lie still.
PUMP_RUNS = {
    "pressure": [(12.75, 7.0, -1.75), (12.4, 5.6, -1.0), (12.2, 4.4, -0.15), (12.2, 3.0, 0.2), (12.2, 0.0, 0.2), (12.25, -3.0, 0.2), (12.4, -4.9, 0.35), (12.5, -5.5, 1.6), (12.2, -5.9, 4.0), (11.4, -6.1, 6.6)],
    "return": [(13.8, 7.3, -1.7), (13.2, 5.8, -1.0), (12.9, 4.4, -0.1), (12.88, 3.0, 0.38), (12.88, 0.0, 0.38), (12.88, -3.0, 0.38), (12.9, -4.9, 0.5), (12.95, -5.5, 2.0), (12.75, -5.95, 4.6), (12.45, -6.1, 5.9)],
}


def _hose(path, r, ends=(0.7, 0.7)):
    """Rubber (slot 0) with a crimped ferrule (slot 1) at each end that has one."""
    hose = Solid.pipe(path, r, 10)
    metal = Solid()
    for length, p, q in ((ends[0], path[0], path[1]), (ends[1], path[-1], path[-2])):
        if length:
            way = (Vector(q) - Vector(p)).normalized()
            metal.join(cyl_between(Vector(p), Vector(p) + way * length, r * 1.16, 12, chamfer=0.03))
    return hose.join(metal, material=1) if any(ends) else hose


def _ended(start, run, end, lead):
    """Path out of one fitting (point, way out), through ``run``, into another."""
    (p0, d0), (p1, d1) = start, end
    pts = [p0, p0 + d0 * lead] + [Vector(p) for p in run] + [p1 + d1 * lead, p1]
    return forms.torsion_free(pts, 4)


def build(b, L):
    mats = ["rubber_black", "zinc_plated"]
    r = L.short_hose_r
    runs = {
        "lower": [(12.2, 8.75, -6.15), (10.4, 9.2, -6.25), (8.6, 9.65, -6.15)],
        "upper": [(13.2, 10.05, -5.1), (11.4, 10.05, -5.15), (9.6, 9.75, -5.35)],
    }
    nut = forms.tube_nut(*NUT)
    for name, word in (("lower", "Lower"), ("upper", "Upper")):
        part = f"steering.cylinder_hose_{name}"
        (p0, d0), (p1, d1) = port(L, name), cylinder_port(L, name)
        path = _ended((p0 + d0 * 0.30, d0), runs[name], (p1 + d1 * 0.30, d1), 0.42)
        b.part(part, _hose(path, r, (0.42, 0.42)), origin=tuple(p0), material=mats)
        b.fasteners(f"{part}.valve_nut", f"{word} cylinder hose nut at valve", nut, [(tuple(p0), tuple(d0))])
        b.fasteners(f"{part}.cylinder_nut", f"{word} cylinder hose nut at cylinder", nut, [(tuple(p1), tuple(d1))])

    big = forms.tube_nut(*BIG)
    r = L.hose_r
    paths = {}
    for name, pump in (("pressure", L.pump_press), ("return", L.pump_return)):
        part = f"steering.{name}_hose"
        p0, d0 = port(L, name)
        p1, d1 = Vector(pump[0]), (Vector(pump[1]) - Vector(pump[0])).normalized()
        tail = 0.25 if name == "pressure" else 0.0
        path = _ended((p0 + d0 * 0.35, d0), PUMP_RUNS[name], (p1 + d1 * tail, d1), 0.75)
        paths[name] = path
        b.part(part, _hose(path, r, (0.5, 0.7 if name == "pressure" else 0.0)), origin=tuple(p0), material=mats)
        b.fasteners(f"{part}.valve_nut", f"{'Pressure' if name == 'pressure' else 'Return'} hose nut at valve", big, [(tuple(p0), tuple(d0))])
        if name == "pressure":
            b.fasteners(f"{part}.pump_nut", "Pressure hose nut at pump", big, [(tuple(p1), tuple(d1))])
        else:
            b.fasteners(f"{part}.clamp", "Return hose clamp", forms.hose_clamp(r + 0.01), [(tuple(p1 + d1 * 0.30), (0.0, 0.0, 1.0))])

    def ring(name, y):
        """A band round a pump hose where it passes ``y``."""
        path = paths[name]
        k = min(range(1, len(path) - 1), key=lambda i: abs(path[i].y - y))
        p, way = path[k], (path[k + 1] - path[k - 1]).normalized()
        return p, tube_between(p - way * 0.22, p + way * 0.22, r + 0.06, r + 0.005, 18)

    face = L.gear_face
    p, retainer = ring("pressure", CLIP_Y)
    q, other = ring("return", CLIP_Y)
    bolt_z = q.z + 0.78
    retainer.join(other, Solid.block(face - 0.07, face, CLIP_Y - 0.25, CLIP_Y + 0.25, p.z - 0.2, bolt_z + 0.32, chamfer=0.02))
    for c in (p, q):
        retainer.join(Solid.block(c.x + r, face - 0.02, CLIP_Y - 0.2, CLIP_Y + 0.2, c.z - 0.03, c.z + 0.03))
    b.part("steering.hose_retainer", retainer, origin=(face, CLIP_Y, (p.z + q.z) / 2.0))
    b.fasteners("steering.hose_retainer.bolt", "Hose retainer bolt", fasteners.bolt_mesh("5/16", 0.5, head="washer", finish="zinc_plated"), [((face - 0.07, CLIP_Y, bolt_z), (-1.0, 0.0, 0.0))])
    p, clamp = ring("pressure", CLAMP_Y)
    q, other = ring("return", CLAMP_Y)
    way = (q - p).normalized()
    clamp.join(other, cyl_between(p + way * (r + 0.03), q - way * (r + 0.03), 0.09, 8))
    b.part("steering.hose_clamp", clamp, origin=tuple((p + q) / 2.0))
