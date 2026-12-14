"""Where every wire runs: one entry for each row of the reference's wire tables.

A wire is one or more runs (a branch is a second run). A run is a list of

* points, in the car's frame;
* ``("D", a, b)``: along bundle D from station a to station b (``layout.TRUNKS``);
* the points with which it leaves or reaches a plug (``out`` and ``into``);
* ring terminals (``ring``).
"""

from mathutils import Vector

from . import forms
from .layout import FLAT, RADII, TRUNKS, WIRE_R, X, Y, Z


class Ring:
    """The end of a wire at a stud."""

    def __init__(self, at, axis, reach, big=False):
        self.at, self.axis, self.reach, self.big = Vector(at), Vector(axis).normalized(), Vector(reach).normalized(), big

    def points(self):
        wide = 0.42 if self.big else 0.23
        return [self.at + self.reach * (wide + 0.95), self.at + self.reach * (wide + 0.15)]

    def solid(self):
        if self.big:
            return forms.lug(self.at, self.axis, self.reach, 0.16, 0.42, 0.07, 0.25)
        return forms.lug(self.at, self.axis, self.reach, 0.12, 0.23, 0.06, 0.1)


class Push:
    """The end of a wire in a push-on terminal, arriving along ``from_``."""

    def __init__(self, at, from_, reach=0.5):
        self.at, self.from_, self.reach = Vector(at), Vector(from_).normalized(), reach

    def points(self):
        return [self.at + self.from_ * self.reach, self.at + self.from_ * 0.1]

    def solid(self):
        return forms.oriented(forms.Solid.cyl(0.11, 0.0, 0.28, 8), self.at, self.from_)


class Harness:
    def __init__(self, L):
        self.L = L
        self.trunks = {name: forms.Trunk(points, FLAT.get(name)) for name, points in TRUNKS.items()}
        self.runs = {}
        self.ends = {}
        define(self, L)
        self._register()
        for t in self.trunks.values():
            t.assign()

    # ---- writing the routes ---------------------------------------------------------------------------------------

    def wire(self, name, *items):
        """Add a run to a wire."""
        flat = []

        def add(item):
            if isinstance(item, list):
                for x in item:
                    add(x)
            elif isinstance(item, tuple) and isinstance(item[0], str):
                flat.append(item)
            elif isinstance(item, (Ring, Push)):
                self.ends.setdefault(name, []).append(item)
                pts = item.points()
                flat.extend(pts if flat else pts[::-1])
            else:
                flat.append(Vector(item))

        for item in items:
            add(item)
        self.runs.setdefault(name, []).append(flat)

    def _edge(self, item, first):
        """The first or last point of a run's item, for aiming the one beside it."""
        if isinstance(item, tuple):
            return self.trunks[item[0]].at(item[1] if first else item[2])
        return item

    def _register(self):
        for name, runs in self.runs.items():
            for run in runs:
                for k, item in enumerate(run):
                    if isinstance(item, tuple):
                        trunk, a, b = item
                        before = self._edge(run[k - 1], False) if k else None
                        after = self._edge(run[k + 1], True) if k + 1 < len(run) else None
                        self.trunks[trunk].use(name, a, b, before, after)

    # ---- reading them ------------------------------------------------------------------------------------------------

    def paths(self, name):
        out = []
        for run in self.runs[name]:
            pts, fixed = [], []
            for item in run:
                if isinstance(item, tuple):
                    leg = self.trunks[item[0]].run(name, item[1], item[2])
                    pts += leg
                    fixed += [False] + [True] * (len(leg) - 2) + [False]
                else:
                    pts.append(item)
                    fixed.append(False)
            if len(pts) < 2:
                raise ValueError(f"{name}: a run of one point")
            out.append([p for p, _ in forms.rounded(pts, 0.55, fixed)])
        return out

    def radius(self, name):
        return RADII.get(name, WIRE_R)


def define(H, L):
    W, q, e, p = H.wire, L.plug, L.e, L.p

    def out(plug, key, reach=0.5, side=1.0):
        return q[plug].out_of(key, reach, side)

    def into(plug, key, reach=0.5, side=1.0):
        return q[plug].into(key, reach, side)

    # ---- the short ways in and out that many wires share ------------------------------------------------------------
    C1 = 0.15  # where wires to and from the firewall plug join the underhood and dash bundles
    FUSE = 0.3  # and those of the fuse panel

    def from_c1(key):
        return out("c1", key, 0.45)

    def to_c1_inside(key):
        return into("c1_dash", key, 0.6)

    def from_c1_inside(key):
        return out("c1_dash", key, 0.6)

    def from_fuse(key):
        pin = q["fuses"].pin(key)
        return out("fuses", key, 0.45) + [Vector((pin.x + (21.4 - pin.x) * 0.5, 21.4, 27.2))]

    def to_fuse(key):
        return from_fuse(key)[::-1]

    cluster = {}

    def to_cluster(key):
        """Off the dash bundle to the cluster plug: each wire leaves the bundle at its own place."""
        return into("c5", key, 0.55)

    gauge = {k: 4.12 + 0.02 * i for i, k in enumerate(("2", "3", "4", "5", "6", "7", "8", "17", "16", "15", "14", "13", "12", "11"))}
    LIGHT = [("SW", 1, 0), ("D", 3, C1)]  # headlight switch to the firewall plug
    COLUMN = [("CO", 1, 0), ("D", 4, C1)]  # column plug to the firewall plug

    b, m = p["relay_stud_b"], p["relay_stud_m"]
    ground = p["ground_dash"]
    roof = Vector((0.0, 0.5, 0.87))  # square to the pedal support's roof
    stack = [0]

    def to_ground(reach=(0.2, 0.2, 0.6)):
        """An eyelet on the dash ground, on top of the ones already there."""
        stack[0] += 1
        return Ring(ground + roof * (0.06 * stack[0]), roof, Vector(reach) - roof * Vector(reach).dot(roof))

    # ---- power and starting ------------------------------------------------------------------------------------------
    W("pwr_w37_main", from_c1("37"), ("F", C1, 23), ("RB", 0, 2), Ring((b.x, b.y - 0.16, b.z), Y, (0.5, 0.0, -0.8)))
    W("pwr_w21", from_c1_inside("21"), ("D", C1, 5), ("IG", 0, 1), into("c7", "b", 0.7))
    W("pwr_w25", from_c1_inside("25"), ("D", C1, 3), ("SW", 0, 1), into("c8", "25", 0.8))
    W("pwr_w37a", from_c1_inside("37a"), (20.0, 21.6, 26.6), into("fuses", "37a", 0.5))
    W("pwr_w297", out("c7", "a", 0.7), ("IG", 1, 0), ("D", 5, FUSE), to_fuse("297"))

    # cables
    top = L.p["battery"].z + L.battery_size[2] / 2.0 + 0.42
    pos, neg = p["battery_pos"], p["battery_neg"]
    W("start_cable_battery", (pos.x, pos.y + 1.05, top), (pos.x, pos.y + 1.6, top), (-18.4, -10.7, 31.7), (-20.6, -10.75, 31.7), Ring((b.x, b.y - 0.34, b.z), Y, (0.1, 0.0, 1.0), True))
    W("start_cable_ground", (neg.x, neg.y + 1.05, top), (neg.x + 0.1, neg.y + 1.8, top), (-14.3, -18.7, 30.3), (-14.0, -17.4, 26.6), (-13.2, -13.0, 20.5), (-10.8, -9.6, 17.4),
      Ring(e["block_ground"], (-0.6, -0.8, 0.0), (-0.8, 0.0, 0.3), True))
    W("start_cable_starter", Ring((m.x, m.y + 0.3, m.z), Y, (0.6, 0.0, -0.8), True), (-20.2, -8.9, 26.6), (-18.4, -9.6, 22.6), (-16.4, -9.5, 18.9), (-13.6, -8.8, 18.6), (-12.6, -6.6, 17.9), (-12.55, -3.8, 18.15), (-12.5, 1.2, 18.1), (-11.8, 2.6, 13.5),
      Ring(e["starter"], e["starter_out"], (-0.1, -0.5, -0.3), True))
    W("start_w32_switch", out("c7", "s", 0.7), ("IG", 1, 0), ("D", 5, 0.6), (20.2, 23.0, 28.9), into("c11", "32s", 0.5))
    W("start_w32_relay", out("c11", "32r", 0.4, -1.0), (19.8, 22.3, 26.3), (20.2, 22.2, 28.0), into("c1_dash", "32", 0.8))
    s, i = p["relay_small_s"], p["relay_small_i"]
    W("start_w32_relay", from_c1("32"), ("F", C1, 23), ("RB", 0, 2), (-21.2, -10.9, 30.6), Push(s, (0.25, -0.5, 0.8), 0.6))
    W("ign_w262_relay", Push(i, (0.5, -0.3, 0.8), 0.6), (-20.9, -10.7, 30.8), ("RB", 2, 0), ("F", 23, C1), from_c1("262")[::-1])

    # grounds
    W("gnd_engine_body", Ring(e["strap_engine"], (-0.3, 1.0, 0.0), (0.3, 0.2, -1.0), True), (-5.6, 14.8, 21.4), (-5.3, 17.2, 21.2), Ring(e["strap_body"] - Y * 0.04, -Y, (0.2, 0.0, -1.0), True))
    f = p["ground_front"]
    W("gnd_front", out("c24", "gnd", 0.4), ("LL", 5, 0), ("F", 11, 14.5), Ring(f, L.pan, (0.6, 0.6, 0.5)))
    W("gnd_front", out("c26", "gnd", 0.4), ("LR", 5, 0), ("F", 18, 14.55))
    for side, sx in (("L", 1.0), ("R", -1.0)):
        W("gnd_front", out("c25" if side == "L" else "c27", "gnd", 1.1), (sx * 21.0, -26.6, 22.6), ("L" + side, 1.45, 1.2))
    W("gnd_dash", ("D", 3.2, 3.7), to_ground((0.0, 0.6, 1.0)))
    r = p["ground_rear"]
    W("gnd_rear", ("T", 28.35, 28.55), Ring(r, Z, (1.0, 0.0, 0.35)))

    # ---- ignition -------------------------------------------------------------------------------------------------------
    W("ign_w16_switch", out("c7", "c", 0.7), ("IG", 1, 0), (9.6, 34.6, 30.5), (10.3, 34.6, 31.4), into("c6", "in", 0.4))
    W("ign_w16_pink", out("c6", "out", 0.4), ("D", 4.8, 6.85), ("G", 0, 3), into("c4", "16", 0.35, -1.0))
    W("ign_w16_coil", out("c4", "16", 0.35), ("E", 0, 5), Ring(e["coil_pos"], Z, (0.0, 1.0, 0.3)))
    W("ign_w262_dash", from_c1_inside("262"), ("D", C1, 6.85), ("G", 0, 3), into("c4", "262", 0.35, -1.0))
    far = e["points"]
    W("ign_points", Ring(e["coil_neg"], Z, (-1.0, 0.2, 0.2)), (4.0, -10.3, 29.6), (3.2, -8.8, 28.6), (2.55, -7.75, 28.05), (2.38, -7.5, 27.55), (2.4, -7.43, 27.0), far + e["points_out"] * 0.04)

    # ---- charging -------------------------------------------------------------------------------------------------------
    W("chg_w38", Ring(e["alt_bat"], Y, (-1.0, 0.0, 0.1)), ("AL", 0, 3), into("c2", "38", 0.4, -1.0))
    W("chg_w38", out("c2", "38", 0.4), ("RB", 0, 2), Ring((b.x, b.y - 0.23, b.z), Y, (0.15, 0.0, -1.0)))
    for name, end, pin in (("chg_w35", "alt_fld", "35"), ("chg_w4", "alt_sta", "4")):
        W(name, Push(e[end], Y), ("AL", 0, 3), into("c2", pin, 0.4, -1.0))
        W(name, out("c2", pin, 0.4), (-22.3, -11.2 + (0.2 if pin == "35" else 0.0), 23.5), into("c3", pin, 0.5))
    W("chg_w26", Ring(e["alt_grd"], Y, (-1.0, 0.0, -0.4)), ("AL", 0, 3), into("c2", "26", 0.4, -1.0))
    g = p["regulator"]
    case = Vector((g.x - L.regulator_size[2] / 2.0 + 0.13, g.y - L.regulator_size[0] / 2.0 + 0.22, g.z - L.regulator_size[1] / 2.0 + 0.3))
    W("chg_w26", out("c2", "26", 0.4), (-22.0, -11.3, 23.4), (-23.0, -13.8, 23.9), Ring(case, X, (0.0, 0.25, -1.0)))
    W("chg_w152", ("RB", 1.0, 0.3), (-22.4, -11.3, 23.7), into("c3", "152", 0.5))
    c = p["capacitor"]
    W("chg_w152a", out("c3", "152a", 0.3), (-23.1, -13.6, 24.3), (-23.3, -14.4, 26.7), Push((c.x, c.y, c.z + 0.8), Z, 0.4))
    W("chg_w904", from_c1("904"), ("F", C1, 23), into("c3", "904", 0.6))
    W("chg_w643", into("c5", "7", 0.55)[::-1], ("D", gauge["7"], C1), to_c1_inside("904"))
    W("chg_w30_lamp", ("D", 4.6, gauge["6"]), to_cluster("6"))

    # ---- gauges -----------------------------------------------------------------------------------------------------------
    W("gauge_w30_resistor", ("D", 4.7, gauge["13"]), to_cluster("13"))
    W("gauge_w640", ("D", 4.9, gauge["8"]), to_cluster("8"))
    t = e["temp_sender"]
    W("gauge_w39_engine", Push(t, Z, 0.5), ("E", 4.7, 0), into("c4", "39", 0.35))
    W("gauge_w39_dash", out("c4", "39", 0.35, -1.0), ("G", 3, 0), ("D", 6.85, gauge["16"]), to_cluster("16"))
    o = e["oil_switch"]
    W("gauge_w31_engine", Push(o, (0.8, -0.5, 0.2)), (8.4, -8.2, 20.5), (6.4, -8.4, 21.0), (5.2, -8.5, 21.7), (4.8, -8.5, 22.4), (4.8, -8.5, 24.6), (4.8, -8.3, 26.5), (4.8, -8.2, 28.6), (5.0, -7.2, 29.3), ("E", 5, 0), into("c4", "31", 0.35))
    W("gauge_w31_dash", out("c4", "31", 0.35, -1.0), ("G", 3, 0), ("D", 6.85, gauge["11"]), to_cluster("11"))
    W("gauge_w29", out("c29", "29", 0.4), (-2.0, 121.2, 15.8), (10.0, 121.2, 16.3), (16.5, 121.9, 16.6), (16.6, 122.45, 17.2), (16.75, 122.6, 17.68),
      (16.86, 122.6, 17.75), (16.98, 122.6, 18.4), (16.98, 122.6, 23.25), (17.6, 122.7, 23.36), (23.7, 123.4, 23.0), (23.9, 123.75, 23.0), (24.2, 124.0, 22.78), (24.75, 124.05, 19.0), (25.05, 124.1, 17.5),
      (25.6, 124.2, 16.85), ("T", 25, 0), ("D", C1, gauge["15"]), to_cluster("15"))
    W("gauge_w977", from_c1_inside("977"), ("D", C1, gauge["12"]), to_cluster("12"))
    W("gauge_w977", ("D", gauge["12"], 5), ("IG", 0, 1), into("c7", "po", 0.7))
    w = e["brake_warning"]
    W("gauge_w977", from_c1("977"), ("F", C1, 1.4), (19.4, 12.3, 25.4), Push(w, Z, 0.9))
    W("gauge_w57", into("c5", "4", 0.5)[::-1], (15.8, 33.6, 29.4), to_ground((0.2, 0.6, 0.8)))
    W("gauge_w19", from_fuse("19"), ("D", FUSE, gauge["2"]), to_cluster("2"))
    W("gauge_w19", ("D", 4.0, gauge["5"]), to_cluster("5"))
    W("gauge_w34", out("c9", "34", 0.4), ("K", 0, 4), ("D", C1, gauge["3"]), to_cluster("3"))

    # ---- lights --------------------------------------------------------------------------------------------------------------
    W("light_w15", out("c8", "15", 0.8), LIGHT, ("K", 4, 0), into("c9", "15", 0.4))
    lamp_run = {"L": ("F", C1, 11), "R": ("F", 11, 18)}
    for name, key in (("light_w12", "12"), ("light_w13", "13")):
        W(name, out("c9", key, 0.4), ("K", 0, 4), (23.4, 20.6, 28.9), to_c1_inside(key))
        W(name, from_c1(key), lamp_run["L"], ("LL", 0, 5), into("c24", key, 0.4))
        W(name, lamp_run["R"], ("LR", 0, 5), into("c26", key, 0.4))
    for side, sx, plug in (("LL", 1.0, "c25"), ("LR", -1.0, "c27")):
        W("light_w12", (side, 1.2, 1.5), (sx * 21.2, -26.7, 22.9), into(plug, "12", 1.1))
    W("light_w11", out("c8", "11", 0.8), LIGHT, to_c1_inside("11"))
    for key, side, sx in (("L", "lh", 1.0), ("R", "rh", -1.0)):
        park = e[f"park_{side}"]
        W("light_w11", from_c1("11") if key == "L" else [], lamp_run[key], ("L" + key, 0, 1), (sx * 21.2, -27.6, 18.2), park + Vector((sx * -0.15, 1.2, 0.6)), park + Vector((sx * -0.15, 0.0, 0.0)))
        mark = e[f"marker_front_{side}"]
        W("light_marker", ("L" + key, 0.8, 4.2), (sx * 29.9, -19.7, 20.6), (sx * 31.0, -18.9, 17.0), mark)
        turn = "turn_w3" if key == "L" else "turn_w2"
        W(turn, out("c10", turn[-1], 0.4), COLUMN, to_c1_inside(turn[-1]))
        W(turn, from_c1(turn[-1]), ("F", C1, 11 if key == "L" else 18), ("L" + key, 0, 1), (sx * 21.4, -27.5, 18.0), park + Vector((sx * 0.15, 1.2, 0.6)), park + Vector((sx * 0.15, 0.0, 0.0)))

    tail = {"lh": e["tail_lh"], "rh": e["tail_rh"]}

    def up_to_tail(sx, dx):
        """From the back edge of the trunk floor, up the panel behind it and under the tail lamp's housing to its socket."""
        t = tail["lh" if sx > 0 else "rh"]
        x = t.x + sx * dx
        return (x, 145.9, 21.2), (x, 146.05, 22.6), (x, 145.3, 22.7), (x, 144.95, 23.92), (x, 144.3, 25.5), t + Vector((sx * dx, 0.0, 0.0))

    def to_marker(sx, k):
        """Out across the trunk's side well and up the quarter panel to the side marker."""
        return (sx * 29.0, 137.75, 15.53), (sx * 30.8, 137.7, 15.95), (sx * 31.4, 137.7, 17.0), (sx * 31.75, 137.7, 18.4), (sx * 31.95, 137.7, 19.0), k

    def down_to_backup(sx):
        """Over the floor's back edge and down onto the back-up lamp."""
        return (sx * 25.45, 142.7, 16.68), (sx * 25.25, 143.36, 16.62), (sx * 24.7, 143.36, 15.45), e["backup_lh" if sx > 0 else "backup_rh"]

    def up_to_pillar(sx, lamp):
        """Up the back of the quarter trim, round its ledge, to the roof-pillar lamp."""
        return ((sx * 23.84, 97.2, 24.75), (sx * 23.86, 97.2, 32.5), (sx * 24.45, 97.2, 33.95), (sx * 26.5, 97.2, 34.5), (sx * 26.25, 97.2, 36.0),
                (sx * 24.75, 97.2, 39.5), lamp)
    W("light_w14", out("c8", "14", 0.8), LIGHT, ("T", 0, 28.9), *up_to_tail(1.0, 0.3))
    W("light_w14", ("T", 28.9, 29), ("TX", 0, 6.9), *up_to_tail(-1.0, 0.3))
    k = e["marker_rear_lh"]
    W("light_w14", ("T", 25.7, 25.79), *to_marker(1.0, k))
    k = e["marker_rear_rh"]
    W("light_w14", ("TX", 9.9, 10), (-26.45, 139.6, 16.42), *to_marker(-1.0, k))
    W("light_w19_switch", out("c8", "19", 0.8), ("SW", 1, 0), ("D", 3, FUSE), to_fuse("19s"))
    W("light_w54", from_fuse("54"), ("D", FUSE, 3), ("SW", 0, 1), into("c8", "54", 0.8))
    W("light_w54", ("D", FUSE, C1), ("T", 0, 3.6), (27.0, 26.4, 18.6), e["door_switch"])
    lamp = e["pillar_lh"]
    W("light_w53", out("c8", "53", 0.8), LIGHT, ("T", 0, 14.25), (24.45, 97.13, 24.5), *up_to_pillar(1.0, lamp))
    lamp = e["pillar_rh"]
    W("light_w53", ("T", 14.25, 17.1), (24.2, 106.0, 28.78), (23.9, 106.0, 28.45), (23.9, 106.0, 25.18), (23.5, 106.0, 25.1), (-23.5, 106.0, 25.1), (-23.9, 106.0, 25.18),
      (-23.9, 106.0, 28.45), (-24.2, 106.0, 28.78), (-24.6, 106.0, 28.7), (-24.6, 104.5, 28.44), (-24.6, 103.0, 28.02), (-24.6, 101.5, 27.43), (-24.6, 100.0, 26.66),
      (-24.6, 98.5, 25.66), (-24.45, 97.13, 24.53), *up_to_pillar(-1.0, lamp))
    W("light_w10", out("c8", "10", 0.8), ("SW", 1, 0), ("D", 3, 5), ("BR", 0, 2), into("c28", "10", 0.5))
    W("light_w511", out("c28", "511", 0.5), ("BR", 2, 0), ("D", 5, 3.75), into("c20", "511", 0.5, -1.0))
    W("light_w511", out("c20", "511", 0.3), into("c10", "511", 0.5))
    u = p["backup_switch"]
    W("light_w140_feed", out("fuses", "140f", 0.4), (20.0, 22.5, 26.6), (19.8, 22.6, 28.4), into("c11", "140f", 0.5))
    W("light_w140_feed", out("c11", "140f", 0.4, -1.0), ("TR", 0, 11), (4.0, 42.9, 13.9), Push((u.x - 0.14, u.y + 1.3, u.z), (0.1, 1.0, 0.1)))
    W("light_w140", Push((u.x + 0.14, u.y + 1.3, u.z), (0.2, 1.0, 0.1)), (4.2, 42.7, 14.0), ("TR", 11, 0), into("c11", "140", 0.4, -1.0))
    W("light_w140", out("c11", "140", 0.5), ("D", 0.5, C1), ("T", 0, 26.6), *down_to_backup(1.0))
    W("light_w140", ("T", 26.6, 29), ("TX", 0, 9.4), *down_to_backup(-1.0))

    # ---- turn signals --------------------------------------------------------------------------------------------------------
    tf, hf = p["flasher_turn"], p["flasher_hazard"]
    low = L.firewall  # the flashers' spades point down
    for name, key, at, dx in (("turn_w8", "8", tf, -0.22), ("turn_w383", "383", hf, 0.22)):
        pin = q["fuses"].pin(key, 0.0, -1.0)
        W(name, out("fuses", key, 0.25, -1.0), (pin.x * 0.3 + at.x * 0.7 + dx * 4.0, at.y + 1.0, 19.6), (at.x + dx, at.y + 0.9, 18.1), Push((at.x + dx, at.y, at.z - 0.78), -Z, 0.4))
    for name, key, at, dx, far in (("turn_w44", "44", tf, 0.22, 23.2), ("turn_w385", "385", hf, -0.22, 23.4)):
        W(name, Push((at.x + dx, at.y, at.z - 0.78), -Z, 0.45), (at.x + 1.0, at.y + 0.6, 17.7), (far, 20.3, 19.6), (far, 20.3, 25.2), ("D", C1, 4), ("CO", 0, 1), into("c10", key, 0.4))
    W("turn_w9", out("c10", "9", 0.4), COLUMN, ("T", 0, 28.9), *up_to_tail(1.0, -0.3))
    W("turn_w5", out("c10", "5", 0.4), COLUMN, ("T", 0, 29), ("TX", 0, 6.9), *up_to_tail(-1.0, -0.3))
    for name, key in (("turn_w49", "14"), ("turn_w50", "17")):
        W(name, ("D", 3.8, gauge[key]), to_cluster(key))
    hood = [(22.1, 16.0, 30.6), (21.8, 16.0, 32.3), (19.0, 15.6, 33.8), (12.0, 15.0, 34.4)]
    W("turn_hood_lh", ("F", 0.5, 0.2), hood, e["hood_lh"] + Vector((0.6, 0.6, -1.0)), e["hood_lh"])
    W("turn_hood_rh", ("F", 0.5, 0.2), [(x + 0.2, y - 0.2, z) for x, y, z in hood], (6.4, 14.4, 34.6), (-5.4, 14.2, 34.8), e["hood_rh"])

    # ---- horn -----------------------------------------------------------------------------------------------------------------
    h = p["horn_relay"]
    spade = [Vector((h.x + dx, -23.41, h.z - 1.2)) for dx in (-0.42, 0.0, 0.42)]
    W("horn_feed", out("c8", "10h", 0.8), LIGHT, to_c1_inside("10"))
    W("horn_feed", from_c1("10"), ("F", C1, 8.4), (22.6, -21.8, 25.0), Push(spade[2], (0.0, 0.2, -1.0), 0.7))
    W("horn_w482", out("c10", "482", 0.4), COLUMN, to_c1_inside("482"))
    W("horn_w482", from_c1("482"), ("F", C1, 8.4), (22.3, -21.8, 24.8), Push(spade[1], (0.0, 0.2, -1.0), 0.7))
    hl, hr = (p[f"horn_{side}"] + Vector((dx, 0.56, 1.0)) for side, dx in (("lh", 0.55), ("rh", -0.55)))
    W("horn_out", Push(spade[0], (0.0, 0.2, -1.0), 0.7), (21.8, -22.2, 24.8), ("F", 9, 11.5), (hl.x + 0.5, hl.y + 0.6, hl.z + 0.4), Push(hl, (0.1, 0.3, 1.0), 0.4))
    W("horn_out", ("F", 11.5, 17.5), (hr.x - 0.5, hr.y + 0.6, hr.z + 0.4), Push(hr, (-0.1, 0.3, 1.0), 0.4))
    W("horn_w460", out("c10", "460", 0.4), ("CO", 1, 0), (16.2, 33.4, 29.2), to_ground((-0.2, 0.6, 0.8)))

    # ---- wipers ---------------------------------------------------------------------------------------------------------------
    W("wiper_feed", from_fuse("wiper"), ("D", FUSE, 3), ("SW", 0, 1), into("c12", "feed", 0.8))
    for key in ("58", "56", "63", "28"):
        W(f"wiper_w{key}", out("c12", key, 0.8), ("SW", 1, 0), ("D", 3, 5.05), into("c13", key, 0.9))
    W("wiper_washer", out("c12", "washer", 0.8), LIGHT, to_c1_inside("washer"))
    W("wiper_washer", from_c1("washer"), ("F", C1, 7.5), e["washer"] + Vector((-0.2, 0.8, 1.0)), e["washer"])

    # ---- air conditioning --------------------------------------------------------------------------------------------------------
    W("ac_w297b", ("D", 5.2, 5.9), into("c14", "297b", 0.5))
    k = p["ac_breaker"]
    bk = [Vector((k.x - 0.13, k.y + dy, k.z + 0.5)) for dy in (-0.3, 0.3)]
    W("ac_w257a", out("c14", "257a", 0.4, -1.0), (-0.4, 28.6, 29.4), (-2.6, 27.4, 28.2), Push(bk[0], (0.4, 0.0, 1.0), 0.5))
    W("ac_w257", Push(bk[1], (0.4, 0.1, 1.0), 0.5), (-3.2, 29.2, 27.3), (-2.4, 30.1, 26.5), into("c15", "257", 0.5, -1.0))
    W("ac_w257", out("c15", "257", 0.4), (1.6, 33.4, 26.4), into("c16", "257", 0.5))
    for key in ("268", "269", "270"):
        W(f"ac_w{key}", out("c16", key, 0.4), ("BW", 0, 2), into("c17", key, 0.6))
    d = e["blower_motor"]
    W("ac_w913", out("c17", "913", 0.5), (-9.8, 30.5, 25.4), (-10.0, 30.6, 28.6), ("S", 1.3, 6), (-17.6, 16.4, 29.2), d + Vector((-0.2, 0.1, 0.9)), d)
    W("ac_blower_ground", d + Vector((0.5, 0.0, 0.0)), d + Vector((0.4, 0.1, 0.9)), (-17.2, 16.5, 29.4), ("S", 6, 0), ("D", 7, 4), to_ground((-0.4, 0.5, 0.8)))
    s = p["ac_mode_switch"]
    W("ac_w348", out("c16", "348", 0.5), (0.8, 34.3, 25.0), Push((s.x + 0.25, s.y - 0.85, s.z), (0.2, -1.0, 0.0), 0.5))
    z = p["deice_switch"]
    ice = [Vector((z.x + dx, z.y - 0.02, z.z + 0.7)) for dx in (-0.35, 0.35)]
    W("ac_w348a", Push((s.x - 0.25, s.y - 0.85, s.z), (-0.2, -1.0, 0.0), 0.5), (-3.8, 33.0, 27.6), (-6.0, 30.6, 29.5), Push(ice[0], (0.0, 0.3, 1.0), 0.3))
    W("ac_w348b", Push(ice[1], (0.2, 0.1, 1.0), 0.3), (-4.2, 29.3, 29.4), (-2.6, 28.0, 28.6), (-2.6, 20.6, 27.4), (-3.4, 18.9, 23.2), (-3.4, 17.6, 22.8), into("c18", "348", 0.25, -1.0))
    W("ac_clutch", out("c18", "348", 0.4), ("A", 0, 6), into("c19", "348", 0.3))
    coil = e["clutch_coil"]
    W("ac_clutch", out("c19", "348", 0.3, -1.0), coil + Vector((-0.7, 0.1, 0.3)), coil)

    # ---- speed control ------------------------------------------------------------------------------------------------------------
    s = p["speed_dash_switch"]
    sw = [Vector((s.x + dx, s.y - 1.22, s.z)) for dx in (0.2, -0.2)]

    def to_pod(k, dx):
        """From the speed bundle's second corner down the glove box's inboard wall (x -8.5), then along the front of the dash's
        lower lip (y 37.48) to the pod's blades. ``k`` lays the pair side by side."""
        o = Vector((0.0, 0.112, 0.1)) * k
        lip = 24.26 + 0.15 * k
        return [Vector((-8.41, 33.8, 28.4)) + o, Vector((-8.41, 34.3, 28.0)) + o, Vector((-8.41, 37.15, 24.85)) + o, (-8.36, 37.38, lip), (s.x + dx, 37.38, lip)]

    W("speed_feed", out("c14", "feed", 0.3, -1.0), (0.4, 30.6, 30.6), ("S", 0, 1.0), *to_pod(1, 0.2), Push(sw[0], (0.0, -1.0, 0.0), 0.3))
    W("speed_run", Push(sw[1], (0.0, -1.0, 0.0), 0.3), *reversed(to_pod(0, -0.2)), ("S", 1.0, 7), into("c21", "run", 0.5))
    for key in ("923", "924", "925"):
        W(f"speed_w{key}", out("c22", key, 0.6), ("D", 4.6, 7), ("S", 0, 7), into("c21", key, 0.6))
    k = p["speed_release_relay"]
    rl = [Vector((k.x + 0.1, k.y + dy, k.z + 0.8)) for dy in (0.35, 0.0)]
    W("speed_w914", out("c20", "914", 0.5, -1.0), ("D", 3.8, 4.95), (9.5, 30.4, 29.6), (9.5, 28.0, 29.4), Push(rl[0], (0.0, 0.5, 1.0), 0.4))
    W("speed_w592", Push(rl[1], (-0.2, 0.2, 1.0), 0.4), (9.1, 28.4, 29.6), (8.6, 31.2, 29.8), ("D", 5.1, 7), ("S", 0, 7), into("c21", "592", 0.6))

    # ---- accessories ----------------------------------------------------------------------------------------------------------------
    W("acc_w40", from_fuse("40"), ("D", FUSE, 5.3), (6.6, 35.0, 29.0), Push(e["lighter"] - Y * 0.3, -Y, 0.8))
    W("acc_w54_clock", from_fuse("clock"), ("D", FUSE, 6.9), (-4.6, 32.2, 31.0), Push(e["clock"], -Y, 0.6))
    W("acc_w137", from_fuse("137"), ("D", FUSE, 6.0), (1.6, 32.8, 29.6), Push(e["radio"], -Y, 0.4))
