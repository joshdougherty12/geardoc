"""Cylinder block: one casting with real bores, crankcase bays, main webs, cam tunnel and tappet bores."""

from mathutils import Vector

from f150.shapes import bolt_circle, cyl_between, xcyl, ycyl, yprism
from f150.solid import Solid, circle, fillet_polygon, lugs, rrect

# Corners of the flywheel housing flange on the rear face, (x, z). The shape is an
# estimate. No bolt hole is drawn in it and the ears below the pan rail are left
# off: the flywheel housing's bolt pattern has to be confirmed before the
# transmission is built.
REAR_FLANGE = [(3.55, 6.50), (-3.55, 6.50), (6.95, 1.30), (-6.95, 1.30)]
# The engine rear plate covers the same face and reaches down round the flywheel.
REAR_PLATE = REAR_FLANGE + [(5.95, -4.05), (-5.95, -4.05)]


def front_flange_outline(L, margin=0.0):
    """Outline (X, Z) of the timing gear housing: the block's front flange, the cover and its gasket share it."""
    cam_r = L.cam_gear_r + 0.62 + margin
    crank_r = L.crank_gear_r + 1.05 + margin
    return lugs(
        [
            (0.0, 0.0, crank_r),
            (L.cam_x, L.cam_z, cam_r),
            (-3.3, 0.0, 0.56 + margin),
            (3.3, 0.0, 0.56 + margin),
            (-2.3, 3.1, 0.5 + margin),
        ],
        0.5,
        steps=10,
    )


def front_lower_outline(L, margin=0.0):
    """The same housing below the pan rail: round the crankshaft, with an ear at each rail. The oil pan seals against it."""
    return lugs([(0.0, 0.0, L.crank_gear_r + 1.05 + margin), (-3.3, 0.0, 0.56 + margin), (3.3, 0.0, 0.56 + margin)], 0.5, steps=10)


def gear_housing(L, y0, y1, margin=0.0):
    """Solid in the shape of the timing gear housing between two Y stations."""
    upper = yprism(front_flange_outline(L, margin), y0, y1)
    upper.common(Solid.block(-12.0, 12.0, y0 - 1.0, y1 + 1.0, L.rail_z, 20.0))
    lower = yprism(front_lower_outline(L, margin), y0, y1)
    lower.common(Solid.block(-12.0, 12.0, y0 - 1.0, y1 + 1.0, -20.0, L.rail_z + 0.01))
    return upper.fuse(lower)


def section(L):
    """Block cross-section (X, Z), seen from the front."""
    points = [
        (L.block_right_top, L.deck),
        (L.block_left_top, L.deck),
        (L.block_left_top, 9.38),
        (L.cover_face_x, 9.38),
        (L.cover_face_x, 4.95),
        (4.80, 4.30),
        (4.80, 2.20),
        (L.case_half, 1.20),
        (L.case_half, L.rail_z),
        (-L.case_half, L.rail_z),
        (-L.case_half, 3.30),
        (L.block_right_top, 5.90),
    ]
    radii = [0.0, 0.0, 0.08, 0.0, 0.25, 0.45, 0.6, 0.5, 0.0, 0.0, 0.7, 0.9]
    return fillet_polygon(points, radii, steps=4)


def bay_outline(L):
    """One crankcase bay (X, Z): room for a rod and its counterweights to swing."""
    points = [(-L.case_inner, -0.2), (-L.case_inner, 1.9), (-2.9, 3.45), (3.0, 3.45), (L.case_inner, 1.9), (L.case_inner, -0.2)]
    return fillet_polygon(points, [0.0, 0.5, 0.7, 0.5, 0.5, 0.0], steps=4)


def build(b, L):
    body = yprism(section(L), L.front, L.rear)

    # ---- things cast onto the outside --------------------------------------
    extras = []
    # Timing gear housing flange on the front face.
    # (Below the pan rail the gear housing belongs to the front cover alone, and the pan seals against that.)
    flange = yprism(front_flange_outline(L), L.front, L.front + 0.55)
    extras.append(flange.common(Solid.block(-12.0, 12.0, L.front - 1.0, L.front + 1.0, L.rail_z, 20.0)))
    # Flywheel housing flange on the rear face, above the pan rail (the rear main cap and the pan close the face below it).
    flange = lugs([(x, z, 0.72) for x, z in REAR_FLANGE] + [(0.0, 7.6, 2.2)], 0.72, steps=8)
    extras.append(yprism(flange, L.rear - 0.62, L.rear))
    # Distributor boss on the left side.
    extras.append(cyl_between(L.dist_on_cam - L.dist_axis * 0.4, L.dist_seat, 1.02, 24))
    extras.append(cyl_between(L.dist_clamp_bolt - L.dist_axis * 0.95, L.dist_clamp_bolt, 0.34, 14))  # lug for the hold-down bolt
    # Fuel pump pad on the left side, at the camshaft eccentric.
    pump_y = L.fuel_pump_y
    extras.append(Solid.block(4.4, 4.98, pump_y - 1.75, pump_y + 1.75, L.cam_z - 1.45, L.cam_z + 1.0, chamfer=0.1))
    # Oil filter boss, low on the left toward the rear.
    extras.append(cyl_between((3.6, L.cyl_y[5], 1.75), (5.05, L.cyl_y[5], 1.45), 1.55, 28))
    # Front mount pads, both sides.
    for side in (1.0, -1.0):
        extras.append(Solid.block(side * 4.25, side * 4.92, L.mount_y - 1.7, L.mount_y + 1.7, 0.45, 3.35, chamfer=0.08))
    # Dipstick tube boss.
    extras.append(cyl_between((4.2, L.cyl_y[4] + 1.2, 0.9), (4.95, L.cyl_y[4] + 1.2, 1.55), 0.42, 16))
    # Water pump mounting face, a raised pad on the front.
    extras.append(ycyl(L.wp_pad_r, L.front - 0.12, L.front + 0.3, L.wp_x, L.wp_z, 32))
    body.fuse(*extras)

    # ---- everything machined or cored out ------------------------------------
    cuts = []
    r = L.bore / 2.0
    for n in range(1, 7):
        cuts.append(Solid.cyl(r, 3.05, L.deck + 0.3, 48).move(0.0, L.cyl_y[n], 0.0))
        y0 = L.main_y[n] + L.main_w[n] / 2.0
        y1 = L.main_y[n + 1] - L.main_w[n + 1] / 2.0
        cuts.append(yprism(bay_outline(L), y0, y1))
    # Main bearing bore (the saddles) and the camshaft tunnel.
    cuts.append(ycyl(L.main_d / 2.0 + 0.085, L.front - 1.0, L.rear + 1.0, segments=40))
    cuts.append(ycyl(L.cam_d / 2.0 + 0.06, L.front - 1.0, L.rear - 0.02, L.cam_x, L.cam_z, 40))
    cuts.append(ycyl(L.cam_d / 2.0 + 0.11, L.rear - 0.22, L.rear + 0.2, L.cam_x, L.cam_z, 40))  # rear plug counterbore
    # Rear main seal counterbore.
    cuts.append(ycyl(2.26, L.rear - 0.50, L.rear + 0.2, segments=40))
    # Pushrod chamber, open to the left under its cover.
    chamber = Solid.rbox(L.chamber_y1 - L.chamber_y0, L.chamber_z1 - L.chamber_z0, 2.4, 0.45, steps=3)
    chamber.rot("x", 90).rot("z", 90)  # length along Y, height along Z, depth along X
    (cx0, cx1), (cy0, cy1), (cz0, cz1) = chamber.bounds()
    chamber.move(2.55 - cx0, (L.chamber_y0 + L.chamber_y1) / 2.0 - (cy0 + cy1) / 2.0, L.chamber_z0 - cz0)
    cuts.append(chamber)
    # Tappet bores and the pushrod passages up through the deck.
    for y, _kind, _cyl in L.valves[1:]:
        cuts.append(cyl_between(L.pushrod_point(0.3, y), L.pushrod_point(2.2, y), L.tappet_d / 2.0 + 0.002, 20))
        cuts.append(cyl_between(L.pushrod_point(5.3, y), L.pushrod_point(6.7, y), 0.30, 14))
    # Head bolt holes.
    for y in L.head_bolt_y:
        for x in (-L.bolt_row, L.bolt_row):
            cuts.append(Solid.cyl(0.215, L.deck - 1.25, L.deck + 0.2, 14).move(x, y, 0.0))
    # Coolant passages in the deck, manifold side.
    for n in range(1, 7):
        for dy in (-1.15, 1.15):
            cuts.append(Solid.cyl(0.21, L.deck - 0.45, L.deck + 0.2, 12).move(-2.82, L.cyl_y[n] + dy, 0.0))
    # Distributor bore, right through to the oil pump.
    cuts.append(cyl_between(L.dist_on_cam - L.dist_axis * 0.85, L.dist_seat + L.dist_axis * 0.3, 0.56, 20))
    cuts.append(cyl_between(L.pump_drive - L.dist_axis * 0.6, L.dist_on_cam, 0.30, 14))
    cuts.append(cyl_between(L.dist_clamp_bolt - L.dist_axis * 0.80, L.dist_clamp_bolt + L.dist_axis * 0.1, 0.135, 10))
    # Water pump opening into the front of the water jacket, and the pump and oil pump bolt holes.
    cuts.append(ycyl(1.05, L.front - 0.5, L.front + 0.9, L.wp_x, L.wp_z, 28))
    for dx, dz in L.wp_bolts:
        cuts.append(ycyl(0.135, L.front - 0.5, L.front + 0.8, L.wp_x + dx, L.wp_z + dz, 10))
    for x, z in L.thrust_screws:
        cuts.append(ycyl(0.135, L.front - 0.5, L.front + 0.85, x, z, 10))
    # Fuel pump lever opening.
    cuts.append(Solid.block(3.9, 5.2, pump_y - 0.55, pump_y + 0.55, L.cam_z - 0.75, L.cam_z + 0.35))
    # Oil filter insert hole, dipstick hole.
    cuts.append(cyl_between((4.2, L.cyl_y[5], 1.625), (5.3, L.cyl_y[5], 1.397), 0.34, 14))
    cuts.append(cyl_between((4.2, L.cyl_y[4] + 1.2, 0.9), (5.2, L.cyl_y[4] + 1.2, 1.767), 0.2, 12))
    # Core plug recesses along the manifold side.
    for n in (1, 3, 5):
        y = (L.cyl_y[n] + L.cyl_y[n + 1]) / 2.0
        cuts.append(xcyl(0.80, L.block_right_top - 0.3, L.block_right_top - 0.06, y, 7.6, 28))
    body.cut(*cuts)

    # Oil pump bolt bosses on the crankcase wall, one each side of the No. 4 web (added after the bays are cored).
    bosses = [Solid.block(3.42, 3.90, L.dist_y + s * 0.52, L.dist_y + s * 1.12, 0.0, 0.85) for s in (-1.0, 1.0)]
    body.fuse(*bosses)
    body.cut(*[Solid.cyl(0.135, -0.1, 0.7, 10).move(L.pump_bolt_x, L.dist_y + s * L.pump_bolt_dy, 0.0) for s in (-1.0, 1.0)])

    # Core plugs sit in those recesses: drawn with the block, as bright discs.
    plugs = None
    for n in (1, 3, 5):
        y = (L.cyl_y[n] + L.cyl_y[n + 1]) / 2.0
        plug = Solid.revolve([(0.0, 0.0), (0.62, 0.0), (0.74, 0.07), (0.78, 0.2), (0.0, 0.2)], 28)
        plug.aim((-1.0, 0.0, 0.0), (L.block_right_top - 0.27, y, 7.6))
        plugs = plug if plugs is None else plugs.join(plug)
    body.join(plugs, material=1)

    b.part("eng.block", body, origin=(0.0, L.mid_y, 5.0), material=["paint_engine", "steel_stamped"])
