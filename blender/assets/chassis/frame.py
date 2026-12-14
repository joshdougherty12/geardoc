"""The ladder frame: two side rails, five crossmembers, the front lower bar and the two engine support brackets.

Ford's parts drawing of this frame covers four wheelbases and carries no
dimensions: it gives the order and the shape of the pieces, which is what is
drawn here. Where each piece stands, and every size, is an estimate set in
``layout.py`` and ``common/truck.py``. The brackets that are riveted to the
rails for the body mounts are drawn as part of the rails.
"""

from f150.shapes import xcyl, xprism, ycyl, yprism, zprism
from f150.solid import Solid, obround

from ..drivetrain.parts import band2d
from ..front_axle import arms as axle_arms

SHEET = 0.19  # stamped crossmembers and brackets
PAD_T = 0.48  # engine support bracket pad: the mount's stud nut seats this far under the mount's base plate


# --------------------------------------------------------------------------- rails


def rail_stations(L):
    """Stations to loft the rail through: close together where it bends."""
    T = L.truck
    y0, y1 = L.frame_y
    stations = [y0]
    for a, b in (T.drop_y, T.kick_y):
        stations.append(a - 0.01)
        steps = 14
        stations += [a + (b - a) * i / steps for i in range(steps + 1)]
    stations.append(y1)
    return sorted(set(stations))


def channel(L, y):
    """The rail's section at station ``y``: a channel, open toward the middle of the truck."""
    xo, xi, zb, zt = L.rail(y)
    t = L.rail_t
    return [(xo, y, zb), (xo, y, zt), (xi, y, zt), (xi, y, zt - t), (xo - t, y, zt - t), (xo - t, y, zb + t), (xi, y, zb + t), (xi, y, zb)]


def body_mount_points(L):
    """Where the body's six mount bolts come down, on the left: radiator support, front of cab, rear of cab."""
    xo, _xi, _zb, zt = L.rail(L.support_mount_y)
    support = (xo + 1.9, L.support_mount_y, zt - 0.6)
    xo, _xi, _zb, zt = L.rail(L.cab_mount_y[0])
    front = (xo + 2.2, L.cab_mount_y[0], zt - 0.5)
    xo, xi, _zb, zt = L.rail(L.cab_mount_y[1])
    rear = ((xo + xi) / 2.0, L.cab_mount_y[1], zt + SHEET)
    return {"support": support, "cab_front": front, "cab_rear": rear}


def rail(L, side):
    """One side rail, drawn for the left and mirrored for the right."""
    y0, y1 = L.frame_y
    solid = Solid.loft([channel(L, y) for y in rail_stations(L)])

    # Closed ends: the front plate takes the two bumper bolts, one above the other.
    xo, xi, zb, zt = L.rail(y0)
    front = Solid.block(xi, xo, y0 - 0.18, y0 + 0.02, zb, zt)
    zc = (zb + zt) / 2.0
    front.cut(*[ycyl(0.27, y0 - 0.4, y0 + 0.3, (xo + xi) / 2.0, zc + dz, 12) for dz in L.bumper_bolt_dz])
    xo, xi, zb, zt = L.rail(y1)
    rear = Solid.block(xi, xo, y1 - 0.02, y1 + 0.16, zb, zt)
    solid.join(front, rear)

    # Brackets riveted to the outer face for the radiator support and the front of the cab:
    # a pad that stands out from the rail on two gussets.
    mounts = body_mount_points(L)
    for key, reach, drop in (("support", 3.3, 3.4), ("cab_front", 3.8, 3.6)):
        px, py, pz = mounts[key]
        xo, _xi, _zb, _zt = L.rail(py)
        pad = Solid.block(xo, xo + reach, py - 1.6, py + 1.6, pz - SHEET, pz, chamfer=0.03)
        pad.cut(Solid.cyl(0.33, pz - 0.5, pz + 0.3, 14).move(px, py, 0.0))
        back = Solid.block(xo, xo + SHEET, py - 1.6, py + 1.6, pz - drop, pz)
        solid.join(pad, back)
        for y in (py - 1.6, py + 1.6 - SHEET):
            solid.join(yprism([(xo, pz - drop), (xo + reach, pz - SHEET), (xo, pz - SHEET)], y, y + SHEET))

    # Hole in the web for the front brake hose's end fitting, which the steel line screws into from inside.
    e = L.faxle(L.FA.side("lh").p(*L.FA.hose_end))
    xo, _xi, _zb, _zt = L.rail(e[1])
    solid.cut(xcyl(0.3, xo - SHEET - 0.3, xo + 0.3, e[1], e[2], 14))

    if side == "lh":
        # Sleeves through the left rail for the steering gear's bolts.
        for y, z in L.gear_bolts:
            xo, xi, _zb, _zt = L.rail(y)
            solid.join(xcyl(0.42, xi, xo + 0.06, y, z, 14))
        solid.cut(*[xcyl(0.24, L.rail(y)[1] - 0.2, L.rail(y)[0] + 0.3, y, z, 10) for y, z in L.gear_bolts])
    else:
        solid.mirror("x")
    return solid


# --------------------------------------------------------------------------- crossmembers


def front_bar(L):
    """Flat bar under the two front frame horns, cranked up at each end to meet the rails."""
    y0, y1 = L.front_bar_y
    xo, xi, zb, _zt = L.rail(y0)
    drop = 1.3
    xa = (xo + xi) / 2.0 + 0.7
    path = [(-xa, zb - 0.15), (-xi + 0.5, zb - 0.15), (-xi + 2.6, zb - drop), (xi - 2.6, zb - drop), (xi - 0.5, zb - 0.15), (xa, zb - 0.15)]
    return yprism(band2d(path, 0.3), y0, y1)


def hat(points, depth, y0, y1):
    """A stamped channel, open underneath: its top skin follows ``points`` (x, z of the top face), its walls hang ``depth``."""
    outer = band2d([(x, z - depth / 2.0) for x, z in points], depth)
    inside = depth + 1.0
    inner = band2d([(x, z - SHEET - inside / 2.0) for x, z in points], inside)
    return yprism(outer, y0, y1).cut(yprism(inner, y0 + SHEET, y1 - SHEET))


def crossmember_1(L):
    """Deep front crossmember: a tower up each rail's inner side, a low centre under the engine's oil pan.

    Its left half stays high to pass over the front axle's differential. The
    left axle arm's pivot bracket hangs from the front of it; the right arm's
    bracket (a part of the axle) bolts against its rear face and up under the
    tongue that runs back from it.
    """
    y0, y1 = L.xm1_y
    xo, xi, zb, zt = L.rail(0.0)
    xw = xo - L.rail_t  # the towers stand against the inside of the rails' webs
    top, low = L.xm1_top, L.xm1_bottom
    left_low, left_top = L.xm1_left
    inside = zb + L.rail_t + 0.2  # underside of a tower where it sits in the rail
    crown = zt - L.rail_t - 0.4
    upper = [(-xw, crown), (-13.2, crown), (-10.6, top), (2.6, top), (3.8, left_top), (11.2, left_top), (13.2, crown), (xw, crown)]
    lower = [(xw, inside), (15.0, inside), (13.8, left_low), (6.6, left_low), (4.4, low), (-12.2, low), (-15.0, inside), (-xw, inside)]
    solid = yprism(upper + lower, y0, y1)
    # stamped: hollow from underneath, the skin and the two walls left standing
    cavity = [(x, z - SHEET) for x, z in upper] + [(x, z - 4.0) for x, z in lower]
    solid.cut(yprism(cavity, y0 + SHEET, y1 - SHEET))
    # the oval slot in the centre's top face
    solid.cut(zprism(obround(3.2, 0.7, 6, centre=(-4.6, (y0 + y1) / 2.0)), top - 0.5, top + 0.2))

    # tongue over the right pivot bracket's top plate; that bracket's two vertical bolts go down through both
    px, py, pz = L.pivot_rh
    wy0, wy1 = axle_arms.bracket_walls(L.FA, L.FA.pivot_rh)
    wall = L.FA.bracket_wall
    tab_top = pz + axle_arms.PIVOT_BRACKET_TOP
    tongue = Solid.block(px - 2.15, px + 2.15, y1 - 0.1, wy1 + axle_arms.REAR_TAB, tab_top, tab_top + axle_arms.TONGUE_T)
    # ... notched where the bracket's front wall stands up against the crossmember's rear face
    cuts = [Solid.block(px - 1.68, px + 1.68, y1 - 0.2, wy0 + wall + 0.06, tab_top - 0.1, tab_top + 0.5)]
    cuts += [Solid.cyl(0.27, tab_top - 0.2, tab_top + 0.5, 12).move(x, wy1 + axle_arms.REAR_BOLT, 0.0) for x in axle_arms.bolt_x(L.FA)]
    tongue.cut(*cuts)
    # the two forward bolts of that bracket thread into the rear wall
    bolt_z = pz + axle_arms.PIVOT_BRACKET_TOP + 0.8
    solid.cut(*[ycyl(0.27, y1 - 0.5, y1 + 0.2, L.truck.place("dana44_ttb", (x, 0.0, 0.0)).x, bolt_z, 12) for x in axle_arms.bolt_x(L.FA)])

    # the left axle arm's pivot bracket: two walls astride the arm's eye, hung from the crossmember's front
    lx, ly, lz = L.pivot_lh
    w0, w1 = axle_arms.bracket_walls(L.FA, L.FA.pivot_lh)
    half = 1.6
    walls = Solid.block(lx - half, lx + half, w0, w0 + wall, lz - 1.0, low + 1.2, chamfer=0.04)
    walls.join(
        Solid.block(lx - half, lx + half, w1 - wall, w1, lz - 1.0, low + 0.9, chamfer=0.04),
        Solid.block(lx - half, lx + half, w0, y0 + 0.1, low + 0.95, low + 1.2),
        # gussets
        Solid.block(lx - half, lx - half + 0.2, w0, w1, low - 0.3, low + 1.2),
        Solid.block(lx + half - 0.2, lx + half, w0, w1, low - 0.3, low + 1.2),
    )
    walls.cut(ycyl(0.33, w0 - 0.2, w1 + 0.2, lx, lz, 16))
    return solid.join(tongue, walls)


def top_hat(L, y0, y1, depth, centre=None, holes=0):
    """A crossmember that lies on the rails' top flanges and hangs between them.

    ``centre`` raises the middle: ``(x0, x1, rise)``.
    """
    ym = (y0 + y1) / 2.0
    xo, xi, _zb, zt = L.rail(ym)
    top = zt + SHEET
    reach = xi - 0.12  # the body stops just short of the flanges
    points = [(-reach, top), (reach, top)]
    if centre is not None:
        x0, x1, rise = centre
        points = [(-reach, top), (x0 - 1.8, top), (x0, top + rise), (x1, top + rise), (x1 + 1.8, top), (reach, top)]
    body = hat(points, depth, y0, y1)
    # a foot on each rail's top flange, spreading fore and aft
    for sx in (-1.0, 1.0):
        outline = [(sx * (reach - 0.4), y0), (sx * (xo - 0.25), y0 - 1.4), (sx * (xo - 0.25), y1 + 1.4), (sx * (reach - 0.4), y1)]
        body.join(zprism(outline if sx > 0 else outline[::-1], zt, top))
    if holes:
        level = top + (centre[2] if centre is not None else 0.0)
        span = reach - 3.0
        body.cut(*[Solid.cyl(0.45, level - 0.35, level + 0.2, 12).move(-span + 2.0 * span * i / (holes - 1), ym, 0.0) for i in range(holes)])
    return body


def crossmember_2(L):
    """Under the rear of the cab: a channel with its centre raised over the driveshaft."""
    y0, y1 = L.xm2_y
    solid = top_hat(L, y0, y1, 2.8, centre=(-7.5, 3.5, 1.15))
    # the small bracket on its centre, with two tabs and a square hole
    _xo, _xi, _zb, zt = L.rail((y0 + y1) / 2.0)
    z = zt + SHEET + 1.15 - 2.8
    tab = Solid.block(-3.0, -1.0, y1 - 0.1, y1 + 1.1, z, z + SHEET)
    tab.cut(Solid.block(-2.35, -1.65, y1 + 0.35, y1 + 0.85, z - 0.2, z + 0.4))
    tab.join(Solid.block(-3.0, -2.8, y1 - 0.1, y1 + 1.1, z - 0.7, z), Solid.block(-1.2, -1.0, y1 - 0.1, y1 + 1.1, z - 0.7, z))
    return solid.join(tab)


def crossmember_3(L):
    """Ahead of the rear axle: a wide flat member with a row of holes, and the tab that holds the rear brake hose."""
    y0, y1 = L.xm3_y
    solid = top_hat(L, y0, y1, 2.9, holes=10)
    hx, hy, hz = L.rear_hose_end
    _xo, _xi, _zb, zt = L.rail((y0 + y1) / 2.0)
    tab = Solid.block(hx - 0.9, hx + 0.9, y1 - SHEET, y1, hz - 0.9, zt + SHEET - 2.8)
    foot = Solid.block(hx - 0.9, hx + 0.9, hy - 0.6, y1, hz - 0.9, hz - 0.9 + SHEET)  # the hose's end fitting stands up through it
    foot.cut(Solid.cyl(0.36, hz - 1.2, hz - 0.4, 12).move(hx, hy, 0.0))
    return solid.join(tab, foot)


def crossmember_4(L):
    """The aft fuel tank's support, behind the rear axle."""
    return top_hat(L, *L.xm4_y, 2.6)


def crossmember_5(L):
    """Between the rail ends: a channel whose top face has two square holes with raised tabs."""
    y0, y1 = L.xm5_y
    solid = top_hat(L, y0, y1, 3.0)
    ym = (y0 + y1) / 2.0
    _xo, _xi, _zb, zt = L.rail(ym)
    top = zt + SHEET
    solid.cut(*[Solid.block(sx * 9.0 - 0.6, sx * 9.0 + 0.6, ym - 0.6, ym + 0.6, top - 0.35, top + 0.2) for sx in (-1.0, 1.0)])
    for sx in (-1.0, 1.0):
        solid.join(Solid.block(sx * 9.0 - 0.6, sx * 9.0 + 0.6, ym + 0.6, ym + 0.6 + SHEET, top - 0.05, top + 0.5))
    return solid


# --------------------------------------------------------------------------- engine support brackets


def engine_bracket(L, side):
    """Bracket from the front crossmember's rear face back and up to an engine mount's stud.

    The pad lies in the engine's own tilted plane, so the mount's base plate
    sits flat on it and the stud's nut seats under it.
    """
    T = L.truck
    E = L.E
    s = 1.0 if side == "lh" else -1.0
    seat = L.mount_seat[side]
    y1 = L.xm1_y[1]
    reach = seat.y + 1.55
    x0, x1 = seat.x - 1.15, seat.x + 1.15
    foot_z = L.xm1_top - 1.3 if side == "rh" else L.xm1_top + 0.1  # the left one lies on the crossmember's rising shoulder
    back = Solid.block(x0, x1, y1, y1 + SHEET, foot_z, seat.z + 0.6)
    body = back.fuse(
        xprism([(y1, foot_z), (reach, seat.z + 0.6), (y1, seat.z + 0.6)], x0, x0 + SHEET),
        xprism([(y1, foot_z), (reach, seat.z + 0.6), (y1, seat.z + 0.6)], x1 - SHEET, x1),
    )
    # trim everything to the underside of the pad, in the engine's frame
    above = Solid.block(-40.0, 40.0, -60.0, 20.0, -1.57 - PAD_T, 30.0).transform(T.matrix("300_i6"))
    body.cut(above)
    pad = Solid.block(s * 6.8 - 1.15, s * 6.8 + 1.15, E.mount_y - 1.9, E.mount_y + 1.55, -1.57 - PAD_T, -1.57, chamfer=0.03)
    pad.cut(Solid.cyl(0.28, -3.0, -1.0, 14).move(s * 6.8, E.mount_y, 0.0))
    return body.join(pad.transform(T.matrix("300_i6")))


# --------------------------------------------------------------------------- build


def build(b, L):
    b.assembly("chassis")
    b.part("chassis.rail_lh", rail(L, "lh"))
    b.part("chassis.rail_rh", rail(L, "rh"))
    b.part("chassis.front_bar", front_bar(L))
    b.part("chassis.crossmember_1", crossmember_1(L))
    b.part("chassis.crossmember_2", crossmember_2(L))
    b.part("chassis.crossmember_3", crossmember_3(L))
    b.part("chassis.crossmember_4", crossmember_4(L))
    b.part("chassis.crossmember_5", crossmember_5(L))
    b.part("chassis.engine_bracket_lh", engine_bracket(L, "lh"))
    b.part("chassis.engine_bracket_rh", engine_bracket(L, "rh"))
