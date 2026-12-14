"""Axle housing, rear cover, filler plug, brake junction block and hose."""

import math

from f150 import fasteners
from f150.shapes import cyl_between, xcyl, xprism, xtube, ycyl, yprism, yrevolve
from f150.solid import Solid, fillet_path, rrect

from ..common import kit

COVER_W, COVER_H, COVER_R = 10.6, 10.3, 3.4
COVER_T = 0.11
FLANGE_T = 0.5
BRAKE_TUBE_YZ = (1.3, 1.3)  # where the brake tubes run along the axle tubes

# Thread sizes the sources do not print, drawn at these sizes (see docs/VEHICLE_SPEC.md).
DRAWN = {
    "fill_plug_drive": "square_socket",
}


def cover_centre_x(L):
    return L.diff_x + 0.45


def _outline(L, inset=0.0):
    """Cover outline in (X, Z), shrunk by ``inset`` all round."""
    return rrect(COVER_W - 2.0 * inset, COVER_H - 2.0 * inset, max(COVER_R - inset, 0.35), 6, (cover_centre_x(L), 0.0))


def cover_bolt_points(L, count=10, inset=0.36):
    """Points (x, z) equally spaced along the bolt line, straddling the vertical centre line, clockwise from the top seen from the rear."""
    w, h, r = COVER_W / 2.0 - inset, COVER_H / 2.0 - inset, COVER_R - inset
    # Walk the rounded rectangle from the top centre. Seen from the rear (+Y looking forward) +X is to the left,
    # so clockwise from the top starts toward -X.
    path = []
    steps = 16

    def corner(cx, cz, a0):
        for k in range(steps + 1):
            a = math.radians(a0 + 90.0 * k / steps)
            path.append((cx + r * math.cos(a), cz + r * math.sin(a)))

    path.append((0.0, h))
    corner(-(w - r), h - r, 90.0)
    corner(-(w - r), -(h - r), 180.0)
    corner(w - r, -(h - r), 270.0)
    corner(w - r, h - r, 0.0)
    path.append((0.0, h))
    lengths = [0.0]
    for a, b in zip(path, path[1:]):
        lengths.append(lengths[-1] + math.dist(a, b))
    total = lengths[-1]
    points = []
    for i in range(count):
        target = total * (i + 0.5) / count
        for k in range(1, len(path)):
            if lengths[k] >= target:
                t = (target - lengths[k - 1]) / max(lengths[k] - lengths[k - 1], 1e-9)
                x = path[k - 1][0] + (path[k][0] - path[k - 1][0]) * t
                z = path[k - 1][1] + (path[k][1] - path[k - 1][1]) * t
                points.append((cover_centre_x(L) + x, z))
                break
    return points


def fill_plug_seat(L):
    """Where the filler plug's bearing face sits and which way it comes out."""
    x, z = L.diff_x + 2.9, 0.55
    y = -math.sqrt(5.36**2 - z * z) - 0.28
    direction = (0.0, y, z)
    n = math.hypot(y, z)
    return (x, y, z), (0.0, y / n, z / n)


def housing(L):
    dx, pz = L.diff_x, L.pinion_z
    profile = [(2.2, -7.6), (2.45, -6.3), (4.2, -5.0), (5.3, -3.4), (L.body_r, 0.0), (5.3, 3.6), (4.2, 5.4), (2.45, 6.6), (2.2, 7.8)]
    body = Solid.revolve(profile, 48).rot("y", 90).move(dx, 0.0, 0.0)
    nose = yrevolve([(3.3, -1.5), (3.2, -5.0), (2.5, -6.0), (2.15, -8.5), (1.85, L.nose_front_y)], dx, pz, 40)
    seat, out = fill_plug_seat(L)
    boss = cyl_between((seat[0] - out[0] * 0.9, seat[1] - out[1] * 0.9, seat[2] - out[2] * 0.9), seat, 0.62, 20)
    # Cast gussets between the pinion nose and the tube sockets, at the pinion's height.
    ribs = []
    for sx in (-1.0, 1.0):
        ribs.append(Solid.prism([(sx * 1.9, -8.3), (sx * 6.7, -2.2), (sx * 6.7, -0.3), (sx * 1.9, -2.5)], pz - 0.22, pz + 0.22).move(dx, 0.0, 0.0))
    body.fuse(nose, boss, *ribs)
    body.cut(Solid.block(-20.0, 20.0, L.face_y, 12.0, -12.0, 12.0))
    body.fuse(yprism(_outline(L), L.face_y - FLANGE_T, L.face_y))

    cavity = Solid.revolve([(0.0, -2.8), (4.2, -2.8), (L.cavity_r, -1.6), (L.cavity_r, 2.9), (4.3, 3.6), (0.0, 3.6)], 40).rot("y", 90).move(dx, 0.0, 0.0)
    cup_r = L.side_bearing["od"] / 2.0
    lh, rh = L.side_bearing_x["lh"], L.side_bearing_x["rh"]
    half = L.side_bearing["w"] / 2.0
    pocket_x = (dx + rh - half - L.shim_t - 0.03, dx + lh + half + L.shim_t + 0.03)
    cuts = [
        cavity,
        # the rear half of each bearing seat is in its cap
        Solid.block(pocket_x[0], pocket_x[1], 0.0, L.face_y + 0.2, -2.62, 2.62),
        xcyl(cup_r, pocket_x[0], pocket_x[1], segments=40),
        xcyl(1.375, dx - 9.0, dx + 9.0, segments=32),
        # drive pinion: head clearance, rear cup, passage, front cup, seal
        ycyl(1.98, -4.5, 0.5, dx, pz, 36),
        ycyl(L.rear_bearing["od"] / 2.0, -5.5, -4.4, dx, pz, 36),
        ycyl(1.30, -7.7, -5.4, dx, pz, 32),
        ycyl(L.front_bearing["od"] / 2.0, -8.56, -7.55, dx, pz, 32),
        ycyl(1.47, L.nose_front_y - 0.1, -8.5, dx, pz, 32),
        cyl_between((seat[0] - out[0] * 2.0, seat[1] - out[1] * 2.0, seat[2] - out[2] * 2.0), (seat[0] + out[0] * 0.1, seat[1] + out[1] * 0.1, seat[2] + out[2] * 0.1), 0.40, 16),
    ]
    # threaded holes: cover bolts, bearing cap bolts
    for x, z in cover_bolt_points(L):
        cuts.append(ycyl(0.14, L.face_y - 0.7, L.face_y + 0.1, x, z, 10))
    for bx in (dx + lh, dx + rh):
        for z in (-L.cap_bolt_z, L.cap_bolt_z):
            cuts.append(ycyl(0.22, -1.6, 0.1, bx, z, 12))
    # the vent fitting's hole in the left tube socket
    body.cut(*cuts)

    # Tubes, their end forgings and brake flanges, spring seats and shock brackets.
    for side in ("lh", "rh"):
        s = 1.0 if side == "lh" else -1.0
        inner = dx + s * 7.0
        hf = s * L.hf_x
        tube = xtube(L.tube_r, L.tube_bore / 2.0, inner, hf - s * 2.0, segments=40)
        if side == "lh":
            tube.cut(Solid.cyl(0.19, 1.0, 3.0, 12).move(junction_x(L), 0.0, 0.0))  # the vent fitting's hole
        body.join(tube)
        bearing_r = max(L.wheel_bearing["od"], L.axle_seal["od"]) / 2.0
        body.join(xtube(L.tube_r + 0.12, bearing_r, hf - s * 2.3, hf - s * 0.3, segments=40, chamfer=0.05))
        by, bz = L.bp_bolt
        plate = xprism(rrect(2.0 * by + 1.25, 2.0 * bz + 1.25, 0.75, 5), min(hf - s * 0.40, hf), max(hf - s * 0.40, hf))
        plate.cut(xcyl(bearing_r + 0.02, -40.0, 40.0, segments=32))
        body.join(plate)
        for y in (-by, by):
            for z in (-bz, bz):
                x0, x1 = hf - s * 0.52, hf + s * 0.78
                body.join(xcyl(0.1875, min(x0, x1), max(x0, x1), y, z, 12))
                x2, x3 = hf - s * 0.60, hf - s * 0.40
                body.join(xcyl(0.36, min(x2, x3), max(x2, x3), y, z, 12))
        # spring seat
        sx = s * L.spring_x
        seat_block = Solid.block(sx - 1.6, sx + 1.6, -2.7, 2.7, 0.55, L.perch_top, chamfer=0.06)
        seat_block.cut(
            xcyl(L.tube_r - 0.02, sx - 3.0, sx + 3.0, segments=32),
            Solid.cyl(0.36, 0.0, 4.0, 14).move(sx, 0.0, 0.0),
            # the brake tube passes through the seat
            xcyl(0.24, sx - 3.0, sx + 3.0, BRAKE_TUBE_YZ[0], BRAKE_TUBE_YZ[1], 10),
        )
        body.join(seat_block)
        # shock lower bracket: two ears hanging ahead of the tube
        px, py, pzz = shock_lower(L, side)
        for off in (-0.82, 0.68):
            ear = xprism([(-1.5, 1.3), (py - 0.75, pzz + 0.5), (py - 0.75, pzz - 0.75), (py + 0.2, pzz - 0.75), (-0.2, -1.5), (-0.2, 1.3)], px + off, px + off + 0.14)
            ear.cut(xcyl(0.26, px - 2.0, px + 2.0, py, pzz, 12))
            body.join(ear)
    return body


def junction_x(L):
    """The junction block sits on the left axle tube, just outboard of the centre casting."""
    return L.diff_x + 8.7


def junction_z(L):
    """Underside of the junction block."""
    return L.tube_r - 0.03


def shock_lower(L, side):
    """Centre of the shock's lower eye."""
    s = 1.0 if side == "lh" else -1.0
    return (s * (L.spring_x - 4.3), -2.75, -1.35)


def shock_upper(L, side):
    """Shoulder of the shock's upper stud, where it passes through the frame bracket: inboard of the rail's flange
    tips and just under its top flange, so the bracket clears the box floor (estimate)."""
    s = 1.0 if side == "lh" else -1.0
    return (s * (L.spring_x - 5.9), -5.4, L.frame_z + 6.37)


def cover(L):
    def dome(shrink, back):
        sections = [(L.face_y + back, _outline(L, 0.80 + shrink))]
        for inset, y in ((0.95, 0.85), (1.45, 1.75), (2.35, 2.30), (3.4, 2.52)):
            sections.append((L.face_y + COVER_T + y - shrink, _outline(L, inset + shrink)))
        from f150.shapes import ystack

        return ystack(sections)

    flange = yprism(_outline(L), L.face_y, L.face_y + COVER_T)
    shell = flange.fuse(dome(0.0, 0.0))
    cuts = [dome(COVER_T, -0.2)]
    for x, z in cover_bolt_points(L):
        cuts.append(ycyl(0.18, L.face_y - 0.2, L.face_y + 0.4, x, z, 12))
    shell.cut(*cuts)
    # the ratio tag under the second bolt
    x, z = cover_bolt_points(L)[1]
    tag = yprism([(x - 0.3, z - 0.3), (x + 0.3, z - 0.3), (x + 0.45, z + 0.3), (x + 1.3, z + 0.9), (x + 0.9, z + 1.3), (x - 0.3, z + 0.35)], L.face_y + COVER_T, L.face_y + COVER_T + 0.03)
    tag.cut(ycyl(0.18, L.face_y - 0.2, L.face_y + 0.4, x, z, 12))
    return shell.join(tag)


def vent_fitting_mesh():
    """Hollow bolt with a hose nipple on top: the axle vent, which also holds the junction block down."""

    def build():
        body = fasteners._crowned_hex(0.625, 0.0, 0.30)
        body.join(Solid.revolve([(0.15, 0.28), (0.15, 0.62), (0.19, 0.66), (0.15, 0.80), (0.19, 0.84), (0.13, 1.0)], 14))
        body.join(fasteners._shank(0.4375, 2.03))
        return body

    return kit.custom_mesh(("vent_fitting",), "vent_fitting_7-16", build, "zinc_plated")


def build(b, L):
    b.assembly("raxle")
    b.part("raxle.housing", housing(L), origin=(0.0, 0.0, 0.0))
    b.part("raxle.cover", cover(L))
    bolt = fasteners.bolt_mesh("5/16", 0.625)
    seat_y = L.face_y + COVER_T
    b.fasteners("raxle.cover.bolt", "Rear cover bolt", bolt, [((x, seat_y, z), (0.0, 1.0, 0.0)) for x, z in cover_bolt_points(L)])

    seat, out = fill_plug_seat(L)
    plug = kit.plug_mesh_solid(0.84, 0.55, head_h=0.34, drive=DRAWN["fill_plug_drive"])
    b.part("raxle.fill_plug", plug, at=seat, aim=out)

    # Junction block on the left tube socket, held by the vent fitting.
    jx = junction_x(L)
    top = junction_z(L)
    block = Solid.block(jx - 0.55, jx + 0.55, -0.45, 0.45, top, top + 0.62, chamfer=0.04)
    block.cut(Solid.cyl(0.24, top - 0.2, top + 1.0, 12).move(jx, 0.0, 0.0))
    # three ports: the hose at the front, a tube to each side
    block.join(ycyl(0.2, -0.62, -0.4, jx, top + 0.31, 10), xcyl(0.17, jx + 0.5, jx + 0.72, 0.0, top + 0.31, 10), xcyl(0.17, jx - 0.72, jx - 0.5, 0.0, top + 0.31, 10))
    b.part("raxle.junction_block", block)
    b.fasteners("raxle.junction_block.vent_fitting", "Axle vent fitting", vent_fitting_mesh(), [((jx, 0.0, top + 0.62), (0.0, 0.0, 1.0))])

    # Hose from the junction block up to where the frame bracket holds its other end.
    start = (jx, -0.62, top + 0.31)
    end = (jx + 2.0, -7.5, L.frame_z + 1.2)
    path = fillet_path([start, (jx, -2.2, top + 0.4), (jx + 1.2, -5.5, top + 4.0), (jx + 2.0, -7.2, L.frame_z - 0.8), end], 1.6, 6)
    hose = Solid.pipe(path, 0.22, 10)
    hose.join(cyl_between(start, (jx, -1.25, top + 0.33), 0.27, 10), material=1)
    hose.join(cyl_between((end[0], end[1], end[2] - 0.7), (end[0], end[1], end[2] + 0.35), 0.27, 10), material=1)
    b.part("raxle.brake_hose", hose, material=["rubber_black", "zinc_plated"])
