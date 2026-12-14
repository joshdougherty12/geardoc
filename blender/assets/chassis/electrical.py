"""Electrical: the battery on its tray, the starter relay with its fuse links and the external regulator on the
right apron, the ignition module and its connectors on the left apron, the inline connectors under the dash, the
clutch lockout switch, the tank selector switch, and every wire of the reference's wire table as a length of
harness: battery and starter cables, the charging circuit to the alternator, the cowl harness across the dash
panel and through its grommet, the run under the instrument panel to the ignition switch, the cluster and the
selector switch, and the frame harness back to the selector valve and both tank senders.

Published (the reference's wire table, connector list and component locations): which wire runs from where to
where, its colour and circuit, which connector it passes, which side of the truck each part is on, the battery
group's case size and the two cable lengths. Every position and every route here is an estimate made to agree
with those statements and to clear the parts round them. Parts the model does not draw (the ignition switch on
the column, the fuse panel, the cluster's connector, the ground screws) are wire ends where they would be.

Bundles: the wires that run together are laid side by side round a centre line (a trunk) and covered with a
black harness covering, as the factory taped them; they are bare where they leave a bundle.
"""

import math

from mathutils import Matrix, Vector

from f150 import fasteners
from f150.shapes import xcyl, ycyl
from f150.solid import Solid, fillet_path

from ..engine import ports
from . import fuel, plumbing, steering

DRAWN = {
    "wire_od": 0.14,  # one insulated wire, 14 to 18 gauge
    "link_od": 0.2,  # fuse links
    "output_od": 0.2,  # circuit 38, alternator output (10 gauge)
    "cable_od": 0.44,  # battery positive and starter cables
    "ground_cable_od": 0.4,
    "selector_nut": "1/2",  # the published 1/2-28 panel nut, drawn on the 1/2 in table
}

WIRE_R = DRAWN["wire_od"] / 2.0
SP = 0.15  # wire to wire in a bundle
CABLE_R = DRAWN["cable_od"] / 2.0

# ---- places, vehicle frame (inches) ----------------------------------------------------------------------------------
RELAY = (-24.9, -23.0, -2.6, -0.4, 38.6, 40.6)  # starter relay body: x0, x1, y0, y1, z0, z1 (bracket on the right apron)
STUDS = {"B": (-2.05, 40.1, 0.16), "M": (-0.95, 40.1, 0.16), "S": (-1.5, 39.05, 0.1), "I": (-0.75, 39.05, 0.1)}  # y, z, r
STUD_LEN = 0.75
LUG_X = {"B": -22.95, "M": -22.95, "J": -22.83}  # ring terminals on the studs: inner face (0.1 thick)
BARREL = (0.75, 1.15)  # cable lugs' crimp barrels: from, to above the stud's centre
REGULATOR = (-24.9, -23.5, 0.6, 3.6, 35.2, 37.2)  # external regulator, below and behind the relay
MODULE = (23.6, 24.95, 7.0, 11.4, 36.6, 39.0)  # ignition module on the left apron
GROMMET = Vector((23.2, 26.04, 42.0))  # harness grommet in the dash panel, driver side (cab.dash_panel cuts its hole)
GROMMET_HOLE = 1.02
GROMMET_CUT = 1.07  # the panel's hole, a little over the grommet's groove (its 20 sides against the hole's 24)
SPLICE = {
    "203": Vector((-21.6, -0.4, 40.6)),
    "202": Vector((-21.6, 1.6, 39.6)),
    "216": Vector((21.9, 1.2, 39.6)),
}
CONN_LEN = 1.2
C121 = Vector((25.7, 30.6, 42.2))  # cab-to-engine connectors, outboard of the cab branch behind the kick panel
C127 = Vector((25.7, 30.6, 43.7))
# the tank wires' places in the breakout to and from C127 (and so its cavities, seen from the cab side)
C127_SLOTS = {"fuel_w673": (0.08, 0.08), "fuel_w675": (-0.08, 0.08), "fuel_w674": (-0.08, -0.08), "fuel_w57": (0.08, -0.08)}
GROMMET_BORES = ((-0.1, 0.12), (0.1, 0.12), (-0.24, -0.12), (-0.08, -0.12), (0.08, -0.12), (0.24, -0.12))  # module's pigtail grommet


def battery_box(L):
    d = L.spec.dim
    length, width, height = d("elec.battery.length"), d("elec.battery.width"), d("elec.battery.height")
    x1 = -18.175
    y0 = -18.95
    z0 = 30.6
    return x1 - width, x1, y0, y0 + length, z0, z0 + height


def posts(L):
    """(positive, negative) post centres on the battery's top: positive at the rear inboard corner."""
    x0, x1, y0, y1, z0, z1 = battery_box(L)
    return Vector((x1 - 1.0, y1 - 1.3, z1)), Vector((x1 - 1.0, y0 + 1.3, z1))


def post_clamp_ends(L):
    """Where the cables leave the post clamps' barrels: (point, direction). Positive toward the rear, negative inboard."""
    pos, neg = posts(L)
    z = pos.z + 0.45
    return (Vector((pos.x, pos.y + 1.3, z)), Vector((0.0, 1.0, 0.0))), (Vector((neg.x + 1.3, neg.y, z)), Vector((1.0, 0.0, 0.0)))


def stud(name):
    y, z, r = STUDS[name]
    return Vector((RELAY[1], y, z)), r


def barrel_top(name):
    p, _r = stud(name)
    return Vector((LUG_X[name] + 0.05, p.y, p.z + BARREL[1]))


# ---- connectors ------------------------------------------------------------------------------------------------------

class Conn:
    """An inline connector, both halves mated, lying along Y round ``centre``: wires pass through its cavities from
    one face to the other. ``cavities`` are (x, z) offsets from the centre. Face +1 is the +Y face."""

    def __init__(self, centre, cavities, width, height, length=CONN_LEN):
        self.c = Vector(centre)
        self.cav = list(cavities)
        self.w, self.h, self.len = width, height, length

    def face(self, k, side):
        dx, dz = self.cav[k]
        return self.c + Vector((dx, side * self.len / 2.0, dz))

    def solid(self):
        c, w, h, ln = self.c, self.w, self.h, self.len
        body = Solid.block(c.x - w / 2.0, c.x + w / 2.0, c.y - ln / 2.0, c.y + ln / 2.0, c.z - h / 2.0, c.z + h / 2.0, chamfer=0.04)
        body.join(Solid.block(c.x - w / 2.0 - 0.04, c.x + w / 2.0 + 0.04, c.y - 0.05, c.y + 0.05, c.z - h / 2.0 - 0.04, c.z + h / 2.0 + 0.04))
        body.join(Solid.block(c.x - 0.15, c.x + 0.15, c.y - 0.35, c.y + 0.25, c.z + h / 2.0, c.z + h / 2.0 + 0.12))  # lock
        body.cut(*[ycyl(WIRE_R + 0.02, c.y - ln, c.y + ln, c.x + dx, c.z + dz, 10) for dx, dz in self.cav])
        return body


def row(n, z=0.0, sp=0.16):
    return [((k - (n - 1) / 2.0) * sp, z) for k in range(n)]


def connectors(L):
    """Module side of C321/C323/C325 faces +Y (the module is behind them); the cab side of C121/C127 faces +Y;
    C610's cab side faces +Y."""
    xc = 23.675
    return {
        "c321": Conn((xc, 3.6, 39.3), row(3), 0.75, 0.42),
        "c323": Conn((xc, 3.6, 37.6), row(4), 0.9, 0.42),
        "c325": Conn((xc, 3.6, 40.9), row(4), 0.9, 0.42),
        "c610": Conn((-23.55, 2.1, 34.5), [(-0.09, 0.09), (0.09, 0.09), (-0.09, -0.09), (0.09, -0.09)], 0.6, 0.5),
        "c121": Conn(C121, [(-0.22, 0.12), (0.0, 0.12), (0.22, 0.12), (-0.22, -0.12), (0.0, -0.12), (0.22, -0.12)], 0.85, 0.62),
        "c127": Conn(C127, [(-sx, sz) for sx, sz in C127_SLOTS.values()], 0.6, 0.55),
    }


CAV = {
    "c321": {"20": 0, "32": 1},
    "c323": {"144": 0, "147": 1, "60": 2, "11": 3},
    "c325": {"16": 0},
    "c610": {"655": 0, "654": 1, "904": 2, "37": 3},
    "c121": {"32": 1},
    "c127": {name.split("_w")[1]: k for k, name in enumerate(C127_SLOTS)},
}


def c322(L):
    """Harness half of the distributor connector C322, on the plug at the end of the distributor's pigtail (engine
    model, ``ignition.stator``): the three engine-end wires pass through it."""
    end, prev = Vector((11.0, -15.1, 8.6)), Vector((10.3, -14.3, 7.9))
    along = (end - prev).normalized()
    plug_end = end + along * 0.80
    side = along.cross(Vector((0.0, 0.0, 1.0))).normalized()
    a = Vector(L.eng_dir(along))
    s = Vector(L.eng_dir(side))
    body = Solid.block(-0.36, 0.36, -0.24, 0.24, 0.0, 0.8, chamfer=0.04)
    body.join(Solid.block(-0.1, 0.1, 0.24, 0.34, 0.1, 0.6))
    body.cut(*[Solid.cyl(WIRE_R + 0.02, -0.5, 1.5, 10).move(0.17 * k, 0.0, 0.0) for k in (-1, 0, 1)])
    m = Matrix((s, a.cross(s), a)).transposed().to_4x4()
    m.translation = Vector(L.eng(plug_end + along * 0.01))
    return body.transform(m)


# ---- trunks ------------------------------------------------------------------------------------------------------------

def slot_xy(k):
    """Slot ``k`` in a round bundle: the centre, a ring of six, a ring of twelve."""
    if isinstance(k, tuple):
        return k
    if k == 0:
        return 0.0, 0.0
    if k <= 6:
        a = math.radians(60.0 * (k - 1))
        return SP * math.cos(a), SP * math.sin(a)
    a = math.radians(30.0 * (k - 7) + 15.0)
    return 2.0 * SP * math.cos(a), 2.0 * SP * math.sin(a)


class Trunk:
    """A bundle's centre line (corners only: each wire is rounded once, at the end)."""

    def __init__(self, points, slots, bend=1.0):
        self.path = [Vector(p) for p in points]
        self.slots = slots
        self.bend = bend
        self.frames = []
        n = len(self.path)
        for k in range(n):
            a = self.path[max(k - 1, 0)]
            b = self.path[min(k + 1, n - 1)]
            t = (b - a).normalized()
            ref = Vector((0.0, 0.0, 1.0)) if abs(t.z) < 0.9 else Vector((0.0, -1.0, 0.0))
            side = t.cross(ref).normalized()
            lift = side.cross(t).normalized()
            self.frames.append((side, lift))

    def at(self, k, name):
        sx, sz = slot_xy(self.slots[name])
        side, lift = self.frames[k]
        return self.path[k] + side * sx + lift * sz

    def run(self, name, ka=0, kb=-1):
        n = len(self.path)
        ka, kb = ka % n, kb % n
        step = 1 if kb >= ka else -1
        return [self.at(k, name) for k in range(ka, kb + step, step)]

    def radial(self, k, name, reach=0.4):
        """Out of the bundle at station ``k`` straight away from its centre line, past every other wire."""
        sx, sz = slot_xy(self.slots[name])
        side, lift = self.frames[k]
        r = math.hypot(sx, sz) or 1.0
        return self.at(k, name) + (side * sx + lift * sz) * (reach / r)

    def out(self, k, angle, reach):
        """A point ``reach`` from the centre line at station ``k``, at ``angle`` degrees round it (0 = side, 90 = lift)."""
        side, lift = self.frames[k]
        a = math.radians(angle)
        return self.path[k] + (side * math.cos(a) + lift * math.sin(a)) * reach

    def radius(self):
        return max(math.hypot(*slot_xy(k)) for k in self.slots.values()) + WIRE_R + 0.04


def trunks(L):
    g = GROMMET
    t = {}
    # A: from C610's cab side up the right apron, across the dash panel under the cowl and over the booster, to the grommet
    t["A"] = Trunk([(-23.55, 3.9, 34.55), (-24.0, 6.0, 36.0), (-24.0, 8.0, 38.6), (-24.0, 17.4, 42.6), (-24.0, 21.4, 44.2), (-23.2, 24.4, 45.5),
                    (-18.0, 25.35, 45.5), (19.0, 25.35, 45.5), (22.2, 25.0, 44.6), (g.x, 24.6, g.z)],
                   {"chg_w37": 1, "pwr_w37_ign": 2, "pwr_w38_lights": 6, "chg_w655": 3, "chg_w654": 4, "chg_w904": 5, "start_w32_relay": 0})
    # C: through the grommet into the cab, up to the corner under the instrument panel by the fuse panel
    t["C"] = Trunk([(g.x, 25.4, g.z), (g.x, 27.2, g.z), (24.0, 29.6, 42.8), (24.6, 31.4, 43.6), (24.6, 32.4, 44.0)],
                   {"ign_w20": 0, "chg_w655": 1, "chg_w654": 2, "chg_w904": 3, "pwr_w37_ign": 4, "pwr_w38_lights": 5, "ign_w11_tach": 6,
                    "start_w32_relay": 7, "ign_w32": 18, "fuel_w673": 8, "fuel_w57": 17, "fuel_w675": 9, "fuel_w674": 16,
                    "ign_w16_resistor": 10, "ign_w262": 11})
    # B: from the grommet forward along the left apron, over the ignition module, to its connectors
    t["B"] = Trunk([(g.x, 24.3, g.z), (24.0, 22.0, 41.4), (24.0, 14.0, 40.8), (21.8, 6.0, 41.0), (21.6, 1.6, 40.0)],
                   {"ign_w20": 0, "ign_w32": 4, "ign_w11_tach": 5, "ign_w16_resistor": 6, "ign_w262": 1})
    # B2: on from B's end, taped, to the front of C321 (the module's start and run wires)
    c321 = connectors(L)["c321"]
    cx = (c321.face(CAV["c321"]["20"], -1).x + c321.face(CAV["c321"]["32"], -1).x) / 2.0
    front = c321.c.y - CONN_LEN / 2.0 - 0.02
    t["B2"] = Trunk([t["B"].path[-1], (22.9, 2.0, 39.45), (cx, front - 0.6, c321.c.z), (cx, front, c321.c.z)],
                    {"ign_w20": (-0.08, 0.0), "ign_w32": (0.08, 0.0)}, 0.4)
    # D: from the corner across under the instrument panel's top, over the pedal support, to the selector switch
    t["D"] = Trunk([(24.6, 32.4, 44.0), (23.4, 32.4, 46.4), (15.6, 32.4, 46.4), (-3.3, 32.4, 46.4)],
                   {"chg_w655": 7, "chg_w654": 8, "ign_w11_tach": 9, "fuel_w30": 10, "fuel_w29": 11, "fuel_w673": 2, "fuel_w675": 1,
                    "fuel_w674": 5, "fuel_w57": 4, "fuel_w973": 3})
    # G: from the corner down, outboard of the pedal support and under its plates, to the ignition switch on the column
    ign = ignition_switch(L)
    t["G"] = Trunk([(24.6, 32.4, 44.0), (23.0, 33.6, 41.4), (19.0, 33.8, 40.6), (16.4, 33.6, 39.6), ign + Vector((0.1, 0.0, 1.3))],
                   {"ign_w20": 0, "chg_w904": 1, "pwr_w37_ign": 2, "ign_w16_resistor": 3, "ign_w262": 4, "start_w32_switch": 5, "fuel_w30": 6})
    # E: from the splices behind the relay inboard and down behind the alternator
    t["E"] = Trunk([(-21.5, 2.4, 39.5), (-20.0, 3.4, 37.0), (-16.0, 2.4, 32.8), (-12.2, 0.9, 31.4), (-10.8, -0.6, 30.6)],
                   {"chg_w904": 3, "chg_w36": 2, "chg_w38_output": 5, "chg_ext_w35": 6})
    # H: from the splices behind the relay down in front of the regulator to connector C610's engine side
    t["H"] = Trunk([(-21.6, 0.6, 40.1), (-22.4, 0.2, 37.6), (-23.4, 0.2, 35.4), (-23.55, 0.7, 34.5)],
                   {"chg_w655": 1, "chg_w904": 2, "chg_w654": 3, "chg_w37": 4})
    # K, K2: the tank wires' loop out of the cab branch to C127 and back; J2: C121's engine side back to the branch
    s2, s3 = t["C"].path[2], t["C"].path[3]
    t["K"] = Trunk([s3, (C127.x - 0.5, C127.y + 1.3, C127.z), (C127.x, C127.y + 1.3, C127.z), (C127.x, C127.y + CONN_LEN / 2.0 + 0.25, C127.z)], C127_SLOTS, 0.5)
    t["K2"] = Trunk([(C127.x, C127.y - CONN_LEN / 2.0 - 0.05, C127.z), (C127.x, C127.y - 1.4, C127.z - 0.1), s2], C127_SLOTS, 0.5)
    t["J2"] = Trunk([(C121.x, C121.y - CONN_LEN / 2.0 - 0.3, C121.z + 0.12), (C121.x, C121.y - 1.4, C121.z + 0.12), s2],
                    {"start_w32_relay": (0.0, 0.08), "ign_w32": (0.0, -0.08)}, 0.5)
    # F: from the grommet down the dash panel, under the left rail's top flange into its channel, back to the selector valve
    t["F"] = Trunk(frame_route(L), {"fuel_w673": 4, "fuel_w675": 1, "fuel_w674": 3, "fuel_w57": 2})
    return t


def frame_route(L):
    pts = [(23.2, 24.5, 41.9), (22.6, 25.0, 38.0), (21.6, 25.0, 31.0), (16.2, 24.9, 29.6), (14.6, 25.4, 28.4), (14.7, 27.4, 21.8), (15.6, 28.6, 21.4)]
    for y in (30.0, 34.0, 40.0, 46.0, 52.0, 58.0, 64.0):
        pts.append(channel_point(L, y))
    return pts


def channel_point(L, y):
    xo, _xi, zb, zt = L.rail(y)
    dz = min(fuel.ENGINE_TUBE_DZ + 1.05, zt - zb - 1.0)
    return (xo - L.rail_t - 0.6, y, zb + dz)


# (trunk, first station, last station, trim at start, trim at end): the harness covering
SLEEVES = {
    "loom_engine_rh": ("A", 0, 3, 0.0, 0.5),
    "loom_cowl": ("A", 4, -1, 0.0, 0.3),
    "loom_cab": ("C", 0, -1, 0.0, 0.0),
    "loom_apron_lh": ("B", 0, -1, 0.5, 0.0),
    "loom_dash": ("D", 0, -1, 0.0, 0.3),
    "loom_column": ("G", 0, -1, 0.0, 0.5),
    "loom_alternator": ("E", 0, -1, 0.0, 0.4),
    "loom_frame": ("F", 0, -1, 0.3, 0.3),
}


def trim(path, a, b):
    """The part of a polyline from arc length ``a`` to (length - ``b``)."""
    pts = [Vector(p) for p in path]
    total = sum((q - p).length for p, q in zip(pts, pts[1:]))

    def point_at(s):
        run = 0.0
        for p, q in zip(pts, pts[1:]):
            seg = (q - p).length
            if run + seg >= s:
                return p + (q - p) * ((s - run) / max(seg, 1e-9))
            run += seg
        return pts[-1]

    out = [point_at(a)]
    run = 0.0
    for p, q in zip(pts, pts[1:]):
        run += (q - p).length
        if a < run < total - b:
            out.append(q)
    out.append(point_at(total - b))
    return out


def sleeve_lines(L, name):
    """The covering's centre lines and radii: [(points, radius)]."""
    trunk, ka, kb, ta, tb = SLEEVES[name]
    T = trunks(L)
    t = T[trunk]
    n = len(t.path)
    pts = t.path[ka % n:(kb % n) + 1]
    if name == "loom_cab":  # the knot in front of the grommet, where the cowl, apron and frame branches meet the cab's
        pts = [GROMMET + Vector((0.0, -2.24, -0.04))] + pts
    if name == "loom_alternator":  # taped over both splices behind the relay
        pts = [SPLICE["203"] + Vector((0.0, -0.3, 0.15)), SPLICE["203"], SPLICE["202"]] + pts
    if name == "loom_engine_rh":  # from C610's cab side
        pts = [connectors(L)["c610"].c + Vector((0.0, CONN_LEN / 2.0 + 0.05, 0.0))] + pts
    if name == "loom_apron_lh":  # on over splice 216
        pts = pts + [SPLICE["216"]]
    if name == "loom_cowl":  # from just before the fuse links join
        pts = [pts[0] - (t.path[4] - t.path[3]).normalized() * 0.4] + pts
    out = [(trim(fillet_path([tuple(p) for p in pts], t.bend, 5), ta, tb), t.radius())]
    if name == "loom_alternator":  # and the branch down to C610's engine side
        h = T["H"]
        hp = h.path + [connectors(L)["c610"].c - Vector((0.0, CONN_LEN / 2.0 + 0.05, 0.0))]
        out.append((fillet_path([tuple(p) for p in hp], h.bend, 5), h.radius()))
    if name == "loom_apron_lh":  # and the branch to C321
        out.append((fillet_path([tuple(p) for p in T["B2"].path], T["B2"].bend, 5), T["B2"].radius()))
    if name == "loom_cab":  # and the breakouts to C121 and C127
        for k in ("K", "K2", "J2"):
            kp = T[k].path
            if k == "J2":
                kp = [Vector((C121.x, C121.y - CONN_LEN / 2.0 - 0.02, C121.z + 0.12))] + kp
            out.append((fillet_path([tuple(p) for p in kp], T[k].bend, 5), T[k].radius()))
    for which, toward in SPLICE_TAPES.get(name, ()):
        q = splice_points(L)[which]
        d = (Vector(toward) - q).normalized()
        out.append(([q - d * 0.3, q + d * 0.4], 0.2))
    return out


def sleeve(L, name):
    out = None
    for path, r in sleeve_lines(L, name):
        piece = Solid.pipe([tuple(p) for p in path], r, 14)
        if out is None:
            out = piece
        else:
            out.join(piece)
    return out


def splice101(L):
    """Splice 101: where circuit 37 has come out of the cowl harness, on the bundle's inboard side."""
    t = trunks(L)["A"]
    return t.radial(3, "chg_w37", 0.45) + (t.path[4] - t.path[3]).normalized() * 0.8


def tach_splice(L):
    """Where the tach lead leaves circuit 11, at the top of its climb from C323."""
    c = connectors(L)["c323"]
    k = CAV["c323"]["11"]
    return c.face(k, -1) + Vector((0.0, -0.9, 0.2 + c323_rise(L, "11")))


def c323_rise(L, wid):
    X = ends(L)
    return X[f"loom_{wid}"][0].z - X["loom_147"][0].z


def splice_points(L):
    return {"203": SPLICE["203"], "202": SPLICE["202"], "216": SPLICE["216"], "155": splice155(L), "101": splice101(L), "tach": tach_splice(L)}


# taped splices, drawn with the covering nearest them: (splice, a point the tape lies toward)
SPLICE_TAPES = {
    "loom_apron_lh": (("tach", (23.915, 2.5, 37.6)),),
    "loom_frame": (("155", (17.33, 66.0, 20.15)),),
    "loom_engine_rh": (("101", (-24.0, 21.4, 44.2)),),
}


def ignition_switch(L):
    """Where the ignition switch's wires meet the top of the column under the instrument panel (switch not drawn)."""
    a = steering.column_axis()
    d = L.column_dash
    y = 33.5
    s = (y - d.y) / a.y
    return Vector((d.x, y, d.z + s * a.z + steering.DRAWN["column_od"] / 2.0 / a.y + 0.05))


def column_top(L, x, y):
    """Height of the steering column's top surface at (x, y)."""
    a = steering.column_axis()
    d = L.column_dash
    r = steering.DRAWN["column_od"] / 2.0
    axis_z = d.z + (y - d.y) / a.y * a.z
    return axis_z + math.sqrt(max(r * r - (x - d.x) ** 2, 0.0)) / a.y


def ign_drop(L, T, name):
    """From a wire's place at the end of the column branch down onto the column (the switch's terminals), each to its
    own spot: the bundle's cross-section spread out and laid on the column's top. Arriving order (reverse to leave)."""
    sx, sz = slot_xy(T["G"].slots[name])
    ign = ignition_switch(L)
    x, y = ign.x + 0.1 - 1.8 * sz, ign.y - 0.12 + 1.8 * sx  # ahead of the column's support band (y 33.8)
    top = column_top(L, x, y)
    return [Vector((x, y, top + 0.55)), Vector((x, y, top + 0.12))]


def cluster_rise(T, name):
    """Where a cluster wire leaves the top of the dash branch, and straight up to the instrument panel's under side.
    Highest wires leave first so none passes through another's riser."""
    j = CLUSTER_ORDER.index(name)
    x = 17.2 - 0.3 * j
    t = T["D"]
    a, b = t.at(1, name), t.at(2, name)
    f = (t.path[1].x - x) / (t.path[1].x - t.path[2].x)
    q = a + (b - a) * f
    return [q, Vector((q.x, q.y, dash_underside(q.y) - 0.12))]


CLUSTER_ORDER = ("ign_w11_tach", "fuel_w30", "chg_w654", "fuel_w29", "chg_w655")


def dash_underside(y):
    """Instrument panel's under side over the driver (cab.dash's body and driver sections)."""
    body = 45.8 + (35.5 - y) * 5.2 / 6.5
    driver = 49.8 - (y - 31.0) * 5.8 / 7.0
    return min(body, driver)


# ---- named ends --------------------------------------------------------------------------------------------------------

SEL_BODY = (35.6, 37.5)  # selector switch body: rear and front faces (y); its plate is ahead of it
SEL_TERMS = {"1": (-0.3, 0.3), "2": (0.0, 0.3), "4": (0.3, 0.3), "5": (-0.15, -0.3), "6": (0.15, -0.3)}


def selector_place():
    """Centre line of the selector switch's bushing (x, z) and the front of its plate (y)."""
    return Vector((-2.3, 37.68, 49.25))


def clutch_switch_place():
    """Centre of the clutch lockout switch, hung from the pedal support's roof behind the clutch pedal."""
    return Vector((19.0, 32.35, 41.45))


def ends(L):
    """Wire ends that are not on a connector: (point, direction the wire leaves)."""
    E = L.E
    out = {}
    p, d = ports.alternator_output(E)
    out["alt_b"] = (Vector(L.eng(p)), Vector(L.eng_dir(d)))
    rear = out["alt_b"][0].y + 0.13
    out["c186_a"] = (Vector((-10.25, rear, 31.0)), Vector((0.0, 1.0, 0.0)))
    out["c186_i"] = (Vector((-9.85, rear, 31.0)), Vector((0.0, 1.0, 0.0)))
    out["c185_s"] = (Vector((-9.6, rear, 27.5)), Vector((0.0, 1.0, 0.0)))
    out["alt_f"] = (Vector((-10.9, rear, 29.4)), Vector((0.0, 1.0, 0.0)))
    out["choke"] = (Vector((-11.4, 10.3, 42.3)), Vector((-1.0, 0.0, 0.0)))
    st, sd = ports.starter_terminal(E)
    out["starter"] = (Vector(L.eng(st)), Vector(L.eng_dir(sd)))
    out["g203"] = (Vector((-6.62, 1.0, 26.8)), Vector((-1.0, 0.0, 0.0)))
    out["g208"] = (Vector((3.42, 20.0, 26.0)), Vector((1.0, 0.0, 0.0)))
    out["g710"] = (Vector((12.0, L.firewall_y - 0.02, 32.0)), Vector((0.0, -1.0, 0.0)))
    out["fuse_panel"] = (Vector((26.2, 33.4, 45.0)), Vector((0.0, -1.0, 0.0)))
    out["g701"] = (Vector((-4.0, 32.7, 46.0)), Vector((1.0, 0.0, 0.0)))
    reg = REGULATOR
    for k, name in enumerate(("A", "F", "S")):
        out[f"reg_{name}"] = (Vector((reg[1] + 0.02, 1.4 + 0.7 * k, 36.6)), Vector((1.0, 0.0, 0.0)))
    p, r = stud("S")
    out["relay_S"] = (Vector((-22.45, p.y, p.z + r + WIRE_R + 0.01)), Vector((0.0, 0.0, 1.0)))
    # the five ignition wires at the loom, leaving the way the engine's wires arrived
    lead_in = {"144": Vector((12.5, -17.2, 10.4)), "147": Vector((12.5, -17.2, 10.4)), "60": Vector((12.5, -17.2, 10.4)),
               "11": Vector((11.8, -20.4, 12.4)), "16": Vector((11.8, -20.4, 12.4))}
    for dz, wid in ((-0.17, "144"), (0.0, "147"), (0.17, "60"), (0.34, "11"), (0.51, "16")):
        q = E.loom + Vector((0.0, 0.0, dz))
        prev = lead_in[wid] + Vector((0.0, 0.0, dz))
        out[f"loom_{wid}"] = (Vector(L.eng(q)), Vector(L.eng_dir((q - prev).normalized())))
    for which in ("mid", "aft"):
        p, d = fuel.sender_terminal(L, which)
        out[f"sender_{which}"] = (Vector(p), Vector(d))
    p, d = fuel.valve_terminal(L)
    out["valve"] = (Vector(p), Vector(d))
    sw = selector_place()
    for term, (dx, dz) in SEL_TERMS.items():
        out[f"sel_{term}"] = (Vector((sw.x + dx, SEL_BODY[0], sw.z + dz)), Vector((0.0, -1.0, 0.0)))
    cs = clutch_switch_place()
    out["c190_a"] = (Vector((cs.x - 0.15, cs.y + 0.55, cs.z + 0.1)), Vector((0.0, 1.0, 0.0)))
    out["c190_b"] = (Vector((cs.x + 0.15, cs.y + 0.55, cs.z + 0.1)), Vector((0.0, 1.0, 0.0)))
    out["cluster"] = (Vector((15.0, 33.8, dash_underside(33.8) - 0.12)), Vector((0.0, 0.0, -1.0)))
    return out


# ---- wires -------------------------------------------------------------------------------------------------------------

def lead(point, direction, reach=0.6):
    p, d = Vector(point), Vector(direction).normalized()
    return [p, p + d * reach]


def into(point, direction, reach=0.6):
    """Arriving at an end: the reverse of ``lead``."""
    return list(reversed(lead(point, direction, reach)))


def through(conn, k, entering, reach=0.5):
    """Through connector cavity ``k``, entering on face ``entering`` (+1/-1)."""
    a, b = conn.face(k, entering), conn.face(k, -entering)
    return [a + Vector((0.0, entering * reach, 0.0)), a, b, b - Vector((0.0, entering * reach, 0.0))]


def wire_paths(L):
    """Every harness wire: node suffix -> (points, radius)."""
    T = trunks(L)
    C = connectors(L)
    X = ends(L)
    S = SPLICE
    out = {}

    def on(trunk, name, ka=0, kb=-1):
        return T[trunk].run(name, ka, kb)

    c610 = C["c610"]
    k610 = CAV["c610"]

    def to_c610(start, name, cav):
        """From a splice (or the alternator branch) down the C610 branch and through the connector."""
        f = c610.face(k610[cav], -1)
        return ([start] if start is not None else []) + on("H", name) + [f + Vector((0.0, -0.3, 0.0))] + through(c610, k610[cav], -1)[1:]

    def alt_end(name, end):
        """Off the end of the alternator branch, out of the bundle first, then onto its terminal."""
        return [T["E"].radial(-1, name)] + into(*end)

    # ---- charging: splices 203 and 202 behind the relay, the alternator's two connectors, the cab leads
    out["chg_w38_shunt"] = ([S["203"], S["203"] + Vector((0.0, 0.6, -0.3)), S["202"] + Vector((0.0, -0.6, 0.3)), S["202"]], WIRE_R + 0.02)
    out["chg_w38_output"] = ([S["202"]] + on("E", "chg_w38_output") + alt_end("chg_w38_output", (X["alt_b"][0] + X["alt_b"][1] * 0.3, X["alt_b"][1])),
                             DRAWN["output_od"] / 2.0)
    out["chg_w36"] = ([S["203"]] + on("E", "chg_w36") + alt_end("chg_w36", X["c186_a"]), WIRE_R)
    out["chg_w655"] = (to_c610(S["203"], "chg_w655", "655") + on("A", "chg_w655") + on("C", "chg_w655") + on("D", "chg_w655", 0, 1) + cluster_rise(T, "chg_w655"), WIRE_R)
    out["chg_w654"] = (to_c610(S["202"], "chg_w654", "654") + on("A", "chg_w654") + on("C", "chg_w654") + on("D", "chg_w654", 0, 1) + cluster_rise(T, "chg_w654"), WIRE_R)
    out["chg_w904"] = (alt_end("chg_w904", X["c186_i"])[::-1] + on("E", "chg_w904", -1, 0) + to_c610(None, "chg_w904", "904") + on("A", "chg_w904") + on("C", "chg_w904") + on("G", "chg_w904") + ign_drop(L, T, "chg_w904"), WIRE_R)
    out["chg_w37"] = (to_c610(S["202"], "chg_w37", "37") + on("A", "chg_w37", 0, 3) + [T["A"].radial(3, "chg_w37", 0.45), splice101(L)], WIRE_R)
    out["chg_w4"] = (lead(*X["c185_s"]) + [Vector((-12.9, 0.4, 29.4)), Vector((-13.2, 4.0, 34.2)), Vector((-12.6, 9.0, 40.4))] + into(*X["choke"], 0.9), WIRE_R)
    # ---- external regulator variant (drawn beside the integral one)
    s203 = S["203"]
    out["chg_ext_w36"] = ([s203, s203 + Vector((0.0, 0.5, -0.25)), Vector((-22.05, 0.1, 40.35)), Vector((-22.4, 1.2, 38.6)), Vector((-22.88, 1.45, 37.4))]
                          + into(*X["reg_A"]), WIRE_R)
    out["chg_ext_w35"] = (lead(*X["reg_F"]) + [Vector((-21.2, 3.0, 36.9)), T["E"].radial(1, "chg_ext_w35")] + on("E", "chg_ext_w35", 1) + alt_end("chg_ext_w35", X["alt_f"]), WIRE_R)
    out["chg_ext_w904"] = ([T["H"].at(1, "chg_w904"), T["H"].out(1, 300.0, 0.6), Vector((-22.3, 1.4, 37.6)), Vector((-22.4, 2.3, 37.6)), Vector((-22.88, 2.8, 37.2))]
                           + into(*X["reg_S"]), WIRE_R)

    # ---- power distribution from the fuse links at splice 101
    links = link_ends(L)
    out["pwr_w37_ign"] = ([links["M"]] + on("A", "pwr_w37_ign", 4) + on("C", "pwr_w37_ign") + on("G", "pwr_w37_ign") + ign_drop(L, T, "pwr_w37_ign"), WIRE_R)
    fp, fd = X["fuse_panel"]
    out["pwr_w38_lights"] = ([links["L"]] + on("A", "pwr_w38_lights", 4) + on("C", "pwr_w38_lights") + [T["D"].at(0, "chg_w655") + Vector((0.6, 0.3, 0.4))]
                             + into(fp + Vector((-0.25, 0.0, -0.15)), fd), WIRE_R)

    # ---- starting
    c121 = C["c121"]
    k121 = CAV["c121"]["32"]
    cs = clutch_switch_place()
    out["start_w32_relay"] = (lead(*X["c190_b"], 0.4) + [Vector((cs.x + 0.6, 33.3, 40.3)), Vector((21.8, 33.0, 40.3)), Vector((24.4, 31.9, 41.4))]
                              + through(c121, k121, 1, 0.4)[:3] + [c121.face(k121, -1) - Vector((0.0, 0.12, 0.0))] + on("J2", "start_w32_relay") + on("C", "start_w32_relay", 2, 0) + on("A", "start_w32_relay", -1, 2)
                              + [Vector((-23.6, 5.0, 39.6)), Vector((-22.45, 0.6, 40.9)), Vector((-22.45, X["relay_S"][0].y, 40.9))] + into(*X["relay_S"], 0.4), WIRE_R)
    out["start_w32_switch"] = (ign_drop(L, T, "start_w32_switch")[::-1] + on("G", "start_w32_switch", -1, 2)
                               + [Vector((cs.x + 0.2, 33.6, 41.6))] + into(*X["c190_a"], 0.4), WIRE_R)

    # ---- ignition: module pigtails, cab feeds, engine leads
    m = MODULE
    gx, gz = m[0] + 0.7, (m[4] + m[5]) / 2.0
    for name, conn, cav, (dx, dz) in (("ign_module_red", "c321", "20", GROMMET_BORES[0]), ("ign_module_white", "c321", "32", GROMMET_BORES[1]),
                                       ("ign_module_orange", "c323", "144", GROMMET_BORES[2]), ("ign_module_purple", "c323", "147", GROMMET_BORES[3]),
                                       ("ign_module_black", "c323", "60", GROMMET_BORES[4]), ("ign_module_green", "c323", "11", GROMMET_BORES[5])):
        c = C[conn]
        kk = CAV[conn][cav]
        back = c.face(kk, 1)
        out[name] = ([Vector((gx + dx, m[2] + 0.32, gz + dz)), Vector((gx + dx, m[2] - 0.5, gz + dz)), back + Vector((0.0, 0.8, 0.0)), back, c.face(kk, 0)], WIRE_R)
    c321 = C["c321"]
    for name, cav in (("ign_w20", "20"), ("ign_w32", "32")):
        kk = CAV["c321"][cav]
        front = c321.face(kk, -1)
        tail = on("B2", name) + [front, c321.face(kk, 0)]
        if name == "ign_w20":
            head = ign_drop(L, T, name)[::-1] + on("G", name, -1, 0) + on("C", name, -1, 0)
        else:
            head = [c121.face(k121, -1), c121.face(k121, -1) - Vector((0.0, 0.12, 0.0))] + on("J2", name) + on("C", name, 2, 0)
        out[name] = (head + on("B", name) + tail, WIRE_R)
    c323 = C["c323"]
    for wid in ("144", "147", "60", "11"):
        kk = CAV["c323"][wid]
        front = c323.face(kk, -1)
        lp, ld = X[f"loom_{wid}"]
        rise = c323_rise(L, wid)
        out[f"ign_w{wid}"] = ([c323.face(kk, 0), front, front + Vector((0.0, -0.5, 0.0)), front + Vector((0.0, -0.9, 0.2 + rise)),
                               Vector((21.2, 2.6, front.z + 0.2 + rise)), Vector((18.6, lp.y - 0.4, lp.z + 0.3)), lp + ld * 0.7, lp], WIRE_R)
    ts = tach_splice(L)
    out["ign_w11_tach"] = ([ts, ts + Vector((0.0, -0.45, 0.1)), Vector((23.4, 1.5, 38.9)), Vector((22.2, 1.4, 39.2))] + on("B", "ign_w11_tach", -1, 0) + on("C", "ign_w11_tach")
                           + on("D", "ign_w11_tach", 0, 1) + cluster_rise(T, "ign_w11_tach"), WIRE_R)
    for name, dx in (("ign_w16_resistor", 0.15), ("ign_w262", 0.45)):
        out[name] = (ign_drop(L, T, name)[::-1] + on("G", name, -1, 0) + on("C", name, -1, 0) + on("B", name)
                     + [S["216"] + Vector((0.0, 0.3, 0.3)), S["216"]], WIRE_R)
    c325 = C["c325"]
    kk = CAV["c325"]["16"]
    lp, ld = X["loom_16"]
    back = c325.face(kk, 1)
    out["ign_w16_coil"] = ([S["216"], S["216"] + Vector((0.3, 0.2, 0.3)), c325.face(kk, -1) + Vector((0.0, -0.6, 0.0))] + through(c325, kk, -1)[1:]
                           + [back + Vector((-0.6, 0.8, -0.2)), Vector((19.6, lp.y - 0.2, lp.z + 0.9)), lp + ld * 0.7, lp], WIRE_R)

    # ---- grounds and cables
    out["gnd_engine_body"] = (lead(*X["g208"], 1.0) + [Vector((8.5, 22.2, 28.6)), Vector((11.0, 25.0, 31.2))] + into(*X["g710"], 0.8), 0.12)
    (pp, pd), (np_, nd) = post_clamp_ends(L)
    bb = barrel_top("B")
    out["start_cable_battery"] = ([pp, pp + pd * 0.6, Vector((-19.6, -6.4, 40.9)), Vector((-21.8, -3.9, 41.9)), Vector((bb.x, bb.y - 0.4, 42.2)),
                                   bb + Vector((0.0, 0.0, 0.5)), bb], CABLE_R)
    mb = barrel_top("M")
    st, sd = X["starter"]
    out["start_cable_starter"] = ([mb, mb + Vector((0.0, 0.0, 0.4)), Vector((-21.0, -0.3, 41.8)), Vector((-18.6, 1.0, 37.5)), Vector((-17.6, 11.0, 31.2)),
                                   Vector((-15.0, 16.0, 30.6)), Vector((-11.6, 20.4, 29.9)), Vector((-10.4, 19.6, 27.4)), Vector((-10.8, 17.9, 25.2)),
                                   st + sd * 0.9, st + sd * 0.35], CABLE_R)
    gp, gd = X["g203"]
    out["start_cable_ground"] = ([np_, np_ + nd * 0.4, Vector((-17.4, -16.6, 40.5)), Vector((-17.3, -13.0, 40.7)), Vector((-17.1, -8.0, 40.0)), Vector((-17.0, -4.0, 37.6)),
                                  Vector((-16.3, -1.8, 33.0)), Vector((-13.3, 1.3, 28.7)), Vector((-9.0, 1.15, 27.0)), gp + gd * 0.9, gp + gd * 0.25],
                                 DRAWN["ground_cable_od"] / 2.0)

    # ---- tank selector: under the instrument panel, and back along the frame
    c127 = C["c127"]

    def sel_exit(term, name):
        """From the selector switch's terminal forward and down out of the panel's cavity to the dash branch, which it
        joins at the terminal's own x (the wires that join first lie furthest up and back in the bundle)."""
        p, d = X[f"sel_{term}"]
        t = T["D"]
        a, b = t.at(2, name), t.at(3, name)
        q = a + (b - a) * ((t.path[2].x - p.x) / (t.path[2].x - t.path[3].x))
        return lead(p, d, 0.4) + [Vector((p.x, 33.6, 47.4)), Vector((p.x, q.y + 0.5, q.z + 0.3)), q]

    def from_switch(term, name):
        return sel_exit(term, name) + on("D", name, 2, 0)

    def via_c127(name):
        k = CAV["c127"][name.split("_w")[1]]
        return on("C", name, -1, 3) + on("K", name) + through(c127, k, 1)[1:3] + on("K2", name) + on("C", name, 2, 0) + on("F", name)

    for name, term in (("fuel_w673", "4"), ("fuel_w675", "6"), ("fuel_w674", "1")):
        out[name] = (from_switch(term, name) + via_c127(name) + frame_tail(L, name, X), WIRE_R)
    out["fuel_w57"] = (into(*X["g701"], 0.5)[::-1] + on("D", "fuel_w57", -1, 0) + via_c127("fuel_w57") + [splice155(L)], WIRE_R)
    vp, _vd = X["valve"]
    sp = splice155(L)
    out["fuel_w57_valve"] = ([sp, sp + Vector((0.0, 0.35, -0.1)), Vector((vp.x + 0.17, vp.y - 0.6, sp.z - 0.05)), Vector((vp.x + 0.17, vp.y, 19.3)), vp + Vector((0.12, 0.0, 0.0))], WIRE_R)
    out["fuel_w57_mid"] = ([sp, sp + Vector((-0.1, 0.35, 0.0))] + frame_tail(L, "fuel_w57_mid", X), WIRE_R)
    out["fuel_w57_aft"] = ([sp, sp + Vector((0.1, 0.35, 0.0))] + frame_tail(L, "fuel_w57_aft", X), WIRE_R)
    out["fuel_w973"] = (lead(fp + Vector((0.25, 0.0, 0.15)), fd, 0.5) + [T["D"].radial(0, "fuel_w973", 0.5)] + on("D", "fuel_w973", 0, 2) + sel_exit("2", "fuel_w973")[::-1], WIRE_R)
    out["fuel_w29"] = (sel_exit("5", "fuel_w29") + on("D", "fuel_w29", 2, 2) + cluster_rise(T, "fuel_w29"), WIRE_R)
    out["fuel_w30"] = (ign_drop(L, T, "fuel_w30")[::-1] + on("G", "fuel_w30", -1, 0) + on("D", "fuel_w30", 0, 1) + cluster_rise(T, "fuel_w30"), WIRE_R)
    return out


def link_ends(L):
    """Fuse links L and M: from splice 101 rearward to where circuits 38 and 37 start, inside the cowl covering."""
    t = trunks(L)["A"]
    return {"L": t.at(4, "pwr_w38_lights"), "M": t.at(4, "pwr_w37_ign")}


def link_paths(L):
    t = trunks(L)["A"]
    back = (t.path[4] - t.path[3]).normalized()
    s = splice101(L)
    beside = t.radial(4, "chg_w37", 0.45) - back * 0.7
    return {k: [s, beside, end] for k, end in link_ends(L).items()}


def fuel_bend():
    """Bend radius the fuel module rounds its nylon tubes with (``fuel.line_mid``, ``fuel.line_aft``)."""
    return 0.45


def _mitre(v, u1, o1, u2, o2, average):
    """Corner of a line run alongside a polyline: where the offset lines before and after corner ``v`` meet (the
    midpoint of their closest approach), or the mean of the offsets where the offset itself changes there."""
    w0 = o1 - o2
    b = u1.dot(u2)
    den = 1.0 - b * b
    if average or den < 1e-6:
        return v + (o1 + o2) * 0.5
    d, e = u1.dot(w0), u2.dot(w0)
    s_ = (b * e - d) / den
    u = (e - b * d) / den
    s_, u = max(-1.0, min(1.0, s_)), max(-1.0, min(1.0, u))
    return v + ((o1 + u1 * s_) + (o2 + u2 * u)) * 0.5


def splice155(L):
    return Vector(channel_point(L, 64.0)) + Vector((0.08, 0.9, 0.35))


def frame_tail(L, name, X):
    """From the end of the frame harness to the selector valve's plug or a sender, alongside the tube that goes there."""
    if name == "fuel_w674":
        p, _d = X["valve"]
        return [Vector((p.x + 0.05 - 0.12, p.y - 0.9, 19.9)), Vector((p.x + 0.05 - 0.12, p.y, 19.3)), p + Vector((-0.12, 0.0, 0.0))]
    which = "mid" if name in ("fuel_w673", "fuel_w57_mid") else "aft"
    side = 0.09 if name.startswith("fuel_w57") else -0.09
    if which == "mid":
        tube, _ne = fuel._mid_tube_points(L)
        tube = [Vector(q) for q in tube]
        tube[-1] = Vector((tube[-1].x, 80.0, tube[-1].z))  # then over the sender's head
        a, b = tube[2], tube[3]  # a straight run, split in three to turn the pair on edge along it
        tube = tube[:3] + [a + (b - a) / 3.0, a + (b - a) * 2.0 / 3.0] + tube[3:]
        lead_in = [Vector((16.5 + side, 66.0, 19.8 + (0.17 if side > 0 else 0.0)))]

        def roll(j):  # the pair turned on edge over the run before the climb, so it rounds the climb's corners one behind the other
            return 0.0 if j <= 2 else 45.0 if j == 3 else 90.0
    else:
        tube, _ne = fuel._aft_tube_points(L)
        tube = [Vector(q) for q in tube]
        lead_in = [Vector((17.6 + side, 66.0, 19.8 + (0.17 if side > 0 else 0.0))), Vector((17.6 + side, 68.0, 19.6))]

        def roll(j):
            return 0.0
    tube = [q for k, q in enumerate(tube) if k == 0 or (q - tube[k - 1]).length > 1e-4]
    offs, dirs, lie = [], [], None
    t0 = (tube[1] - tube[0]).normalized()
    s_ = t0.cross(Vector((0.0, 0.0, 1.0))).normalized()
    up = s_.cross(t0).normalized()
    prev = t0
    for j in range(len(tube) - 1):
        t = (tube[j + 1] - tube[j]).normalized()
        q = prev.rotation_difference(t)
        s_, up, prev = q @ s_, q @ up, t
        r = math.radians(roll(j))
        lie = s_ * math.cos(r) + up * math.sin(r)
        offs.append(up * 0.48 + lie * side)
        dirs.append(t)
    path = [tube[0] + offs[0]]
    for j in range(1, len(tube) - 1):
        path.append(_mitre(tube[j], dirs[j - 1], offs[j - 1], dirs[j], offs[j], roll(j - 1) != roll(j)))
    path.append(tube[-1] + offs[-1])
    p, d = X[f"sender_{which}"]
    come = Vector((p.x, p.y, 0.0)) - Vector((tube[-1].x, tube[-1].y, 0.0))
    across = Vector((-come.y, come.x, 0.0)).normalized()
    if across.dot(lie) < 0.0:
        across = -across
    shift = across * side  # the pair straddles the terminal square to the way it comes in, keeping its order
    return lead_in + path + [p + shift + d * 0.75, p + shift + d * 0.3, p + shift]


# ---- parts --------------------------------------------------------------------------------------------------------------

def battery(L):
    """Case, cover and vent strip (material 0); posts and the cables' post clamps (material 1)."""
    x0, x1, y0, y1, z0, z1 = battery_box(L)
    case = Solid.block(x0, x1, y0, y1, z0, z1 - 0.3, chamfer=0.1)
    case.join(Solid.block(x0 + 0.05, x1 - 0.05, y0 + 0.05, y1 - 0.05, z1 - 0.32, z1, chamfer=0.1))
    case.join(Solid.block((x0 + x1) / 2.0 - 0.9, (x0 + x1) / 2.0 + 0.9, y0 + 2.2, y1 - 2.2, z1 - 0.02, z1 + 0.06, chamfer=0.03))  # vent strip
    metal = None
    for post, (end, d) in zip(posts(L), post_clamp_ends(L)):
        piece = Solid.cyl(0.62, z1 - 0.02, z1 + 0.1, 20).move(post.x, post.y, 0.0)
        piece.join(Solid.cyl(0.36, z1 + 0.1, z1 + 0.85, 20, top_radius=0.31).move(post.x, post.y, 0.0))
        clamp = Solid.tube(0.56, 0.34, z1 + 0.25, z1 + 0.65, 20).move(post.x, post.y, 0.0)
        tab_mid = Vector((post.x, post.y, end.z)) + d * 0.68
        tab = Solid.block(-0.2, 0.2, -0.15, 0.15, -0.24, 0.24).aim(d, tab_mid)
        barrel = Solid.cyl(0.28, -0.4, 0.0, 16).aim(d, end)
        piece.join(clamp, tab, barrel)
        metal = piece if metal is None else metal.join(piece)
    return case.join(metal, material=1)


def clamp_bolt_x(L):
    x0, x1, _y0, _y1, _z0, _z1 = battery_box(L)
    return x0 - 0.15, x1 + 0.17


def battery_tray(L):
    x0, x1, y0, y1, z0, _z1 = battery_box(L)
    t = 0.1
    xa, xb, ya, yb = -24.95, x1 + 0.45, y0 - 0.25, y1 + 0.3
    tray = Solid.block(xa, xb, ya, yb, z0 - t, z0)
    tray.join(
        Solid.block(xa, xa + t, ya, yb, z0 - t, z0 + 0.7),
        Solid.block(xb - t, xb, ya, yb, z0 - t, z0 + 0.7),
        Solid.block(xa, xb, ya, ya + t, z0 - t, z0 + 0.7),
        Solid.block(xa, xb, yb - t, yb, z0 - t, z0 + 0.7),
        Solid.block(-24.98, xa + 0.02, ya + 1.0, yb - 1.0, z0 - 2.6, z0 - t),  # flange on the apron
    )
    ym = (y0 + y1) / 2.0
    tray.cut(*[Solid.block(x - 0.2, x + 0.2, ym - 0.35, ym + 0.35, z0 - 1.0, z0 + 0.5) for x in clamp_bolt_x(L)])  # J-bolt slots
    # support brace from the tray's front inboard corner down toward the radiator support
    ylo = L.support_y[1] + 0.2
    xc = xb - 0.4
    brace = Solid.block(xc - 0.1, xc, ylo, ylo + 1.6, L.rad_z[0] - 0.35, z0 - t)
    return tray.join(brace)


def battery_clamp(L):
    x0, x1, y0, y1, z0, z1 = battery_box(L)
    ym = (y0 + y1) / 2.0
    xa, xb = clamp_bolt_x(L)
    bar = Solid.block(xa - 0.16, xb + 0.16, ym - 0.6, ym + 0.6, z1 + 0.1, z1 + 0.26, chamfer=0.03)
    bar.join(Solid.block(xa - 0.16, xb + 0.16, ym - 0.12, ym + 0.12, z1 + 0.26, z1 + 0.5))  # stiffening rib
    for x in (xa, xb):
        bar.join(Solid.cyl(0.14, z0 - 0.3, z1 + 0.62, 10).move(x, ym, 0.0))  # J-bolt
        bar.join(Solid.block(x - 0.14, x + 0.14, ym - 0.14, ym + 0.14, z0 - 0.42, z0 - 0.18))  # its hook under the tray
        bar.join(Solid.cyl(0.24, z1 + 0.26, z1 + 0.46, 6).move(x, ym, 0.0))  # nut
    return bar


def starter_relay(L):
    """Body (material 0); its bracket, studs and the ring terminals on them (material 1)."""
    x0, x1, y0, y1, z0, z1 = RELAY
    body = Solid.block(x0 + 0.12, x1, y0, y1, z0, z1, chamfer=0.12)
    metal = Solid.block(-24.98, x0 + 0.12, y0 - 0.6, y1 + 0.6, z0 + 0.3, z1 - 0.3, chamfer=0.03)
    for name, (y, z, r) in STUDS.items():
        metal.join(xcyl(r, x1, x1 + STUD_LEN, y, z, 12), xcyl(r + 0.22, x1, x1 + 0.08, y, z, 12))
    for name in ("B", "M", "J"):
        p, r = stud("B" if name == "J" else name)
        lx = LUG_X[name]
        ring = xcyl(0.34, lx, lx + 0.1, p.y, p.z, 16).cut(xcyl(r + 0.01, lx - 0.1, lx + 0.2, p.y, p.z, 12))
        if name == "J":  # fuse link J's lug: its tab hangs down
            ring.join(Solid.block(lx, lx + 0.1, p.y - 0.15, p.y + 0.15, p.z - 0.75, p.z - 0.3))
        else:  # cable lugs: tab and crimp barrel up
            ring.join(Solid.block(lx, lx + 0.1, p.y - 0.2, p.y + 0.2, p.z + 0.3, p.z + BARREL[0]))
            ring.join(Solid.cyl(CABLE_R + 0.05, p.z + BARREL[0], p.z + BARREL[1], 16).move(lx + 0.05, p.y, 0.0))
        metal.join(ring)
    return body.join(metal, material=1)


def regulator(L):
    x0, x1, y0, y1, z0, z1 = REGULATOR
    cover = Solid.block(x0 + 0.1, x1, y0, y1, z0, z1, chamfer=0.1)
    base = Solid.block(-24.98, x0 + 0.1, y0 - 0.5, y1 + 0.5, z0 + 0.2, z1 - 0.2)
    block = Solid.block(x1 - 0.02, x1 + 0.02, y0 + 0.5, y1 - 0.5, 36.3, 36.9)  # terminal block
    return cover.join(base, block)


def ign_module(L):
    """Finned aluminium body with its mounting flange (material 0); the wiring grommet (material 1)."""
    x0, x1, y0, y1, z0, z1 = MODULE
    body = Solid.block(x0, x1 - 0.12, y0 + 0.3, y1, z0, z1, chamfer=0.15)
    for k in range(5):
        body.join(Solid.block(x0 - 0.12, x0, y0 + 0.8 + 0.7 * k, y0 + 1.0 + 0.7 * k, z0 + 0.3, z1 - 0.3))  # fins
    body.join(Solid.block(24.88, 24.98, y0 - 0.3, y1 + 0.6, z0 + 0.1, z1 - 0.1))  # mounting flange on the apron
    gx, gz = x0 + 0.7, (z0 + z1) / 2.0
    grommet = ycyl(0.42, y0 - 0.15, y0 + 0.35, gx, gz, 16)
    bores = GROMMET_BORES
    grommet.cut(*[ycyl(WIRE_R + 0.015, y0 - 0.5, y0 + 0.6, gx + dx, gz + dz, 8) for dx, dz in bores])
    body.cut(*[ycyl(WIRE_R + 0.015, y0 - 0.5, y0 + 0.6, gx + dx, gz + dz, 8) for dx, dz in bores])
    return body.join(grommet, material=1)


def fuse_links(L):
    """Link J from its lug on the relay's battery stud to splice 203; links L and M from splice 101 on the cowl harness."""
    p, _r = stud("B")
    lx = LUG_X["J"] + 0.05
    s203 = SPLICE["203"]
    j = [(lx, p.y, p.z - 0.75), (lx, p.y, p.z - 1.15), (-22.0, p.y - 0.15, p.z - 1.35), (-21.6, s203.y - 1.1, s203.z - 0.6), tuple(s203)]
    out = Solid.pipe([tuple(q) for q in fillet_path(j, 0.3, 4)], DRAWN["link_od"] / 2.0, 10)
    for path in link_paths(L).values():
        out.join(Solid.pipe([tuple(q) for q in fillet_path([tuple(q) for q in path], 0.3, 4)], DRAWN["link_od"] / 2.0, 10))
    return out


def dash_grommet(L):
    return plumbing.grommet(tuple(GROMMET), (0.0, 1.0, 0.0), 0.72, GROMMET_HOLE, 0.4)


def clutch_switch(L):
    """Switch body hung from the pedal support's roof on a strap, its plunger reaching forward to the clutch pedal."""
    c = clutch_switch_place()
    body = Solid.block(c.x - 0.32, c.x + 0.32, c.y - 0.55, c.y + 0.55, c.z - 0.45, c.z + 0.45, chamfer=0.06)
    strap = Solid.block(c.x - 0.25, c.x + 0.25, c.y + 0.1, c.y + 0.22, c.z + 0.45, 45.675)
    strap.join(Solid.block(c.x - 0.25, c.x + 0.25, c.y + 0.1, c.y + 0.9, 45.555, 45.675))
    rod = ycyl(0.1, c.y - 1.05, c.y - 0.55, c.x, c.z - 0.1, 10)
    return body.join(strap, rod)


def selector_switch(L):
    """Switch body behind the instrument panel's pocket, its retainer plate in the pocket, the bushing and knob out
    through the panel's face."""
    s = selector_place()
    yb, yf = SEL_BODY
    body = Solid.block(s.x - 0.42, s.x + 0.42, yb, yf, s.z - 0.6, s.z + 0.6, chamfer=0.05)
    tab = Solid.block(s.x + 0.42, s.x + 0.75, yb, yb + 0.12, s.z - 0.25, s.z + 0.25)
    tab.cut(ycyl(0.09, yb - 0.2, yb + 0.4, s.x + 0.59, s.z, 10))
    body.join(tab)
    body.join(Solid.block(s.x - 0.48, s.x + 0.48, yf, s.y, s.z - 0.73, s.z + 0.73))  # retainer plate
    bush = ycyl(0.21, s.y, s.y + 0.62, s.x, s.z, 16)
    knob = ycyl(0.42, s.y + 0.62, s.y + 1.2, s.x, s.z, 20, chamfer=0.06)
    knob.join(Solid.block(s.x - 0.08, s.x + 0.08, s.y + 1.05, s.y + 1.3, s.z - 0.38, s.z + 0.38))
    return body.join(bush, knob)


def build(b, L):
    b.assembly("elec")
    x0, x1, y0, y1, z0, z1 = battery_box(L)
    b.part("elec.battery", battery(L), origin=((x0 + x1) / 2.0, (y0 + y1) / 2.0, z0), material=["plastic_black", "zinc_plated"])
    b.part("elec.battery_tray", battery_tray(L))
    b.part("elec.battery_clamp", battery_clamp(L))
    b.part("elec.starter_relay", starter_relay(L), material=["plastic_black", "steel_stamped"])
    b.part("elec.fuse_links", fuse_links(L))
    b.part("elec.regulator", regulator(L))
    b.part("elec.ign_module", ign_module(L), material=["aluminum_cast", "rubber_black"])
    con = connectors(L)
    for name in ("c321", "c323", "c325", "c610", "c121", "c127"):
        b.part(f"elec.{name}", con[name].solid())
    b.part("elec.c322", c322(L))
    b.part("elec.dash_grommet", dash_grommet(L))
    b.part("elec.clutch_switch", clutch_switch(L))
    b.part("elec.selector_switch", selector_switch(L))
    s = selector_place()
    nut = fasteners.nut_mesh(DRAWN["selector_nut"], style="jam")
    b.fasteners("elec.selector_switch.nut", "Selector switch panel nut", nut, [((s.x, s.y + 0.005, s.z), (0.0, 1.0, 0.0))])
    screw = fasteners.machine_screw_mesh("8", 0.75, head="pan")
    b.fasteners("elec.selector_switch.screw", "Selector switch retainer screw", screw, [((s.x + 0.59, SEL_BODY[0] - 0.005, s.z), (0.0, -1.0, 0.0))])

    b.assembly("elec.harness")
    for name in SLEEVES:
        b.part(f"elec.harness.{name}", sleeve(L, name))
    for name, (pts, radius) in wire_paths(L).items():
        b.wire(f"elec.harness.{name}", smooth(pts, radius), radius=radius)


def smooth(points, radius):
    """Drop repeated and in-line points, then round every corner once."""
    pts = []
    for p in points:
        p = Vector(p)
        if pts and (p - pts[-1]).length < 0.06:
            continue
        pts.append(p)
    keep = [pts[0]]
    for k in range(1, len(pts) - 1):
        a = (pts[k] - keep[-1]).normalized()
        b = (pts[k + 1] - pts[k]).normalized()
        if a.dot(b) > 0.9995:
            continue
        keep.append(pts[k])
    keep.append(pts[-1])
    return fillet_path([tuple(p) for p in keep], max(0.35, min(0.6, radius * 5.0)), 3)
