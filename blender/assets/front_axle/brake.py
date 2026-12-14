"""Front disc brakes: sliding calipers on their pins, pads, bleeder screws and hoses."""

import math

from f150 import fasteners
from f150.shapes import cyl_between, xcyl, xprism
from f150.solid import Solid, arc, fillet_path

from . import hardware

# Printed for a replacement caliper listed for the truck (see docs/VEHICLE_SPEC.md).
BLEEDER_THREAD = 0.4375

# Sizes the sources do not print, drawn at these sizes (see docs/VEHICLE_SPEC.md).
DRAWN = {
    "caliper_pin_diameter": 0.40,
    "hose_bolt": ("3/8", 0.9),
}

PAD_MATERIALS = ["friction_lining", "steel_stamped"]
HOSE_MATERIALS = ["rubber_black", "zinc_plated"]
PIN_LENGTH = 1.3
BANJO = (4.75, -0.25)  # y and z of the hose bolt on the back of the piston housing
BLEEDER = (-5.55, 0.94, -0.34)  # x of the bleeder screw on top of the housing, and its lean (up, inboard)


def sector(r0, r1, a0, a1, steps=10):
    """Outline in (Y, Z) of a piece of a ring about the spindle axis, angles measured from straight back."""
    return arc(r1, a0, a1, steps) + arc(r0, a1, a0, steps)


def bleeder_seat(L):
    x, up, lean = BLEEDER
    n = math.hypot(up, lean)
    out = (lean / n, 0.0, up / n)
    r = L.caliper_r + 0.22
    return (x + out[0] * r * 0.0, L.caliper_y, r), out


def caliper(L):
    """Single-piston sliding caliper, in the wheel-end frame: the piston housing inboard of the rotor, a bridge over it, two legs outboard."""
    cy, cr = L.caliper_y, L.caliper_r
    x0, x1 = L.caliper_x
    r0, r1 = L.bridge_r
    a = L.bridge_deg
    fx0, fx1 = L.finger_x
    rz = L.rail_z - 0.02
    body_x = L.rail_x[0]
    housing = xcyl(cr, x0, x1, cy, 0.0, 40, chamfer=0.10)
    # The body and the legs stop inside the bridge's thickness, so no two of them share a face.
    mid = (r0 + r1) / 2.0
    body = xprism([(3.6, -rz), (5.2, -rz)] + arc(mid, -a + 1.0, a - 1.0, 12) + [(5.2, rz), (3.6, rz), (3.25, 1.9), (3.05, 0.0), (3.25, -1.9)], body_x + 0.03, x1)
    bridge = xprism(sector(r0, r1, -a, a, 12), body_x, fx1)
    legs = xprism(arc(mid, -a + 1.0, a - 1.0, 12) + arc(3.9, a - 1.0, 9.0, 6) + arc(5.0, 9.0, -9.0, 4) + arc(3.9, -9.0, -a + 1.0, 6), fx0, fx1 - 0.03)
    # the bridge is thicker where it leaves the housing, inboard of the wheel's rim, and covers the housing's end
    shoulder = xprism(sector(mid, cy + cr + 0.03, -a + 0.8, a - 0.8, 12), body_x + 0.02, x1 + 0.22)
    seat, out = bleeder_seat(L)
    boss = cyl_between((seat[0] - out[0] * 0.7, seat[1], seat[2] - out[2] * 0.7), seat, 0.32, 16)
    banjo_pad = xcyl(0.5, x0 - 0.06, x0 + 0.2, BANJO[0], BANJO[1], 20)
    housing.fuse(body, bridge, shoulder, legs, boss, banjo_pad)
    cuts = [
        xcyl(L.piston_r + 0.02, x1 - 1.3, x1 + 0.1, cy, 0.0, 36),
        cyl_between((seat[0] - out[0] * 0.9, seat[1], seat[2] - out[2] * 0.9), (seat[0] + out[0] * 0.1, seat[1], seat[2] + out[2] * 0.1), BLEEDER_THREAD / 2.0 - 0.02, 10),
        xcyl(0.17, x0 - 0.2, x0 + 0.6, BANJO[0], BANJO[1], 10),
    ]
    for s in (1.0, -1.0):
        cuts.append(xcyl(L.pin_r + 0.01, body_x - 0.2, x1 + 0.2, L.pin_y, s * L.rail_z, 14))
    housing.cut(*cuts)
    # the piston, out against the inner pad, and its dust boot
    face = L.rotor_in - L.pad_inner["t"]
    piston = Solid.revolve([(L.piston_r - 0.22, x1 - 1.0), (L.piston_r, x1 - 1.0), (L.piston_r, face), (L.piston_r - 0.22, face), (L.piston_r - 0.22, face - 0.5)], 36).rot("y", 90).move(0.0, cy, 0.0)
    boot = Solid.revolve([(L.piston_r, x1 - 0.02), (L.piston_r + 0.12, x1 - 0.02), (L.piston_r + 0.12, x1 + 0.05), (L.piston_r, x1 + 0.05)], 36, closed=True).rot("y", 90).move(0.0, cy, 0.0)
    return housing.join(piston, boot)


def pad(L, which):
    """Brake pad in place against the rotor: lining in slot 0, steel backing plate in slot 1."""
    if which == "inner":
        size, plate_t = L.pad_inner, L.pad_plate[0]
        lining_x = (L.rotor_in - (size["t"] - plate_t), L.rotor_in)
        plate_x = (L.rotor_in - size["t"], lining_x[0])
    else:
        size, plate_t = L.pad_outer, L.pad_plate[1]
        lining_x = (L.rotor_out, L.rotor_out + size["t"] - plate_t)
        plate_x = (lining_x[1], L.rotor_out + size["t"])
    ri, ro = L.pad_ri, L.pad_ro
    half = math.degrees(math.asin(size["w"] / 2.0 / ro))
    lining = xprism(sector(ri + 0.05, ro, -half + 0.8, half - 0.8, 12), *lining_x).set_material(0)
    plate = xprism(sector(ri - 0.05, ro + 0.05, -half, half, 12), *plate_x)
    if which == "inner":
        # anti-rattle clip, sprung against the lower support
        clip = xprism([(4.3, -2.95), (5.0, -3.16), (5.2, -3.05), (5.0, -3.08), (4.3, -2.88)], plate_x[0], plate_x[1])
        plate.join(clip)
    return lining.join(plate, material=1)


def hose(L):
    """Brake hose from the caliper to the frame rail (slot 0), with the banjo fitting and the frame end fitting (slot 1)."""
    x0 = L.caliper_x[0]
    by, bz = BANJO
    start = (x0 - 0.2, by, bz)
    end = L.hose_end
    path = [start, (x0 - 0.2, by + 1.0, bz + 0.5), (x0 - 1.5, by + 2.6, bz + 2.4), (-10.5, 8.3, 5.6), (end[0] + 1.6, end[1] + 0.6, end[2] - 0.5), (end[0] + 0.5, end[1], end[2])]
    rubber = Solid.pipe([tuple(p) for p in fillet_path(path, 1.4, 5)], 0.21, 10)
    banjo = xcyl(0.36, x0 - 0.34, x0 - 0.06, by, bz, 20)
    banjo.cut(xcyl(0.19, x0 - 0.5, x0 + 0.1, by, bz, 12))
    banjo.join(cyl_between(start, (x0 - 0.2, by + 0.75, bz + 0.375), 0.15, 10), cyl_between((end[0] + 0.55, end[1], end[2]), end, 0.26, 12))
    banjo.join(Solid.block(end[0], end[0] + 0.12, end[1] - 0.6, end[1] + 0.6, end[2] - 0.6, end[2] + 0.9))
    return rubber.join(banjo, material=1)


def bleeder():
    """Bleeder screw: seat at z = 0, nipple toward +Z."""
    screw = fasteners._crowned_hex(0.4375, 0.02, 0.24)
    screw.join(Solid.cyl(0.26, 0.0, 0.03, 14), Solid.revolve([(0.0, -0.5), (BLEEDER_THREAD / 2.0 - 0.03, -0.42), (BLEEDER_THREAD / 2.0 - 0.03, 0.0)], 12))
    screw.join(Solid.revolve([(0.10, 0.24), (0.10, 0.46), (0.13, 0.50), (0.13, 0.56), (0.09, 0.62), (0.0, 0.62)], 10))
    return screw


def build(b, L):
    pin = hardware.pin_mesh(PIN_LENGTH, DRAWN["caliper_pin_diameter"] / 2.0 - 0.005)
    hose_bolt = fasteners.bolt_mesh(*DRAWN["hose_bolt"])
    bleeder_mesh = bleeder().mesh("faxle_bleeder_screw")
    seat, out = bleeder_seat(L)
    for name in ("lh", "rh"):
        sd = L.side(name)
        word = "Left" if name == "lh" else "Right"
        pre = f"faxle.{name}"
        b.part(f"{pre}.caliper", sd.solid(caliper(L)), origin=sd.p(L.caliper_x[1], L.caliper_y, 0.0))
        b.part(f"{pre}.bleeder_screw", bleeder_mesh, at=sd.p(*seat), aim=sd.d(*out))
        b.part(f"{pre}.pad_inner", sd.solid(pad(L, "inner")), material=PAD_MATERIALS)
        b.part(f"{pre}.pad_outer", sd.solid(pad(L, "outer")), material=PAD_MATERIALS)
        b.part(f"{pre}.brake_hose", sd.solid(hose(L)), material=HOSE_MATERIALS)
        # the pins come out toward the middle of the truck
        b.fasteners(f"{pre}.caliper.pin", f"{word} caliper pin", pin, [(sd.p(L.rail_x[0] - 0.06, L.pin_y, z), sd.d(-1.0)) for z in (L.rail_z, -L.rail_z)])
        b.fasteners(f"{pre}.brake_hose.bolt", f"{word} brake hose bolt", hose_bolt, [(sd.p(L.caliper_x[0] - 0.34, BANJO[0], BANJO[1]), sd.d(-1.0))])
