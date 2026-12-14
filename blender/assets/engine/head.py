"""Cylinder head and everything above it: gasket, valves, springs, rockers, valve cover, pushrod cover."""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import cyl_between, xcyl, ycyl, yprism, zprism
from f150.solid import Solid, arc, circle, fillet_path, obround, rrect

from .layout import DRAWN


# --------------------------------------------------------------------------- head casting


def chamber_outline(L, y):
    """D-shaped combustion chamber (X, Y): the bore circle with a flat on the spark plug side."""
    r = L.gasket_bore / 2.0 - 0.06
    half = math.degrees(math.acos(L.chamber_flat_x / r))
    return arc(r, half, 360.0 - half, 30, centre=(0.0, y))


def head_casting(L):
    z0, top, ledge = L.head_z0, L.head_top, L.head_ledge
    step_x = L.cover_x0 - 0.14
    body = yprism(
        [(L.head_right, z0), (L.head_left, z0), (L.head_left, top), (step_x, top), (step_x, ledge), (L.head_right, ledge)],
        L.front,
        L.rear,
    )
    # Rocker pedestals: a threaded tower under each fulcrum, joined in pairs by a rib.
    extras = []
    for n in range(1, 7):
        for y in (L.exh_y[n], L.int_y[n]):
            extras.append(Solid.cyl(0.44, top - 0.2, L.pedestal_top, 20).move(L.fulcrum_x, y, 0.0))
        extras.append(Solid.block(L.fulcrum_x - 0.17, L.fulcrum_x + 0.17, L.exh_y[n], L.int_y[n], top - 0.2, L.pedestal_top - 0.4))
    body.fuse(*extras)

    cuts = []
    roof = z0 + L.chamber_depth
    for n in range(1, 7):
        cuts.append(zprism(chamber_outline(L, L.cyl_y[n]), z0 - 0.2, roof))
        # Spark plug: threaded bore into the chamber, and the counterbore its seat sits in.
        mouth = Vector((L.head_left, L.cyl_y[n], L.plug_z))
        cuts.append(cyl_between(mouth + L.plug_out * 0.4, mouth - L.plug_out * 2.7, 0.355, 18))
        cuts.append(cyl_between(mouth + L.plug_out * 0.6, mouth - L.plug_out * L.plug_seat_depth, 0.62, 24))
    for y, kind, _cyl in L.valves[1:]:
        head_r = (L.int_head_d if kind == "intake" else L.exh_head_d) / 2.0
        throat = head_r - 0.14
        x = L.valve_x
        cuts.append(Solid.cyl(head_r + 0.03, roof - 0.15, roof + 0.17, 28, top_radius=throat).move(x, y, 0.0))
        cuts.append(Solid.cyl(throat, roof + 0.1, L.port_z, 28).move(x, y, 0.0))
        cuts.append(Solid.sphere(throat, 28, 12).move(x, y, L.port_z))
        cuts.append(xcyl(throat, L.head_right - 0.3, x, y, L.port_z, 28))
        cuts.append(Solid.cyl(L.stem_d / 2.0 + 0.004, roof, top + 0.3, 12).move(x, y, 0.0))
        cuts.append(Solid.cyl(0.80, L.spring_seat_z, top + 0.3, 28).move(x, y, 0.0))
        # Pushrod passage.
        lo = L.pushrod_point((z0 - 0.3 - L.cam_z) / L.push_axis.z, y)
        hi = L.pushrod_point((top + 0.3 - L.cam_z) / L.push_axis.z, y)
        cuts.append(cyl_between(lo, hi, 0.27, 14))
        # Threaded hole in the pedestal.
        fy = y
        cuts.append(Solid.cyl(0.135, L.pedestal_top - 1.1, L.pedestal_top + 0.1, 10).move(L.fulcrum_x, fy, 0.0))
    for y in L.head_bolt_y:
        for x in (-L.bolt_row, L.bolt_row):
            cuts.append(Solid.cyl(0.275, z0 - 0.2, top + 0.3, 14).move(x, y, 0.0))
            # Bolt head wells: scallops in the cover rail on the manifold side, pockets on the pushrod side.
            cuts.append(Solid.cyl(0.66, ledge, top + 0.3, 24).move(x, y, 0.0))
    # Coolant passages matching the block deck.
    for n in range(1, 7):
        for dy in (-1.15, 1.15):
            cuts.append(Solid.cyl(0.21, z0 - 0.2, z0 + 0.45, 12).move(-2.82, L.cyl_y[n] + dy, 0.0))
    # Manifold studs and bolt holes.
    for y in L.manifold_upper_y:
        cuts.append(xcyl(0.16, L.head_right - 0.2, L.head_right + 0.85, y, L.manifold_upper_z, 12))
    for y in L.manifold_lower_y:
        cuts.append(xcyl(0.16, L.head_right - 0.2, L.head_right + 0.85, y, L.manifold_lower_z, 12))
    # Water outlet and its two bolt holes on the front face.
    t = L.thermostat
    cuts.append(ycyl(0.86, L.front - 0.2, L.front + 0.95, t.x, t.z, 28))
    for dx in (-L.thermostat_bolt_dx, L.thermostat_bolt_dx):
        cuts.append(ycyl(0.135, L.front - 0.2, L.front + 0.8, t.x + dx, t.z, 10))
    # Lifting eye holes on the manifold-side shoulder.
    for y in L.lifting_eye_y:
        cuts.append(Solid.cyl(0.135, ledge - 0.26, ledge + 0.2, 10).move(L.head_right + 0.42, y, 0.0))
    body.cut(*cuts)

    # Valve guides stand up inside the spring pockets.
    for y, _kind, _cyl in L.valves[1:]:
        body.join(Solid.tube(0.29, L.stem_d / 2.0 + 0.004, L.spring_seat_z - 0.02, L.spring_seat_z + 0.40, 16).move(L.valve_x, y, 0.0))
    # Manifold studs at positions 1, 5 and 7 of the upper row.
    for position in L.manifold_nuts:
        y = L.manifold_upper_y[position - 1]
        stud = fasteners.stud("3/8", 2.0).aim((-1.0, 0.0, 0.0), (L.head_right + 0.6, y, L.manifold_upper_z))
        body.join(stud, material=1)
    return body


def head_gasket(L):
    outline = [(L.head_right, L.front), (L.head_left, L.front), (L.head_left, L.rear), (L.head_right, L.rear)]
    gasket = zprism(outline, L.deck, L.head_z0)
    cuts = [Solid.cyl(L.gasket_bore / 2.0, L.deck - 0.2, L.head_z0 + 0.2, 48).move(0.0, L.cyl_y[n], 0.0) for n in range(1, 7)]
    for y in L.head_bolt_y:
        for x in (-L.bolt_row, L.bolt_row):
            cuts.append(Solid.cyl(0.29, L.deck - 0.2, L.head_z0 + 0.2, 14).move(x, y, 0.0))
    for y, _kind, _cyl in L.valves[1:]:
        p = L.pushrod_point((L.deck - L.cam_z) / L.push_axis.z, y)
        cuts.append(Solid.cyl(0.31, L.deck - 0.2, L.head_z0 + 0.2, 14).move(p.x, p.y, 0.0))
    for n in range(1, 7):
        for dy in (-1.15, 1.15):
            cuts.append(Solid.cyl(0.21, L.deck - 0.2, L.head_z0 + 0.2, 12).move(-2.82, L.cyl_y[n] + dy, 0.0))
    return gasket.cut(*cuts)


# --------------------------------------------------------------------------- valves and springs


def valve(L, kind):
    """Valve standing on its head face (z = 0), tip up."""
    r = (L.int_head_d if kind == "intake" else L.exh_head_d) / 2.0
    s = L.stem_d / 2.0
    n = L.valve_len
    profile = [
        (r - 0.03, 0.0),
        (r, 0.03),
        (r, 0.07),
        (r - 0.12, 0.19),
        (0.46, 0.40),
        (0.27, 0.72),
        (s, 1.15),
        (s, n - 0.42),
        (s - 0.035, n - 0.40),
        (s - 0.035, n - 0.33),
        (s, n - 0.31),
        (s, n - 0.02),
        (s - 0.02, n),
    ]
    return Solid.revolve(profile, 28)


def spring_assembly(L, kind, lift):
    """Spring, retainer and keys (and the rotator under an exhaust spring), standing on the spring seat."""
    total = L.spring_h["intake"] - lift  # seat to the underside of the retainer
    base = 0.0
    parts = None
    if kind == "exhaust":
        base = L.spring_h["intake"] - L.spring_h["exhaust"]
        parts = Solid.tube(0.74, 0.22, 0.0, base, 24, chamfer=0.03)
    height = total - base
    coil = Solid.helix(0.56, 0.085, 0.34, 5.5, segments_per_turn=14, wire_segments=6)
    (_x0, _x1), (_y0, _y1), (z0, z1) = coil.bounds()
    coil.move(0.0, 0.0, -z0).scale(1.0, 1.0, height / (z1 - z0)).move(0.0, 0.0, base)
    parts = coil if parts is None else parts.join(coil)
    retainer = Solid.revolve(
        [(0.26, total - 0.16), (0.46, total - 0.16), (0.46, total), (0.72, total), (0.72, total + 0.10), (0.36, total + 0.14), (0.24, total + 0.12)],
        24,
        closed=True,
    )
    keys = Solid.tube(0.25, L.stem_d / 2.0, total - 0.10, total + 0.16, 16)
    keys.cut(Solid.block(-0.5, 0.5, -0.025, 0.025, total - 0.2, total + 0.3))
    return parts.join(retainer, keys)


def stem_seal(L):
    s = L.stem_d / 2.0
    return Solid.revolve([(s, 0.0), (0.33, 0.0), (0.33, 0.22), (0.24, 0.34), (s, 0.34)], 16, closed=True)


# --------------------------------------------------------------------------- rockers


def rocker(L, lift_valve=0.0):
    """Rocker arm with its fulcrum, drawn around the pivot axis: +X toward the pushrod, -X toward the valve."""
    valve_arm, push_arm = L.valve_arm, L.pushrod_arm
    tip = L.valve_tip_z - L.fulcrum_z  # valve tip, below the pivot
    cup = L.cup_z - L.fulcrum_z  # top of the pushrod ball, above the pivot
    t = 0.09
    stations = [
        (-valve_arm - 0.20, 0.60, tip + 0.02, 0.16),
        (-valve_arm + 0.15, 0.66, tip, 0.30),
        (-0.62, 0.80, -0.46, 0.50),
        (0.0, 0.84, -0.46, 0.58),
        (push_arm * 0.52, 0.78, -0.46 + (cup + 0.46) * 0.55, 0.46),
        (push_arm, 0.62, cup, 0.24),
        (push_arm + 0.28, 0.50, cup + 0.04, 0.14),
    ]
    rings = []
    for x, w, zb, h in stations:
        rings.append(
            [
                (x, -w / 2.0, zb + h),
                (x, -w / 2.0, zb),
                (x, w / 2.0, zb),
                (x, w / 2.0, zb + h),
                (x, w / 2.0 - t, zb + h),
                (x, w / 2.0 - t, zb + t),
                (x, -w / 2.0 + t, zb + t),
                (x, -w / 2.0 + t, zb + h),
            ]
        )
    arm = Solid.loft(rings)
    arm.cut(Solid.block(-0.27, 0.27, -0.24, 0.24, -0.6, -0.2))  # slot for the fulcrum's stem
    if lift_valve:
        arm.rot("y", -math.degrees(lift_valve / valve_arm))
    # Fulcrum: a half-round that bears in the rocker's trough, with a stem down onto the guide.
    fulcrum = ycyl(0.36, -0.30, 0.30, segments=24).common(Solid.block(-0.4, 0.4, -0.31, 0.31, -0.4, 0.20))
    fulcrum.fuse(Solid.block(-0.22, 0.22, -0.20, 0.20, -L.fulcrum_stem, -0.2))
    fulcrum.cut(Solid.cyl(0.17, -1.0, 0.5, 12))
    return arm.join(fulcrum)


def fulcrum_guide(L):
    """Two-hole guide shared by the rockers of one cylinder, drawn around the point midway between them."""
    half = L.valve_pair / 2.0
    plate = zprism(obround(L.valve_pair, 0.42, 8, angle_deg=90.0), 0.0, L.guide_t)
    cuts = [Solid.cyl(0.17, -0.1, 0.2, 12).move(0.0, s * half, 0.0) for s in (-1.0, 1.0)]
    plate.cut(*cuts)
    for s in (-1.0, 1.0):
        for side in (-1.0, 1.0):
            plate.join(Solid.block(-0.30, 0.30, s * half + side * 0.445 - 0.025, s * half + side * 0.445 + 0.025, 0.0, 0.26))
    return plate


# --------------------------------------------------------------------------- covers


def valve_cover(L):
    width = L.cover_x1 - L.cover_x0
    length = L.cover_y1 - L.cover_y0
    cx = (L.cover_x0 + L.cover_x1) / 2.0
    cy = (L.cover_y0 + L.cover_y1) / 2.0
    h = L.cover_h
    wall = 0.05
    outer = Solid.rbox(width - 0.5, length - 0.5, h, 0.85, rt=0.55, steps=5, taper=0.10)
    flange = zprism(rrect(width, length, 1.05, 5), 0.0, wall)
    outer.fuse(flange)
    # Raised panel on the top, as on the factory stamping.
    panel = Solid.rbox(width - 2.6, length - 11.0, 0.07, 0.5, rt=0.05, steps=3).move(0.0, 0.0, h - 0.02)
    outer.fuse(panel)
    inner = Solid.rbox(width - 0.5 - 2 * wall, length - 0.5 - 2 * wall, h - wall + 0.1, 0.80, rt=0.50, steps=5, taper=0.10).move(0.0, 0.0, -0.1)
    cap_y = L.oil_cap_y - cy
    pcv_y = L.pcv_y - cy
    cuts = [inner, Solid.cyl(0.62, h - 0.5, h + 0.5, 24).move(0.0, cap_y, 0.0), Solid.cyl(0.40, h - 0.5, h + 0.5, 20).move(0.0, pcv_y, 0.0)]
    outer.cut(*cuts)
    outer.join(Solid.tube(0.70, 0.62, h - 0.1, h + 0.42, 24).move(0.0, cap_y, 0.0))  # filler neck
    return outer.move(cx, cy, L.cover_base)


def valve_cover_gasket(L):
    width = L.cover_x1 - L.cover_x0
    length = L.cover_y1 - L.cover_y0
    ring = zprism(rrect(width, length, 1.05, 5), L.head_top, L.cover_base)
    ring.cut(zprism(rrect(width - 0.72, length - 0.72, 0.70, 5), L.head_top - 0.1, L.cover_base + 0.1))
    return ring.move((L.cover_x0 + L.cover_x1) / 2.0, (L.cover_y0 + L.cover_y1) / 2.0, 0.0)


def oil_cap(L):
    """Twist-on breather cap with the nipple for the hose to the air cleaner."""
    cap = Solid.revolve([(0.74, 0.0), (0.98, 0.0), (1.0, 0.1), (1.0, 0.55), (0.88, 0.74), (0.0, 0.80)], 28)
    cuts = [Solid.block(0.93, 1.1, -0.06, 0.06, 0.08, 0.6).rot("z", 30.0 * i) for i in range(12)]
    cap.cut(*cuts)
    cap.join(cyl_between((0.0, 0.0, 0.45), (-1.45, 0.25, 0.45), 0.31, 14))
    return cap


def pcv_valve(L):
    grommet = Solid.revolve([(0.30, -0.12), (0.46, -0.12), (0.46, -0.02), (0.58, -0.02), (0.58, 0.14), (0.30, 0.14)], 20, closed=True)
    body = Solid.revolve([(0.0, -0.45), (0.24, -0.45), (0.30, -0.3), (0.30, 0.70), (0.36, 0.76), (0.36, 0.95), (0.22, 1.05), (0.22, 1.55), (0.0, 1.55)], 16)
    return grommet.join(body)


def pushrod_cover_frame(L):
    """Cover footprint on the block's left face: (y0, y1, z0, z1)."""
    return L.chamber_y0 - 0.40, L.chamber_y1 + 0.40, L.chamber_z0 - 0.30, L.chamber_z1 + 0.30


def pushrod_cover(L):
    y0, y1, z0, z1 = pushrod_cover_frame(L)
    length, height = y1 - y0, z1 - z0
    x = L.cover_face_x + 0.06
    plate = Solid.rbox(length, height, 0.05, 0.5, steps=4)
    emboss = Solid.rbox(length - 1.3, height - 1.5, 0.30, 0.45, rt=0.22, steps=4, taper=0.08).move(0.0, 0.0, 0.03)
    plate.fuse(emboss)
    hollow = Solid.rbox(length - 1.4, height - 1.6, 0.27, 0.40, rt=0.18, steps=4, taper=0.08).move(0.0, 0.0, -0.02)
    plate.cut(hollow)
    plate.rot("x", 90).rot("z", 90)  # length along Y, height along Z, thickness toward +X
    (bx0, _bx1), (by0, by1), (bz0, bz1) = plate.bounds()
    return plate.move(x - bx0, (y0 + y1) / 2.0 - (by0 + by1) / 2.0, z0 - bz0)


def pushrod_cover_gasket(L):
    y0, y1, z0, z1 = pushrod_cover_frame(L)
    length, height = y1 - y0, z1 - z0
    ring = Solid.rbox(length, height, 0.06, 0.5, steps=4)
    ring.cut(Solid.rbox(length - 0.9, height - 0.9, 0.3, 0.3, steps=4).move(0.0, 0.0, -0.1))
    ring.rot("x", 90).rot("z", 90)
    (bx0, _bx1), (by0, by1), (bz0, bz1) = ring.bounds()
    return ring.move(L.cover_face_x - bx0, (y0 + y1) / 2.0 - (by0 + by1) / 2.0, z0 - bz0)


# --------------------------------------------------------------------------- build


def build(b, L):
    # ---- eng.top, upper parts -------------------------------------------------
    cover_cx = (L.cover_x0 + L.cover_x1) / 2.0
    b.part("eng.top.oil_cap", oil_cap(L), at=(cover_cx, L.oil_cap_y, L.cover_top + 0.16))
    pcv_base = (cover_cx, L.pcv_y, L.cover_top + 0.05)
    b.part("eng.top.pcv_valve", pcv_valve(L), at=pcv_base)
    top_of_valve = Vector(pcv_base) + Vector((0.0, 0.0, 1.45))
    path = fillet_path(
        [top_of_valve, top_of_valve + Vector((0.0, 0.0, 0.45)), Vector((L.pcv_port.x, L.pcv_port.y, top_of_valve.z + 0.45)), L.pcv_port + Vector((0.0, 0.0, 0.25))],
        0.7,
        6,
    )
    b.part("eng.top.pcv_hose", Solid.pipe(path, 0.33, 12))
    b.part("eng.top.valve_cover", valve_cover(L))
    b.part("eng.top.valve_cover_gasket", valve_cover_gasket(L))

    # ---- rockers ------------------------------------------------------------------
    closed = rocker(L).mesh("rocker")
    size, length = DRAWN["rocker_bolt"]
    rocker_bolt = fasteners.bolt_mesh(size, length, head="flange")
    for number, (y, kind, cylinder) in enumerate(L.valves[1:], start=1):
        lift = L.valve_lift(kind, cylinder)
        shape = closed if lift < 1e-4 else rocker(L, lift)
        b.part(f"eng.top.rocker_{number}", shape, at=(L.fulcrum_x, y, L.fulcrum_z), origin=(0.0, 0.0, 0.0))
        b.fasteners(f"eng.top.rocker_{number}.bolt", f"Rocker arm {number} fulcrum bolt", rocker_bolt, [((L.fulcrum_x, y, L.fulcrum_z + 0.20), (0.0, 0.0, 1.0))])
    guide = fulcrum_guide(L).mesh("fulcrum_guide")
    for n in range(1, 7):
        b.part("eng.top.fulcrum_guide", guide, at=(L.fulcrum_x, L.cyl_y[n], L.pedestal_top), index=n)

    cover = pushrod_cover(L)
    x_out = cover.bounds()[0][1]
    _y0, _y1, z0, z1 = pushrod_cover_frame(L)
    size, length = DRAWN["pushrod_cover_screw"]
    b.part("eng.top.pushrod_cover", cover)
    b.fasteners(
        "eng.top.pushrod_cover.screw",
        "Pushrod cover screw and grommet",
        fasteners.bolt_mesh(size, length, head="washer", washer_od_in=0.62),
        [((x_out, L.cyl_y[n], (z0 + z1) / 2.0), (1.0, 0.0, 0.0)) for n in range(1, 7)],
    )
    b.part("eng.top.pushrod_cover_gasket", pushrod_cover_gasket(L))

    # ---- eng.head ---------------------------------------------------------------------
    b.part("eng.head.casting", head_casting(L), origin=(0.0, L.mid_y, L.head_z0 + 1.8), material=["paint_engine", "steel_machined"])
    size, length = DRAWN["head_bolt"]
    head_bolt = fasteners.bolt_mesh(size, length, head="flange")
    placements = [((-L.bolt_row, y, L.head_ledge), (0.0, 0.0, 1.0)) for y in L.head_bolt_y]
    placements += [((L.bolt_row, y, L.head_ledge), (0.0, 0.0, 1.0)) for y in L.head_bolt_y]
    b.fasteners("eng.head.casting.bolt", "Cylinder head bolt", head_bolt, placements)
    b.part("eng.head.gasket", head_gasket(L))

    spring_meshes = {}
    seal_mesh = stem_seal(L).mesh("valve_stem_seal")
    valve_meshes = {kind: valve(L, kind).mesh(f"{kind}_valve") for kind in ("intake", "exhaust")}
    counts = {"intake": 0, "exhaust": 0}
    for number, (y, kind, cylinder) in enumerate(L.valves[1:], start=1):
        lift = L.valve_lift(kind, cylinder)
        key = (kind, round(lift, 3))
        if key not in spring_meshes:
            spring_meshes[key] = spring_assembly(L, kind, lift).mesh(f"valve_spring_{kind}_{int(round(lift * 1000))}")
        b.part("eng.head.valve_spring", spring_meshes[key], at=(L.valve_x, y, L.spring_seat_z), index=number)
        b.part("eng.head.stem_seal", seal_mesh, at=(L.valve_x, y, L.spring_seat_z + 0.40), index=number)
        counts[kind] += 1
        b.part(f"eng.head.{kind}_valve", valve_meshes[kind], at=(L.valve_x, y, L.valve_seat_z - lift), index=counts[kind])
