"""Front disc brakes: floating calipers, anchor plates, shoes, hoses."""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import cyl_between, xcyl, xprism, ycyl
from f150.solid import Solid, arc, fillet_polygon, lugs, rrect

from ...common import kit
from . import forms
from .knuckle import _area

# Sizes the sources do not print, drawn at these sizes.
DRAWN = {
    "upper_bolt": ("1/2", 2.75),
    "lower_bolt": ("7/16", 1.0),
    "stabilizer_bolt": ("1/4", 0.45),
    "clip_screw": ("10", 0.4),
    "hose_bolt": ("3/8", 1.0),
    "block_bolt": ("5/16", 0.6),
}

PAD = ["friction_lining", "steel_black_oxide"]


class Cal:
    """The left caliper's own directions: t up along the rotor's edge, r out through the piston, x across the car."""

    def __init__(self, L):
        self.L = L

    def prism(self, outline_tr, x0, x1):
        pts = [self.L.yz(t, r) for t, r in outline_tr]
        if _area(pts) < 0.0:
            pts = pts[::-1]
        return xprism(pts, x0, x1)

    def p(self, x, t, r):
        y, z = self.L.yz(t, r)
        return (x, y, z)

    def cyl(self, radius, x0, x1, t, r, segments=24, chamfer=0.0):
        y, z = self.L.yz(t, r)
        return xcyl(radius, x0, x1, y, z, segments, chamfer)

    def band(self, r0, r1, half_deg, steps=10):
        """A piece of ring round the wheel's center: the outline in (t, r)."""
        out = []
        for r, seq in ((r1, range(-steps, steps + 1)), (r0, range(steps, -steps - 1, -1))):
            for k in seq:
                a = math.radians(half_deg) * k / steps
                out.append((r * math.sin(a), r * math.cos(a)))
        return out


def _tr(L, y, z):
    c, s = math.cos(math.radians(L.cal_deg)), math.sin(math.radians(L.cal_deg))
    return (-y * s + z * c, y * c + z * s)


def _x(L):
    """X of the faces that stack up across the rotor, brake released."""
    inner_face = L.rotor_in - L.pad_gap
    outer_face = L.rotor_out + L.pad_gap
    return {
        "inner": (inner_face - L.pad_i["t"] - L.pad_plate, inner_face - L.pad_i["t"], inner_face),
        "outer": (outer_face, outer_face + L.pad_o["t"], outer_face + L.pad_o["t"] + L.pad_plate),
    }


FINGER_T = 1.45  # a finger's middle, either side
EAR_X = (24.95, 25.60)
HOSE_PORT = (-0.95, 4.45)  # (t, r) of the hose's bolt on the back of the cylinder
BLEED = (0.62, 24.95)  # t and x of the bleeder's boss


def _housing(L, C, x):
    """Floating caliper: cylinder inboard, bridge over the rotor, two fingers outboard, an ear at each end for the pins."""
    r0, lift = L.cal_r, L.bridge_r
    front = x["inner"][0] - 0.10  # open end of the cylinder
    finger0, finger1 = x["outer"][2], L.cal_out
    pins = [_tr(L, y, z) for y, z in L.pins_yz]
    body = C.cyl(1.58, L.cal_in, front, 0.0, r0, 36, chamfer=0.14)
    plate = C.prism(lugs([(0.0, r0, 1.50)] + [(t, r, 0.52) for t, r in pins], 0.5, 8), EAR_X[0], EAR_X[1])
    rotor = L.rotor_r + 0.13
    half = math.degrees(math.asin(L.cal_half / lift)) - 5.0
    bridge = C.prism(C.band(rotor, lift, half, 8), EAR_X[0] + 0.1, finger1)
    neck = C.prism([(-2.1, r0 + 0.4), (2.1, r0 + 0.4), (2.5, rotor + 0.15), (-2.5, rotor + 0.15)], EAR_X[0] + 0.05, front - 0.02)
    fingers = []
    for s in (-1.0, 1.0):
        t = s * FINGER_T
        outline = fillet_polygon([(t - 0.80, 3.95), (t + 0.80, 3.95), (t + 1.02, rotor + 0.12), (t - 1.02, rotor + 0.12)], [0.45, 0.45, 0.0, 0.0], 4)
        fingers.append(C.prism(outline, finger0, finger1 - 0.04))
    hose = C.cyl(0.46, L.cal_in - 0.06, L.cal_in + 0.6, *HOSE_PORT, 20)
    seat, out = _bleeder(L, C)
    boss = cyl_between(seat - out * 1.0, seat, 0.30, 16)
    body.fuse(plate, bridge, neck, *fingers, hose, boss)
    window = fillet_polygon([(-0.85, 5.2), (0.85, 5.2), (0.85, 7.0), (-0.85, 7.0)], 0.0)
    body.cut(
        C.cyl(L.piston_r + 0.13, front - 0.22, front + 0.2, 0.0, r0, 36),
        C.cyl(L.piston_r + 0.008, L.cal_in + 0.30, front + 0.2, 0.0, r0, 36),
        C.prism(window, L.rotor_in - 0.30, L.rotor_out + 0.45),
    )
    return body


def _bleeder(L, C):
    """Seat of the bleeder screw and the way it points: up and inboard."""
    t, x = BLEED
    base = Vector(C.p(x, t, L.cal_r + 1.35))
    out = Vector((-0.45, -0.15, 0.88)).normalized()
    return base + out * 0.28, out


def _bleeder_mesh():
    screw = fasteners._crowned_hex(0.4375, 0.02, 0.22)
    screw.join(Solid.cyl(0.2, -0.45, 0.03, 12))
    return screw.join(Solid.revolve([(0.10, 0.22), (0.10, 0.42), (0.135, 0.46), (0.135, 0.52), (0.09, 0.60), (0.0, 0.60)], 12))


def _anchor_outline():
    return fillet_polygon(
        [(-3.95, 5.85), (-2.72, 5.85), (-2.72, 4.0), (-2.2, 3.35), (-1.2, 2.98), (0.0, 2.92), (1.2, 2.98), (2.2, 3.35), (2.72, 4.0), (2.72, 5.85), (3.95, 5.85), (3.98, 4.4), (3.35, 2.9), (2.4, 2.02), (1.2, 1.76), (0.0, 1.72), (-1.2, 1.72), (-2.4, 1.86), (-3.3, 2.8), (-3.98, 4.4)],
        [0.3, 0.12, 0.2, 0.2, 0.2, 0.2, 0.2, 0.2, 0.2, 0.12, 0.3, 0.5, 0.5, 0.4, 0.3, 0.3, 0.3, 0.4, 0.5, 0.5],
        2,
    )


def _anchor(L, C):
    """Ribbed casting inboard of the rotor, bolted to the spindle; the pins slide in its two ends."""
    x0, x1 = L.plate_x - L.plate_t / 2.0, L.plate_x + L.plate_t / 2.0
    pins = [_tr(L, y, z) for y, z in L.pins_yz]
    plate = C.prism(_anchor_outline(), x0, x1)
    bosses = [C.cyl(0.58, x0 - 0.12, x1 + 0.10, t, r, 22, chamfer=0.04) for t, r in pins]
    rib = [(-3.55, 5.5), (-3.25, 5.5), (-3.2, 3.5), (-2.35, 2.25), (-1.0, 2.18), (0.0, 2.18), (1.0, 2.2), (2.35, 2.35), (3.2, 3.6), (3.25, 5.5), (3.55, 5.5), (3.62, 4.2), (2.9, 2.5), (2.0, 1.92), (0.0, 1.86), (-2.0, 1.92), (-2.9, 2.5), (-3.62, 4.2)]
    raised = C.prism(rib, x1 - 0.05, x1 + 0.08)
    # the ear the upper bolt screws into, behind the spindle
    ux, uz = L.up_bolt
    ear = Solid.block(ux - 0.42, x0 + 0.1, 0.78, 1.95, uz - 0.48, uz + 0.48, chamfer=0.08)
    plate.fuse(ear, *bosses, raised)
    plate.cut(*[C.cyl(0.37, x0 - 1.0, x1 + 1.0, t, r, 18) for t, r in pins])
    plate.cut(xcyl(0.22, x0 - 0.05, x1 + 0.2, L.low_bolt_y, 0.0, 14), ycyl(0.25, 0.5, 2.2, ux, uz, 14))
    return plate


def _pads(L, C, x):
    """Inner and outer brake shoes: lining in slot 0, steel in slot 1."""
    (b0, b1, f1), (g0, g1, g2) = x["inner"], x["outer"]
    r = L.cal_r
    i, o = L.pad_i, L.pad_o

    def half(length, height):
        return math.degrees(math.asin(length / 2.0 / (r + height / 2.0)))

    hi, ho = half(i["len"], i["h"]), half(o["len"], o["h"])
    inner = C.prism(C.band(r - i["h"] / 2.0, r + i["h"] / 2.0, hi, 8), b1, f1)
    steel = C.prism(C.band(r - i["h"] / 2.0 - 0.06, r + i["h"] / 2.0 + 0.06, hi + 0.4, 8), b0, b1)
    for s in (-1.0, 1.0):
        steel.join(C.prism(rrect(0.55, 0.62, 0.1, 2, centre=(s * 2.72, r + 0.10)), b0 + 0.01, b1 - 0.01))
    inner.join(steel, material=1)
    outer = C.prism(C.band(r - o["h"] / 2.0, r + o["h"] / 2.0, ho, 8), g0, g1)
    plate = C.prism(C.band(r - o["h"] / 2.0 - 0.06, r + o["h"] / 2.0 + 0.06, ho + 0.4, 8), g1, g2)
    outer.join(plate, material=1)
    return inner, outer


def _hose_path(L, C):
    """From the end at the caliper to the block on the apron."""
    y, z = L.yz(*HOSE_PORT)
    hx = L.cal_in - 0.06 - 0.07 - 0.20
    start = Vector((hx, y, z))
    b = Vector(L.hose_block)
    pts = [start + Vector((0.0, 0.45, -0.12)), start + Vector((-0.1, 1.2, -0.45)), Vector((22.9, 6.5, 0.45)), Vector((21.6, 7.3, -0.35)), Vector((20.1, 7.95, -0.55)), Vector((18.7, 8.3, 0.2)), Vector((17.9, 8.3, 1.7)), b + Vector((0.03, 0.02, -1.0)), b + Vector((0.0, 0.0, -0.3))]
    return start, forms.torsion_free(pts, 4)


def _hose(L, C):
    """Rubber hose (slot 0) with the eye at the caliper and the block at the apron (slot 1)."""
    start, path = _hose_path(L, C)
    hose = Solid.pipe(path, 0.20, 10)
    metal = Solid.tube(0.36, 0.2, -0.20, 0.20, 18).rot("y", 90).move(*start)
    metal.join(cyl_between(start + Vector((0.0, 0.28, -0.08)), start + Vector((-0.02, 0.95, -0.30)), 0.24, 10))
    b = Vector(L.hose_block)
    metal.join(cyl_between(b + Vector((0.03, 0.02, -0.8)), b, 0.25, 10))
    metal.join(Solid.block(b.x - 0.30, b.x + 0.30, b.y - 0.36, b.y + 0.36, b.z - 0.06, b.z + 0.40, chamfer=0.04), Solid.block(b.x - 0.30, b.x - 0.18, b.y - 1.15, b.y + 0.30, b.z - 0.06, b.z + 0.40, chamfer=0.03))
    return hose.join(metal, material=1)


def _pin_mesh():
    """Locating pin: hex head, smooth shank."""

    def build():
        return fasteners._crowned_hex(0.625, 0.0, 0.28).join(Solid.cyl(0.36, 0.0, 0.02, 18), Solid.cyl(0.19, -1.95, 0.0, 14, chamfer=0.03))

    return kit.custom_mesh(("fe_locating_pin",), "fe_locating_pin", build, "zinc_plated")


def build(b, L):
    C = Cal(L)
    x = _x(L)
    pins = [_tr(L, y, z) for y, z in L.pins_yz]
    x0, x1 = L.plate_x - L.plate_t / 2.0, L.plate_x + L.plate_t / 2.0
    cy, cz = L.yz(0.0, L.cal_r)
    piston_face = x["inner"][0]
    sleeve = Solid.revolve([(0.20, -0.46), (0.46, -0.46), (0.46, -0.36), (0.365, -0.33), (0.365, 0.33), (0.46, 0.36), (0.46, 0.46), (0.20, 0.46)], 12, closed=True).mesh("fe_pin_insulator")
    pin = Solid.cyl(0.13, -0.60, 0.42, 12, chamfer=0.02).join(Solid.cyl(0.21, -0.66, -0.60, 12)).mesh("fe_shoe_pin")
    clip = Solid.pipe(forms.torsion_free([(0.14, 0.0, 0.0), (-0.14, 0.03, 0.0), (-0.34, 0.02, 0.0), (-0.40, 0.12, 0.0), (-0.30, 0.20, 0.0), (-0.10, 0.18, 0.0), (0.0, 0.22, 0.0), (0.16, 0.18, 0.0)], 3), 0.032, 5).mesh("fe_shoe_pin_clip")
    bleeder = _bleeder_mesh().mesh("fe_bleeder")
    copper = Solid.tube(0.33, 0.19, 0.0, 0.07, 14).mesh("fe_copper_washer")
    locating = _pin_mesh()
    for name, word in L.sides:
        sd, pre = L.side(name), f"faxle.{name}"
        cal = f"{pre}.caliper"
        out, inward = sd.d(1.0), sd.d(-1.0)
        b.part(f"{cal}.housing", sd.solid(_housing(L, C, x)), origin=sd.p(25.5, cy, cz))
        piston = C.cyl(L.piston_r, piston_face - L.piston_len, piston_face, 0.0, L.cal_r, 28, chamfer=0.05)
        b.part(f"{cal}.piston", sd.solid(piston))

        def ring(profile):
            return forms.xrev(profile, 26, closed=True).move(0.0, cy, cz)

        r = L.piston_r
        b.part(f"{cal}.piston_seal", sd.solid(ring([(r, 25.45), (r + 0.12, 25.45), (r + 0.12, 25.60), (r, 25.60)])))
        e = piston_face - 0.10
        b.part(f"{cal}.piston_boot", sd.solid(ring([(r + 0.005, e - 0.16), (r + 0.12, e - 0.20), (r + 0.12, e - 0.10), (r + 0.06, e - 0.08), (r + 0.11, e - 0.03), (r + 0.04, e + 0.04), (r + 0.005, e + 0.06)])))
        b.part(f"{cal}.anchor_plate", sd.solid(_anchor(L, C)))
        b.fasteners(f"{cal}.anchor_plate.locating_pin", f"{word} caliper locating pin", locating, [(sd.p(*C.p(EAR_X[0], t, rr)), inward) for t, rr in pins])
        for k, (t, rr) in enumerate(pins, start=1):
            b.part(f"{cal}.insulator", sleeve, index=k, at=sd.p(*C.p(L.plate_x, t, rr)), aim=out)
        # the flat spring across the plate's outboard face, its ends turned out to bear on the caliper
        strip = [(-2.9, 3.0), (-2.2, 2.50), (-1.2, 2.34), (1.2, 2.34), (2.2, 2.55), (2.9, 3.1), (2.75, 3.3), (2.1, 2.82), (1.2, 2.62), (-1.2, 2.62), (-2.1, 2.77), (-2.75, 3.2)]
        spring = C.prism(strip, x1 + 0.08, x1 + 0.12)
        b.part(f"{cal}.stabilizer", sd.solid(spring))
        b.fasteners(f"{cal}.stabilizer.bolt", f"{word} stabilizer bolt", fasteners.bolt_mesh(*DRAWN["stabilizer_bolt"], head="hex", finish="zinc_plated"), [(sd.p(*C.p(x1 + 0.12, t, 2.48)), out) for t in (0.85, -0.85)])
        for part, s in (("upper", 1.0), ("lower", -1.0)):
            t = s * 3.05
            tab = C.prism(rrect(0.5, 0.42, 0.08, 2, centre=(t, L.cal_r + 0.10)), x1, x1 + 0.05)
            tab.join(C.prism(rrect(0.62, 0.30, 0.06, 2, centre=(s * 2.55, L.cal_r + 0.10)), x1 + 0.02, x1 + 0.06))
            b.part(f"{cal}.shoe_clip_{part}", sd.solid(tab))
            b.fasteners(f"{cal}.shoe_clip_{part}.screw", f"{word} {part} shoe clip screw", fasteners.machine_screw_mesh(*DRAWN["clip_screw"], head="pan"), [(sd.p(*C.p(x1 + 0.05, t, L.cal_r + 0.10)), out)])
        for k, s in enumerate((1.0, -1.0), start=1):
            where = C.p(L.cal_out, s * FINGER_T, 5.05)
            b.part(f"{cal}.shoe_pin", pin, index=k, at=sd.p(*where), aim=out)
            b.part(f"{cal}.shoe_pin_clip", clip, index=k, at=sd.p(where[0] + 0.28, where[1], where[2]), aim=out)
        inner, outer = _pads(L, C, x)
        b.part(f"{pre}.pad_inner", sd.solid(inner), material=PAD)
        b.part(f"{pre}.pad_outer", sd.solid(outer), material=PAD)
        seat, way = _bleeder(L, C)
        b.part(f"{pre}.bleeder_screw", bleeder, at=sd.p(*seat), aim=sd.d(*way))
        ux, uz = L.up_bolt
        b.fasteners(f"{cal}.upper_bolt", f"{word} caliper upper bolt", fasteners.bolt_mesh(*DRAWN["upper_bolt"], head="washer"), [(sd.p(ux, -0.735, uz), (0.0, -1.0, 0.0))])
        b.fasteners(f"{cal}.lower_bolt", f"{word} caliper lower bolt", fasteners.bolt_mesh(*DRAWN["lower_bolt"], head="washer"), [(sd.p(25.5, L.low_bolt_y, 0.0), inward)])

        b.part(f"{pre}.brake_hose", sd.solid(_hose(L, C)), material=["rubber_black", "zinc_plated"])
        start, _ = _hose_path(L, C)
        b.fasteners(f"{pre}.brake_hose.bolt", f"{word} brake hose bolt", fasteners.bolt_mesh(*DRAWN["hose_bolt"], head="hex", finish="zinc_plated"), [(sd.p(start.x - 0.27, start.y, start.z), inward)])
        h = L.hose_block
        b.fasteners(f"{pre}.brake_hose.bracket_bolt", f"{word} brake hose block bolt", fasteners.bolt_mesh(*DRAWN["block_bolt"], head="hex", finish="zinc_plated"), [(sd.p(h[0] - 0.18, h[1] - 0.80, h[2] + 0.17), out)])
        for k, wx in enumerate((start.x + 0.20, start.x - 0.27), start=1):
            b.part(f"{pre}.brake_hose_washer", copper, index=k, at=sd.p(wx if sd.sign > 0 else wx, start.y, start.z), aim=out)
