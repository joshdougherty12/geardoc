"""Leaf springs, U-bolts, shackles, the staggered shock absorbers and the axle bumpers."""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import xcyl, xprism, xtube
from f150.solid import Solid, circle, hull2d, rrect

from ...common import kit, springs

# Thread sizes the sources do not print, drawn at these.
DRAWN = {
    "u_nut": "7/16",
    "front_bolt": ("1/2", 3.6),
    "shackle_nut": "7/16",
    "shock_nut": "3/8",
}
RAIL = 1.5  # half the width of the body's rail and of the hanger for the spring's front eye
GRIP = 1.58  # inner face of a shackle bar, out from the spring's center line


def _leaf_line(L):
    """The top of the main leaf: flat ahead of the axle, rising behind it. Returns ``f(y) -> (y, z, normal)``."""
    z0 = L.perch_z
    fy, fz = L.front_eye
    ry, rz = L.rear_eye
    rise_f = (fz - L.eye_r) - z0
    rise_r = (rz - L.eye_r + 0.02) - z0
    ry_end = ry + 0.18

    def at(y):
        if y < 0.0:
            k = rise_f / (fy * fy)
        else:
            k = rise_r / (ry_end * ry_end)
        z = z0 + k * y * y
        slope = 2.0 * k * y
        n = math.hypot(1.0, slope)
        return y, z, (-slope / n, 1.0 / n)

    return at, (fy, ry_end)


def leaf_spring(L):
    at, (y_front, y_rear) = _leaf_line(L)
    t, w = L.leaf_t, L.leaf_w
    step = t + 0.015
    spans = [(y_front, y_rear)]
    for total in L.leaf_lengths:
        spans.append((-total * 0.44, total * 0.56))
    solid = None
    for k, (y0, y1) in enumerate(spans):
        # rounded ends, in plan, on all but the main leaf
        if k == 0:
            stations = [(y0 + (y1 - y0) * i / 18.0, 1.0) for i in range(19)]
        else:
            ends = ((0.0, 0.35), (0.12, 0.68), (0.40, 0.92), (0.85, 1.0))
            count = max(4, int((y1 - y0) / 3.2))
            stations = [(y0 + d, s) for d, s in ends]
            stations += [(y0 + 0.85 + (y1 - y0 - 1.7) * i / count, 1.0) for i in range(1, count)]
            stations += [(y1 - d, s) for d, s in reversed(ends)]
        rings = []
        for y, share in stations:
            py, pz, (ny, nz) = at(y)
            h = w / 2.0 * share
            top = (py - ny * step * k, pz - nz * step * k)
            bot = (top[0] - ny * t, top[1] - nz * t)
            rings.append([(-h, *top), (h, *top), (h, *bot), (-h, *bot)])
        leaf = Solid.loft(rings)
        solid = leaf if solid is None else solid.join(leaf)
    for (y, z) in (L.front_eye, L.rear_eye):
        solid.join(xtube(L.eye_r + t, L.eye_r, -w / 2.0, w / 2.0, y, z, 22))
    # clamps round the pack toward each end, and the center bolt
    depth = step * 3
    for y in (-9.6, 12.4):
        py, pz, (ny, nz) = at(y)
        strap = Solid.block(-w / 2.0 - 0.12, w / 2.0 + 0.12, -0.5, 0.5, -depth - 0.10, 0.10)
        strap.cut(Solid.block(-w / 2.0 - 0.01, w / 2.0 + 0.01, -0.7, 0.7, -depth + 0.005, 0.005))
        solid.join(strap.rot("x", -math.degrees(math.atan2(ny, nz))).move(0.0, py, pz))
    pack = step * 4 - 0.015
    solid.join(Solid.cyl(0.26, L.perch_z - 0.05, L.perch_z + 0.20, 12, chamfer=0.03))
    solid.join(Solid.prism(circle(0.36, 6), L.perch_z - pack - 0.30, L.perch_z - pack + 0.02))
    return solid


def spring_plate(L, fore_aft):
    """Plate under the spring with its tongue for the shock: ``fore_aft`` is +1 with the tongue behind the axle, -1 ahead."""
    z1 = L.splate_z
    z0 = z1 - L.splate_t
    hx, hy = 2.05, 2.25
    lx, ly = L.shock_low[0] - L.spring_x, fore_aft * L.shock_low[1]
    plate = Solid.prism(rrect(2 * hx, 2 * hy, 0.35, 3), z0, z1)
    tongue = Solid.prism(hull2d([(-hx, fore_aft * 0.2), (-hx, fore_aft * 1.9), (-0.7, fore_aft * hy * 0.98), (-hx, fore_aft * hy * 0.8)] + circle(0.85, 24, centre=(lx, ly))), z0, z1)
    plate.fuse(tongue)
    holes = [Solid.cyl(0.24, z0 - 1.0, z1 + 1.0, 10).move(sx * L.ubolt_x, sy * L.ubolt_y, 0.0) for sx in (-1.0, 1.0) for sy in (-1.0, 1.0)]
    holes.append(Solid.cyl(0.45, z0 - 1.0, z1 + 1.0, 16))
    holes.append(Solid.cyl(0.30, z0 - 1.0, z1 + 1.0, 14).move(lx, ly, 0.0))
    plate.cut(*holes)
    # its turned-down outboard edge
    return plate.join(Solid.block(hx - 0.20, hx, -hy + 0.4, hy - 0.4, z0 - 0.40, z0 + 0.05))


def shock_body(L, length):
    """The sealed shock along Z: lower mount at z = 0, upper at ``length``. Slots: body, bare rod."""
    r1 = L.shock_d / 2.0
    r0 = r1 - 0.125
    low, high = 0.62, length - 0.48
    mid = low + (high - low) * 0.52
    body = Solid.revolve([(0.30, low - 0.02), (r0 - 0.15, low), (r0, low + 0.18), (r0, mid + 0.6)], 24)
    shield = Solid.revolve([(r1, mid), (r1, high - 0.30), (r1 * 0.55, high), (0.30, high)], 24)
    body.join(shield)
    studs = Solid.cyl(0.1875, -0.98, low + 0.05, 10, chamfer=0.03).join(Solid.cyl(0.1875, high - 0.05, length + 0.95, 10, chamfer=0.03))
    return body.join(studs, material=1)


def bushings(gap):
    """Two rubber bushings with a washer outside each, along Z about the sheet they grip. Slots: rubber, washers."""
    g = gap / 2.0
    rubber = None
    for s in (-1.0, 1.0):
        b = Solid.revolve([(0.20, g), (0.46, g), (0.60, g + 0.10), (0.60, g + 0.28), (0.50, g + 0.36), (0.20, g + 0.36)], 14, closed=True)
        if s < 0.0:
            b.rot("x", 180)
        w = Solid.tube(0.64, 0.20, g + 0.36, g + 0.42, 14)
        if s < 0.0:
            w.rot("x", 180)
        b.join(w, material=1)
        rubber = b if rubber is None else rubber.join(b)
    return rubber


def shackle_bar(L, x0, x1):
    (ry, rz), (ty, tz) = L.rear_eye, L.shackle_top
    return xprism(hull2d(circle(0.62, 20, centre=(ry, rz)) + circle(0.62, 20, centre=(ty, tz))), x0, x1)


def build(b, L):
    w = L.leaf_w
    z_plate = L.splate_z - L.splate_t
    # U-bolt: legs down, the bend over the tube
    u = springs.u_bolt(2.0 * L.ubolt_y - L.ubolt_d, -z_plate + 0.62, L.ubolt_d).rot("x", 180).rot("z", 90).mesh("raxle9_u_bolt")
    u_drop = L.ubolt_y - L.ubolt_d / 2.0 - L.tube_at(L.spring_x)
    u_nut = fasteners.hex_nut_mesh(DRAWN["u_nut"])
    s_nut = fasteners.hex_nut_mesh(DRAWN["shock_nut"])
    k_nut = fasteners.hex_nut_mesh(DRAWN["shackle_nut"])

    e = L.eye_r - 0.02
    pin = L.shackle_pin_r
    bush = Solid.revolve([(pin + 0.005, 0.02), (e, 0.02), (e, w / 2.0 + 0.004), (0.92, w / 2.0 + 0.004), (0.92, GRIP - 0.06), (0.86, GRIP), (pin + 0.005, GRIP)], 22, closed=True).mesh("raxle9_shackle_bushing")
    eye_bush = xtube(e, 0.40, -w / 2.0 - 0.08, w / 2.0 + 0.08, segments=22)
    eye_bush.join(xtube(0.40, 0.26, -RAIL + 0.02, RAIL - 0.02, segments=16), material=1)
    eye_mesh = eye_bush.mesh("raxle9_eye_bushing")

    for name in ("lh", "rh"):
        sp = L.spring_side(name)
        s = sp.sign
        word = "Left" if name == "lh" else "Right"
        pre = f"raxle.{name}"
        out, inward = sp.d(1.0), sp.d(-1.0)
        down, up = (0.0, 0.0, -1.0), (0.0, 0.0, 1.0)
        fore_aft = 1.0 if name == "lh" else -1.0

        b.part(f"{pre}.leaf_spring", sp.solid(leaf_spring(L)), origin=sp.p(0.0, 0.0, L.perch_z))
        b.part(f"{pre}.spring_plate", sp.solid(spring_plate(L, fore_aft)))
        for index, x in ((1, L.ubolt_x), (2, -L.ubolt_x)):
            b.part(f"{pre}.u_bolt", u, index=index, at=sp.p(x, 0.0, -u_drop), rot=(0.0, 0.0, 0.0))
        b.fasteners(f"{pre}.spring_plate.nut", f"{word} spring U-bolt nut", u_nut, [(sp.p(x, y, z_plate), down) for x in (L.ubolt_x, -L.ubolt_x) for y in (-L.ubolt_y, L.ubolt_y)])

        # ---- eyes and shackle --------------------------------------------------------
        fy, fz = L.front_eye
        b.part(f"{pre}.spring_bushing", eye_mesh, at=sp.p(0.0, fy, fz), rot=(0.0, 0.0, 0.0), material=["rubber_black", "steel_machined"])
        nominal, length = DRAWN["front_bolt"]
        b.fasteners(f"{pre}.leaf_spring.front_bolt", f"{word} spring front eye bolt", kit.bolt_nut_mesh(nominal, length, 2.0 * RAIL), [(sp.p(-RAIL, fy, fz), inward)])
        t = L.shackle_t
        ends = (L.rear_eye, L.shackle_top)
        link = shackle_bar(L, GRIP, GRIP + t)
        for y, z in ends:
            link.join(xcyl(pin, -GRIP - t - 0.48, GRIP + 0.02, y, z, 14, chamfer=0.03), xcyl(0.36, GRIP + t - 0.01, GRIP + t + 0.10, y, z, 12, chamfer=0.03))
        b.part(f"{pre}.shackle", sp.solid(link))
        bar = shackle_bar(L, -GRIP - t, -GRIP)
        bar.cut(*[xcyl(pin + 0.01, -3.0, 0.0, y, z, 12) for y, z in ends])
        b.part(f"{pre}.shackle_bar", sp.solid(bar))
        b.fasteners(f"{pre}.shackle_bar.nut", f"{word} shackle nut", k_nut, [(sp.p(-GRIP - t, y, z), inward) for y, z in (L.shackle_top, L.rear_eye)])
        for index, (y, z) in enumerate(ends, start=1):
            b.part(f"{pre}.shackle_bushing_outer", bush, index=index, at=sp.p(0.0, y, z), aim=out)
            b.part(f"{pre}.shackle_bushing_inner", bush, index=index, at=sp.p(0.0, y, z), aim=inward)

        # ---- shock ----------------------------------------------------------------------
        lx, ly, _lz = L.shock_low
        low = Vector((s * lx, fore_aft * ly, L.splate_z - L.splate_t / 2.0))
        ux, uy, uz = L.shock_high[name]
        high = Vector((s * ux, uy, uz))
        axis = (high - low).normalized()
        b.part(f"{pre}.shock", shock_body(L, (high - low).length), at=tuple(low), aim=tuple(axis), material=["paint_satin_black", "steel_machined"])
        rubber = ["rubber_black", "zinc_plated"]
        b.part(f"{pre}.shock_lower_bushing", bushings(L.splate_t), at=tuple(low), aim=tuple(axis), material=rubber)
        b.part(f"{pre}.shock_upper_bushing", bushings(0.10), at=tuple(high), aim=tuple(axis), material=rubber)
        b.fasteners(f"{pre}.shock.lower_nut", f"{word} rear shock lower nut", s_nut, [(tuple(low - axis * (L.splate_t / 2.0 + 0.42)), tuple(-axis))])
        b.fasteners(f"{pre}.shock.upper_nut", f"{word} rear shock upper nut", s_nut, [(tuple(high + axis * 0.47), tuple(axis))])
        # the cover over the upper nut, in the trunk floor
        cover = Solid.revolve([(2.15, 0.05), (2.15, 0.10), (1.72, 0.10), (1.50, 1.10), (1.30, 1.28), (0.0, 1.32), (0.0, 1.27), (1.27, 1.23), (1.45, 1.06), (1.67, 0.05)], 28)
        b.part(f"{pre}.shock_cover", cover.scale(1.25, 1.0, 1.0), at=tuple(high + axis * 0.0), rot=(0.0, 0.0, 0.0))

        # ---- axle bumper, under the body rail over the tube -------------------------------
        zr = L.rail_z
        h = L.bumper_h
        sections = [(zr - h, rrect(1.2, 1.9, 0.4, 3)), (zr - h + 0.25, rrect(1.7, 2.5, 0.5, 3)), (zr - h * 0.55, rrect(2.0, 2.9, 0.5, 3)), (zr - h * 0.42, rrect(1.7, 2.6, 0.45, 3)), (zr - h * 0.24, rrect(2.3, 3.3, 0.4, 3)), (zr - 0.12, rrect(2.3, 3.3, 0.4, 3))]
        bumper = Solid.stack(sections)
        bumper.join(Solid.prism(rrect(2.5, 3.9, 0.4, 3), zr - 0.12, zr), material=1)
        b.part(f"{pre}.axle_bumper", sp.solid(bumper), material=["rubber_black", "steel_stamped"])
