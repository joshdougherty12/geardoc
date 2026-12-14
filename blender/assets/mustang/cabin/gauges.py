"""The instrument cluster in the driver's panel, and the clock in the passenger's.

Everything here is drawn in a pod's own frame: origin on the needle's pivot at the dial's face, x to the
driver's right, y up the dial, z out toward the driver. Angles on a dial are clockwise from straight up.
"""

import math

from mathutils import Vector

from f150.solid import Solid, rrect

from . import forms
from .dash import column_clearance
from .forms import lettering, polar, stroke

SPEED = (-130.0, 130.0, 120.0)  # needle angle at zero, at the end; the end's reading
TACH = (-120.0, 120.0, 8.0)
LOW, HIGH = -135.0, -225.0  # fuel and temperature: E or C low left, F or H low right, swinging through the bottom


def needle(angle, length, tail=0.35, hub=0.17, z=0.1):
    tip = polar(angle, length)
    end = polar(angle + 180.0, tail)
    side = polar(angle + 90.0, 1.0)
    w0, w1 = 0.055, 0.018
    outline = [
        (end[0] + side[0] * w0, end[1] + side[1] * w0),
        (tip[0] + side[0] * w1, tip[1] + side[1] * w1),
        (tip[0] - side[0] * w1, tip[1] - side[1] * w1),
        (end[0] - side[0] * w0, end[1] - side[1] * w0),
    ]
    s = Solid.prism(outline, z, z + 0.03)
    s.join(Solid.cyl(hub, 0.0, z + 0.06, 20, 0.02), material=1)
    return s


def ticks(angles, r0, r1, width):
    out = Solid()
    for a in angles:
        out.join(stroke(polar(a, r0), polar(a, r1), width))
    return out


def spread(start, end, count):
    return [start + (end - start) * i / (count - 1) for i in range(count)]


def arrow(sign):
    """Turn arrow pointing left (sign -1) or right."""
    return Solid.prism([(0.0, 0.13), (sign * 0.26, 0.0), (0.0, -0.13)][:: 1 if sign < 0 else -1], 0.0, 0.06)


def pod(opening, dial, depth):
    """Wall of a well, from its mouth back to the dial: origin at the dial's face."""
    floor = dial + 0.12
    return Solid.revolve([(opening - 0.02, depth - 0.12), (opening + 0.1, depth - 0.12), (floor + 0.22, -0.08), (dial - 0.1, -0.08), (dial - 0.1, -0.02), (floor, 0.02)], 36, closed=True)


def gauge(dial, can, deep):
    """A dial and the can behind it."""
    s = Solid.cyl(dial, -0.06, 0.0, 40)
    s.join(Solid.cyl(can, -deep, -0.05, 28, 0.08))
    return s


def _cluster(B, L):
    d = L.pod_depth
    frames = {name: L.panel(x, d) for name, x in L.pods.items()}
    face = L.face_frame(d)
    toward = face.to_3x3() @ Vector((0.0, 0.0, 1.0))

    housing = Solid()
    plate = Solid.prism(rrect(21.2, 6.1, 1.2, 5, (14.6, 0.0)), d - 0.3, d - 0.16)
    for name, x in L.pods.items():
        radii = L.pod_large if name in ("speedo", "tach") else L.pod_small
        plate.cut(Solid.cyl(radii[1] - 0.05, -5.0, 5.0, 40).move(x, 0.0, 0.0))
    housing.join(plate.transform(face))
    back = Solid.prism(rrect(20.4, 4.9, 1.0, 5, (14.6, 0.0)), -1.5, -0.1).transform(face)
    housing.join(back)
    for name in L.pods:
        radii = L.pod_large if name in ("speedo", "tach") else L.pod_small
        housing.join(pod(radii[1], radii[2], d).transform(frames[name]))
    housing.cut(column_clearance(L, 1.5))
    B.part("cabin.dash.cluster.housing", housing)
    spots = [(25.0 - 0.25, -2.5), (4.2 + 0.25, -2.5), (21.55, 2.55), (7.85, 2.55)]
    B.fasteners("cabin.dash.cluster.screw", "Instrument cluster screw", forms.screw_mesh(0.13, 0.5, "steel_black_oxide"), [(face @ Vector((x, u, d - 0.16)), toward) for x, u in spots])

    circuit = Solid.prism(rrect(19.6, 4.2, 0.6, 3, (14.6, 0.0)), -1.56, -1.5)
    B.part("cabin.dash.cluster.circuit", circuit.transform(face))

    lens = Solid()
    for name in L.pods:
        radii = L.pod_large if name in ("speedo", "tach") else L.pod_small
        # only the rim of each lens is drawn: a whole one would gray the dial behind it
        lens.join(Solid.tube(radii[2] + 0.16, radii[2] - 0.06, 0.28, 0.34, 40).transform(frames[name]))
    B.part("cabin.dash.cluster.lens", lens, material="glass")

    white = 1
    both = ["gauge_face", "gauge_white"]

    # speedometer
    r = L.pod_large[2]
    start, end, top = SPEED
    s = gauge(r, 1.9, 1.3)
    s.join(ticks(spread(start, end, 25)[::2], r - 0.32, r - 0.1, 0.05), material=white)
    s.join(ticks(spread(start, end, 25)[1::2], r - 0.24, r - 0.1, 0.03), material=white)
    for value in range(0, 121, 10):
        s.join(lettering(str(value), polar(start + (end - start) * value / top, r - (0.58 if value < 100 else 0.62)), 0.25, 0.04), material=white)
    s.join(lettering("MPH", (0.0, 0.72), 0.16, 0.026), material=white)
    f = frames["speedo"]
    B.part("cabin.dash.cluster.speedometer", s.transform(f), origin=f.translation, material=both)
    B.part("cabin.dash.cluster.speedometer.needle", needle(start, r - 0.45).transform(f), origin=f.translation, material=["gauge_white", "gauge_face"])
    drums = Solid()
    for k in range(6):
        x = -0.6 + 0.24 * k
        drums.join(Solid.block(x - 0.11, x + 0.11, -1.02, -0.74, -0.02, 0.03))
        drums.join(lettering("0", (x, -0.88), 0.18, 0.03, 0.028), material=1)
    B.part("cabin.dash.cluster.speedometer.odometer", drums.transform(f), material=["gauge_white", "gauge_face"])

    # tachometer
    start, end, top = TACH
    s = gauge(r, 1.9, 1.3)
    s.join(ticks(spread(start, end, 33)[::4], r - 0.36, r - 0.1, 0.055), material=white)
    s.join(ticks([a for i, a in enumerate(spread(start, end, 33)) if i % 4], r - 0.24, r - 0.1, 0.03), material=white)
    for value in range(9):
        s.join(lettering(str(value), polar(start + (end - start) * value / top, r - 0.62), 0.3, 0.045), material=white)
    s.join(lettering("RPM", (0.0, 0.62), 0.16, 0.026), material=white)
    red = Solid()
    for a in spread(60.0, 120.0, 13):
        red.join(stroke(polar(a - 2.0, r - 0.06), polar(a + 2.0, r - 0.06), 0.06))
    s.join(red, material=2)
    f = frames["tach"]
    B.part("cabin.dash.cluster.tachometer", s.transform(f), origin=f.translation, material=both + ["lens_red"])
    B.part("cabin.dash.cluster.tachometer.needle", needle(start, r - 0.45).transform(f), origin=f.translation, material=["gauge_white", "gauge_face"])
    for k, name in enumerate(("brake", "oil", "alt")):
        lamp = Solid.prism(rrect(0.5, 0.2, 0.06, 3, (-0.6 + 0.6 * k, -1.25)), 0.0, 0.05)
        B.part(f"cabin.dash.cluster.lamp_{name}", lamp.transform(f))
    beam = Solid.cyl(0.11, 0.0, 0.05, 16, 0.02).move(0.0, 1.08, 0.0)
    B.part("cabin.dash.cluster.lamp_high_beam", beam.transform(f))

    # the two small ones
    r = L.pod_small[2]
    for name, word, first, last, side in (("temp", "TEMP", "C", "H", -1), ("fuel", "FUEL", "E", "F", 1)):
        f = frames[name]
        s = gauge(r, 1.0, 1.1)
        s.join(ticks(spread(LOW, HIGH, 5), r - 0.28, r - 0.08, 0.045), material=white)
        s.join(lettering(word, (0.0, 0.62), 0.17, 0.028), material=white)
        for a, text in ((LOW + 2.0, first), (HIGH - 2.0, last)):
            x, y = polar(a, r - 0.5)
            s.join(lettering(text, (x * 1.06, y + 0.14), 0.2, 0.035), material=white)
        posts = [(-0.45, 0.0), (0.45, 0.0)]
        for x, y in posts:
            s.join(Solid.cyl(0.09, -1.95, -1.0, 10).move(x, y, 0.0), material=2)
        B.part(f"cabin.dash.cluster.{name}", s.transform(f), origin=f.translation, material=both + ["brass"])
        B.part(f"cabin.dash.cluster.{name}.needle", needle(LOW, r - 0.2, 0.2, 0.13).transform(f), origin=f.translation, material=["gauge_white", "gauge_face"])
        B.fasteners(f"cabin.dash.cluster.{name}.nut", f"{'Temperature' if name == 'temp' else 'Fuel'} gauge nut", forms.hex_mesh(0.375, 0.14, 0.0, "zinc_plated", 0.2), [(f @ Vector((x, y, -1.56)), -toward) for x, y in posts])
        mark = arrow(side).move(side * 0.86, 0.1, 0.0)
        B.part(f"cabin.dash.cluster.lamp_turn_{'lh' if name == 'temp' else 'rh'}", mark.transform(f))


def _clock(B, L):
    _ring, opening, dial = L.clock_r
    pivot = L.row("pivot_clock")
    depth = (L.face.y - pivot[1]) / math.cos(L.tilt)
    f = L.panel(L.clock_x, depth)
    s = gauge(dial, 1.5, 1.6)
    s.join(ticks(spread(0.0, 330.0, 12), dial - 0.36, dial - 0.12, 0.06), material=1)
    s.join(ticks([a for a in spread(0.0, 354.0, 60) if a % 30.0 > 1.0], dial - 0.22, dial - 0.12, 0.022), material=1)
    for hour in (12, 3, 6, 9):
        s.join(lettering(str(hour), polar(hour * 30.0, dial - 0.6), 0.26, 0.04), material=1)
    s.join(pod(opening, dial, depth), material=2)
    back = Solid.cyl(dial + 0.3, -0.5, -0.07, 32)
    s.join(back, material=2)
    B.part("cabin.dash.clock", s.transform(f), origin=f.translation, material=["gauge_face", "gauge_white", "plastic_black"])
    # ten past ten, the way a stopped clock is drawn
    B.part("cabin.dash.clock.hour_hand", needle(305.0, dial * 0.52, 0.2, 0.12, 0.06).transform(f), origin=f.translation, material=["gauge_white", "gauge_face"])
    B.part("cabin.dash.clock.minute_hand", needle(60.0, dial * 0.8, 0.25, 0.1, 0.1).transform(f), origin=f.translation, material=["gauge_white", "gauge_face"])
    B.part("cabin.dash.clock.second_hand", needle(180.0, dial * 0.78, 0.3, 0.06, 0.15).transform(f), origin=f.translation, material=["lens_red", "gauge_face"])


def build(B, L):
    _cluster(B, L)
    _clock(B, L)
