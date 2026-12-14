"""Valve covers, their gaskets, the PCV valve and the oil filler cap."""

from f150 import fasteners
from f150.solid import Solid, rrect

from .layout import DRAWN, SIDES

WALL = 0.06
BODY = (0.13, 4.42)  # v of the cover's sides


def _rail(L, z0, z1, width=0.34, r=1.1):
    """The ring the cover sits on."""
    ring = Solid.prism(rrect(L.cover_wid, L.cover_len, r, 6, centre=(L.cover_v, 0.0)), z0, z1)
    return ring.cut(Solid.prism(rrect(L.cover_wid - 2.0 * width, L.cover_len - 2.0 * width, r - width, 6, centre=(L.cover_v, 0.0)), z0 - 1.0, z1 + 1.0))


def _bolt_holes(L, d, z0, z1):
    return [Solid.cyl(d / 2.0, z0, z1, 10).move(v, y, 0.0) for v, y in L.cover_bolts]


def gasket(L):
    z0, z1 = L.head_u1, L.head_u1 + L.cover_gasket_t
    return _rail(L, z0, z1, 0.4).cut(*_bolt_holes(L, 0.27, z0 - 0.1, z1 + 0.1))


def _body(L, z0, inset, notch):
    """The cover's dome, hollowed round each bolt."""
    top = L.cover_top_u - inset
    sx, sy = BODY[1] - BODY[0] - 2.0 * inset, L.cover_len - 0.56 - 2.0 * inset
    body = Solid.rbox(sx, sy, top - z0, 1.05 - inset, rt=0.72 - inset, steps=5).move((BODY[0] + BODY[1]) / 2.0, 0.0, z0)
    h = 0.75 + notch - 0.4
    dents = [Solid.revolve([(notch, z0 - 0.1), (notch, z0 + h), (notch * 0.85, z0 + h + 0.16), (notch * 0.5, z0 + h + 0.27), (0.0, z0 + h + 0.3)], 20).move(v, y, 0.0) for v, y in L.cover_bolts]
    return body.cut(*dents)


def cover(L):
    z0 = L.head_u1 + L.cover_gasket_t
    shell = _body(L, z0, 0.0, 0.37)
    # a raised band along the top for the POWERED BY FORD lettering, with a shallow field inside its rim
    band = Solid.rbox(1.9, 12.2, 0.45, 0.55, rt=0.06, steps=4).move(L.cover_v, -1.2, L.cover_top_u - 0.33)
    band.cut(Solid.rbox(1.55, 11.85, 0.3, 0.4, rt=0.03, steps=3).move(L.cover_v, -1.2, L.cover_top_u + 0.07))
    shell.fuse(band)
    flange = Solid.prism(rrect(L.cover_wid, L.cover_len, 1.1, 6, centre=(L.cover_v, 0.0)), z0, z0 + WALL)
    shell.fuse(flange)
    hv, hy, hr = L.cover_hole
    hole = Solid.cyl(hr, L.cover_top_u - 0.6, L.cover_top_u + 0.6, 24).move(hv, hy, 0.0)
    # a drawn collar round the hole, for the grommet or the filler cap
    shell.cut(_body(L, z0 - 0.02, WALL, 0.37 + WALL), hole, *_bolt_holes(L, 0.27, z0 - 0.1, z0 + 0.2))
    return shell


def oil_cap():
    """Sits on z = 0 over the filler hole."""
    cap = Solid.revolve([(0.5, -0.25), (0.5, 0.02), (0.82, 0.02), (0.86, 0.1), (1.28, 0.16), (1.36, 0.24), (1.36, 0.74), (1.28, 0.84), (0.9, 0.94), (0.0, 0.96)], 32)
    cuts = [Solid.cyl(0.13, 0.1, 0.9, 8).move(1.44, 0.0, 0.0).rot("z", 30.0 * k) for k in range(12)]
    return cap.cut(*cuts)


def pcv(L):
    """Valve in its grommet: z = 0 is the cover's top. The hose end points back and inboard."""
    valve = Solid.revolve([(0.45, -0.16), (0.54, -0.04), (0.54, 0.0), (0.72, 0.0), (0.72, 0.14), (0.6, 0.2), (0.36, 0.2), (0.36, 0.78), (0.31, 0.84), (0.0, 0.84)], 24)
    valve.join(Solid.pipe([(0.0, 0.0, 0.62), (0.4, 0.0, 0.7), (0.95, 0.0, 0.8)], 0.17, 12))
    valve.join(Solid.cyl(0.2, 0.0, 0.07, 12).aim((1.0, 0.0, 0.2), (0.86, 0.0, 0.785)))
    return valve


def build(b, L):
    z0 = L.head_u1 + L.cover_gasket_t
    origin_u = z0
    cover_mesh = cover(L).mesh("valve_cover", origin=(L.cover_v, 0.0, origin_u))
    gasket_mesh = gasket(L).mesh("valve_cover_gasket", origin=(L.cover_v, 0.0, L.head_u1))
    size, length = DRAWN["cover_bolt"]
    bolt = fasteners.bolt_mesh(size, length, head="washer", washer_od_in=0.56, finish="paint_ford_blue")
    hv, hy, _hr = L.cover_hole
    b.part("eng.top_rh.pcv_valve", pcv(L), at=L.p("rh", L.cover_top_u, hv, L.y("rh", hy)), rot=L.rot("rh"))
    b.part("eng.top_lh.oil_cap", oil_cap(), at=L.p("lh", L.cover_top_u, hv, L.y("lh", hy)), rot=L.rot("lh"))
    for side in SIDES:
        y = L.head_y[side]
        b.part(f"eng.top_{side}.valve_cover", cover_mesh, at=L.p(side, origin_u, L.cover_v, y), rot=L.rot(side))
        b.part(f"eng.top_{side}.valve_cover_gasket", gasket_mesh, at=L.p(side, L.head_u1, L.cover_v, y), rot=L.rot(side))
        up = L.d(side, 1.0)
        spots = sorted((L.p(side, z0 + WALL, v, L.y(side, ly)) for v, ly in L.cover_bolts), key=lambda p: (round(abs(p.x), 1), p.y))
        b.fasteners(f"eng.top_{side}.valve_cover.bolt", "Valve cover bolt", bolt, [(p, up) for p in spots])
