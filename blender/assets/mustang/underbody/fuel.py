"""Fuel tank, sender, filler and the steel line to the pump.

The tank hangs in a hole in the trunk floor by its rim, so its ribbed top is the trunk floor. Its front face
slopes and carries the sender; a short pipe from the tail panel fills it through a rubber hose.
"""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import cyl_between
from f150.solid import Solid, rrect

from ...common import kit
from . import forms

FRONT_TOP = 124.3  # where the sloping front face meets the rim: just inside the hole in the floor
REAR_TOP = 142.3
SIDE_TOP = 14.7
RIM_T = 0.09
DOME = 0.45
PANEL_SLOPE = 21.5  # the tail panel leans forward this far at the filler, degrees
CLIP_Y = (81.0, 70.0, 54.0, 38.0, 24.5)


def _ring(x, y0, y1, z, corner, steps=4):
    return [(px, py, z) for px, py in rrect(2.0 * x, y1 - y0, corner, steps, (0.0, (y0 + y1) / 2.0))]


class Tank:
    def __init__(self, L):
        self.rim_x, self.rim_y0, self.rim_y1, self.rim_z = L.row("fuel.layout.flange")
        self.x, self.y0, self.y1, self.bottom = L.row("fuel.layout.body")
        self.top = L.row("fuel.layout.top")[0]
        self.neck = L.point("fuel.layout.neck")
        self.drain = L.point("fuel.layout.drain")
        self.sender = L.point("fuel.layout.sender")
        self.face = self.rim_z + RIM_T  # top of the rim
        # the sender's plate sits on the front face
        t = (self.rim_z - self.sender.z) / (self.rim_z - self.bottom)
        self.seat = Vector((self.sender.x, FRONT_TOP + (self.y0 - FRONT_TOP) * t, self.sender.z))
        self.out = Vector((0.0, -(self.rim_z - self.bottom), -(self.y0 - FRONT_TOP))).normalized()

    def solid(self):
        b = self.bottom
        at = lambda z: (self.rim_z - z) / (self.rim_z - b)
        rings = []
        for z, inset in ((self.rim_z + 0.02, 0.0), (b + 1.3, 0.0), (b + 0.55, 0.22), (b + 0.15, 0.62), (b, 1.15)):
            t = at(z)
            rings.append(
                _ring(SIDE_TOP + (self.x - SIDE_TOP) * t - inset, FRONT_TOP + (self.y0 - FRONT_TOP) * t + inset, REAR_TOP + (self.y1 - REAR_TOP) * t - inset, z, 1.7)
            )
        s = Solid.loft(rings[::-1])
        mid = (self.rim_y0 + self.rim_y1) / 2.0
        s.join(Solid.prism(rrect(2.0 * self.rim_x, self.rim_y1 - self.rim_y0, 1.4, 4, (0.0, mid)), self.rim_z, self.face))
        # top: a step up inside the rim, and ribs running fore and aft
        z0, z1 = self.face, self.face + DOME
        s.join(
            Solid.loft(
                [_ring(14.6 - k, 124.4 + k, 142.0 - k, z, 1.6) for z, k in ((z0 - 0.02, 0.0), (z0 + 0.25, 0.2), (z1, 0.5))]
            )
        )
        for k in range(-5, 6):
            short = abs(k) <= 0  # the middle rib stops ahead of the neck
            y_end = 136.6 if short else 140.9
            rib = Solid.rbox(1.0, y_end - 125.6, self.top - z1 + 0.04, 0.45, rt=0.2, steps=3).move(k * 2.45, (125.6 + y_end) / 2.0, z1 - 0.02)
            s.join(rib)
        n = self.neck
        s.join(Solid.cyl(1.75, z1 - 0.05, z1 + 0.2, 28, top_radius=1.3).move(n.x, n.y, 0.0))
        s.join(Solid.tube(1.125, 1.04, z1, n.z, 28).move(n.x, n.y, 0.0))
        s.join(Solid.torus(1.125, 0.05, 28, 8).move(n.x, n.y, n.z - 0.12))
        d = self.drain
        s.join(Solid.cyl(0.62, b - 0.14, b + 0.1, 24).move(d.x, d.y + 0.6, 0.0))
        # dish pressed round the sender, and a seam along the bottom of the front face
        s.join(Solid.tube(1.62, 1.36, -0.05, 0.1, 32).aim(self.out, self.seat))
        for x in (-8.5, 8.5):
            s.join(Solid.rbox(5.0, 13.0, 0.2, 0.8, rb=0.15, steps=3).move(x, 133.6, b - 0.14))
        return s

    def rim_path(self, inset, z, steps=4):
        mid = (self.rim_y0 + self.rim_y1) / 2.0
        pts = rrect(2.0 * (self.rim_x - inset), self.rim_y1 - self.rim_y0 - 2.0 * inset, 1.4 - inset * 0.5, steps, (0.0, mid))
        return [Vector((x, y, z)) for x, y in pts]

    def screws(self, count):
        """Evenly round the rim, the first in the middle of the rear edge."""
        pts = self.rim_path(0.42, self.face)
        pts = pts + [pts[0]]
        total = sum((b - a).length for a, b in zip(pts, pts[1:]))
        start = None
        run = 0.0
        for a, b in zip(pts, pts[1:]):
            if a.y > 140.0 and b.y > 140.0 and a.x * b.x <= 0.0 and a.x != b.x:
                start = run + abs(a.x)
            run += (b - a).length
        out = []
        for k in range(count):
            want = (start + total * k / count) % total
            run = 0.0
            for a, b in zip(pts, pts[1:]):
                d = (b - a).length
                if run <= want <= run + d:
                    out.append((tuple(a.lerp(b, (want - run) / d)), (0.0, 0.0, 1.0)))
                    break
                run += d
        return out


def _sender(T):
    """Plate, can, terminal and outlet pipe outside; pickup tube, rheostat arm and float inside."""
    s = Solid.revolve([(0.0, 0.0), (1.28, 0.0), (1.28, 0.07), (0.95, 0.1), (0.85, 0.22), (0.0, 0.22)], 32)
    s.join(Solid.cyl(0.16, 0.2, 0.62, 12).move(0.42, 0.3, 0.0))
    s.join(Solid.cyl(0.22, 0.2, 0.34, 14).move(0.42, 0.3, 0.0))
    # inside: frame, pickup pipe with its strainer, wire and float
    s.join(Solid.block(-0.45, 0.45, 0.05, 0.12, -2.4, 0.02))
    s.join(forms.tube([(-0.25, -0.3, 0.0), (-0.25, -0.3, -2.0), (-0.25, -3.9, -2.6)], 0.16, 0.8, 8))
    s.join(Solid.cyl(0.42, -0.5, 0.5, 14).rot("y", 90.0).move(-0.25, -3.9, -2.7))
    s.join(Solid.pipe([(0.2, 0.2, -2.0), (0.2, 0.3, -2.4), (0.6, -1.4, -5.8)], 0.05, 6))
    s.join(Solid.cyl(0.55, -0.7, 0.7, 18).rot("y", 90.0).move(0.6, -1.4, -5.8))
    s.aim(T.out, T.seat)
    return s


def filler_frame(L):
    p = L.point("fuel.layout.filler")
    a = math.radians(PANEL_SLOPE)
    out = Vector((0.0, math.cos(a), math.sin(a)))
    # the panel's own skin is a little ahead of the row's point
    return p - out * 0.42, out


def build(b, L):
    T = Tank(L)
    b.assembly("fuel")
    b.part("fuel.tank", T.solid(), origin=(0.0, (T.rim_y0 + T.rim_y1) / 2.0, T.rim_z))
    b.fasteners("fuel.tank.screw", "Tank rim screw", forms.hex_screw(0.7, 0.4375, 0.2, 0.68), T.screws(11))
    cord = T.rim_path(0.75, T.rim_z - 0.05)
    b.part("fuel.tank_seal", Solid.loft([[tuple(c + o) for o in _cord(cord, i)] for i, c in enumerate(cord)], closed=True, cap_start=False, cap_end=False))
    plug = kit.plug_mesh_solid(0.5, 0.45, drive="hex", hex_af=0.75, head_h=0.3).rot("x", 180.0)
    d = T.drain
    b.part("fuel.drain_plug", plug, at=(d.x, d.y + 0.6, T.bottom - 0.14))

    gasket = Solid.tube(1.3, 1.0, 0.0, 0.08, 32)
    b.part("fuel.sender_gasket", gasket, at=T.seat, aim=T.out)
    b.part("fuel.sender", _sender_at(T))
    ring = Solid.tube(1.45, 0.98, 0.1, 0.17, 36)
    for k in range(3):
        a = math.radians(30.0 + 120.0 * k)
        ring.join(Solid.block(-0.16, 0.16, 0.95, 1.45, 0.12, 0.42).rot("z", math.degrees(a)))
    b.part("fuel.lock_ring", ring, at=T.seat + T.out * 0.05, aim=T.out)

    _filler(b, L, T)
    _lines(b, L, T)


def _cord(path, i):
    """The seal's round section at point ``i`` of its closed path."""
    n = len(path)
    t = (path[(i + 1) % n] - path[i - 1]).normalized()
    side = t.cross(Vector((0.0, 0.0, 1.0))).normalized()
    up = Vector((0.0, 0.0, 1.0))
    return [side * (0.11 * math.cos(a)) + up * (0.06 * math.sin(a)) for a in [math.tau * k / 8 for k in range(8)]]


def _sender_at(T):
    s = _sender(T)
    # outlet pipe, bent up and inboard to the hose
    root = T.seat + T.out * 0.15 + Vector((-0.1, 0.0, 0.35))
    s.join(forms.tube([root, root + T.out * 0.75, (-2.5, 122.95, 15.5)], 0.1875, 0.4, 10))
    return s


def _filler(b, L, T):
    p, out = filler_frame(L)
    n = T.neck
    mouth = p - out * 0.1
    path = forms.smooth([mouth, mouth - out * 3.4, (0.0, n.y + 0.2, n.z + 4.6), (0.0, n.y, n.z + 0.55)], 3.2, 10.0)
    pipe = Solid.pipe(path, 1.125, 28)
    pipe.cut(cyl_between(mouth + out * 0.3, mouth - out * 2.2, 1.05, 28))
    flange = Solid.tube(2.05, 1.08, 0.0, 0.09, 32).aim(out, mouth - out * 0.02)
    pipe.join(flange)
    stud = cyl_between(mouth + Vector((0.0, 0.0, -1.7)), mouth + Vector((0.0, 0.0, -1.7)) - out * 0.55, 0.09, 10)
    pipe.join(stud)
    b.part("fuel.filler", pipe, origin=tuple(mouth))
    up = out.cross(Vector((1.0, 0.0, 0.0))).normalized()
    spots = []
    for k in range(4):
        a = math.radians(45.0 + 90.0 * k)
        spots.append((tuple(p + Vector((1.62 * math.cos(a), 0.0, 0.0)) + up * (1.62 * math.sin(a)) + out * 0.12), tuple(out)))
    b.fasteners("fuel.filler.screw", "Filler and gas cap screw", fasteners.machine_screw_mesh("10", 0.7, "pan"), spots)
    nut_at = mouth + Vector((0.0, 0.0, -1.7)) - out * 0.06
    b.fasteners("fuel.filler.nut", "Filler flange nut", forms.flange_nut("1/4"), [(tuple(nut_at), tuple(-out))])
    b.part("fuel.filler_gasket", Solid.tube(2.05, 1.1, 0.0, 0.1, 32), at=mouth + out * 0.07, aim=out)
    z0, z1 = n.z - 0.75, n.z + 1.75
    b.part("fuel.filler_hose", Solid.tube(1.34, 1.13, z0, z1, 28).move(n.x, n.y, 0.0))

    def wire_clamp():
        ring = Solid.torus(1.37, 0.05, 28, 6).join(Solid.torus(1.37, 0.05, 28, 6).move(0.0, 0.0, 0.18))
        ring.join(Solid.cyl(0.09, -0.75, 0.75, 8).rot("y", 90.0).move(0.0, 1.55, 0.09))
        ring.join(Solid.cyl(0.17, 0.75, 0.87, 10).rot("y", 90.0).move(0.0, 1.55, 0.09))
        for x in (-0.3, 0.3):
            ring.join(Solid.block(x - 0.08, x + 0.08, 1.3, 1.7, -0.06, 0.24))
        return ring

    mesh = kit.custom_mesh(("filler_clamp",), "filler_clamp", wire_clamp, "zinc_plated")
    b.fasteners("fuel.filler_hose.clamp", "Filler hose clamp", mesh, [((n.x, n.y, z0 + 0.22), (0, 0, 1)), ((n.x, n.y, z1 - 0.42), (0, 0, 1))])


def _lines(b, L, T):
    r = L.spec.dim("fuel.line_diameter") / 2.0
    hose_r = L.spec.dim("fuel.hose_diameter") / 2.0 + 0.11
    rear, front = forms.smooth(L.route["fuel.line_rear"], 2.0), forms.smooth(L.route["fuel.line_front"], 1.5)
    b.part("fuel.line_rear", Solid.pipe(rear, r, 8))
    front_solid = Solid.pipe(front, r, 8)
    # flared coupling where the two halves meet
    d = (front[0] - front[1]).normalized()
    front_solid.join(cyl_between(front[0] - d * 0.3, front[0] + d * 0.3, 0.3, 6))
    b.part("fuel.line_front", front_solid)
    ends = {
        "fuel.tank_hose": L.route["fuel.tank_hose"],
        "fuel.pump_hose": L.route["fuel.pump_hose"],
    }
    mesh = forms.pinch_clamp(hose_r * 2.0)
    for name, pts in ends.items():
        line = forms.smooth(pts, 1.6)
        b.part(name, Solid.pipe(line, hose_r, 12))
        spots = []
        for a, c in ((line[0], line[1]), (line[-1], line[-2])):
            d = (c - a).normalized()
            spots.append((tuple(a + d * 0.3), tuple(-d)))
        b.fasteners(f"{name}.clamp", "Fuel hose clamp", mesh, spots)
    for k, y in enumerate(CLIP_Y, 1):
        line = rear if y > 50.0 else front
        p, d = forms.along(line, y)
        s, hole, down = forms.pclip(p, d if d.y > 0 else -d, (0.0, 0.0, 1.0), r, 0.62)
        b.part(f"fuel.line_clip_{k}", s)
        b.fasteners(f"fuel.line_clip_{k}.bolt", "Fuel line clamp bolt", forms.hex_screw(0.5, 0.375), [(hole, down)])
