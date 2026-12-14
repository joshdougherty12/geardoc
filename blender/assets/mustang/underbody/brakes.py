"""Power brake hydraulics: booster and master cylinder on the firewall, the brass valve on the left apron, the tubes."""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import cyl_between, xcyl, xtube, ycyl, yprism, yrevolve
from f150.solid import Solid, hull2d, rrect

from ...common import kit
from . import forms

REAR_CLIPS_Y = (34.0, 48.0, 62.0, 90.0)
TIE_Y = 9.8
PLATE_CORNERS = ((-2.4, -2.4), (2.4, -2.4), (2.4, 2.5), (-2.4, 2.5))  # booster plate, from its axis
PLATE_STUDS = ((-1.7, -1.7), (1.7, -1.7), (1.7, 1.8), (-1.7, 1.8))  # inside the pedal support's side walls
PLATE_T = 0.09
GASKET_T = 0.07


class Brakes:
    def __init__(self, L):
        self.L = L
        self.x, self.z = L.row("brakes.layout.booster_axis")
        self.y0, self.y1 = L.row("brakes.layout.booster_y")
        self.r = L.spec.dim("brakes.layout.booster_diameter") / 2.0
        self.cyl_y0, self.cyl_y1 = L.row("brakes.layout.cylinder_y")
        self.res_w, self.res_l, self.res_h = L.row("brakes.layout.cylinder_size")
        self.port_f, self.port_r = L.point("brakes.layout.port_front"), L.point("brakes.layout.port_rear")
        self.valve = L.point("brakes.layout.check_valve")
        self.valve_dir = Vector((0.0, -0.9, 0.44)).normalized()
        self.pin = L.point("cabin.layout.brake_pin")
        self.eye_x = self.pin.x + 0.04  # pedal arm, spacer, eye, spacer, clip, then the stop lamp switch
        self.block = L.point("brakes.layout.block")
        self.block_len, self.block_w, self.boss = L.row("brakes.layout.block_length")
        self.boss_y = L.row("brakes.layout.block_bosses")
        row = L.row("brakes.layout.prop_valve")
        self.prop = (Vector(row[:3]), Vector(row[3:6]))
        self.prop_r = row[6] / 2.0 if len(row) > 6 else 0.45
        self.tube_r = L.spec.dim("brakes.layout.tube_diameter") / 2.0
        self.plate_y = L.firewall - GASKET_T  # rear face of the booster's plate
        self.res_y0 = self.cyl_y0 + 0.7
        self.res_y1 = self.res_y0 + self.res_l
        self.lid_z = self.z + self.res_h

    # ---- booster

    def plate_outline(self):
        pts = []
        for sx, sz in PLATE_CORNERS:
            pts += [(self.x + sx + 0.6 * math.cos(math.tau * k / 12), self.z + sz + 0.6 * math.sin(math.tau * k / 12)) for k in range(12)]
        return hull2d(pts)

    def booster(self):
        r, y0, y1 = self.r - 0.14, self.y0, self.y1
        mid = (y0 + y1) / 2.0 + 0.2
        profile = [
            (0.0, y1), (1.5, y1), (1.6, y1 - 0.25), (2.9, y1 - 0.4), (r - 0.2, y1 - 0.65), (r, y1 - 1.1),
            (r, mid + 0.22), (self.r, mid + 0.16), (self.r, mid - 0.1), (r, mid - 0.16),
            (r, y0 + 2.0), (r - 0.1, y0 + 1.6), (r - 0.4, y0 + 1.15), (r - 0.9, y0 + 0.75), (r - 1.4, y0 + 0.5), (1.9, y0 + 0.28), (1.55, y0), (0.0, y0),
        ]  # fmt: skip
        s = yrevolve(profile, self.x, self.z, 44)
        # a step pressed round the rear shell, where the second diaphragm sits
        s.join(yrevolve([(r - 0.05, y1 - 1.35), (r + 0.06, y1 - 1.3), (r + 0.06, y1 - 1.15), (r - 0.05, y1 - 1.1)], self.x, self.z, 44, closed=True))
        # boot over the push rod
        s.join(yrevolve([(0.95, y1 - 0.05), (0.95, y1 + 0.3), (0.75, y1 + 0.5), (0.8, self.plate_y + 0.05), (0.55, self.plate_y + 0.05), (0.5, y1 - 0.05)], self.x, self.z, 24, closed=True))
        plate = yprism(self.plate_outline(), self.plate_y - PLATE_T, self.plate_y)
        plate.cut(ycyl(1.05, self.plate_y - 1.0, self.plate_y + 1.0, self.x, self.z, 24))
        s.join(plate)
        # three bent legs, shell to plate
        for a, (sx, sz) in ((90.0, (0.0, 2.75)), (215.0, (-2.2, -2.1)), (325.0, (2.2, -2.1))):
            c, d = math.cos(math.radians(a)), math.sin(math.radians(a))
            p0 = Vector((self.x + 2.0 * c, y1 - 0.2, self.z + 2.0 * d))
            p1 = Vector((self.x + 2.6 * c, y1 + 0.15, self.z + 2.6 * d))
            p2 = Vector((self.x + sx, self.plate_y - 0.1, self.z + sz))
            p3 = Vector((self.x + sx * 1.16, self.plate_y - PLATE_T, self.z + sz * 1.16))
            s.join(forms.strap([p0, p1, p2, p3], (-d, 0.0, c), 1.1, 0.12))
        # nuts stand on these, inside the car
        s.join(*[ycyl(0.15, self.plate_y - 0.05, self.L.cabin_wall + 0.62, self.x + sx, self.z + sz, 12) for sx, sz in PLATE_STUDS])
        # master cylinder studs
        s.join(*[ycyl(0.16, self.y0 - 0.95, self.y0 + 0.3, self.x + k * 1.75, self.z, 12) for k in (-1.0, 1.0)])
        return s

    def gasket(self):
        s = yprism(self.plate_outline(), self.plate_y, self.L.firewall)
        s.cut(ycyl(1.05, self.plate_y - 1.0, self.plate_y + 1.0, self.x, self.z, 24))
        return s

    # ---- master cylinder

    def cylinder(self):
        x, z, y0, y1 = self.x, self.z, self.cyl_y0, self.cyl_y1
        s = ycyl(1.02, y0, y1 - 0.2, x, z, 28, chamfer=0.12)
        s.join(ycyl(0.8, y0 - 0.12, y0 + 0.1, x, z, 6))
        flange = yprism(hull2d([(x + k * 1.75 + 0.55 * math.cos(math.tau * i / 12), z + 0.55 * math.sin(math.tau * i / 12)) for k in (-1, 1) for i in range(12)] + [(x + 1.25 * math.cos(math.tau * i / 20), z + 1.25 * math.sin(math.tau * i / 20)) for i in range(20)]), y1 - 0.42, y1)
        s.join(flange, ycyl(1.15, y1 - 0.8, y1 - 0.4, x, z, 24))
        ry0, ry1 = self.res_y0, self.res_y1
        w = self.res_w
        tub = Solid.loft(
            [[(px + x, py + (ry0 + ry1) / 2.0, zz) for px, py in rrect(w - k, self.res_l - k, 0.4, 3)] for zz, k in ((z - 0.35, 0.9), (z + 0.5, 0.35), (self.lid_z - 0.15, 0.0), (self.lid_z, 0.0))]
        )
        tub.cut(
            Solid.rbox(w - 0.5, 3.35, 2.4, 0.25, steps=2).move(x, ry1 - 0.25 - 3.35 / 2.0, self.lid_z - 1.5),
            Solid.rbox(w - 0.5, 1.85, 2.4, 0.25, steps=2).move(x, ry0 + 0.25 + 1.85 / 2.0, self.lid_z - 1.5),
        )
        s.join(tub)
        for p in (self.port_f, self.port_r):
            s.join(xcyl(0.36, x + 0.7, p.x, p.y, p.z, 18, chamfer=0.03))
        # trunnions the bail swings on
        s.join(xcyl(0.13, x - w / 2.0 - 0.14, x + w / 2.0 + 0.14, (ry0 + ry1) / 2.0, z + 0.9, 12))
        return s

    def cover(self):
        x, ry0, ry1, z = self.x, self.res_y0, self.res_y1, self.lid_z
        w = self.res_w
        mid = (ry0 + ry1) / 2.0
        rim = lambda k, zz: [(px + x, py + mid, zz) for px, py in rrect(w + k, self.res_l + k, 0.42, 3)]
        s = Solid.loft([rim(0.16, z - 0.16), rim(0.16, z + 0.1), rim(0.0, z + 0.16)])
        for y, l in ((ry1 - 1.75, 2.7), (ry0 + 1.1, 1.5)):
            s.join(Solid.rbox(w - 0.6, l, 0.2, 0.3, rt=0.12, steps=3).move(x, y, z + 0.14))
        k = w / 2.0 + 0.14
        bail = [(x - k + 0.05, mid, self.z + 0.9), (x - k, mid + 0.5, z + 0.1), (x - k + 0.35, mid + 0.15, z + 0.36), (x, mid, z + 0.42), (x + k - 0.35, mid + 0.15, z + 0.36), (x + k, mid + 0.5, z + 0.1), (x + k - 0.05, mid, self.z + 0.9)]
        s.join(Solid.pipe(forms.smooth(bail, 0.3, 30.0), 0.07, 8))
        return s

    # ---- valve

    def boss_top(self):
        return self.block.z + 0.8

    def boss_low(self):
        return self.block.z - 0.8

    def block_solid(self):
        c, w = self.block, self.block_w / 2.0
        y0, y1 = c.y - self.block_len / 2.0, c.y + self.block_len / 2.0
        s = Solid.block(c.x - w, c.x + w, y0, y1, c.z - w, c.z + w, chamfer=0.06)
        for k, y in enumerate(self.boss_y):
            s.join(Solid.cyl(0.36, c.z, self.boss_top(), 18, chamfer=0.04).move(c.x, y, 0.0))
            if k != 1:
                s.join(Solid.cyl(0.36, -0.8, 0.0, 18).move(c.x, y, c.z))
        s.join(ycyl(0.3, y0 - 0.02, y0 + 0.2, c.x, c.z, 16))
        s.join(fasteners._crowned_hex(0.62, 0.0, 0.3).rot("x", -90.0).move(c.x, y1, c.z))
        return s

    def bracket(self):
        """Bent plate on the apron's wall, a cradle for the valve's bar, a loop for the proportioning valve."""
        c = self.block
        wall = lambda z: 19.04 + (z - 17.6) * 0.15
        s = Solid.loft([[(wall(z) + dx, y, z) for dx, y in ((0.0, 11.7), (0.0, 14.5), (0.09, 14.5), (0.09, 11.7))] for z in (18.0, 20.35)])
        # cradle: out from the plate's top and up round the bar
        s.join(Solid.block(c.x - 0.5, wall(20.35) + 0.09, 12.65, 13.05, 20.3, 20.4))
        s.join(Solid.block(c.x + self.block_w / 2.0, c.x + self.block_w / 2.0 + 0.09, 12.65, 13.05, 20.3, 21.65), Solid.block(c.x - self.block_w / 2.0 - 0.09, c.x - self.block_w / 2.0, 12.65, 13.05, 20.3, 21.65))
        for y in (12.2, 14.0):
            s.join(xcyl(0.13, wall(19.2), wall(19.2) + 0.95, y, 19.2, 12))
        a, b = self.prop
        mid, u = (a + b) / 2.0, (b - a).normalized()
        n = Vector((0.0, -u.z, u.y))  # square to the valve, up and to the rear
        ring = Solid.tube(self.prop_r + 0.07, self.prop_r, -0.3, 0.3, 24).aim(u, mid)
        s.join(ring)
        for k in (-1.0, 1.0):
            ear = mid + n * (k * 0.12)
            s.join(forms.plate(ear + Vector((-self.prop_r + 0.02, 0, 0)), ear + Vector((-self.prop_r - 0.55, 0, 0)), u, 0.6, 0.07))
        s.join(forms.plate(mid + Vector((self.prop_r, 0.0, 0.0)), Vector((wall(mid.z) + 0.03, mid.y, mid.z)), u, 0.6, 0.09))
        self.prop_bolt = (mid + Vector((-self.prop_r - 0.32, 0.0, 0.0)) + n * 0.16, n)
        self.nut_spots = [((wall(19.2) + 0.26, y, 19.2), (1.0, 0.0, 0.0)) for y in (12.2, 14.0)]
        return s

    def prop_solid(self):
        a, b = self.prop
        u = (b - a).normalized()
        s = cyl_between(a + u * 0.25, b - u * 0.25, self.prop_r, 24)
        s.join(cyl_between(a, a + u * 0.3, 0.3, 6), cyl_between(b - u * 0.3, b, 0.3, 6))
        return s


def _tube(b, L, name, r, label, seats=True, material=None, extra=None, nuts=True, bend=0.75):
    line = forms.smooth(L.route[name], bend, 20.0)
    s = Solid.pipe(line, r, 8)
    if extra is not None:
        s.join(extra, material=1)
    b.part(name, s, material=material)
    if nuts:
        ends = [(line[0], line[1]), (line[-1], line[-2])]
        b.fasteners(f"{name}.tube_nut", label, forms.tube_nut(r), [(tuple(p), tuple((q - p).normalized())) for p, q in ends])
    return line


def build(b, L):
    B = Brakes(L)
    b.assembly("brakes")
    x, z = B.x, B.z
    b.part("brakes.booster", B.booster(), origin=(x, B.y1, z))
    nut = forms.flange_nut("5/16")
    b.fasteners("brakes.booster.nut", "Booster nut, inside the car", nut, [((x + sx, L.cabin_wall + 0.1, z + sz), (0, 1, 0)) for sx, sz in PLATE_STUDS])
    b.fasteners("brakes.booster.bolt", "Booster to firewall bolt", fasteners.bolt_mesh("5/16", 0.75, "lock"), [((x, B.plate_y - PLATE_T, z - 2.4), (0, -1, 0))])
    b.part("brakes.booster_gasket", B.gasket())

    b.part("brakes.master_cylinder", B.cylinder(), origin=(x, B.cyl_y1, z))
    b.fasteners("brakes.master_cylinder.nut", "Master cylinder nut", forms.flange_nut("5/16"), [((x + k * 1.75, B.cyl_y1 - 0.42, z), (0, -1, 0)) for k in (1.0, -1.0)])
    b.part("brakes.master_cover", B.cover())

    d, seat = B.valve_dir, B.valve
    valve = Solid.revolve([(0.0, -0.3), (0.42, -0.3), (0.42, 0.0), (0.56, 0.02), (0.56, 0.14), (0.4, 0.2), (0.4, 0.62), (0.2, 0.7), (0.2, 1.15), (0.24, 1.2), (0.17, 1.4), (0.0, 1.4)], 20)
    b.part("brakes.check_valve", valve, at=seat, aim=d)
    tip = seat + d * 1.35
    pts = L.route["brakes.vacuum_hose"][:-2] + [tip + d * 2.2, tip - d * 0.5]
    line = forms.smooth(pts, 1.6)
    hose = Solid.pipe(line, 0.36, 14)
    hose.cut(cyl_between(tip - d * 0.56, tip + d * 0.1, 0.26, 14))
    b.part("brakes.vacuum_hose", hose)
    b.fasteners("brakes.vacuum_hose.clamp", "Booster hose clamp", forms.pinch_clamp(0.72), [(tuple(line[0] + (line[1] - line[0]).normalized() * 0.3), tuple((line[0] - line[1]).normalized())), (tuple(tip - d * 0.25), tuple(d))])

    # push rod, and what goes on the pedal's pin with it
    pin, ex = B.pin, B.eye_x
    rod = Solid.pipe(forms.smooth([(x, B.y1 - 0.4, z), (x, 19.4, z - 0.05), (ex, 23.0, pin.z + 0.62), (ex, pin.y - 0.3, pin.z + 0.07)], 1.5, 12.0), 0.2, 12)
    rod.join(xtube(0.46, 0.3, ex - 0.1, ex + 0.1, pin.y, pin.z, 22))
    b.part("brakes.push_rod", rod, origin=(ex, pin.y, pin.z))
    b.part("brakes.push_rod_bushing", xtube(0.3, 0.205, ex - 0.12, ex + 0.12, pin.y, pin.z, 20), origin=(ex, pin.y, pin.z))
    for name, x0 in (("inner", ex - 0.18), ("outer", ex + 0.13)):
        b.part(f"brakes.pin_spacer_{name}", xtube(0.42, 0.205, x0, x0 + 0.05, pin.y, pin.z, 20), origin=(ex, pin.y, pin.z))
    b.fasteners("brakes.push_rod.clip", "Push rod hairpin clip", forms.hairpin(1.4, "y"), [((ex + 0.25, pin.y, pin.z), (0, 0, 1))])

    # the valve on the apron
    c = B.block
    b.part("brakes.dist_block", B.block_solid(), origin=tuple(c))
    b.part("brakes.dist_block_bracket", B.bracket())
    b.fasteners("brakes.dist_block.nut", "Valve to apron nut", forms.flange_nut("1/4"), B.nut_spots)
    switch = Solid.revolve([(0.0, -0.3), (0.16, -0.3), (0.16, 0.0), (0.3, 0.0), (0.3, 0.3), (0.26, 0.34), (0.26, 0.75), (0.0, 0.75)], 18)
    switch.join(Solid.block(-0.07, 0.07, -0.03, 0.03, 0.7, 1.0))
    b.part("brakes.warning_switch", switch, at=(c.x, B.boss_y[1], B.boss_top()), aim=(0, 0, 1))
    impulse = fasteners._crowned_hex(0.8, 0.06, 0.62).join(Solid.cyl(0.3, 0.55, 0.9, 18), Solid.cyl(0.2, -0.35, 0.08, 16))
    b.part("brakes.impulse_valve", impulse, at=(c.x, B.boss_y[0], B.boss_top()), aim=(0, 0, 1))
    b.part("brakes.prop_valve", B.prop_solid())
    point, way = B.prop_bolt
    b.fasteners("brakes.prop_valve.bolt", "Proportioning valve clamp bolt", kit.bolt_nut_mesh("1/4", 0.7, 0.34), [(tuple(point), tuple(way))])

    r = B.tube_r
    mc1 = _tube(b, L, "brakes.line_mc_1", r, "Tube nut, rear brakes")
    mc2 = _tube(b, L, "brakes.line_mc_2", r, "Tube nut, front brakes")
    for way in ("in", "out"):
        _tube(b, L, f"brakes.line_prop_{way}", r, "Tube nut, proportioning valve", bend=0.5)
    def through_apron(name):
        # each front tube ends going down out through the apron, into the hose's block under it
        pts = L.route[name]
        return forms.grommet(pts[-3], (pts[-2] - pts[-4]).normalized(), r)

    lh = _tube(b, L, "brakes.line_front_lh", r, "Tube nut, left front brake", material=["steel_machined", "rubber_black"], extra=through_apron("brakes.line_front_lh"))
    rh = _tube(b, L, "brakes.line_front_rh", r, "Tube nut, right front brake", material=["steel_machined", "rubber_black"], extra=through_apron("brakes.line_front_rh"))
    rear = _tube(b, L, "brakes.line_rear", r, "Tube nut, rear brakes")

    p, _ = forms.along(mc1[1:], TIE_Y)
    q, _ = forms.along(mc2[1:], TIE_Y)
    tie = forms.plate(p + (p - q).normalized() * 0.16, q + (q - p).normalized() * 0.16, (0, 1, 0), 0.5, 0.06)
    tie.move(*((p - q).cross(Vector((0, 1, 0))).normalized() * (r + 0.03)))
    for e in (p, q):
        tie.join(Solid.tube(r + 0.05, r, -0.25, 0.25, 12).aim((0.3, 1, -0.1), e))
    b.part("brakes.tube_tie", tie)

    def on_x(line, x0):
        for a, e in zip(line, line[1:]):
            if a.y > 17.0 and (a.x - x0) * (e.x - x0) <= 0.0 and a.x != e.x and abs(a.z - 30.8) < 0.1:
                return a.lerp(e, (x0 - a.x) / (e.x - a.x)), (e - a).normalized()
        raise ValueError(x0)

    def near(line, target):
        t = Vector(target)
        best = min(range(len(line) - 1), key=lambda i: ((line[i] + line[i + 1]) / 2.0 - t).length)
        return (line[best] + line[best + 1]) / 2.0, (line[best + 1] - line[best]).normalized()

    spots = []
    for x0 in (12.0, -17.5):
        p, d = on_x(rh, x0)
        spots.append((p, d, (0, 1, 0), L.firewall - p.y))
    # on the engine side of the aprons (the panel direction and gap measured on the body)
    p, d = near(rh, (-18.6, 9.6, 21.5))
    spots.append((p, d, (-0.61, -0.36, -0.7), 0.5))
    p, d = near(rh, (-20.4, 13.0, 21.25))
    spots.append((p, d, (-0.15, 0.0, -0.99), 0.56))
    p, d = near(lh, (18.0, 9.3, 20.15))
    spots.append((p, d, (0.89, -0.33, -0.32), 0.44))
    p, d = near(rear, (12.6, 18.0, 13.2))  # on the rail's inner wall, above the fuel line
    spots.append((p, d, (1, 0, 0), 13.3 - p.x))
    for k, (p, d, panel, gap) in enumerate(spots, 1):
        s, hole, out = forms.saddle_clip(p, d, panel, r, gap)
        b.part(f"brakes.tube_clip_{k}", s)
        b.fasteners(f"brakes.tube_clip_{k}.screw", "Brake tube clip screw", forms.hex_screw(0.45, 0.3125, 0.15, 0.46), [(hole, out)])

    # the rear tube is clipped along the fuel line
    fuel = forms.smooth(L.route["fuel.line_rear"], 2.0), forms.smooth(L.route["fuel.line_front"], 1.5)
    fr = L.spec.dim("fuel.line_diameter") / 2.0
    for k, y in enumerate(REAR_CLIPS_Y, 1):
        p, d = forms.along(rear[4:], y)
        q, _ = forms.along(fuel[0] if y > 50.0 else fuel[1], y)
        s = Solid.tube(r + 0.045, r, -0.2, 0.2, 12).aim(d, p)
        s.join(Solid.tube(fr + 0.045, fr, -0.2, 0.2, 16).aim(d, q))
        u = (q - p).normalized()
        s.join(forms.plate(p + u * r, q - u * fr, (0, 1, 0), 0.4, 0.06))
        b.part(f"brakes.tube_clip_rear_{k}", s)
    h = L.point("brakes.layout.hose_rear")
    clip = Solid.prism([(-0.5, -0.5), (-0.27, -0.5), (-0.27, 0.1), (-0.15, 0.27), (0.15, 0.27), (0.27, 0.1), (0.27, -0.5), (0.5, -0.5), (0.5, 0.35), (0.25, 0.55), (-0.25, 0.55), (-0.5, 0.35)], -0.04, 0.04)
    b.part("brakes.hose_clip_rear", clip.move(h.x, h.y, h.z - 0.35))
