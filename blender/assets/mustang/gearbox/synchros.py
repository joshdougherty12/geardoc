"""The two synchronizers: hubs, sleeves, inserts, insert springs and the four bronze blocker rings."""

import math

from f150.shapes import ycyl, yrevolve
from f150.solid import Solid

from .gears import MAIN, toward
from .shapes import bored, c_ring, toothed, ygear

INSERT_AT = (30.0, 150.0, 270.0)  # degrees, from +X toward +Z


def _slot(r0, r1, y0, y1, half, degrees):
    return Solid.block(r0, r1, y0, y1, -half, half).rot("y", -degrees)


def hub(L, kind, span, bore, splines):
    n, tip, root = L.dog[kind]
    y0, y1 = span
    body = toothed(n, tip - 0.005, root, y0, y1)
    web = yrevolve([(bore + 0.24, y0 - 0.1), (tip - 0.30, y0 - 0.1), (tip - 0.34, y0 + 0.24), (bore + 0.28, y0 + 0.24)], segments=36, closed=True)
    back = yrevolve([(bore + 0.24, y1 + 0.1), (tip - 0.30, y1 + 0.1), (tip - 0.34, y1 - 0.24), (bore + 0.28, y1 - 0.24)], segments=36, closed=True)
    cuts = [web, back, *[_slot(root - 0.16, tip + 0.1, y0 - 0.1, y1 + 0.1, 0.15, a) for a in INSERT_AT]]
    if splines:
        cuts.append(toothed(splines, bore + 0.008, bore - 0.072, y0 - 0.2, y1 + 0.2))
    else:
        cuts.append(ycyl(bore, y0 - 0.2, y1 + 0.2, segments=36))
    return body.cut(*cuts)


def _inside(L, kind, y0, y1):
    n, tip, root = L.dog[kind]
    return toothed(n, tip + 0.012, root + 0.012, y0 - 0.2, y1 + 0.2)


def sleeve34(L):
    y0, y1 = L.y_sleeve34
    g0, g1 = L.y_groove34
    r = L.sleeve34_r
    body = yrevolve([(1.30, y0), (r - 0.10, y0), (r - 0.03, y0 + 0.05), (r - 0.03, g0 - 0.14), (r, g0 - 0.12), (r, g0), (r - 0.17, g0), (r - 0.17, g1), (r, g1), (r, g1 + 0.12), (r - 0.03, g1 + 0.14), (r - 0.03, y1 - 0.05), (r - 0.10, y1), (1.30, y1)], segments=52, closed=True)
    return body.cut(_inside(L, "34", y0, y1))


def sleeve12(L):
    y0, y1 = L.y_sleeve12
    g0, g1 = L.y_groove12
    t0, t1 = L.y_reverse_teeth
    g = L.g_sleeve
    r = 2.11  # clear of the reverse sliding gear's teeth
    body = yrevolve([(1.50, y0), (1.92, y0), (1.98, y0 + 0.06), (g.root_r - 0.02, t0), (g.root_r - 0.02, t1), (2.04, t1 + 0.03), (r, g0 - 0.10), (r, g0), (1.90, g0), (1.90, g1), (r, g1), (r, y1 - 0.04), (r - 0.04, y1), (1.50, y1)], segments=56, closed=True)
    body.cut(_inside(L, "12", y0, y1))
    teeth = bored(ygear(g, t0, t1, toward=toward(MAIN, L.idler), tooth=True), g.root_r - 0.04, t0, t1)
    return body.join(teeth)


def blocker(L, gear):
    """Bronze ring: a cone inside, teeth round the edge nearest its gear, three notches for the inserts."""
    kind = "34" if gear in (3, 4) else "12"
    n, tip, root = L.dog[kind]
    y0, y1 = L.y_blocker[gear]
    r = L.cone[kind] + 0.02
    gear_ahead = gear in (4, 2)  # the gear is in front of the ring
    near, far = (y0, y1) if gear_ahead else (y1, y0)
    step = 1.0 if gear_ahead else -1.0
    edge = near + step * 0.11
    body = yrevolve([(r + 0.095, near), (root, near), (root, edge), (root - 0.10, edge), (root - 0.12, far), (r, far)], segments=44, closed=True)
    a, c = min(near, edge), max(near, edge)
    body.join(bored(toothed(n, tip, root, a, c), root - 0.05, a, c))
    # the notched rim that the inserts' ends stand in
    h0, h1 = min(far, far - step * 0.12), max(far, far - step * 0.12)
    for k, deg in enumerate(INSERT_AT):
        start = deg + 60.0
        arc = []
        for i in range(7):
            t = math.radians(start - 38.0 + 76.0 * i / 6.0)
            co, si = math.cos(t), math.sin(t)
            arc.append([(co * (root - 0.13), h0, si * (root - 0.13)), (co * (root - 0.02), h0, si * (root - 0.02)), (co * (root - 0.02), h1, si * (root - 0.02)), (co * (root - 0.13), h1, si * (root - 0.13))])
        body.join(Solid.loft(arc))
    return body


def insert_mesh(length):
    """A little pressed key with a bump in the middle, lying along Y, its outside toward +X."""
    key = Solid.block(-0.05, 0.05, -length / 2.0, length / 2.0, -0.13, 0.13, chamfer=0.015)
    return key.join(Solid.block(0.03, 0.09, -0.11, 0.11, -0.13, 0.13, chamfer=0.02))


def build(b, L):
    def main(y):
        return (0.0, y, 0.0)

    for kind, span, sleeve, bore, splines in (("34", L.y_hub34, sleeve34, 0.79, 28), ("12", L.y_hub12, sleeve12, 0.945, 0)):
        y0, y1 = span
        mid = (y0 + y1) / 2.0
        n, tip, root = L.dog[kind]
        base = f"trans.case.sync_{kind}"
        if kind == "34":
            b.part(f"{base}_snap_ring", c_ring(0.66, 0.90, 8.225, 8.285), origin=main(8.25))
        else:
            b.part(f"{base}_snap_ring", c_ring(0.85, 1.10, 12.545, 12.605), origin=main(12.57))
        b.part(f"{base}_hub", hub(L, kind, span, bore, splines), origin=main(mid))
        b.part(f"{base}_sleeve", sleeve(L), origin=main(mid))
        mesh = insert_mesh(y1 - y0 - 0.10).mesh(f"sync_insert_{kind}")
        for i, deg in enumerate(INSERT_AT, 1):
            a = math.radians(deg)
            r = root - 0.07
            b.part(f"{base}_insert", mesh, at=(r * math.cos(a), mid, r * math.sin(a)), rot=(0.0, -deg, 0.0), index=i)
        for i, y in enumerate((y0 + 0.17, y1 - 0.17), 1):
            b.part(f"{base}_spring", c_ring(root - 0.22, root - 0.16, y - 0.03, y + 0.03, 24.0, 60.0 + 180.0 * (i - 1)), origin=main(y), index=i)
    for gear in (4, 3, 2, 1):
        y0, y1 = L.y_blocker[gear]
        b.part(f"trans.case.blocker_{gear}", blocker(L, gear), origin=main((y0 + y1) / 2.0))
