"""Front buckets, rear seat and belts. The left seat is drawn and mirrored for the right."""

import math

import numpy as np

from f150 import shapes
from f150.solid import Solid, fillet_polygon

from . import forms
from .forms import ease, interp, sheet, strap, upholstery

PLEATS = 7
ZONE = 5.9  # half the width of the fluted panel
SHELL_TOP = 39.2  # where the hard shell behind a seat back ends and the padding comes over the top


def flutes(x0, half, depth, seam=0.3, steps=4):
    """The fluted panel about ``x0``: [(x, height), ...] from its left edge to its right."""
    out = [(x0 - half, -seam)]
    width = 2.0 * half / PLEATS
    for k in range(PLEATS):
        for j in range(1, steps):
            t = j / steps
            out.append((x0 - half + width * (k + t), depth * math.sin(math.pi * t) ** 0.6))
        out.append((x0 - half + width * (k + 1), -seam if k == PLEATS - 1 else -0.02))
    return out


def edge(half, zone, high, round_=0.9):
    """One bolster, from the seat's outer edge in to the fluted panel: [(x from the middle, height), ...], outermost first."""
    mid = (half + zone) / 2.0
    return [(half, high - round_), (half - round_ * 0.13, high - round_ * 0.5), (half - round_ * 0.5, high - round_ * 0.13), (half - round_, high), (mid, high + 0.06), (zone + 0.45, high * 0.8)]


def bucket(x0, half, zone, high, depth):
    side = edge(half, zone, high)
    return [(x0 - x, h) for x, h in side] + flutes(x0, zone, depth) + [(x0 + x, h) for x, h in reversed(side)]


def _cushion(L, x0):
    line = [(52.3, 11.2)] + forms.smooth([(51.4, 11.8)] + L.yz("seat.cushion"), 15) + [(67.4, 14.2)]
    half_w = L.row("seat_width")[0] / 2.0
    n = len(line)
    base = [(52.6 + 14.8 * (i / (n - 1)) ** 1.4, 11.05) for i in range(n)]

    def strip(i, u):
        half = half_w - 0.75 * (1.0 - ease(u, 0.0, 0.35))
        return bucket(x0, half, ZONE - 0.5 * (1.0 - ease(u, 0.0, 0.3)), 0.55, 0.42)

    def under(x, y, z):
        return x, y, max(z, min(L.carpet_z(x, y) + 0.12, 14.6))

    s = upholstery(line, base, strip, under=under)
    s.join(Solid.block(x0 - half_w + 3.6, x0 + half_w - 0.8, 52.2, 67.2, 10.6, 11.1, 0.1), material=1)
    # piping round the fluted panel
    normal = forms.normals2d(line)
    for side in (1, -1):
        path = []
        for i, ((y, z), (ny, nz)) in enumerate(zip(line, normal)):
            x = ZONE - 0.5 * (1.0 - ease(i / (n - 1), 0.0, 0.3)) + 0.42
            path.append((x0 + side * x, y + ny * 0.48, z + nz * 0.48))
        s.join(forms.piping(path, 0.09, 5))
    return s


def back_half(L, z):
    """Half the width of the seat back at a height: full at the shoulders, narrowing to the headrest."""
    full = L.row("seat_width")[0] / 2.0
    head, top = L.row("headrest")[0] / 2.0, L.row("headrest")[1]
    t = min(1.0, max(0.0, (z - top + 2.2) / 2.25))
    corner = 1.9 * (1.0 - math.sqrt(1.0 - t * t))
    return full - (full - head) * ease(z, 27.5, 36.5) - corner - 0.35 * (1.0 - ease(z, 15.0, 18.0))


def _split_back(L):
    pts = L.yz("seat.back")
    k = max(range(len(pts)), key=lambda i: pts[i][1])
    return pts[: k + 1], pts[k:]


def _back(L, x0):
    front, rear = _split_back(L)
    ry, rz = zip(*[(y, z) for y, z in reversed(rear)])

    def rear_y(z):
        return interp(z, rz, ry)

    whole = forms.smooth(front + [rear[1], (rear_y(SHELL_TOP) + 0.1, SHELL_TOP - 0.1)], 64)
    cut = next(i for i, q in enumerate(whole) if q[1] > 38.4)
    line = whole[0:cut:3] + whole[cut:]
    crest = max(range(len(line)), key=lambda i: line[i][1])
    base = []
    for i, (y, z) in enumerate(line):
        base.append((rear_y(min(z, SHELL_TOP)) - 0.75, min(z, SHELL_TOP - 0.2)) if i < crest else (rear_y(SHELL_TOP) - 0.7, SHELL_TOP - 0.2))

    def strip(i, u):
        z = line[i][1]
        half = back_half(L, z)
        fade = 1.0 - ease(z, 30.5, 33.5)
        zone = min(ZONE - 0.3, half - 2.2)
        round_over = ease(i, crest - 6, crest)  # toward the top the edges stop falling away: the corner's curve does it
        side = [(x, h + (0.42 - h) * round_over) for x, h in edge(half, zone, 0.35 + 0.25 * fade)]
        panel = [(x, h * fade + (1.0 - fade) * 0.42) for x, h in flutes(x0, zone, 0.4)]
        # over the top the padding thins and its corners draw in, to tuck under the shell's edge
        over = ease(i, crest - 2, len(line) - 1)
        slim = 1.0 - 0.05 * ease(i, crest - 5, crest + 2)
        side = [(x * slim, h * (1.0 - over)) for x, h in side]
        panel = [(x0 + (x - x0) * slim, h * (1.0 - over)) for x, h in panel]
        return [(x0 - x, h) for x, h in side] + panel + [(x0 + x, h) for x, h in reversed(side)]

    s = upholstery(line, base, strip)
    # the arch of piping over the fluted panel
    normal = forms.normals2d(line)
    path = []
    for (y, z), (ny, nz) in zip(line, normal):
        if 16.0 < z < 32.5:
            path.append((min(ZONE - 0.3, back_half(L, z) - 2.2) + 0.42, y + ny * 0.52, z + nz * 0.52))
    top_y, top_z = [(y + ny * 0.5, z + nz * 0.5) for (y, z), (ny, nz) in zip(line, normal) if z > 32.5][0]
    arch = [(x0 + x, y, z) for x, y, z in path]
    arch += [(x0 + path[-1][0] * math.cos(a), top_y + 0.35 * math.sin(a), top_z + 0.9 * math.sin(a)) for a in np.radians([20, 45, 70, 90, 110, 135, 160])]
    arch += [(x0 - x, y, z) for x, y, z in reversed(path)]
    s.join(forms.piping(arch, 0.09, 5))
    return s


def _shell(L, x0):
    _front, rear = _split_back(L)
    up = [q for q in reversed(rear[1:]) if q[1] < SHELL_TOP]
    up.append((interp(SHELL_TOP, [q[1] for q in reversed(rear)], [q[0] for q in reversed(rear)]), SHELL_TOP))
    line = forms.smooth(up, 13)
    rows = []
    for y, z in line:
        half = back_half(L, z) - 0.06
        across = [(-half, -0.95), (-half + 0.1, -0.5), (-half + 0.35, -0.16), (-half + 0.9, 0.0), (-half * 0.4, 0.12)]
        across += [(0.0, 0.14)] + [(-x, d) for x, d in reversed(across)]
        rows.append([(x0 + x, y + d, z) for x, d in across])
    return sheet(rows, -0.14)


def _front(B, L, side):
    name = "lh" if side > 0 else "rh"
    label = "Left" if side > 0 else "Right"
    cx = L.row("seat_x")[0]
    py, pz = L.row("seat_hinge")
    inner, outer = L.row("seat_tracks")
    ys = L.row("seat_studs")[:2]
    half = L.row("seat_width")[0] / 2.0
    root = f"cabin.seat_{name}"

    def put(solid):
        return solid if side > 0 else solid.mirror("x")

    def p(x, y, z):
        return (side * x, y, z)

    B.part(f"{root}.cushion", put(_cushion(L, cx)), material=["leather_black", "paint_satin_black"])
    pivot = p(cx, py, pz)
    B.part(f"{root}.back", put(_back(L, cx)), origin=pivot)
    B.part(f"{root}.back_panel", put(_shell(L, cx)), origin=pivot)
    clips = []
    _f, rear = _split_back(L)
    for z in (17.0, 24.0, 31.0):
        y = interp(z, [q[1] for q in reversed(rear)], [q[0] for q in reversed(rear)])
        for k in (1, -1):
            clips.append((p(cx + k * (back_half(L, z) - 1.1), y - 0.18, z), (0, -1, 0)))
    B.fasteners(f"{root}.back_panel.clip", f"{label} seat back shell clip", forms.clip_mesh("zinc_plated"), clips)

    # hinge covers: one each side, the outer one with the release
    outline = fillet_polygon([(63.8, 11.6), (72.0, 11.2), (73.2, 14.6), (72.6, 18.6), (70.6, 19.0), (68.4, 15.6), (64.2, 14.2)], [0.8, 1.0, 0.8, 1.0, 1.0, 1.6, 0.8], 5)
    covers = Solid()
    # the inner one is cut short and thin, to pass between the console and the tunnel
    short = fillet_polygon([(64.6, 13.5), (72.0, 13.5), (73.1, 15.2), (72.6, 18.6), (70.6, 19.0), (68.4, 15.9), (64.8, 15.0)], [0.4, 0.8, 0.8, 1.0, 1.0, 1.6, 0.4], 5)
    for k in (1, -1):
        x = cx + k * (half + 0.02)
        plate = shapes.xprism(outline if k > 0 else short, x - 0.05 * k, x + (0.5 if k > 0 else 0.28) * k)
        plate.bevel(0.12, 60.0)
        covers.join(plate)
    B.part(f"{root}.hinge_cover", put(covers))
    spots = [(cx + (half + 0.52), y, z, 1) for y, z in ((64.8, 12.9), (71.6, 12.2), (71.9, 16.8), (70.4, 17.9))]
    spots += [(cx - (half + 0.3), y, z, -1) for y, z in ((65.4, 14.3), (71.6, 14.3), (71.6, 17.4))]
    B.fasteners(f"{root}.hinge_cover.screw", f"{label} seat hinge cover screw", forms.screw_mesh(0.15, 0.5, "chrome"), [(p(x, y, z), (side * k, 0, 0)) for x, y, z, k in spots])
    x = cx + half + 0.5
    release = shapes.xcyl(0.42, x - 0.1, x + 0.16, py + 0.4, 15.4, 20, 0.05)
    release.join(shapes.xprism(fillet_polygon([(py + 0.15, 15.2), (py + 0.75, 15.2), (py + 1.5, 18.6), (py + 1.1, 19.3), (py + 0.6, 19.0)], 0.2, 3), x + 0.08, x + 0.26))
    release.bevel(0.04, 60.0)
    B.part(f"{root}.release", put(release))

    stop = Solid()
    for k in (1, -1):
        sx = cx + k * 6.3
        stop.join(Solid.block(sx - 0.9, sx + 0.9, 67.6, 69.4, 11.02, 11.14), Solid.block(sx - 0.5, sx + 0.5, 69.3, 69.42, 11.02, 12.6), shapes.ycyl(0.3, 69.3, 69.9, sx, 12.1, 12))
    B.part(f"{root}.stop", put(stop))
    B.fasteners(f"{root}.stop.screw", f"{label} seat back stop screw", forms.screw_mesh(0.18, 0.5, "zinc_plated"), [(p(cx + k * 6.3 + dx, 68.3, 11.14), (0, 0, 1)) for k in (1, -1) for dx in (-0.55, 0.55)])

    tracks = Solid()
    for x in (inner, outer):
        z0 = L.floor_z(60.0) + 0.02
        rail = Solid.block(x - 0.75, x + 0.75, 53.2, 68.8, z0, z0 + 0.1)
        for k in (1, -1):
            rail.join(Solid.block(x + k * 0.65, x + k * 0.75, 53.2, 68.8, z0, z0 + 1.0))
        rail.join(Solid.block(x - 0.6, x + 0.6, 52.4, 67.6, z0 + 0.75, z0 + 1.45, 0.08))
        for y in ys:
            rail.join(Solid.cyl(0.19, L.floor_z(y) - 0.75, z0 + 0.35, 12).move(x, y, 0.0))
        rail.join(Solid.block(x - 0.6, x + 0.6, 53.0, 55.6, z0 + 1.4, 10.62), Solid.block(x - 0.6, x + 0.6, 64.6, 67.2, z0 + 1.4, 10.62))
        tracks.join(rail)
    bar = Solid.pipe([(inner, 54.5, 10.0), (inner + 1.6, 51.8, 10.3), (inner + 3.2, 50.9, 10.9)], 0.17, 8)
    bar.join(Solid.pipe([(inner, 53.6, 9.9), (outer, 53.6, 9.9)], 0.11, 6))
    tracks.join(bar)
    B.part(f"{root}.tracks", put(tracks))
    B.fasteners(f"{root}.tracks.screw", f"{label} seat track to seat screw", forms.hex_mesh(0.5, 0.22, 0.6, "zinc_plated", 0.34), [(p(x, y, 10.1), (0, 0, -1)) for x in (inner + 0.95, outer - 0.95) for y in (54.3, 66.0)])
    plugs = Solid()
    nuts = []
    for x in (inner, outer):
        for y in ys:
            z = L.floor_z(y) - 0.08
            plugs.join(Solid.revolve([(0.95, z), (0.95, z - 0.08), (0.78, z - 0.1), (0.72, z - 0.95), (0.0, z - 1.0)], 20).move(x, y, 0.0))
            nuts.append((p(x, y, z), (0, 0, -1)))
    B.part(f"{root}.floor_plugs", put(plugs))
    B.fasteners(f"{root}.nut", f"{label} front seat nut", forms.hex_mesh(0.5625, 0.34, 0.0, "zinc_plated", 0.42), nuts)


def _rear(B, L):
    half = L.row("rear_seat_width")[0] / 2.0
    cx = L.row("seat_x")[0]
    zone = 5.6

    def strip(centre, high, depth, flat=1.0):
        out = [(-half, high - 0.9), (-half + 0.12, high - 0.45), (-half + 0.45, high - 0.12), (-half + 0.9, high), (-cx - zone - 0.45, high * 0.8)]
        out += flutes(-cx, zone, depth)
        out += [(-cx + zone + 0.45, high * 0.8), (-cx + zone + 1.2, high)]
        left = out
        return left + [(-2.6, high + centre * 0.75), (0.0, high + centre)] + [(2.6, high + centre * 0.75)] + [(-x, h) for x, h in reversed(left)]

    line = [(78.6, 13.9)] + forms.smooth(L.yz("rear_seat.cushion"), 13) + [(94.0, 18.0)]
    base = [(max(y, 79.0), min(L.floor_z(max(y, 79.0)) + 0.35, z - 0.2)) for y, z in line]
    def over_floor(x, y, z):
        return x, y, max(z, min(L.carpet_z(x, y) + 0.05, 18.6))

    s = upholstery(line, base, lambda i, u: strip(1.3 * ease(u, 0.1, 0.5), 0.5, 0.4), under=over_floor)
    B.part("cabin.rear_seat.cushion", s)

    pts = L.yz("rear_seat.back")
    line = [(93.9, 18.1)] + forms.smooth(pts[:6], 17)
    ry, rz = zip(*[(94.6, 18.2)] + [(y, z) for y, z in reversed(pts[5:])])
    base = [(max(y + 0.6, interp(z, rz, ry)), min(z, 32.8)) if y < 103.0 else (103.9, 32.8) for y, z in line]

    def back_strip(i, u):
        fade = 1.0 - ease(line[i][1], 31.0, 33.6)
        face = strip(0.2, 0.5, 0.4)
        shrink = 1.0 - 0.05 * ease(line[i][1], 24.0, 34.0)
        return [(x * shrink, h * fade + (1 - fade) * 0.35) for x, h in face]

    def ahead_of_floor(x, y, z):
        """The floor kicks up over the axle right behind the seat: the back's foot stops short of it."""
        while y > 93.0 and L.carpet_z(x, y) + 0.05 > z:
            y -= 0.1
        return x, y, z

    b = upholstery(line, base, back_strip, under=ahead_of_floor)
    B.part("cabin.rear_seat.back", b)
    B.fasteners("cabin.rear_seat.back.screw", "Rear seat back screw", forms.hex_mesh(0.4375, 0.2, 0.6, "zinc_plated", 0.3), [((x, pts[0][0] + 0.2, pts[0][1] - 0.15), (0, -0.5, -0.85)) for x in (-16.0, -6.0, 6.0, 16.0)])


def _buckle(at, rot):
    s = Solid.rbox(1.9, 2.9, 0.75, 0.3, 0.2, 0.15, 3)
    s.join(Solid.rbox(1.2, 1.0, 0.12, 0.15, 0.04, 0.0, 2).move(0.0, -0.4, 0.72), material=1)
    for axis, deg in rot:
        s.rot(axis, deg)
    return s.move(*at)


def _belts(B, L):
    out, inn, roof = L.row("belt_outer"), L.row("belt_inner"), L.row("belt_roof")
    bolt = forms.hex_mesh(0.75, 0.3, 0.8, "zinc_plated", 0.5)
    for side, name, label in ((1, "lh", "Left"), (-1, "rh", "Right")):
        def put(solid):
            return solid if side > 0 else solid.mirror("x")

        # outer half: up from the sill, in over the seat's edge and down across the cushion
        ox, oy, oz = out
        run = forms.smooth([(ox - 0.25, oy, oz + 0.9), (ox - 0.6, oy - 0.6, 15.0), (25.4, 68.2, 17.6), (23.4, 66.6, 18.3), (20.0, 64.6, 17.6), (16.8, 62.8, 17.5)], 18)
        belt = strap(run, (0.0, 1.0, 0.15), 1.9, 0.09)
        belt.join(Solid.block(ox - 0.15, ox + 0.18, oy - 0.75, oy + 0.75, oz - 0.8, oz + 1.2, 0.05), material=1)
        tongue = Solid.rbox(1.9, 2.6, 0.3, 0.25, 0.1, 0.0, 3).rot("z", 60.0).move(15.6, 62.2, 17.5)
        belt.join(tongue, material=1)
        # inner half: a short stalk with the buckle
        ix, iy, iz = inn
        stalk = strap(forms.smooth([(ix + 0.1, iy + 0.2, iz + 0.2), (ix + 0.6, iy - 1.8, 12.6), (ix - 0.1, iy - 3.6, 16.4)], 9), (0.75, 0.4, 0.2), 1.9, 0.1)
        belt.join(stalk)
        belt.join(Solid.block(-0.75, 0.75, -0.9, 0.8, -0.05, 0.1, 0.04).rot("y", 22.0).move(ix, iy, iz), material=1)
        belt.join(_buckle((ix - 0.3, iy - 4.3, 17.6), (("x", 78.0), ("z", 65.0))), material=0)
        B.part(f"cabin.belt_front_{name}", put(belt), material=["plastic_black", "chrome"])
        B.fasteners(f"cabin.belt_front_{name}.bolt", f"{label} front seat belt bolt", bolt, [((side * (ox - 0.15), oy, oz), (-side, 0, 0)), ((side * (ix + 0.04), iy, iz + 0.1), (side * 0.37, 0, 0.93))])

        # shoulder belt, stowed along the roof rail
        rx, ry, rz = roof
        def rail(y):
            return interp(y, [50.5, 60, 70, 80], [22.3, 23.5, 23.7, 23.7]), interp(y, [50.5, 60, 70, 80], [46.1, 46.6, 46.4, 45.6])
        run = []
        for y in np.linspace(ry - 0.4, 57.5, 11):
            x, z = rail(y)
            run.append((x - 0.65, y, z - 0.75))
        sh = strap(run, (0.55, 0.0, -0.85), 1.9, 0.14)
        sh.join(Solid.block(rx - 0.6, rx - 0.45, ry - 0.8, ry + 0.8, rz - 0.9, rz + 0.5, 0.05), material=1)
        x, z = rail(57.0)
        sh.join(Solid.rbox(1.6, 2.2, 0.28, 0.25, 0.1, 0.0, 3).rot("y", -57.0).move(x - 0.65, 56.8, z - 0.8), material=1)
        for y in (60.0, 66.0):
            x, z = rail(y)
            sh.join(strap([(x - 0.65, y - 0.2, z - 0.75), (x - 0.65, y + 0.2, z - 0.75)], (0.55, 0.0, -0.85), 2.2, 0.26))
        B.part(f"cabin.belt_shoulder_{name}", put(sh), material=["plastic_black", "chrome"])
        B.fasteners(f"cabin.belt_shoulder_{name}.bolt", f"{label} shoulder belt bolt", bolt, [((side * (rx - 0.6), ry, rz - 0.2), (-side, 0, 0))])

        x0, x1, by, bz = L.row("belt_rear")
        rb = Solid()
        for x, way in ((x0, 1), (x1, -1)):
            run = forms.smooth([(x, by - 0.4, bz + 0.2), (x, by - 1.8, bz + 1.35), (x + way * 0.4, by - 4.4, bz + 1.35), (x + way * 1.8, by - 7.0, bz + 1.5)], 10)
            rb.join(strap(run, (1.0, 0.0, 0.0), 1.9, 0.09))
            rb.join(Solid.block(-0.75, 0.75, -0.7, 0.7, 0.03, 0.15, 0.03).rot("x", 36.0).move(x, by, bz), material=1)
            if way > 0:
                rb.join(_buckle((x + 2.2, by - 8.2, bz + 1.5), (("z", -18.0),)))
            else:
                rb.join(Solid.rbox(1.9, 2.4, 0.3, 0.25, 0.1, 0.0, 3).rot("z", 18.0).move(x - 2.2, by - 8.0, bz + 1.5), material=1)
        B.part(f"cabin.belt_rear_{name}", put(rb), material=["plastic_black", "chrome"])
        B.fasteners(f"cabin.belt_rear_{name}.bolt", f"{label} rear seat belt bolt", bolt, [((side * x, by - 0.09, bz + 0.12), (0, -0.588, 0.809)) for x in (x0, x1)])


def build(B, L):
    for side in (1, -1):
        _front(B, L, side)
    _rear(B, L)
    _belts(B, L)
