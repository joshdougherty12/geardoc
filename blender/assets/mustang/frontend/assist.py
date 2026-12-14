"""Power steering: the control valve on the center link's left end and the assist cylinder."""

import math

from mathutils import Vector

from f150 import fasteners
from f150.shapes import cyl_between, tube_between, xcyl, xprism, xtube
from f150.solid import Solid, lugs, obround, rrect

from ...common import bearings, kit
from . import forms
from .layout import frame
from .linkage import EYE

# Sizes the sources do not print, drawn at these sizes.
DRAWN = {
    "stud_nut": "9/16",
    "clamp_bolt": ("5/16", 1.1),
    "housing_bolt": ("5/16", 0.75),
    "cap_screw": ("1/4", 0.5),
    "spring_nut": "5/16",
    "rod_nut": "7/16",
    "bracket_bolt": ("3/8", 0.75),
}

# Valve: (x, y, z, way out) of the four ports' faces, from the valve's own axis
PORTS = {
    "pressure": (12.90, -0.20, 1.10, (0.0, 0.0, 1.0)),
    "return": (14.15, 0.10, 1.10, (0.0, 0.0, 1.0)),
    "lower": (13.00, 0.27, -1.01, (0.0, 0.259, -0.966)),
    "upper": (14.15, 0.95, -0.44, (0.0, 0.906, -0.423)),
}
BOSS = 0.10  # a port's boss stands this far out
CYL_PORTS = {"lower": (10.15, -70.0), "upper": (10.75, -40.0)}  # (along the cylinder, degrees up from straight ahead)
CYL_PORT_R = 1.02
# housing to sleeve bolts, and the spring cap's screws: (y, z) from the valve's axis, up and back on one side and down and forward on
# the other, below the Pitman arm as it sweeps over the valve at full lock
BOLTS = [(1.12 * math.sin(math.radians(a)), 1.12 * math.cos(math.radians(a))) for a in (70.0, 250.0)]
SCREWS = [(1.04 * math.sin(math.radians(a)), 1.04 * math.cos(math.radians(a))) for a in (70.0, 250.0)]


def port(L, name):
    """A valve port's face and the way out of it."""
    x, dy, dz, out = PORTS[name]
    y, z = L.link_yz
    out = Vector(out)
    return Vector((x, y + dy, z + dz)) + out * BOSS, out


def cylinder_port(L, name):
    s, deg = CYL_PORTS[name]
    a = math.radians(deg)
    out = (L.cyl.to_3x3() @ Vector((math.sin(a), math.cos(a), 0.0))).normalized()
    return L.cyl @ Vector((0.0, 0.0, s)) + out * CYL_PORT_R, out


def _valve(b, L):
    pre = "steering.control_valve"
    x0, x1, x2, x3 = L.valve_x
    y, z = L.link_yz
    r, h = L.valve_sleeve_r, L.valve_half
    ball = L.valve_ball
    up = L.up_sec
    out = (1.0, 0.0, 0.0)
    b.assembly(pre, at=tuple(ball))

    def part(name, solid, at_x=None, **kw):
        b.part(f"{pre}.{name}", solid, origin=(at_x, y, z) if at_x is not None else None, **kw)

    flange = lugs([(y, z, r + 0.10)] + [(y + dy, z + dz, 0.31) for dy, dz in BOLTS], 0.3, 7)
    sleeve = xcyl(r, x0, x1 - 0.02, y, z, 32, chamfer=0.05)
    sleeve.fuse(xprism(flange, x1 - 0.22, x1))
    sleeve.cut(xcyl(0.425, x0 - 0.5, x0 + 1.4, y, z, 20), xcyl(0.68, x0 + 1.3, x1 + 0.5, y, z, 26))
    slot = Solid.prism(obround(1.0, 0.72, 6), 0.2, 1.6).transform(frame(ball, up, (1.0, 0.0, 0.0)))
    sleeve.cut(slot)
    part("sleeve", sleeve, (x0 + x1) / 2.0)
    cx = x0 + 0.42
    clamp = xtube(r + 0.10, r, cx - 0.24, cx + 0.24, y, z, 28)
    for s in (-1.0, 1.0):  # the ears hang below the sleeve
        y0, y1 = sorted((y + s * 0.07, y + s * 0.23))
        clamp.join(Solid.block(cx - 0.24, cx + 0.24, y0, y1, z - r - 0.60, z - r, chamfer=0.03))
    part("sleeve_clamp", clamp, cx)
    b.fasteners(f"{pre}.sleeve_clamp.bolt", "Valve sleeve clamp bolt", kit.bolt_nut_mesh(*DRAWN["clamp_bolt"], 0.46), [((cx, y + 0.23, z - r - 0.36), (0.0, 1.0, 0.0))])
    px = x0 + 0.95
    b.part(f"{pre}.roll_pin", Solid.tube(0.10, 0.05, -r - 0.04, r + 0.04, 10).move(px, y, z), origin=(px, y, z))
    plug = kit.plug_mesh_solid(0.25, 0.25, drive="hex", head_h=0.16, hex_af=0.375)
    b.part(f"{pre}.lube_plug", plug, at=tuple(ball - up * r), aim=tuple(-up))

    # inside the sleeve: the ball stud between its seats
    rise = L.arm_c - L.ball_c
    stud = Solid.sphere(0.48, 18, 10)
    stud.join(Solid.revolve([(0.0, 0.2), (0.30, 0.2), (0.31, rise - EYE), (0.27, rise + EYE), (0.235, rise + EYE + 0.02), (0.235, rise + EYE + 0.62), (0.0, rise + EYE + 0.62)], 16))
    b.part(f"{pre}.ball_stud", stud.aim(up, ball), origin=tuple(ball))
    b.fasteners(f"{pre}.stud_nut", "Control valve ball stud nut", forms.castle_nut(DRAWN["stud_nut"], 0.80), [(tuple(ball + up * (rise + EYE)), tuple(up))])
    boot = Solid.revolve([(0.29, rise - EYE - 0.02), (0.40, rise - EYE - 0.04), (0.50, r + 0.06), (0.70, r + 0.02), (0.70, r - 0.16), (0.29, r - 0.16)], 24, closed=True).aim(up, ball)
    boot.join(xtube(r + 0.05, r, ball.x - 0.72, ball.x - 0.52, y, z, 26), xtube(r + 0.05, r, ball.x + 0.52, ball.x + 0.72, y, z, 26), material=1)
    part("dust_shield", boot, ball.x, material=["rubber_black", "steel_stamped"])
    socket = xtube(0.66, 0.54, ball.x - 0.75, ball.x + 0.95, y, z, 24)
    socket.cut(slot)
    part("ball_socket", socket, ball.x)
    cup = [(0.12, -0.62), (0.52, -0.62), (0.52, -0.24), (0.42, -0.24), (0.12, -0.47)]
    part("stud_seat_inner", forms.xrev(cup, 20, closed=True).move(ball.x, y, z), ball.x - 0.5)
    part("stud_seat_outer", forms.xrev([(rr, -xx) for rr, xx in cup][::-1], 20, closed=True).move(ball.x, y, z), ball.x + 0.5)
    part("bumper", xcyl(0.40, ball.x + 0.63, ball.x + 0.72, y, z, 18).join(Solid.helix(0.32, 0.04, 0.10, 1.4, 10, 4).aim(out, (ball.x + 0.74, y, z))), ball.x + 0.7)
    sx = ball.x + 1.0
    part("travel_stop", Solid.prism(rrect(0.5, 0.5, 0.05, 2), -0.10, 0.10).cut(Solid.cyl(0.19, -1.0, 1.0, 12)).aim(out, (sx, y, z)).join(xtube(0.53, 0.30, sx - 0.10, sx + 0.10, y, z, 20)), sx)
    b.part(f"{pre}.stop_pin", Solid.cyl(0.05, 0.34, 0.66, 8).move(sx, y, z), origin=(sx, y, z + 0.5))
    bolt = xcyl(0.15, x1 - 0.2, x3 - 0.22, y, z, 12)
    bolt.join(xcyl(0.27, x1 - 0.20, x1 - 0.04, y, z, 6))
    part("spool_bolt", bolt, x1)

    # housing with its four ports
    body = xprism(rrect(2.0 * h, 2.0 * h, 0.5, 4, centre=(y, z)), x1, x2)
    f2 = lugs([(y, z, r + 0.16)] + [(y + dy, z + dz, 0.28) for dy, dz in SCREWS], 0.3, 7)
    extra = [xprism(flange, x1, x1 + 0.24), xprism(f2, x2 - 0.24, x2)]
    for name in PORTS:
        p, way = port(L, name)
        extra.append(cyl_between(p - way * 0.5, p, 0.42, 18, chamfer=0.03))
    body.fuse(*extra)
    body.cut(xcyl(0.60, x1 - 0.5, x2 + 0.5, y, z, 26))
    part("housing", body, (x1 + x2) / 2.0)
    b.fasteners(f"{pre}.housing.bolt", "Valve housing bolt", fasteners.bolt_mesh(*DRAWN["housing_bolt"]), [((x1 - 0.22, y + dy, z + dz), (-1.0, 0.0, 0.0)) for dy, dz in BOLTS])
    spool = [(0.17, x1 + 0.12), (0.42, x1 + 0.12)]
    for k in range(3):
        c = x1 + 0.75 + 0.6 * k
        spool += [(0.42, c - 0.12), (0.34, c - 0.10), (0.34, c + 0.10), (0.42, c + 0.12)]
    spool += [(0.42, x2 - 0.12), (0.17, x2 - 0.12)]
    part("spool", forms.xrev(spool, 22, closed=True).move(0.0, y, z), (x1 + x2) / 2.0)
    for k, s in enumerate((1.0, -1.0), start=1):
        edge = x1 if s > 0 else x2
        a0, a1 = sorted((edge + s * 0.04, edge + s * 0.22))
        b.part(f"{pre}.spool_bushing", xtube(0.60, 0.43, a0, a1, y, z, 22), index=k, origin=((a0 + a1) / 2.0, y, z))
        c = edge + s * 0.30
        b.part(f"{pre}.spool_seal", xtube(0.58, 0.425, c - 0.07, c + 0.07, y, z, 22), index=k, origin=(c, y, z))
    adapter = xprism(f2, x2, x2 + 0.14)
    adapter.fuse(xcyl(0.56, x2 + 0.13, x2 + 0.30, y, z, 22))
    part("adapter", adapter.cut(xcyl(0.19, x2 - 1.0, x2 + 1.0, y, z, 12)), x2)
    s0, s1 = x2 + 0.32, x2 + 0.92
    spring = Solid.helix(0.44, 0.055, 0.15, 3.0, 12, 5).aim(out, (s0 + 0.08, y, z))
    spring.join(xtube(0.56, 0.18, s0, s0 + 0.06, y, z, 20), xtube(0.56, 0.18, s1, s1 + 0.06, y, z, 20), xtube(0.24, 0.17, s0, s1, y, z, 14))
    part("centering_spring", spring, s0)
    b.fasteners(f"{pre}.centering_spring.nut", "Valve centering spring nut", fasteners.nut_mesh(DRAWN["spring_nut"], "hex"), [((s1 + 0.06, y, z), out)])
    f = x2 + 0.14
    cap = xprism(f2, f, f + 0.10)
    cap.join(forms.xrev([(0.72, f + 0.08), (0.70, x3 - 0.30), (0.60, x3 - 0.08), (0.42, x3), (0.0, x3)], 28).move(0.0, y, z))
    part("spring_cap", cap, f)
    b.fasteners(f"{pre}.spring_cap.screw", "Spring cap screw", fasteners.bolt_mesh(*DRAWN["cap_screw"], head="hex", finish="zinc_plated"), [((f + 0.10, y + dy, z + dz), out) for dy, dz in SCREWS])
    reaction = kit.plug_mesh_solid(0.375, 0.5, drive="hex", head_h=0.18, hex_af=0.5)
    b.part(f"{pre}.reaction_valve", reaction, at=((x1 + x2) / 2.0 + 0.1, y, z - h), aim=(0.0, 0.0, -1.0))
    p, way = port(L, "return")
    b.part(f"{pre}.relief_valve", Solid.tube(0.20, 0.08, -0.40, -0.03, 14), at=tuple(p), aim=tuple(way))


def _cylinder(b, L):
    pre = "steering.assist_cylinder"
    m, r = L.cyl, L.cyl_r
    end = L.cyl_body
    y = L.link_yz[0]
    at = lambda s: tuple(m @ Vector((0.0, 0.0, s)))
    along = tuple(m.to_3x3() @ Vector((0.0, 0.0, 1.0)))
    b.assembly(pre, at=at(0.0))
    body = Solid.revolve([(0.0, -0.78), (0.50, -0.78), (0.68, -0.62), (0.70, 0.55), (0.60, 0.75), (0.60, 0.95), (r, 1.10), (r, 9.60), (0.0, 9.60)], 32)
    hexes = Solid.prism([((r + 0.13) * math.cos(math.radians(60.0 * k + 30.0)), (r + 0.13) * math.sin(math.radians(60.0 * k + 30.0))) for k in range(6)], 9.50, 11.05)
    body.fuse(hexes, Solid.cyl(0.72, 11.0, end, 26, chamfer=0.05))
    body.cut(Solid.cyl(0.46, 10.1, end + 0.5, 24))
    body.transform(m)
    for name in CYL_PORTS:
        p, way = cylinder_port(L, name)
        body.fuse(cyl_between(p - way * 0.35, p, 0.36, 16))
    ball = L.cyl_ball
    body.join(cyl_between(ball, (ball.x, y + 0.52, ball.z), 0.28, 16), cyl_between((ball.x, y + 0.52, ball.z), (ball.x, y - 0.52, ball.z), 0.27, 16), cyl_between((ball.x, y - 0.52, ball.z), (ball.x, y - 1.12, ball.z), 0.235, 14), material=1)
    boot = Solid.revolve([(0.29, 0.40), (0.60, 0.40), (0.58, 0.50), (0.36, 0.49), (0.29, 0.49)], 20, closed=True).aim((0.0, -1.0, 0.0), ball)
    body.join(boot, material=2)
    b.part(f"{pre}.body", body, origin=at(0.0), material=["paint_satin_black", "steel_machined", "rubber_black"])
    b.fasteners(f"{pre}.stud_nut", "Assist cylinder ball stud nut", forms.castle_nut(DRAWN["stud_nut"], 0.80), [((ball.x, y - 0.52, ball.z), (0.0, -1.0, 0.0))])

    mid = L.cyl_len
    rod = Solid.revolve([(0.0, 4.60), (0.80, 4.60), (0.80, 5.10), (L.rod_r, 5.10), (L.rod_r, mid - 0.50), (0.21, mid - 0.48), (0.21, mid + 1.40), (0.0, mid + 1.45)], 24)
    b.part(f"{pre}.rod", rod.transform(m), origin=at(mid))
    ring = lambda name, ro, s0, s1, ri=L.rod_r + 0.005: b.part(f"{pre}.{name}", Solid.tube(ro, ri, s0, s1, 22).transform(m), origin=at((s0 + s1) / 2.0))
    ring("seal_inner", 0.45, 10.15, 10.33)
    ring("seal_insert", 0.45, 10.34, 10.46)
    ring("seal_outer", 0.45, 10.47, 10.65)
    ring("seal_retainer", 0.45, 10.66, 10.78)
    ring("wiper", 0.44, 10.79, 10.95)
    ring("scraper", 0.45, 10.96, 11.04)
    b.part(f"{pre}.snap_ring", bearings.snap_ring(0.84, 0.07, 60.0).mesh("fe_cylinder_snap_ring"), at=at(11.11), aim=along)
    for k, name in enumerate(CYL_PORTS, start=1):
        p, way = cylinder_port(L, name)
        b.part(f"{pre}.tube_seat", Solid.revolve([(0.08, -0.3), (0.2, -0.3), (0.2, -0.12), (0.1, -0.02), (0.08, -0.02)], 14, closed=True), index=k, at=tuple(p), aim=tuple(way))

    # the rod's end: rubber each side of the bracket, nut and pressed locknut
    def rubber(side):
        pts = [(0.22, 0.10), (0.46, 0.10), (0.56, 0.20), (0.56, 0.36), (0.46, 0.44), (0.22, 0.44)]
        cup = [(0.22, 0.43), (0.62, 0.43), (0.62, 0.49), (0.22, 0.49)]
        s = Solid.revolve([(a, side * h) for a, h in pts], 22, closed=True)
        s.join(Solid.revolve([(a, side * h) for a, h in cup], 22, closed=True), material=1)
        return s.transform(m @ _shift(mid))

    mats = ["rubber_black", "zinc_plated"]
    b.part("steering.cylinder_insulator_inner", rubber(-1.0), origin=at(mid - 0.3), material=mats)
    b.part("steering.cylinder_insulator_outer", rubber(1.0), origin=at(mid + 0.3), material=mats)
    nut = fasteners.nut_mesh(DRAWN["rod_nut"], "hex")
    t = fasteners.HEX_NUT[DRAWN["rod_nut"]][1]
    b.fasteners(f"{pre}.rod_nut", "Assist cylinder rod nut", nut, [(at(mid + 0.49), along)])
    b.fasteners(f"{pre}.rod_lock_nut", "Assist cylinder rod locknut", fasteners.nut_mesh(DRAWN["rod_nut"], "jam", thickness_in=0.12), [(at(mid + 0.49 + t), along)])
    _bracket(b, L)


def _shift(s):
    from mathutils import Matrix

    return Matrix.Translation((0.0, 0.0, s))


def _bracket(b, L):
    """Pressed bracket hung under the left rail: a flange bolted up into the rail's bottom, a tab up its inner face,
    and a plate down to the rod's eye."""
    e = L.rod_end
    face = L.gear_face
    rail = lambda y: -0.80 - 0.11 * (y - 11.3)  # the rail's underside slopes down toward the back here
    y0, y1 = e.y - 0.75, e.y + 1.30
    t = 0.16
    flange = xprism([(y0, rail(y0) - t), (y1, rail(y1) - t), (y1, rail(y1)), (y0, rail(y0))], face - 0.18, e.x + 0.30)
    plate = xprism(lugs([(e.y, e.z, 0.78), (e.y - 0.45, rail(e.y - 0.45) - 0.1, 0.30), (e.y + 1.0, rail(e.y + 1.0) - 0.1, 0.30)], 0.4, 8), e.x - 0.10, e.x + 0.10)
    ty = (e.y + 0.35, e.y + 1.30)
    plate.fuse(flange, Solid.block(face - 0.18, face, ty[0], ty[1], rail(ty[1]) - t, rail(ty[0]) + 1.15, chamfer=0.05))
    plate.cut(xcyl(0.26, e.x - 1.0, e.x + 1.0, e.y, e.z, 14))
    b.part("steering.cylinder_bracket", plate, origin=(e.x, e.y, rail(e.y)))
    bolt = fasteners.bolt_mesh(*DRAWN["bracket_bolt"], head="washer")
    b.fasteners("steering.cylinder_bracket.side_bolt", "Cylinder bracket side bolt", bolt, [((face - 0.18, e.y + 0.85, rail(e.y) + 0.55), (-1.0, 0.0, 0.0))])
    by = e.y + 0.2
    b.fasteners("steering.cylinder_bracket.bottom_bolt", "Cylinder bracket bottom bolt", bolt, [((e.x - 1.25, by, rail(by) - t), (0.0, 0.0, -1.0))])


def build(b, L):
    _valve(b, L)
    _cylinder(b, L)
