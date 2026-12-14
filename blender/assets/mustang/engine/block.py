"""Cylinder block with its drain and gallery plugs."""

import math

from mathutils import Vector

from assets.common import kit
from f150.shapes import cyl_between, ycyl, yprism
from f150.solid import Solid, arc, circle, lugs

from .layout import C45, SIDES

WALL_V = -2.72  # water jacket, outside
MATERIALS = ["paint_ford_blue", "cast_iron", "cast_iron_machined"]


def _xz(u, v):
    """(X, Z) on the left bank."""
    return (u - v) * C45, (u + v) * C45


def _mirror(half):
    """Closed outline from its left half, listed from the bottom up."""
    return list(half) + [(-x, z) for x, z in reversed(half)]


def body_outline(L):
    rail_v = L.valley_rail_z / C45 - L.deck_u  # where the deck's plane meets the end rails
    half = [
        (L.rail_x, L.rail_z),
        (L.rail_x, 0.42),
        (4.74, 0.62),
        _xz(5.25, WALL_V),
        _xz(8.95, WALL_V),
        _xz(9.06, L.deck_out),
        _xz(L.deck_u, L.deck_out),
        _xz(L.deck_u, rail_v),
    ]
    return _mirror(half)


def _valley_cut(L):
    """Everything between the banks above the valley floor, short of the two end rails."""
    floor = [(2.2, L.valley_floor), _xz(6.2, L.deck_in), _xz(12.0, L.deck_in)]
    return yprism(_mirror(floor), *L.valley_y)


def _bay(y0, y1):
    """The crankcase between two webs: round the crankshaft, open below."""
    outline = [(4.4, -1.0), (4.4, 0.6)] + arc(3.75, 12.0, 168.0, 18) + [(-4.4, 0.6), (-4.4, -1.0)]
    return yprism(outline, y0, y1)


def mount_bolts(L, side):
    x, y, z = L.mount
    s = L.sign(side)
    return [Vector((s * x, y + dy, z)) for dy in (-1.15, 1.15)]


def drain_at(L, side):
    """Point on the water jacket's outside and the way out of it."""
    return L.p(side, 5.95, WALL_V, -8.6 if side == "rh" else -7.75), L.d(side, 0.0, -1.0)


GALLERY = [(-2.05, 5.9), (2.05, 5.9), (1.75, 3.35)]


def casting(L):
    front, rear = L.front, 0.0
    block = yprism(body_outline(L), front, rear)

    # Round-topped flange for the bellhousing.
    flange = yprism([(8.15, 0.0)] + arc(8.15, 0.0, 180.0, 40, centre=(0.0, 0.7)) + [(-8.15, 0.0)], -0.55, rear)
    mx, my, mz = L.mount
    pads = [Solid.block(s * 4.6, s * mx, my - 1.75, my + 1.75, mz - 0.95, mz + 0.95, chamfer=0.12) for s in (-1.0, 1.0)]
    f_in = L.filter_at - L.filter_out * 1.6
    spigot = cyl_between(f_in, L.filter_at, 1.45, 36)
    bosses = []
    for side in SIDES:
        at, out = drain_at(L, side)
        bosses.append(cyl_between(at - out * 0.3, at + out * 0.14, 0.52, 20, chamfer=0.03))
        # ribs down the side of the jacket, at the gaps between the bores
        for y in (L.head_y[side] + c for c in L.bolt_col[1:-1]):
            a, b_ = L.p(side, 5.4, WALL_V, y), L.p(side, 9.0, WALL_V, y)
            bosses.append(cyl_between(a, b_, 0.26, 10))
    flange.cut(ycyl(0.6, -1.0, 1.0, *L.starter_ear, 20), *[ycyl(0.22, -1.0, 1.0, x, z, 12) for x, z in L.bell_bolts])
    block.fuse(flange, spigot, *pads, *bosses)
    # The left bank's front end stands back from the front face, outside the timing cover.
    step = Solid.block(-6.0, -0.15, front - 1.0, front + 0.7, 6.3, 8.65).rot("y", -45.0).mirror("x")
    corner = Solid.block(-6.0, 3.2, front - 1.0, front + 0.7, 8.65, 10.0).rot("y", -45.0).mirror("x")
    block.cut(_valley_cut(L)).cut(step.fuse(corner))

    # Tappet bosses: a rail along each bank with a round boss for every tappet, and the distributor's.
    raised = []
    for s in (-1.0, 1.0):
        rail = [_xz(5.2, 2.7), _xz(5.92, 2.7), _xz(5.92, 4.02), _xz(5.2, 4.02)]
        raised.append(yprism([(s * x, z) for x, z in rail], -18.9, -1.8))
    tappets = []
    for side, _index, kind, cyl in L.valves():
        y = L.along(side, kind, cyl, L.pushrod_dy)
        raised.append(Solid.cyl(0.62, 4.9, 6.06, 18).aim(L.d(side, 1.0), L.p(side, 0.0, L.tappet_v, y)))
        tappets.append(Solid.cyl(L.tappet_r + 0.004, 4.3, 6.5, 20).aim(L.d(side, 1.0), L.p(side, 0.0, L.tappet_v, y)))
    seat = L.dist_at(L.dist_seat)
    raised.append(cyl_between(L.dist_at(5.9), seat, 0.98, 32))
    block.fuse(*raised)

    # ---- everything bored, drilled and hollowed. One kind at a time: cutters that cross one another in a
    # single boolean leave stray walls behind.
    block.cut(*tappets)
    block.cut(*[_bay(y0, y1) for y0, y1 in L.bays])
    block.cut(*[ycyl(1.25, y0, y1, 0.0, L.cam_z, 24) for y0, y1 in L.bays])
    block.cut(*[Solid.cyl(L.bore_r, 3.5, 10.0, 48).aim(L.d(L.side_of(n), 1.0), (0.0, L.cyl_y[n], 0.0)) for n in range(1, 9)])
    block.cut(ycyl(L.cam_bore_r, front - 1.0, rear + 1.0, 0.0, L.cam_z, 28))
    block.cut(ycyl(L.main_bore_r, -19.57, 1.0, segments=40))
    block.cut(ycyl(1.2, front - 1.0, -19.0, segments=28))
    block.cut(ycyl(L.rear_bore_r, -0.85, 0.5, segments=40))
    # distributor: its pocket in the front rail, its bore, then the pump shaft's hole down to the rail
    block.cut(cyl_between(seat, seat + L.dist_axis * 4.0, 1.3, 32))
    block.cut(cyl_between(L.dist_at(L.pump_top.z), seat + L.dist_axis * 0.1, 0.64, 24))
    block.cut(cyl_between(L.pump_at(-0.5), L.pump_at(L.pump_top.z + 0.2), 0.3, 14))
    holes, flats = [], []
    for side in SIDES:
        s = L.sign(side)
        for c in L.bolt_col:
            for v in (-L.bolt_v, L.bolt_v):
                holes.append(Solid.cyl(0.25, L.deck_u - 1.3, L.deck_u + 0.5, 12).aim(L.d(side, 1.0), L.p(side, 0.0, v, L.head_y[side] + c)))
        for p in mount_bolts(L, side):
            holes.append(cyl_between(p - Vector((s * 0.8, 0.0, 0.0)), p + Vector((s * 0.1, 0.0, 0.0)), 0.21, 12))
        at, out = drain_at(L, side)
        holes.append(cyl_between(at - out * 0.6, at + out * 0.3, 0.26, 14))
        for y in pan_bolt_y(L):
            holes.append(Solid.cyl(0.13, -0.1, 0.6, 8).move(s * L.pan_bolt_x, y, 0.0))
        for y in L.main_y.values():
            holes.append(Solid.cyl(0.25, -0.1, 1.3, 12).move(s * L.cap_bolt_x, y, 0.0))
        # core plugs' seats in the water jacket
        for c in (-6.6, -2.2, 2.2):
            at = L.p(side, 7.3, WALL_V, L.head_y[side] + c)
            out = L.d(side, 0.0, -1.0)
            flats.append(cyl_between(at - out * 0.16, at + out * 0.3, 0.82, 28))
    for r, deep, points in ((0.15, 0.8, L.cover_short + L.cover_long), (0.15, L.pump_bolt_tip - front + 0.1, L.pump_block_bolts), (0.12, 0.6, L.thrust_bolts), (0.26, 0.7, GALLERY)):
        holes += [ycyl(r, front - 0.1, front + deep, x, z, 12) for x, z in points]
    block.cut(*flats)
    block.cut(*holes)
    block.cut(*[yprism(lugs([(s * 3.25, 5.75), (s * 3.25, 6.6)], 0.42, 6), front - 0.1, front + 0.6) for s in (-1.0, 1.0)])  # coolant
    # the filter's seat: a gutter for its gasket round the hole its insert screws into
    block.cut(Solid.tube(1.22, 0.75, -0.22, 0.1, 32).aim(L.filter_out, L.filter_at))
    block.cut(cyl_between(L.filter_at - L.filter_out * 0.9, L.filter_at + L.filter_out * 0.1, 0.375, 16))
    _finishes(L, block)
    return block.join(*[ycyl(0.25, -0.3, 0.3, x, z, 16, chamfer=0.04) for x, z in L.dowels], material=2)


def pan_bolt_y(L):
    """The nine bolts along each pan rail."""
    y0, y1 = -20.2, -0.75
    return [y0 + (y1 - y0) * k / 8.0 for k in range(9)]


def _finishes(L, block):
    """Paint outside, bare iron inside, bright where it is machined."""
    deck = [(L.d(side, 1.0), side) for side in SIDES]
    for face in block.bm.faces:
        c, n = face.calc_center_median(), face.normal
        slot = 0
        for axis, side in deck:
            u, v = c.dot(axis), c.dot(L.d(side, 0.0, 1.0))
            if n.dot(axis) > 0.99 and abs(u - L.deck_u) < 0.02:
                slot = 2
            elif 3.4 < u < L.deck_u:
                for cyl in range(1, 9):
                    if L.side_of(cyl) == side and abs(math.hypot(v, c.y - L.cyl_y[cyl]) - L.bore_r) < 0.02 and abs(n.dot(axis)) < 0.1:
                        slot = 2
        r = math.hypot(c.x, c.z)
        in_bay = any(y0 - 0.01 <= c.y <= y1 + 0.01 for y0, y1 in L.bays)
        if slot == 0 and in_bay and (r < 3.77 or (abs(c.x) < 4.41 and c.z < 0.9)):
            slot = 1
        if slot == 0 and r < L.rear_bore_r + 0.02:
            slot = 2
        right, left = c.dot(L.d("rh", 0.0, 1.0)), c.dot(L.d("lh", 0.0, 1.0))
        if slot == 0 and c.z > 4.0 and min(right, left) > L.deck_in - 0.25 and L.valley_y[0] - 0.02 <= c.y <= L.valley_y[1] + 0.02:
            slot = 1
        if slot == 0 and abs(math.hypot(c.x, c.z - L.cam_z)) < L.cam_bore_r + 0.2 and L.front + 0.01 < c.y < -0.01:
            slot = 1
        face.material_index = slot
    return block


def build(b, L):
    b.part("eng.block", casting(L), origin=(0.0, -10.35, 3.0), material=MATERIALS)
    plug = kit.plug_mesh_solid(0.5, 0.45, head_d=0.5, head_h=0.16, drive="square")
    plug_mesh = plug.mesh("block_drain_plug")
    for side in SIDES:
        at, out = drain_at(L, side)
        b.part(f"eng.block.drain_plug_{side}", plug_mesh, at=at + out * 0.14, aim=out)
    gallery = Solid.cyl(0.255, -0.5, -0.02, 16)
    gallery.cut(Solid.block(-0.13, 0.13, -0.13, 0.13, -0.3, 0.1))
    gallery_mesh = gallery.mesh("gallery_plug")
    for k, (x, z) in enumerate(GALLERY, start=1):
        b.part(f"eng.block.gallery_plug_{k}", gallery_mesh, at=(x, L.front, z), aim=(0.0, -1.0, 0.0))
