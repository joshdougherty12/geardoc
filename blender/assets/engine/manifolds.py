"""Intake and exhaust manifolds, the intake gasket and the thirteen fasteners that hold both to the head."""

from mathutils import Vector

from f150 import fasteners
from f150.shapes import cyl_between, hex_bar, xcyl, ycyl, yprism, zprism
from f150.solid import Solid, fillet_path, lugs

from .layout import DRAWN

PAD_HALF = 0.92


def _fastener_points(L):
    """(y, z) of the thirteen fasteners in the reference's numbering."""
    return [(y, L.manifold_upper_z) for y in L.manifold_upper_y] + [(y, L.manifold_lower_z) for y in L.manifold_lower_y]


def _pad(L, y, gasket):
    x1 = L.head_right - (L.manifold_gasket_t if gasket else 0.0)
    return Solid.block(L.manifold_bolt_x, x1, y - PAD_HALF, y + PAD_HALF, L.port_z - 1.0, L.port_z + 1.0, chamfer=0.06)


def _bolt_reliefs(L):
    return [xcyl(0.22, L.head_right - 1.0, L.head_right + 0.1, y, z, 12) for y, z in _fastener_points(L)]


def intake_manifold(L):
    lx, lz, lr = L.intake_log
    pz = L.port_z
    log = ycyl(lr, L.int_y[1] - 0.75, L.int_y[6] + 0.75, lx, lz, 32, chamfer=0.3)
    extras = []
    bores = []
    for n in range(1, 7):
        y = L.int_y[n]
        path = fillet_path([(L.head_right - 0.05, y, pz), (L.head_right - 1.25, y, pz + 0.05), (lx + 0.35, y, lz - 0.35)], 0.7, 6)
        extras.append(Solid.pipe(path, 0.82, 20))
        extras.append(_pad(L, y, gasket=True))
        bores.append(Solid.pipe([(L.head_right + 0.2, y, pz)] + path[1:], 0.64, 16))
    # Carburetor riser and pad, and the hot spot underneath that bolts to the exhaust manifold.
    cx, cy, cz = L.carb_x, L.carb_y, L.carb_flange_z
    extras.append(Solid.cyl(1.32, lz, cz - 0.1, 28).move(cx, cy, 0.0))
    extras.append(zprism(lugs([(cx, cy - L.carb_stud_dy, 0.52), (cx, cy + L.carb_stud_dy, 0.52), (cx, cy, 1.42)], 0.5, 10), cz - 0.32, cz))
    extras.append(Solid.block(lx - 1.05, lx + 0.75, cy - 0.95, cy + 0.95, pz - 0.15, lz, chamfer=0.1))
    # PCV and brake booster vacuum fittings.
    extras.append(cyl_between(L.pcv_port - Vector((0.0, 0.0, 0.5)), L.pcv_port + Vector((0.0, 0.0, 0.3)), 0.22, 12))
    extras.append(Solid.cyl(0.32, lz, lz + lr + 0.25, 6).move(lx, L.int_y[6] - 0.9, 0.0))
    manifold = log.fuse(*extras)
    cuts = bores + _bolt_reliefs(L)
    cuts.append(ycyl(lr - 0.2, L.int_y[1] - 0.5, L.int_y[6] + 0.5, lx, lz, 24))
    cuts.append(Solid.cyl(0.845, lz, cz + 0.2, 28).move(cx, cy, 0.0))
    cuts.append(cyl_between(L.pcv_port - Vector((0.0, 0.0, 0.6)), L.pcv_port + Vector((0.0, 0.0, 0.4)), 0.14, 8))
    manifold.cut(*cuts)
    # The two carburetor studs.
    for s in (-1.0, 1.0):
        stud = fasteners.stud("3/8", 2.05).move(cx, cy + s * L.carb_stud_dy, cz - 0.4)
        manifold.join(stud, material=1)
    return manifold


def exhaust_manifold(L):
    lx, lz, lr = L.exhaust_log
    pz = L.port_z
    log = ycyl(lr, L.exh_y[1] - 0.7, L.exh_y[6] + 0.7, lx, lz, 32, chamfer=0.3)
    extras = []
    bores = []
    for n in range(1, 7):
        y = L.exh_y[n]
        path = fillet_path([(L.head_right - 0.05, y, pz), (L.head_right - 1.15, y, pz - 0.05), (lx, y, lz + 0.3)], 0.65, 6)
        extras.append(Solid.pipe(path, 0.76, 20))
        extras.append(_pad(L, y, gasket=False))
        bores.append(Solid.pipe([(L.head_right + 0.2, y, pz)] + path[1:], 0.60, 16))
    cy = L.mid_y
    # Outlet down to the exhaust pipe, with its two-stud flange.
    out_path = [(lx, cy, lz - 0.2), (lx - 0.15, cy, lz - 1.6), (lx - 0.3, cy, lz - 2.7)]
    extras.append(Solid.pipe(out_path, 1.08, 24))
    fz = lz - 2.7
    extras.append(zprism(lugs([(lx - 0.3, cy - 1.6, 0.48), (lx - 0.3, cy + 1.6, 0.48), (lx - 0.3, cy, 1.3)], 0.48, 10), fz - 0.1, fz + 0.38))
    # Boss under the intake manifold's hot spot.
    ix = L.intake_log[0]
    extras.append(Solid.block(ix - 1.0, lx + 0.3, cy - 0.9, cy + 0.9, lz, pz - 0.15, chamfer=0.1))
    manifold = log.fuse(*extras)
    cuts = bores + _bolt_reliefs(L)
    cuts.append(ycyl(lr - 0.22, L.exh_y[1] - 0.45, L.exh_y[6] + 0.45, lx, lz, 24))
    cuts.append(Solid.pipe([out_path[0], out_path[1], (lx - 0.33, cy, lz - 3.0)], 0.86, 20))
    manifold.cut(*cuts)
    for s in (-1.0, 1.0):
        stud = fasteners.stud(DRAWN["exhaust_flange_stud"], 1.7).rot("x", 180).move(lx - 0.3, cy + s * 1.6, fz + 0.3)
        manifold.join(stud, material=1)
    return manifold


def intake_gasket(L):
    gasket = None
    for n in range(1, 7):
        y = L.int_y[n]
        pad = Solid.block(L.head_right - L.manifold_gasket_t, L.head_right, y - PAD_HALF, y + PAD_HALF, L.port_z - 1.0, L.port_z + 1.0)
        gasket = pad if gasket is None else gasket.join(pad)
    cuts = [xcyl(0.76, L.head_right - 0.2, L.head_right + 0.2, L.int_y[n], L.port_z, 24) for n in range(1, 7)]
    return gasket.cut(*cuts, *_bolt_reliefs(L))


def throttle_bracket(L):
    """Accelerator cable bracket: a foot on the head's manifold-side ledge, a post, and an arm out to the cable's line."""
    y = L.carb_y + 2.55  # between two head bolts
    x0 = L.head_right + 0.05
    z0 = L.head_ledge
    z_top = L.carb_base[2] + 1.40
    foot = Solid.block(x0, x0 + 0.75, y - 0.45, y + 0.45, z0, z0 + 0.10)
    post = Solid.block(x0, x0 + 0.10, y - 0.45, y + 0.45, z0, z_top)
    x_cable = L.carb_x + 2.0
    arm = Solid.block(x_cable - 0.6, x0 + 0.10, y - 0.05, y + 0.05, z_top - 1.0, z_top)
    arm.cut(ycyl(0.20, y - 0.3, y + 0.3, x_cable, z_top - 0.5, 12))
    return foot.join(post, arm)


def build(b, L):
    b.part("eng.manifold.intake", intake_manifold(L), origin=(L.intake_log[0], L.mid_y, L.intake_log[1]), material=["aluminum_cast", "zinc_plated"])
    b.part("eng.manifold.exhaust", exhaust_manifold(L), origin=(L.exhaust_log[0], L.mid_y, L.exhaust_log[1]), material=["cast_iron", "steel_black_oxide"])
    b.part("eng.manifold.gasket", intake_gasket(L))
    bolt = fasteners.bolt_mesh("3/8", 1.25, head="washer", washer_od_in=1.0)
    nut = fasteners.nut_mesh(DRAWN["manifold_stud_nut"], style="washer", washer_od_in=1.0)
    placements = []
    for position, (y, z) in enumerate(_fastener_points(L), start=1):
        mesh = nut if position in L.manifold_nuts else bolt
        placements.append(((L.manifold_bolt_x, y, z), (-1.0, 0.0, 0.0), mesh))
    b.fasteners("eng.manifold.fastener", "Manifold fastener", bolt, placements)
    b.part("eng.throttle_bracket", throttle_bracket(L))
