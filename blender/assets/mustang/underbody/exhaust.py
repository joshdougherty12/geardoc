"""The dual exhaust: H-pipe, two resonators, one muffler lying across the car behind the axle, two pairs of tips."""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import cyl_between, xprism, zprism
from f150.solid import Solid, lugs, rrect

from . import forms
from .layout import SIDES

SEG = 20
GASKET_T = 0.34
FLANGE_T = 0.5
STUDS = 1.6  # each way from the middle of the manifold's outlet
BEND = 3.0
FLOOR_RISE = math.atan(0.079)  # the floor's rise rearward over the mid hangers' stud plates


def _flange_z(L):
    z = L.row("exhaust.layout.manifold")[2]
    return z, z - GASKET_T - 0.28, z - GASKET_T - 0.28 - FLANGE_T  # manifold face; top and bottom of the loose flange


def gasket(L, side):
    x, y, z = L.row("exhaust.layout.manifold")
    s = Solid.revolve([(1.08, z - GASKET_T), (1.42, z - GASKET_T), (1.36, z - GASKET_T * 0.4), (1.3, z), (1.04, z)], 32, closed=True).move(x, y, 0.0)
    return side.solid(s)


def h_pipe(L):
    r = L.spec.dim("exhaust.inlet_diameter") / 2.0
    face, top, low = _flange_z(L)
    out = Solid()
    overlap = L.spec.dim("exhaust.joint_overlap")
    for side in SIDES:
        pts = [p.copy() for p in L.route["exhaust.inlet_pipe." + ("left" if side.name == "lh" else "right")]]
        start = pts[0]
        pts[0] = Vector((start.x, start.y, face - GASKET_T - 0.3))
        end = (pts[-1] - pts[-2]).normalized()
        pts[-1] = pts[-1] + end * overlap
        pipe = Solid.pipe(forms.smooth(pts, BEND, 12.0), r, SEG)
        # flared lip the gasket seats in, above the loose flange
        z0 = face - GASKET_T
        lip = Solid.revolve([(1.02, z0 - 0.42), (r + 0.02, z0 - 0.42), (1.46, z0 - 0.06), (1.46, z0), (1.08, z0)], 28, closed=True).move(start.x, start.y, 0.0)
        flange = zprism(lugs([(0.0, -STUDS, 0.5), (0.0, STUDS, 0.5), (0.0, 0.0, 1.62)], 0.5, 8), low, top)
        flange.cut(Solid.cyl(r + 0.06, low - 0.2, top + 0.2, 28), *[Solid.cyl(0.25, low - 0.2, top + 0.2, 14).move(0.0, s * STUDS, 0.0) for s in (-1.0, 1.0)])
        flange.move(start.x, start.y, 0.0)
        out.join(pipe, lip, flange)
    y, z = L.row("exhaust.layout.crossover")
    x = forms.along(forms.smooth(L.route["exhaust.inlet_pipe.left"], BEND), y)[0].x
    out.join(Solid.cyl(r, -x + 0.4, x - 0.4, SEG).rot("y", 90.0).move(0.0, y, z))
    for s in (-1.0, 1.0):  # weld beads
        out.join(Solid.torus(r + 0.02, 0.09, SEG, 6).rot("y", 90.0).move(s * (x - r * 0.96), y, z))
    return out


def resonator(L, side):
    r = L.spec.dim("exhaust.rear_diameter") / 2.0
    pts = [p.copy() for p in L.route["exhaust.resonator_lh"]]
    overlap = L.spec.dim("exhaust.joint_overlap")
    front = (pts[1] - pts[0]).normalized()
    pts[0] = pts[0] - front * overlap
    line = forms.smooth(pts, BEND, 12.0)
    # opened out at the front to slip over the H-pipe
    big = L.spec.dim("exhaust.inlet_diameter") / 2.0 + 0.07
    radii = [big if p.y < 46.2 else r for p in line]
    s = Solid.pipe(line, r, SEG, radii=radii)
    x, y0, y1, z = L.row("exhaust.layout.resonator")
    R = L.spec.dim("exhaust.layout.resonator_diameter") / 2.0
    can = [(r * 0.9, y0 - 0.35), (r + 0.08, y0 - 0.35), (r + 0.2, y0), (R - 0.25, y0 + 0.7), (R, y0 + 1.3), (R, y1 - 1.3), (R - 0.25, y1 - 0.7), (r + 0.2, y1), (r + 0.08, y1 + 0.35), (r * 0.9, y1 + 0.35)]
    s.join(Solid.revolve(can, 32, closed=True).rot("x", -90.0).move(x, 0.0, z))
    for y in (y0 + 1.3, y1 - 1.3):
        s.join(Solid.torus(R, 0.05, 32, 6).rot("x", 90.0).move(x, y, z))
    # tab for the hanger, welded to the pipe's inner side
    hx, hy, _t, low = L.row("exhaust.layout.hanger_mid")
    on, _d = forms.along(line, hy)
    s.join(Solid.block(hx - 0.55, on.x - r * 0.7, hy - 0.06, hy + 0.06, low - 0.75, low + 0.75))
    return side.solid(s)


def hanger_tab(L):
    hx, hy, top, low = L.row("exhaust.layout.hanger_mid")
    return hx, hy, top, low


def mid_hanger(L):
    """Plate under the floor, a loop of rubber and fabric, and a steel tail with two holes (material 1: rubber)."""
    x, y, top, low = hanger_tab(L)
    steel = Solid.prism(rrect(3.4, 1.5, 0.3, 3), -0.12, 0.0).rot("x", math.degrees(FLOOR_RISE)).move(x, y, top)  # follows the floor
    steel.join(Solid.block(x - 0.62, x + 0.62, y - 0.62, y - 0.5, top - 1.5, top - 0.1))
    tail = Solid.block(x - 0.6, x + 0.6, y - 0.18, y - 0.06, low - 0.75, low + 2.0)
    steel.join(tail)
    # the loop: a flat belt through both
    h0, h1 = low + 1.5, top - 0.9
    belt = [(-0.55, h0 + 0.5), (-0.55, h1 - 0.5), (-0.3, h1), (0.1, h1), (0.3, h1 - 0.5), (0.3, h0 + 0.5), (0.1, h0), (-0.3, h0), (-0.55, h0 + 0.5)]
    rubber = Solid.prism(forms.band2d([(y + a, z) for a, z in belt], 0.2), -0.5, 0.5)
    rubber.transform(forms.frame((0, 1, 0), (0, 0, 1), (1, 0, 0), (x, 0, 0)))
    return steel.join(rubber, material=1)


def mid_hanger_studs(L):
    x, y, top, _low = hanger_tab(L)
    return [(x + s * 1.25, y, top) for s in (-1.0, 1.0)]


def retainer(L):
    s = Solid.prism(rrect(3.6, 1.6, 0.3, 3), 0.0, 0.08)
    x, y, top, _low = hanger_tab(L)
    s.rot("x", math.degrees(FLOOR_RISE)).move(x, y, top + 0.02)  # on the floor, under the carpet; the floor rises rearward here
    for px, py, pz in mid_hanger_studs(L):
        s.join(Solid.cyl(0.15, pz - 0.62, pz + 0.1, 12).move(px, py, 0.0))
    return s


def muffler(L):
    X = L.row("exhaust.layout.muffler_x")[0]
    y0, y1 = L.row("exhaust.layout.muffler_y")
    z, thick = L.row("exhaust.layout.muffler_z")
    cy = (y0 + y1) / 2.0

    def oval(k=0.0, n=36):
        a, c = (y1 - y0) / 2.0 + k, thick / 2.0 + k
        e = 2.6
        pts = []
        for i in range(n):
            t = math.tau * i / n
            pts.append((cy + a * math.copysign(abs(math.cos(t)) ** (2.0 / e), math.cos(t)), z + c * math.copysign(abs(math.sin(t)) ** (2.0 / e), math.sin(t))))
        return pts

    s = xprism(oval(), -X + 0.3, X - 0.3)
    for k in (-1.0, 1.0):
        lo, hi = sorted((k * (X - 0.36), k * X))
        s.join(xprism(oval(0.09), lo, hi))  # rolled seams
        lo, hi = sorted((k * (X - 0.1), k * (X + 0.12)))
        s.join(xprism(oval(-0.4), lo, hi))
    for x in (-5.4, 5.4):
        s.join(xprism(oval(0.05), x - 0.2, x + 0.2))
    s.join(Solid.block(-X + 0.4, X - 0.4, cy - 0.3, cy + 0.3, z - thick / 2.0 - 0.06, z - thick / 2.0 + 0.05))
    r = L.spec.dim("exhaust.rear_diameter") / 2.0
    for row in ("exhaust.layout.neck_in", "exhaust.layout.neck_out"):
        nx, ny, nz = L.row(row)
        for k in (-1.0, 1.0):
            neck = Solid.tube(r + 0.09, r + 0.005, 0.0, nx - X + 0.3, 24).rot("y", 90.0).move(X - 0.3, ny, nz)
            neck.cut(Solid.block(nx - 0.9, nx + 0.1, ny - 0.04, ny + 0.04, nz + r - 0.2, nz + r + 0.3))  # slot the clamp closes
            s.join(neck if k > 0 else neck.mirror("x"))
    return s


def outlet_pipe(L, side):
    r = L.spec.dim("exhaust.rear_diameter") / 2.0
    pts = [p.copy() for p in L.route["exhaust.outlet_pipe_lh"]]
    pts[0] = pts[0] + Vector((-L.spec.dim("exhaust.joint_overlap") * 1.6, 0.0, 0.0))
    d = (pts[-1] - pts[-2]).normalized()
    pts[-1] = pts[-1] + d * L.spec.dim("exhaust.joint_overlap")
    return side.solid(Solid.pipe(forms.smooth(pts, 2.4, 12.0), r, SEG))


def tip(L, side):
    r = L.spec.dim("exhaust.layout.tip_diameter") / 2.0
    jx, jy, jz = L.row("exhaust.layout.joint_tip")
    xa, xb, yt, zt = L.row("exhaust.layout.tips")
    neck_r = L.spec.dim("exhaust.rear_diameter") / 2.0 + 0.08
    s = Solid.tube(neck_r, neck_r - 0.07, 0.0, 3.5, 26).rot("x", -90.0).move(jx, jy - 0.6, jz)
    fork = Vector((jx, jy + 2.7, jz))
    for x in (xa, xb):
        path = forms.smooth([fork, fork + Vector(((x - jx) * 0.15, 0.6, 0.0)), (x, jy + 5.6, zt), (x, yt, zt)], 3.0, 10.0)
        pipe = Solid.pipe(path, r, 26)
        pipe.cut(cyl_between((x, yt - 3.2, zt), (x, yt + 0.2, zt), r - 0.07, 26))
        s.join(pipe)
    s.join(Solid.sphere(neck_r, 20, 10).move(*fork))
    return side.solid(s)


class RearHanger:
    """J-hook strap round the tips' neck, forward to a rubber block under a bracket on the rail, ahead of the spring's shackle."""

    def __init__(self, L):
        self.x, self.y, self.z = L.row("exhaust.layout.hook")
        self.bx, self.by, self.bz = L.row("exhaust.layout.bracket_rear")
        _jx, _jy, self.pz = L.row("exhaust.layout.joint_tip")
        self.px = L.row("exhaust.layout.joint_tip")[0]
        self.neck_r = L.spec.dim("exhaust.rear_diameter") / 2.0 + 0.08
        self.shelf = self.bz - 0.15  # underside of the bracket's shelf

    def bracket(self):
        y = self.by
        s = Solid.block(self.bx, self.bx + 0.14, y - 1.35, y + 1.35, self.shelf, self.bz + 2.2, chamfer=0.02)
        s.join(Solid.block(self.x - 0.8, self.bx + 0.1, y - 0.9, y + 0.9, self.shelf, self.shelf + 0.14))
        for k in (-1.0, 1.0):  # ribs between plate and shelf
            s.join(Solid.block(self.x + 0.4, self.bx + 0.05, y + k * 0.86 - 0.05, y + k * 0.86 + 0.05, self.shelf + 0.1, self.shelf + 0.55))
        return s

    def nuts(self):
        return [((self.bx, self.by + k * 0.95, self.bz + 1.5), (-1.0, 0.0, 0.0)) for k in (-1.0, 1.0)]

    def rubber(self):
        z1 = self.shelf
        s = Solid.block(self.x - 0.62, self.x + 0.62, self.by - 0.55, self.by + 0.55, z1 - 1.2, z1, chamfer=0.1)
        s.cut(Solid.cyl(0.2, -2.0, 2.0, 14).rot("x", 90.0).move(self.x, self.by, z1 - 0.8))
        return s

    def rubber_screw(self):
        return [((self.x + 0.0, self.by, self.shelf + 0.14), (0.0, 0.0, 1.0))]

    def hook(self):
        y = self.y
        ring = Solid.tube(self.neck_r + 0.1, self.neck_r, -0.4, 0.4, 26).rot("x", 90.0).move(self.px, y - 0.9, self.pz)
        ears = Solid.block(self.px - self.neck_r - 0.62, self.px - self.neck_r + 0.06, y - 1.3, y - 0.5, self.pz - 0.16, self.pz - 0.05)
        ears.join(Solid.block(self.px - self.neck_r - 0.62, self.px - self.neck_r + 0.06, y - 1.3, y - 0.5, self.pz + 0.05, self.pz + 0.16))
        zr = self.shelf - 0.8
        by = self.by
        rod = forms.tube([(self.px, y - 0.9, self.pz + self.neck_r), (self.px, y - 0.95, zr - 0.1), (self.x, y - 1.5, zr), (self.x, by - 0.95, zr)], 0.18, 0.5, 10)
        rod.join(Solid.sphere(0.24, 10, 6).move(self.x, by - 0.95, zr))
        return ring.join(ears, rod)

    def hook_screw(self):
        return [((self.px - self.neck_r - 0.34, self.y - 0.9, self.pz - 0.16), (0.0, 0.0, -1.0))]


def build(b, L):
    b.assembly("exhaust")
    x, y, z = L.row("exhaust.layout.manifold")
    for side in SIDES:
        b.part(f"exhaust.flange_gasket_{side.name}", gasket(L, side))
    b.part("exhaust.inlet_pipe", h_pipe(L), origin=(0.0, 30.0, 6.3))
    _f, _t, low = _flange_z(L)
    nut = fasteners.nut_mesh("7/16", "lock")
    for side in SIDES:
        b.fasteners(f"exhaust.inlet_pipe.flange_nut_{side.name}", "Pipe to manifold nut", nut, side.spots([((x, y + s * STUDS, low), (0.0, 0.0, -1.0)) for s in (-1.0, 1.0)]))

    clamp_nut = fasteners.nut_mesh("3/8", "lock")
    jf = L.point("exhaust.layout.joint_front")
    route = L.route["exhaust.resonator_lh"]
    joint_dir = (route[1] - route[0]).normalized()
    ni, no, jt = L.point("exhaust.layout.neck_in"), L.point("exhaust.layout.neck_out"), L.point("exhaust.layout.joint_tip")
    rear_r = L.spec.dim("exhaust.rear_diameter") / 2.0
    clamps = {
        "inlet": forms.UClamp(jf, joint_dir, (0, 0, -1), L.spec.dim("exhaust.inlet_diameter") / 2.0 + 0.07),
        "muffler_in": forms.UClamp(ni - Vector((0.5, 0, 0)), (1, 0, 0), (0, -1, 0), rear_r + 0.09),
        "muffler_out": forms.UClamp(no - Vector((0.5, 0, 0)), (1, 0, 0), (0, 1, 0), rear_r + 0.09),
        "tip": forms.UClamp(jt, (0, 1, 0), (0, 0, -1), rear_r + 0.08),
    }
    muf = muffler(L)
    b.part("exhaust.muffler", muf)
    for side in SIDES:
        b.part(f"exhaust.resonator_{side.name}", resonator(L, side), origin=side.p(route[3]))
        b.part(f"exhaust.outlet_pipe_{side.name}", outlet_pipe(L, side))
        b.part(f"exhaust.tip_{side.name}", tip(L, side))
        for name, clamp in clamps.items():
            part = f"exhaust.clamp_{name}_{side.name}"
            b.part(part, side.solid(clamp.solid()), origin=side.p(clamp.centre))
            b.fasteners(f"{part}.nut", "Exhaust clamp nut", clamp_nut, side.spots(clamp.nuts()))

        b.part(f"exhaust.hanger_retainer_{side.name}", side.solid(retainer(L)))
        hx, hy, top, hlow = hanger_tab(L)
        b.fasteners(f"exhaust.hanger_retainer_{side.name}.screw", "Hanger stud plate screw", forms.hex_screw(0.4, 0.25, 0.09, 0.36), side.spots([((hx, hy + 0.5, top + 0.1 + 0.5 * math.tan(FLOOR_RISE)), (0.0, 0.0, 1.0))]))
        b.part(f"exhaust.hanger_mid_{side.name}", side.solid(mid_hanger(L)), material=["steel_black_oxide", "rubber_black"])
        b.fasteners(f"exhaust.hanger_mid_{side.name}.nut", "Resonator hanger nut", forms.flange_nut("5/16"), side.spots([((px, py, top - 0.12), (0.0, 0.0, -1.0)) for px, py, _z in mid_hanger_studs(L)]))
        b.fasteners(f"exhaust.hanger_mid_{side.name}.screw", "Resonator hanger screw", forms.hex_screw(0.6, 0.4375, 0.2, 0.66), side.spots([((hx, hy - 0.18, hlow + dz), (0.0, -1.0, 0.0)) for dz in (-0.35, 0.35)]))

        h = RearHanger(L)
        b.part(f"exhaust.bracket_rear_{side.name}", side.solid(h.bracket()))
        b.fasteners(f"exhaust.bracket_rear_{side.name}.nut", "Rear bracket nut", forms.flange_nut("3/8"), side.spots(h.nuts()))
        b.part(f"exhaust.insulator_rear_{side.name}", side.solid(h.rubber()))
        b.fasteners(f"exhaust.insulator_rear_{side.name}.screw", "Rear hanger rubber screw", forms.hex_screw(0.7, 0.5, 0.22, 0.72), side.spots(h.rubber_screw()))
        b.part(f"exhaust.hook_{side.name}", side.solid(h.hook()))
        b.fasteners(f"exhaust.hook_{side.name}.screw", "J-hook strap screw", forms.hex_screw(0.6, 0.5, 0.22, 0.66), side.spots(h.hook_screw()))
