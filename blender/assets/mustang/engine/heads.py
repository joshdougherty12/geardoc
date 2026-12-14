"""Cylinder heads and their gaskets: one casting, drawn for the right bank and turned end for end for the left."""

import math

from f150 import fasteners
from f150.shapes import xcyl, xprism, yprism
from f150.solid import lugs
from f150.solid import Solid, circle, hull2d, rrect

from .layout import C45, DRAWN, SIDES

MATERIALS = ["paint_ford_blue", "cast_iron", "cast_iron_machined"]
ORIGIN = (11.2, 0.6)  # u, v of the casting's own origin


def _tilted(L, dy, r, z0, z1, segments=24):
    """Cylinder on a valve's axis, ``z`` up the stem from the closed valve's face."""
    return Solid.cyl(r, z0, z1, segments).rot("y", L.valve_angle).move(L.valve_v, dy, L.valve_u)


def _valve_rows(L):
    """(bore's place along the head, kind, the valve's place)."""
    for bore in L.bore_row:
        yield bore, "intake", bore - L.valve_dy["intake"]
        yield bore, "exhaust", bore + L.valve_dy["exhaust"]


def _chamber(L, bore):
    dots = [(L.valve_v, bore - L.valve_dy["intake"], 0.99), (L.valve_v, bore + L.valve_dy["exhaust"], 0.85), (-0.75, bore - 0.25, 0.8)]
    cloud = []
    for x, y, r in dots:
        cloud += circle(r, 28, centre=(x, y))
    room = Solid.prism(hull2d(cloud), L.head_u0 - 0.2, L.head_u0 + 1.2)
    roof = Solid.block(-4.0, 4.0, -4.0, 4.0, 0.03, 4.0).rot("y", L.valve_angle).move(L.valve_v, bore, L.valve_u)
    return room.cut(roof)


def _intake_port(L, bore):
    yc = bore - L.in_port_dy
    w, h = L.in_port[0] / 2.0, L.in_port[1] / 2.0
    u = L.in_port_u

    def ring(v, y0, y1, z0, z1, r):
        cy, cz = (y0 + y1) / 2.0, (z0 + z1) / 2.0
        return [(v, cy + a, cz + b) for a, b in rrect(y1 - y0, z1 - z0, r, 3)]

    return Solid.loft(
        [
            ring(L.head_in + 0.2, yc - w, yc + w, u - h, u + h, 0.2),
            ring(L.head_in - 0.08, yc - w, yc + w, u - h, u + h, 0.2),
            ring(L.head_in - 0.5, yc - w + 0.1, bore - 1.26, u - h + 0.04, u + h - 0.1, 0.2),
            ring(3.6, bore - 1.95, bore - 1.28, u - 0.85, u + 0.65, 0.2),
            ring(2.4, bore - 1.75, bore - 1.15, u - 0.9, u + 0.5, 0.2),
            ring(0.6, bore - 1.5, bore - 0.4, 10.4, 11.4, 0.25),
        ]
    )


def casting(L):
    u0, u1, half = L.head_u0, L.head_u1, L.head_half
    side_v = -2.65  # the outer wall between the port flanges
    outline = [
        (L.deck_out, u0), (L.head_in, u0), (L.head_in, u1), (L.cover_v - L.cover_wid / 2.0, u1),
        (L.cover_v - L.cover_wid / 2.0, u1 - 0.36), (side_v + 0.12, 11.9), (side_v, 11.7), (side_v, 9.98), (L.deck_out, 9.88),
    ]
    head = yprism(outline, -half, half)
    pads = []
    for bore in L.bore_row:
        # round the port and out to the manifold's two bolts
        y, u = bore + L.valve_dy["exhaust"], L.ex_port_u
        outline = lugs([(y, u + 0.02, 0.85), (y - L.ex_bolt, u - L.ex_drop, 0.42), (y + L.ex_bolt, u - L.ex_drop, 0.42)], 0.4, 6)
        pads.append(xprism(outline, L.head_out, side_v + 0.4))
    head.fuse(*pads)

    # ---- the well inside the cover rail, and what stands in it
    deck = L.rocker_deck_u
    head.cut(Solid.prism(rrect(L.cover_wid - 0.76, L.cover_len - 0.76, 0.75, 5, centre=(L.cover_v, 0.0)), deck, u1 + 1.0))
    raised = []
    for bore, kind, y in _valve_rows(L):
        raised.append(_tilted(L, y, 0.74, 2.2, L.spring_seat, 24))
        raised.append(_tilted(L, y, 0.33, 2.5, 3.78, 16))
        stud_y = bore + (-1.0 if kind == "intake" else 1.0) * L.stud_dy[kind]
        raised.append(Solid.cyl(0.4, -2.4, -1.5, 16).rot("y", L.stud_lean).move(L.pivot_v, stud_y, L.pivot_u))
    head.fuse(*raised)

    # ---- holes, one kind at a time: cutters that cross in a single boolean leave stray walls
    rooms, ports, exits, wells, threads, throats, guides, pushes, studs, bolts, pockets, small = ([] for _ in range(12))
    plug_out = (-math.sin(math.radians(L.plug_lean)), 0.0, math.cos(math.radians(L.plug_lean)))
    slope = math.tan(math.radians(L.pushrod_lean))
    for bore in L.bore_row:
        rooms.append(_chamber(L, bore))
        ports.append(_intake_port(L, bore))
        y = bore + L.valve_dy["exhaust"]
        w, h = L.ex_port[0] / 2.0, L.ex_port[1] / 2.0
        ring = [(a, b) for a, b in rrect(2.0 * w, 2.0 * h, 0.25, 3)]
        exits.append(Solid.loft([[(v, y + a, L.ex_port_u + b) for a, b in ring] for v in (L.head_out - 0.2, -0.3)]))
        seat = (L.plug_seat_v, bore - L.plug_dy, L.plug_seat_u)
        wells.append(Solid.cyl(0.56, 0.0, 3.0, 24).aim(plug_out, seat))
        threads.append(Solid.cyl(L.plug_r, -1.6, 0.1, 18).aim(plug_out, seat))
    for bore, kind, y in _valve_rows(L):
        throats.append(_tilted(L, y, L.valve_r[kind] - 0.07, -0.05, 1.15, 24))
        guides.append(_tilted(L, y, L.stem_r + 0.003, 0.5, 4.5, 12))
        push_y = bore + (-1.0 if kind == "intake" else 1.0) * L.pushrod_dy[kind]
        hole = Solid.cyl(0.27, -1.0, 5.0, 14).rot("y", L.pushrod_lean)
        pushes.append(hole.move(L.tappet_v + (u0 - L.pushrod_seat_u) * slope, push_y, u0))
        studs.append(Solid.cyl(0.18, 0.0, 2.0, 12).rot("y", L.stud_lean).move(L.pivot_v - 1.95 * math.sin(math.radians(L.stud_lean)), bore + (-1.0 if kind == "intake" else 1.0) * L.stud_dy[kind], L.pivot_u - 1.95 * math.cos(math.radians(L.stud_lean))))
    for y in L.bolt_col:
        bolts.append(Solid.cyl(0.27, u0 - 0.5, deck + 1.0, 12).move(L.bolt_v, y, 0.0))
        bolts.append(Solid.cyl(0.27, u0 - 0.5, L.short_bolt_u + 0.1, 12).move(-L.bolt_v, y, 0.0))
        pocket = Solid.cyl(0.52, L.short_bolt_u, u1 + 0.2, 24).move(-L.bolt_v, y, 0.0)
        pockets.append(pocket.fuse(Solid.block(-4.0, -L.bolt_v, y - 0.52, y + 0.52, L.short_bolt_u, u1)))
    for v, y in L.cover_bolts:
        small.append(Solid.cyl(0.11, u1 - 0.45, u1 + 0.1, 8).move(v, y, 0.0))
    for end in (-1.0, 1.0):
        # water passages at both ends of the intake face, and a core plug in each end
        yw = end * (half - 0.45)
        small.append(Solid.block(L.head_in - 0.6, L.head_in + 0.2, yw - 0.26, yw + 0.26, 10.5, 11.9))
        y0, y1 = sorted((end * (half - 0.14), end * (half + 0.5)))
        small.append(Solid.cyl(0.72, y0, y1, 24).rot("x", -90).move(0.5, 0.0, 10.9))
    # the manifolds' bolt holes (20-induction-ignition.md): the intake face, then the exhaust face
    manifold = [xcyl(0.2, L.head_in - 1.0, L.head_in + 0.1, y, u, 12) for y, u in L.intake_bolts]
    manifold += [xcyl(0.22, L.head_out - 0.1, L.head_out + 0.88, bore + L.valve_dy["exhaust"] + s * L.ex_bolt, L.ex_port_u - L.ex_drop, 12) for bore in L.bore_row for s in (-1.0, 1.0)]
    for cuts in (rooms, ports, exits, wells, threads, throats, guides, pushes, studs, bolts, pockets, small, manifold):
        head.cut(*cuts)
    return _finishes(L, head)


def _finishes(L, head):
    for face in head.bm.faces:
        c, n = face.calc_center_median(), face.normal
        slot = 0
        if c.z < L.head_u0 + 0.005:
            slot = 2
        elif c.z < 10.45 and abs(c.x) < 1.6 and n.z < 0.35 and min(abs(c.y - b) for b in L.bore_row) < 1.95 and c.z < L.valve_u + 0.6:
            slot = 2
        elif c.z > L.rocker_deck_u - 0.02 and c.z < L.head_u1 - 0.003 and c.x > L.cover_v - L.cover_wid / 2.0 + 0.2 and c.x < L.cover_v + L.cover_wid / 2.0 - 0.2:
            slot = 1
        elif c.z > L.rocker_deck_u and abs(c.x) < 4.0 and abs(c.y) < 9.4 and c.x > 0.25:
            slot = 1
        elif (c.x > L.head_in - 0.004 and n.x > 0.99) or (c.x < L.head_out + 0.004 and n.x < -0.99):
            slot = 2  # manifold faces
        elif abs(c.z - L.head_u1) < 0.003 and n.z > 0.99:
            slot = 2
        face.material_index = slot
    return head


def gasket(L):
    sheet = Solid.prism(rrect(L.deck_in - L.deck_out, 2.0 * L.head_half - 0.1, 0.3, 4, centre=((L.deck_in + L.deck_out) / 2.0, 0.0)), L.deck_u, L.head_u0)
    cuts = [Solid.cyl(L.bore_r + 0.04, 9.0, 10.0, 48).move(0.0, y, 0.0) for y in L.bore_row]
    cuts += [Solid.cyl(0.28, 9.0, 10.0, 12).move(s * L.bolt_v, y, 0.0) for y in L.bolt_col for s in (-1.0, 1.0)]
    for y in (-8.76, -4.38, 0.0, 4.38, 8.76):
        cuts += [Solid.cyl(0.16, 9.0, 10.0, 8).move(x, y + 0.42, 0.0) for x in (-2.55, 2.5)]
    return sheet.cut(*cuts)


def build(b, L):
    u, v = ORIGIN
    head_mesh = casting(L).mesh("head_casting", origin=(v, 0.0, u))
    gasket_mesh = gasket(L).mesh("head_gasket", origin=(0.0, 0.0, L.deck_u))
    long_bolt = fasteners.bolt_mesh("1/2", DRAWN["head_long"])
    short_bolt = fasteners.bolt_mesh("1/2", DRAWN["head_short"], finish="paint_ford_blue")
    for side in SIDES:
        y = L.head_y[side]
        b.part(f"eng.head_{side}.casting", head_mesh, at=L.p(side, u, v, y), rot=L.rot(side), material=MATERIALS)
        b.part(f"eng.head_{side}.gasket", gasket_mesh, at=L.p(side, L.deck_u, 0.0, y), rot=L.rot(side))
        up = L.d(side, 1.0)
        placements = [(L.p(side, L.rocker_deck_u, L.bolt_v, y + c), up, long_bolt) for c in L.bolt_col]
        placements += [(L.p(side, L.short_bolt_u, -L.bolt_v, y + c), up, short_bolt) for c in L.bolt_col]
        name = "Right" if side == "rh" else "Left"
        b.fasteners(f"eng.head_{side}.casting.bolt", f"{name} cylinder head bolt", long_bolt, placements)
