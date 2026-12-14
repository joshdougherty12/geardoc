"""Leaf springs, overload leaves, U-bolts, shackles and hangers, shocks and axle bumpers."""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import xcyl, xprism, xtube
from f150.solid import Solid, obround, rrect

from ..common import kit, springs
from .housing import shock_lower, shock_upper

# Published by the part makers for this truck (see docs/VEHICLE_SPEC.md).
U_BOLT_NUT = "9/16"
SHACKLE_BOLT = ("9/16", 5.0)

# Thread sizes the sources do not print, drawn at these sizes (see docs/VEHICLE_SPEC.md).
DRAWN = {
    "front_eye_bolt": ("9/16", 5.0),
    "shock_upper_nut": "3/8",
    "shock_lower_bolt": ("1/2", 2.75),
    "bumper_nut": "3/8",
}

LEAVES = [1.0, 0.83, 0.64]  # each first-stage leaf's length as a share of the main leaf
STAGE2 = 0.55  # the second-stage leaf's length, the same way
STAGE2_RADIUS = 900.0  # it is nearly flat, so its ends stand clear of the leaves above until the spring is loaded


def main_pack(L):
    lengths = [(L.spring_front * f, L.spring_rear * f) for f in LEAVES[: L.leaf_count]]
    pack, ends = springs.pack(lengths, L.leaf_radius, L.spring_w, L.leaf_t, top_z=L.main_top, eye_r=L.eye_r, eye="berlin")
    stage2, _ = springs.pack([(L.spring_front * STAGE2, L.spring_rear * STAGE2)], STAGE2_RADIUS, L.spring_w, L.stage2_t, top_z=L.main_top - L.leaf_count * L.leaf_t)
    pack.join(stage2)
    # rebound clips round the pack, and the centre bolt's head under the bottom leaf
    for y_arc in (-L.spring_front * 0.42, L.spring_rear * 0.42):
        a = y_arc / L.leaf_radius
        y = L.leaf_radius * math.sin(a)
        z = L.main_top + L.leaf_radius * (1.0 - math.cos(a))
        clip = Solid.block(-L.spring_w / 2.0 - 0.14, L.spring_w / 2.0 + 0.14, y - 0.5, y + 0.5, z - 3 * L.leaf_t - 0.12, z + 0.14)
        clip.cut(Solid.block(-L.spring_w / 2.0 - 0.02, L.spring_w / 2.0 + 0.02, y - 0.6, y + 0.6, z - 3 * L.leaf_t - 0.02, z + 0.04))
        pack.join(clip)
    return pack, ends


def build(b, L):
    w = L.spring_w
    aux_top = L.main_top + L.aux_spacer_h + L.aux_t
    plate_top = aux_top + L.plate_t
    leg_y = L.tube_r + L.ubolt_d / 2.0
    u_bolt = springs.u_bolt(L.tube_d, plate_top + 0.85, L.ubolt_d).rot("z", 90).mesh("raxle_u_bolt")
    u_nut = fasteners.nut_mesh(U_BOLT_NUT)
    plate_w = L.ubolt_x + 0.6
    shackle_mesh = None

    for name in ("lh", "rh"):
        sp = L.spring_side(name)
        word = "Left" if name == "lh" else "Right"
        pre = f"raxle.{name}"
        out = sp.d(1.0)

        block = Solid.block(-w / 2.0, w / 2.0, -2.5, 2.5, L.perch_top, L.perch_top + L.block_h, chamfer=0.06)
        block.join(Solid.cyl(0.34, L.perch_top - 0.3, L.perch_top + 0.02, 12))
        b.part(f"{pre}.spacer_block", sp.solid(block))

        pack, ends = main_pack(L)
        b.part(f"{pre}.leaf_spring", sp.solid(pack), origin=sp.p(0.0, 0.0, L.main_top))

        aux = Solid.block(-w / 2.0, w / 2.0, -2.5, 2.5, L.main_top, L.main_top + L.aux_spacer_h, chamfer=0.04)
        leaf, _ = springs.pack([(13.5, 13.5)], 900.0, w, L.aux_t, top_z=aux_top)
        b.part(f"{pre}.aux_spring", sp.solid(aux.join(leaf)))

        plate = Solid.block(-plate_w, plate_w, -leg_y - 0.6, leg_y + 0.6, aux_top, plate_top, chamfer=0.05)
        plate.cut(*[Solid.cyl(L.ubolt_d / 2.0 + 0.03, aux_top - 0.2, plate_top + 0.2, 12).move(x, y, 0.0) for x in (-L.ubolt_x, L.ubolt_x) for y in (-leg_y, leg_y)])
        b.part(f"{pre}.spring_plate", sp.solid(plate))
        b.part(f"{pre}.u_bolt", u_bolt, index=1, at=sp.p(L.ubolt_x), rot=(0.0, 0.0, 0.0))
        b.part(f"{pre}.u_bolt", u_bolt, index=2, at=sp.p(-L.ubolt_x), rot=(0.0, 0.0, 0.0))
        b.fasteners(
            f"{pre}.spring_plate.nut",
            f"{word} spring U-bolt nut",
            u_nut,
            [(sp.p(x, y, plate_top), (0.0, 0.0, 1.0)) for x in (L.ubolt_x, -L.ubolt_x) for y in (-leg_y, leg_y)],
        )

        # ---- front hanger and eye bolt ------------------------------------------------
        (fy, fz), (ry, rz) = ends
        za, zb = L.frame_at(fy - 1.7), L.frame_at(fy + 2.0)
        side_x = w / 2.0 + 0.12
        wall = 0.19
        hanger = None
        for sx in (-1.0, 1.0):
            x0 = sx * side_x
            x1 = sx * (side_x + wall)
            cheek = xprism([(fy - 1.7, za), (fy + 2.0, zb), (fy + 1.25, fz - 1.25), (fy - 1.05, fz - 1.25)], min(x0, x1), max(x0, x1))
            hanger = cheek if hanger is None else hanger.join(cheek)
        hanger.cut(xcyl(0.31, -4.0, 4.0, fy, fz, 14))
        # the plate under the rail, which is still rising here, and the plate up its outer face
        hanger.join(xprism([(fy - 1.7, za - wall), (fy + 2.0, zb - wall), (fy + 2.0, zb), (fy - 1.7, za)], -side_x - wall, side_x + wall))
        hanger.join(xprism([(fy - 1.7, za), (fy + 2.0, zb), (fy + 2.0, zb + 3.2), (fy - 1.7, za + 3.2)], L.rail_x_local, -side_x))
        b.part(f"{pre}.front_hanger", sp.solid(hanger))
        nominal, length = DRAWN["front_eye_bolt"]
        grip = 2.0 * (side_x + wall)
        b.fasteners(f"{pre}.leaf_spring.front_bolt", f"{word} spring front eye bolt", kit.bolt_nut_mesh(nominal, length, grip), [(sp.p(side_x + wall, fy, fz), out)])

        # ---- shackle and its frame bracket ----------------------------------------------
        py, pz = ry - 0.55, rz + L.shackle_len
        link = None
        for sx in (-1.0, 1.0):
            x0, x1 = sx * side_x, sx * (side_x + wall)
            outline = [(ry + 0.95 * math.cos(math.radians(a)), rz + 0.95 * math.sin(math.radians(a))) for a in range(180, 361, 20)]
            outline += [(py + 0.95 * math.cos(math.radians(a)), pz + 0.95 * math.sin(math.radians(a))) for a in range(0, 181, 20)]
            cheek = xprism(outline, min(x0, x1), max(x0, x1))
            link = cheek if link is None else link.join(cheek)
        link.cut(xcyl(0.31, -4.0, 4.0, ry, rz, 12), xcyl(0.31, -4.0, 4.0, py, pz, 12))
        b.part(f"{pre}.shackle", sp.solid(link))
        bracket = xtube(0.92, 0.31, -w / 2.0, w / 2.0, py, pz, 20)
        bracket.join(Solid.block(-w / 2.0, w / 2.0, py - 0.95, py + 0.95, pz + 0.55, pz + 1.3))
        rail = L.rail_x_local  # the plate up the rail's outer face, and the web that carries the pivot out from it
        bracket.join(Solid.block(rail, rail + wall, py - 2.3, py + 2.3, pz + 0.2, pz + 4.6))
        bracket.join(Solid.block(rail, w / 2.0, py - 0.95, py + 0.95, pz + 1.1, pz + 1.3))
        b.part(f"{pre}.rear_bracket", sp.solid(bracket))
        nominal, length = SHACKLE_BOLT
        bolt = kit.bolt_nut_mesh(nominal, length, grip)
        b.fasteners(f"{pre}.shackle.spring_bolt", f"{word} shackle to spring eye bolt", bolt, [(sp.p(side_x + wall, ry, rz), out)])
        b.fasteners(f"{pre}.shackle.frame_bolt", f"{word} shackle to frame bracket bolt", bolt, [(sp.p(side_x + wall, py, pz), out)])

        # ---- overload leaf brackets: one over each end of the overload leaf ---------------
        pads = None
        for y in (-12.6, 12.6):
            pad_z = aux_top + 0.95
            piece = Solid.block(-w / 2.0 - 0.1, w / 2.0 + 0.1, y - 1.3, y + 1.3, pad_z, pad_z + 0.3, chamfer=0.05)
            piece.join(Solid.block(L.rail_x_local, -w / 2.0 - 0.1, y - 1.3, y + 1.3, pad_z, L.frame_z + 3.0))
            for yy in (y - 1.3, y + 1.3 - wall):
                piece.join(Solid.prism([(-w / 2.0 - 0.1, pad_z + 0.3), (w / 2.0 - 0.3, pad_z + 0.3), (-w / 2.0 - 0.1, pad_z + 2.6)], yy, yy + wall).rot("x", 90).move(0.0, 2.0 * yy + wall, 0.0))
            pads = piece if pads is None else pads.join(piece)
        b.part(f"{pre}.aux_bracket", sp.solid(pads))

        # ---- axle bumper, on the frame above the axle tube ----------------------------------
        bx = L.rail_x_local - 1.75  # under the rail's lower flange, clear of the spring plate
        bumper = Solid.rbox(2.3, 3.0, 2.5, 0.5, rt=0.0, rb=0.6, taper=0.0).move(bx, 0.0, L.frame_z - 2.7)
        bumper.join(Solid.block(bx - 1.3, bx + 1.3, -1.9, 1.9, L.frame_z - 0.22, L.frame_z))
        bumper.join(Solid.cyl(0.1875, L.frame_z - 0.05, L.frame_z + 0.85, 12).move(bx, 0.0, 0.0))
        b.part(f"{pre}.axle_bumper", sp.solid(bumper))
        b.fasteners(f"{pre}.axle_bumper.nut", f"{word} axle bumper nut", fasteners.nut_mesh(DRAWN["bumper_nut"]), [(sp.p(bx, 0.0, L.frame_z + L.rail_t), (0.0, 0.0, 1.0))])

        # ---- shock, its frame bracket and its fasteners ---------------------------------------
        lower = Vector(shock_lower(L, name))
        upper = Vector(shock_upper(L, name))
        axis = (upper - lower).normalized()
        length = (upper - lower).length
        low, high = L.shock_range
        if not low < length < high:
            raise ValueError(f"rear shock drawn {length:.2f} in long; the published range is {low} to {high} in")
        b.part(f"{pre}.shock", springs.shock(length, 2.1, lower="eye", upper="stud"), at=tuple(lower), aim=tuple(axis), material=["paint_chassis_black", "rubber_black", "steel_machined"])
        s = sp.sign
        # bracket: a shelf from the stud out through the rail's open side to a tab on the web, lipped fore and aft
        web = L.rail_x_local + L.spring_x - L.rail_t - abs(upper.x)  # the web's inner face, from the stud

        def xs(a, c):  # an outboard x range, on this side
            return (a, c) if s > 0 else (-c, -a)
        plate = Solid.block(*xs(-1.3, web), -1.3, 1.3, -0.07, 0.07)
        plate.join(Solid.block(*xs(web - 0.14, web), -1.3, 1.3, -2.4, 0.07))
        plate.join(*[Solid.block(*xs(-1.3, web - 0.14), e - 0.07, e + 0.07, -0.6, 0.0) for e in (-1.23, 1.23)])
        plate.cut(Solid.cyl(0.24, -0.5, 0.5, 12))
        b.part(f"{pre}.shock_bracket", plate, at=tuple(upper))
        b.fasteners(f"{pre}.shock.upper_nut", f"{word} rear shock upper stud nut", fasteners.nut_mesh(DRAWN["shock_upper_nut"]), [(tuple(upper + axis * 0.44), tuple(axis))])
        nominal, length = DRAWN["shock_lower_bolt"]
        head_x = lower.x + s * (0.68 + 0.14 if s > 0 else 0.82)
        b.fasteners(f"{pre}.shock.lower_bolt", f"{word} rear shock lower bolt", kit.bolt_nut_mesh(nominal, length, 1.64), [((head_x, lower.y, lower.z), (s, 0.0, 0.0))])
