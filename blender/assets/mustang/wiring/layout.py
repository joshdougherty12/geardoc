"""Where everything electrical sits in the 1969 Mustang: the one place this package's numbers live.

Car frame, inches: +X the car's left, the front is -Y, +Z up, Z = 0 on the ground.

* Parts of this model sit where the reference's ``elec.layout`` rows put them (``85-electrical.md``).
* ``ends()`` is the table of the places a wire ends on somebody else's part. Where the other section
  has a row for it the row is read, so the wire follows the part; the rest are plain points to move.
* ``TRUNKS`` are the centre lines of the bundles the wires run in.
* ``plugs()`` are the connectors, with a place for each wire in each.
"""

import math
import re

from mathutils import Vector

from assets import vehicle_layout

NUMBER = re.compile(r"-?\d+(?:\.\d+)?")

WIRE_R = 0.07  # one wire as drawn: fatter than life, so that a finger can find it
SPACING = 0.15  # wire to wire in a bundle
RADII = {  # the wires that are not WIRE_R
    "start_cable_battery": 0.21,
    "start_cable_starter": 0.21,
    "start_cable_ground": 0.21,
    "gnd_engine_body": 0.13,
    "pwr_w37_main": 0.095,
    "chg_w38": 0.095,
    "ign_w16_pink": 0.09,
}

X, Y, Z = Vector((1.0, 0.0, 0.0)), Vector((0.0, 1.0, 0.0)), Vector((0.0, 0.0, 1.0))


def mirrored(points):
    return [(-x, y, z) for x, y, z in points]


# ---- the bundles: corners of their centre lines -----------------------------------------------------------------------

LAMPS = [  # left front lamps, from the front harness round the end of the radiator support to the outer headlamp
    (18.2, -25.1, 20.2), (21.0, -25.6, 20.4), (24.2, -25.2, 21.6), (26.2, -22.8, 23.0), (27.6, -20.0, 23.5), (28.4, -18.9, 23.6),
]

TRUNKS = {
    # Underhood: firewall plug, left apron, round the engine side of the left tower, down to the opening in the end of
    # the radiator support, over the frame rail, across the splash pan ahead of the condenser, back through the right opening, outboard of the battery tray.
    "F": [
        (21.6, 15.9, 27.8), (21.5, 13.6, 27.4), (20.4, 10.2, 27.8), (17.0, 6.6, 28.5), (14.7, 3.6, 28.7), (14.3, -4.2, 28.3),
        (17.2, -7.4, 27.2), (21.6, -10.4, 25.2), (22.6, -16.0, 22.5), (21.2, -21.6, 22.3), (19.6, -24.3, 22.4), (18.2, -25.1, 20.2),
        (15.3, -25.9, 18.7), (13.3, -26.6, 18.3), (11.6, -26.75, 16.2),
        (-11.6, -26.75, 16.2), (-13.3, -26.6, 18.3), (-15.3, -25.9, 18.7), (-18.2, -25.1, 20.2), (-19.6, -24.3, 22.4),
        (-21.2, -23.35, 22.4), (-23.45, -22.0, 22.5), (-23.45, -13.6, 22.5), (-22.6, -11.7, 22.9),
    ],
    "LL": LAMPS,
    "LR": mirrored(LAMPS),
    # up past the regulator to the starter relay
    "RB": [(-21.4, -11.3, 24.2), (-21.35, -11.3, 27.4), (-21.4, -11.3, 28.6)],
    # alternator to its plug beside the regulator
    "AL": [(-12.0, -6.6, 19.4), (-13.8, -9.4, 19.0), (-16.4, -10.6, 19.6), (-17.9, -10.5, 21.6)],
    # engine gauge feed: firewall plug, strapped along the firewall, down the inner edge of the left rocker cover
    "E": [(1.6, 17.45, 29.4), (3.0, 17.4, 29.3), (4.6, 15.2, 28.6), (5.3, 12.6, 28.3), (5.75, 4.0, 29.4), (5.8, -3.6, 29.6)],
    # A/C clutch lead: across the firewall, along the left rocker cover to the compressor
    "A": [(0.0, 16.7, 23.2), (3.4, 16.4, 25.6), (6.1, 12.6, 28.7), (6.1, 4.0, 29.1), (6.1, -4.0, 29.9), (6.35, -7.6, 30.9), (6.4, -10.6, 30.7)],
    # Behind the dash, all of it below the cowl's floor (Z 30.3) until it is past it: firewall plug, left of the
    # pedal support, over its rear end, along behind the cluster to the middle
    "D": [(21.7, 21.6, 28.9), (21.0, 25.0, 29.3), (20.0, 29.5, 29.3), (18.6, 32.4, 29.5), (15.4, 33.0, 29.9), (9.2, 32.8, 30.1), (3.0, 31.8, 30.3), (-1.0, 30.8, 30.5)],
    "SW": [(19.0, 33.4, 29.0), (19.8, 35.6, 28.0)],  # down to the light and wiper switches
    "BW": [(1.6, 34.2, 25.3), (-3.0, 31.6, 24.7), (-6.4, 30.8, 24.4)],  # blower switch to its resistor
    "IG": [(9.0, 34.0, 29.4), (8.6, 36.0, 28.5)],  # down to the ignition switch
    "CO": [(15.0, 33.6, 29.0), (14.6, 34.4, 28.2)],  # down to the column plug
    "BR": [(9.4, 31.6, 28.4), (9.4, 28.4, 25.2), (10.8, 27.2, 23.8)],  # down to the brake pedal
    "K": [(24.9, 20.9, 15.2), (25.6, 20.1, 17.2), (25.8, 18.8, 20.5), (25.6, 18.8, 26.2), (24.4, 18.85, 28.75)],  # dimmer switch
    "G": [(-1.0, 28.2, 29.8), (-1.0, 21.0, 29.6), (-1.0, 19.4, 29.8), (-1.0, 17.5, 29.7)],  # to the gauge feed hole
    # speed control: behind the A/C case and round its outer end, out through the firewall
    "S": [(-1.8, 30.6, 30.5), (-8.0, 30.3, 30.2), (-17.0, 30.1, 29.8), (-22.6, 29.6, 29.6), (-23.0, 18.85, 29.7), (-19.6, 18.8, 29.85), (-19.4, 17.2, 29.95), (-19.2, 14.4, 29.9)],
    # back-up switch: down behind the firewall, through it over the bellhousing, back between the gearbox and the tunnel
    "TR": [(19.2, 21.2, 26.0), (19.0, 19.75, 23.6), (18.2, 19.65, 22.0), (13.5, 19.65, 21.9), (9.7, 19.6, 21.9), (9.2, 17.5, 21.3), (7.6, 17.0, 19.9), (4.9, 18.2, 18.7), (4.1, 21.0, 18.1), (4.2, 28.5, 16.9), (4.75, 35.0, 15.05), (4.75, 40.0, 14.25)],
    # Tail: down between the kick panel and the body's side, along the sill between the carpet and the rocker, up behind
    # the quarter trim (flat all that way: see FLAT), over the wheelhouse, down the quarter, across behind the tail panel
    "T": [
        (23.2, 22.6, 29.4), (25.2, 23.5, 29.75), (26.84, 24.5, 29.75), (26.84, 24.5, 23.0), (26.86, 24.6, 17.6), (26.99, 26.6, 14.3),
        (27.308, 32.0, 13.3), (27.308, 72.5, 13.3), (26.9, 75.4, 13.45), (26.95, 82.65, 16.3), (27.445, 83.3, 16.0), (27.445, 91.5, 17.6),
        # over the left wheelhouse, a little off its arch (centre about Y 107.8, Z 13), then along the trunk's left well
        (26.0, 92.88, 18.43), (26.0, 94.38, 21.55), (26.0, 96.52, 24.28), (26.0, 99.21, 26.48), (26.0, 102.32, 28.05), (26.0, 105.71, 28.91),
        (26.0, 109.2, 29.02), (26.0, 112.65, 28.37), (26.0, 115.88, 26.99), (26.0, 118.73, 24.93), (26.0, 121.09, 22.3), (26.0, 122.64, 19.61),
        (26.1, 123.52, 17.21), (26.3, 124.3, 16.56), (26.3, 141.3, 16.43),
        # up onto the floor over the left rail, to its back edge
        (25.1, 141.7, 18.2), (24.35, 142.0, 20.85), (23.55, 146.0, 20.66),
    ],
    # the right-hand rear lamps' wires: along the back edge of the trunk floor and down into the right well
    "TX": [
        (23.55, 146.0, 20.66), (17.9, 145.95, 20.92), (16.5, 145.7, 20.56), (16.4, 144.2, 17.82), (-16.4, 144.2, 17.82), (-16.5, 145.7, 20.56),
        (-17.9, 145.95, 20.92), (-23.55, 146.0, 20.66), (-24.35, 142.0, 20.85), (-25.1, 141.7, 18.2), (-26.3, 141.3, 16.43),
    ],
}

# (part, trunk, first station, last station): where the tape is. A station is a corner's number, with a fraction along the run after it.
# where a bundle is a flat strip instead of a round one: the direction of its row of wires at each corner
FLAT = {"T": {2: Y, 3: Y, 4: Y, 5: Y + Z, 6: Z, 7: Z, 8: Z, 9: Z, 10: Z, 11: Z}}

LOOMS = [
    ("loom_front", "F", 0.3, 22.8),
    ("loom_lamps_lh", "LL", 0.2, 4.4),
    ("loom_lamps_rh", "LR", 0.2, 4.4),
    ("loom_alternator", "AL", 0.25, 2.9),
    ("loom_gauge_feed", "E", 0.2, 4.7),
    ("loom_ac", "A", 0.3, 5.8),
    ("loom_dash", "D", 0.35, 6.9),
    ("loom_column", "CO", 0.0, 0.9),
    ("loom_tail", "T", 0.35, 1.2),
    ("loom_tail", "T", 4.05, 11.0),
    ("loom_tail", "T", 11.9, 29.0),
    ("loom_tail", "TX", 0.0, 9.85),
    ("loom_speed", "S", 0.1, 6.8),
]

# grommets drawn with the tape, where a bundle goes through sheet metal: part -> (trunk, station)
GROMMETS = [("loom_speed", "S", 5.36)]


class Plug:
    """A connector: a block whose wires leave one face (or, inline, two).

    ``at`` is its middle, ``out`` the way the wires leave, ``up`` its top. ``pins`` gives each wire's
    place on the face as (right, up), as seen by someone looking at the face.
    """

    def __init__(self, at, out, up, wide, tall, length, pins):
        self.at = Vector(at)
        self.out = Vector(out).normalized()
        up = Vector(up)
        self.up = (up - self.out * up.dot(self.out)).normalized()
        self.right = self.up.cross(self.out)
        self.wide, self.tall, self.length = wide, tall, length
        self.pins = pins

    def pin(self, key, reach=0.0, side=1.0):
        u, v = self.pins[key]
        return self.at + self.right * u + self.up * v + self.out * (side * (self.length / 2.0 + reach))

    def into(self, key, reach=0.5, side=1.0):
        """The two points with which a wire arrives at the plug."""
        return [self.pin(key, reach, side), self.pin(key, -0.12, side)]

    def out_of(self, key, reach=0.5, side=1.0):
        return self.into(key, reach, side)[::-1]


def grid(rows, across, down, shift=(0.0, 0.0)):
    """Pins from rows of keys, top to bottom and left to right; None for an empty place."""
    pins = {}
    for r, row in enumerate(rows):
        for c, key in enumerate(row):
            if key is not None:
                pins[key] = (shift[0] + (c - (len(row) - 1) / 2.0) * across, shift[1] + ((len(rows) - 1) / 2.0 - r) * down)
    return pins


class Layout:
    def __init__(self, spec):
        self.spec = spec
        self.car = vehicle_layout(spec)
        self.firewall = spec.dim("car.layout.firewall")
        self.p = {name: self.point(name) for name in (
            "battery", "battery_pos", "battery_neg", "battery_tray", "relay", "regulator", "capacitor", "horn_relay", "bulkhead", "gauge_feed_hole",
            "gauge_feed_plug", "fuse_panel", "ignition_switch", "light_switch", "wiper_switch", "cluster_plug", "tach_plug", "gauge_limiter",
            "column_plug", "dimmer", "brake_switch", "wiper_motor", "accessory_plug", "ac_breaker", "blower_switch", "ac_mode_switch", "deice_switch",
            "ac_exit", "speed_dash_switch", "speed_release_relay", "speed_exit", "ground_front", "ground_dash", "ground_rear", "backup_switch",
        )}
        for name, parts in (("relay_stud", ("b", "m")), ("relay_small", ("s", "i")), ("horn", ("lh", "rh")), ("flasher", ("turn", "hazard"))):
            n = self.row({"relay_stud": "relay_studs", "relay_small": "relay_small", "horn": "horns", "flasher": "flashers"}[name])
            for k, part in enumerate(parts):
                self.p[f"{name}_{part}"] = Vector(n[3 * k:3 * k + 3])
        self.battery_size = self.row("battery_size")
        self.regulator_size = self.row("regulator_size")
        self.fuse_panel_size = self.row("fuse_panel_size")
        self.bulkhead_size = self.row("bulkhead_size")
        # the back of the instrument cluster (75-interior.md): its tilt, and how far its plugs stand behind the face
        tilt = math.radians(self.numbers("cabin.layout.cluster_tilt")[0])
        self.cluster_out = Vector((0.0, -math.cos(tilt), -math.sin(tilt)))
        self.cluster_up = Vector((0.0, -math.sin(tilt), math.cos(tilt)))
        column = math.radians(self.numbers("cabin.layout.column_angle")[0])
        self.column = Vector((0.0, math.cos(column), math.sin(column)))
        self.pan = Vector((0.0, 0.39, 0.92))  # square to the splash pan ahead of the radiator support
        self.toe = Vector((0.0, 0.647, 0.763))  # square to the toe board
        # underside of the dash's lower trim where the speed control switch hangs, as (y, z), read off the interior's model
        self.dash_underside = [(38.0, 24.10), (38.4, 24.03), (38.8, 23.96), (39.05, 23.91), (39.4, 23.98), (39.8, 24.06)]
        self.e = self.ends()
        self.plug = self.plugs()
        from .routes import Harness  # needs the numbers above

        self.harness = Harness(self)
        self.trunk = self.harness.trunks

    # ---- the reference --------------------------------------------------------------------------------------------

    def numbers(self, dim_id):
        """Every number in a row's value cell, for rows that give a position or several sizes at once."""
        return [float(n) for n in NUMBER.findall(self.spec.dims[dim_id]["text"])]

    def row(self, name):
        return self.numbers(f"elec.layout.{name}")

    def point(self, name):
        return Vector(self.row(name)[:3])

    def dash_under(self, y):
        """Height of the lower trim's underside at ``y``, along the table above (held level past its ends)."""
        t = self.dash_underside
        if y <= t[0][0]:
            return t[0][1]
        for (ya, za), (yb, zb) in zip(t, t[1:]):
            if y <= yb:
                return za + (zb - za) * (y - ya) / (yb - ya)
        return t[-1][1]

    def engine(self, x, y, z):
        """A point in the engine's frame, in the car's."""
        return self.car.place("351w_v8", (x, y, z))

    # ---- wire ends on other sections' parts -------------------------------------------------------------------------

    def ends(self):
        """The place a wire ends on each part this model does not draw."""
        n, d = self.numbers, self.spec.dim
        e = {}

        # alternator (351w_accessories): four terminals on the outboard side of its rear face
        ax, az = n("eng.acc.layout.alternator_center")
        rear = d("eng.acc.layout.line_alternator") + 1.0 + n("eng.acc.layout.alternator_case")[1]
        for key, x, z, y in (("alt_bat", -1.75, -0.55, 0.3), ("alt_grd", -1.35, -1.35, 0.25), ("alt_fld", -0.7, -1.62, 0.15), ("alt_sta", -0.2, -1.62, 0.15)):
            e[key] = self.engine(ax + x, rear + y, az + z)
        # starter: the post on its outboard side
        sx, sz = n("eng.acc.layout.starter_axis")
        e["starter"] = self.engine(sx - 2.95, -5.2, sz + 0.53)
        e["starter_out"] = self.car.direction("351w_v8", (-1.0, 0.0, 0.18)).normalized()
        # compressor: the clutch coil's lead, on the inboard side
        cx, cz = n("eng.acc.layout.compressor_center")
        e["clutch_coil"] = self.engine(cx - 2.5, d("eng.acc.layout.compressor_mid") - 2.8, cz + 0.4)
        # coil: two studs on top, positive toward the engine
        kx, ky, kz, _dia, tall = n("eng.ign.layout.coil")
        top = kz + tall / 2.0
        e["coil_pos"] = self.engine(kx, ky + 0.62, top + 0.55)  # on the nuts
        e["coil_neg"] = self.engine(kx, ky - 0.62, top + 0.55)
        # distributor: the points lead's grommet, in the bowl's side toward the coil
        # (the induction section draws it 2.02 up the axis from the seat, at 330 degrees, the bowl's radius out)
        a = math.radians(d("eng.layout.distributor_tilt"))
        axis, across = Vector((-math.sin(a), 0.0, math.cos(a))), Vector((math.cos(a), 0.0, math.sin(a)))
        z = d("eng.layout.distributor_seat")
        seat = Vector((d("eng.layout.distributor_x") - (z - d("eng.layout.cam_centre_distance")) * math.tan(a), -d("eng.layout.distributor_ahead"), z))
        out = across * math.cos(math.radians(330.0)) + Y * math.sin(math.radians(330.0))
        e["points"] = self.engine(*(seat + axis * 2.02 + out * (n("eng.ign.layout.bowl")[2] / 2.0 + 0.25)))
        e["points_out"] = self.car.direction("351w_v8", tuple(out)).normalized()
        # senders
        tx, ty, tz = n("eng.intake.layout.temp_sender")
        e["temp_sender"] = self.engine(tx, ty, tz + 0.95)
        e["oil_switch"] = self.engine(8.4, -19.6, 3.4)  # no section draws it: low on the left front of the block
        e["fuel_sender"] = Vector(n("fuel.layout.sender"))
        bx, _by, bz = n("brakes.layout.block")
        e["brake_warning"] = Vector((bx, n("brakes.layout.block_bosses")[1], bz + 1.3))
        # engine ground strap: back of the right head to the firewall
        e["strap_engine"] = self.engine(-6.0, -0.45, 10.6)
        e["strap_body"] = Vector((-5.4, self.firewall, 22.6))
        # block end of the battery's ground cable: right front, below the alternator
        e["block_ground"] = self.engine(-6.6, -18.6, 1.9)
        # speed control regulator: plug on top, toward the fender
        rx, ry, rz = n("cruise.layout.regulator")
        e["speed_regulator"] = Vector((rx, ry - 1.8, rz + n("cruise.layout.regulator_size")[2] / 2.0 + 0.45))  # the plug's well on top
        # blower motor, engine side of the firewall; its resistor, on the rear of the case
        mx, my, mz = n("ac.layout.blower_motor")
        e["blower_motor"] = Vector((mx - 0.4, my - 1.0, mz + 2.2))
        bx, _by, bz = n("ac.layout.blower_resistor")
        e["resistor"] = Vector((bx, n("ac.layout.case_high")[1], bz))
        # washer pump: no section draws one yet
        e["washer"] = Vector((23.2, -13.4, 21.8))

        # lamps (70-body.md): the plug stands on the back of the sealed beam
        z, outer, inner = d("body.layout.headlamp_z"), d("body.headlamp_outer"), d("body.headlamp_inner")
        yo, yi = d("body.layout.headlamp_outer_y") + 3.4, d("body.layout.headlamp_inner_y") + 3.4
        turn = n("body.layout.turn_lamp")
        mark_f, mark_r = n("body.layout.marker_front"), n("body.layout.marker_rear")
        tail_x, tail_z = n("body.layout.tail_lens_x")[1], d("body.layout.tail_lens_z")
        back_x, back_z = n("body.layout.backup_lamp")[:2]
        for side, s in (("lh", 1.0), ("rh", -1.0)):
            e[f"headlamp_outer_{side}"] = Vector((s * 29.3, yo, z))  # where the body draws it; 70-body.md says 29.8
            e[f"headlamp_inner_{side}"] = Vector((s * inner, yi, z))
            e[f"park_{side}"] = Vector((s * 20.9, -30.2, turn[1]))
            e[f"marker_front_{side}"] = Vector((s * 32.0, mark_f[0], mark_f[1]))
            e[f"hood_{side}"] = Vector((s * 5.66, 13.5, 35.3))  # 70-body.md draws these lamps without a row
            e[f"tail_{side}"] = Vector((s * tail_x, 144.36, tail_z))  # the socket, on the housing's sloping front face
            e[f"backup_{side}"] = Vector((s * back_x, 143.32, back_z - 0.18))  # on top of the lamp, under the floor's back edge
            e[f"marker_rear_{side}"] = Vector((s * 32.2, mark_r[0], mark_r[1]))
        px, py, pz = n("cabin.layout.pillar_lamp")[0], n("cabin.layout.pillar_lamp")[2], n("cabin.layout.pillar_lamp")[3]
        e["door_switch"] = Vector((27.25, 27.2, 19.0))  # no section draws one
        e["pillar_lh"], e["pillar_rh"] = Vector((px - 0.25, py, pz - 0.5)), Vector((-px + 0.25, py, pz - 0.5))

        # inside (75-interior.md)
        x, y, z = n("cabin.layout.lighter")
        e["lighter"] = Vector((x, y - 0.75, z))
        x, _y, z = n("cabin.layout.clock")
        e["clock"] = Vector((x, 36.0, z - 0.6))
        x, _y, z = n("cabin.layout.radio")[:3]
        e["radio"] = Vector((x + 0.8, 34.15, z + 0.3))
        return e

    # ---- connectors --------------------------------------------------------------------------------------------------

    def plugs(self):
        p, e = self.p, self.e
        q = {}
        bw, bt = self.bulkhead_size
        c1 = grid(
            [["37", None, "2", "3", "11", "12"], ["32", None, "262", "13", "482", "904"], [None] * 6, [None, None, None, None, "10", None], [None, "977", None, "washer", None, None]],
            0.5, 0.72,
        )
        b = p["bulkhead"]
        q["c1"] = Plug((b.x, b.y - 0.7, b.z), -Y, Z, bw, bt, 1.3, c1)
        # the inside half, seen from the seat, is the mirror image; three wires share the main feed's place
        inside = {k: (-u, v) for k, (u, v) in c1.items()}
        u, v = inside["37"]
        inside.update({"21": (u, v + 0.13), "25": (u - 0.12, v - 0.1), "37a": (u + 0.12, v - 0.1)})
        q["c1_dash"] = Plug((b.x, b.y + 0.95, b.z), Y, Z, bw - 0.7, bt, 1.9, inside)  # narrower, clear of the parking brake
        q["c2"] = Plug((-19.5, -10.4, 22.6), (-0.82, 0.06, 0.55), Z, 1.5, 0.6, 1.1, grid([["38", "35", "4", "26"]], 0.33, 0.0))
        r = p["regulator"]
        tall = self.regulator_size[1]
        q["c3"] = Plug((r.x + 0.2, r.y, r.z - tall / 2.0 - 0.55), -Z, X, 2.1, 0.7, 0.9, grid([["904", "152", "4", "35"]], 0.5, 0.0))
        q["c3"].pins["152a"] = (q["c3"].pins["152"][0] - 0.1, 0.18)
        q["c4"] = Plug(p["gauge_feed_plug"], X, Z, 0.55, 1.05, 1.3, grid([["39"], ["31"], ["16"]], 0.0, 0.32))
        q["c4"].pins["262"] = (0.0, -0.4)
        rows = [["18", "1"], ["17", "2"], ["16", "3"], ["15", "4"], ["14", "5"], ["13", "6"], ["12", "7"], ["11", "8"], ["10", "9"]]
        q["c5"] = Plug(p["cluster_plug"], self.cluster_out, self.cluster_up, 1.15, 2.6, 0.8, grid(rows, 0.5, 0.27))
        q["c6"] = Plug(p["tach_plug"], self.cluster_out, self.cluster_up, 0.75, 0.45, 0.7, grid([["in", "out"]], 0.32, 0.0))
        s = p["ignition_switch"]
        q["c7"] = Plug((s.x, s.y - 1.45, s.z), -Y, Z, 1.5, 1.5, 0.9, {"a": (-0.3, 0.32), "b": (0.0, 0.0), "s": (-0.4, -0.08), "c": (0.0, -0.42), "po": (0.32, 0.3)})
        s = p["light_switch"]
        q["c8"] = Plug((s.x, s.y - 1.35, s.z), -Y, Z, 1.6, 0.95, 0.8, grid([["25", "10", "11", "14"], ["15", "19", "54", "53"]], 0.38, 0.42))
        q["c8"].pins["10h"] = (q["c8"].pins["10"][0] + 0.1, q["c8"].pins["10"][1] + 0.14)
        s = p["dimmer"]
        along = Vector((0.0, -0.763, 0.647))
        q["c9"] = Plug(s + along * 1.55, along, self.toe, 1.05, 0.5, 0.8, grid([["13", "15", "12"]], 0.32, 0.0))
        q["c9"].pins["34"] = (0.32, 0.16)
        q["c10"] = Plug(p["column_plug"], -self.column, Z, 1.0, 1.0, 1.7, grid([["482", "460"], ["2", "385"], ["3", "9"], ["511", "5"], [None, "44"]], 0.45, 0.19))
        q["c11"] = Plug((19.3, 21.6, 27.5), Z, Y, 0.7, 0.7, 1.0, grid([["140", "140f"], ["32r", "32s"]], 0.32, 0.32))
        s = p["wiper_switch"]
        q["c12"] = Plug((s.x, s.y - 1.35, s.z), -Y, Z, 1.3, 0.85, 0.8, grid([["feed", "58", "56"], ["63", "28", "washer"]], 0.38, 0.38))
        s = p["wiper_motor"]
        q["c13"] = Plug((s.x + 0.6, s.y + 3.2, s.z + 0.2), Y, Z, 0.8, 0.8, 0.9, grid([["56", "58"], ["63", "28"]], 0.36, 0.36))
        q["c14"] = Plug(p["accessory_plug"], X, Z, 0.9, 0.5, 1.2, {"297b": (0.0, 0.0), "257a": (-0.22, 0.0), "feed": (0.22, 0.0)})
        q["c15"] = Plug((-1.0, 30.4, 26.4), (0.85, 0.5, -0.15), Z, 0.6, 0.45, 1.0, {"257": (0.0, 0.0)})
        s = p["blower_switch"]
        q["c16"] = Plug((s.x, s.y - 0.85, s.z), -Y, Z, 1.7, 0.6, 0.6, grid([["257", "268", "269", "270", "348"]], 0.31, 0.0))
        r = e["resistor"]
        q["c17"] = Plug((r.x, r.y + 0.4, r.z), Y, Z, 1.1, 0.5, 0.7, grid([["268", "269", "270"]], 0.32, 0.0))
        q["c17"].pins["913"] = (0.32, 0.16)
        x = p["ac_exit"]
        q["c18"] = Plug((x.x + 1.1, x.y - 0.75, x.z), X, Z, 0.34, 0.34, 1.1, {"348": (0.0, 0.0)})
        q["c19"] = Plug((6.5, -11.9, 30.0), (-0.1, 0.87, 0.48), Z, 0.34, 0.34, 1.1, {"348": (0.0, 0.0)})
        q["c20"] = Plug((16.6, 34.5, 28.6), (-1.0, 0.1, -0.25), Z, 0.6, 0.45, 1.0, grid([["511", "914"]], 0.28, 0.0))
        r = e["speed_regulator"]
        q["c21"] = Plug(r + Vector((0.0, -0.1, 0.45)), Z, -Y, 0.85, 0.6, 0.9, grid([["923", "924"], ["925", "592"]], 0.36, 0.26))
        q["c21"].pins["run"] = (0.0, 0.0)
        q["c22"] = Plug((11.9, 36.0, 26.9), -self.column, Z, 0.85, 0.4, 0.9, grid([["923", "924", "925"]], 0.26, 0.0))
        q["c23"] = Plug((26.84, 24.5, 21.6), Z, (0.062, 1.0, 0.0), 0.12, 1.2, 1.3, {})  # flat, to go behind the kick panel
        for name, key in (("c24", "outer_lh"), ("c26", "outer_rh")):
            q[name] = Plug(e[f"headlamp_{key}"] + Vector((0.0, 0.45, 0.0)), Y, Z, 1.3, 0.9, 0.9, {"12": (-0.4, 0.15), "13": (0.4, 0.15), "gnd": (0.0, -0.2)})
        for name, key in (("c25", "inner_lh"), ("c27", "inner_rh")):
            q[name] = Plug(e[f"headlamp_{key}"] + Vector((0.0, 0.45, 0.0)), Y, Z, 1.3, 0.8, 0.9, {"12": (-0.3, 0.0), "gnd": (0.3, 0.0)})
        s = p["brake_switch"]
        q["c28"] = Plug((s.x + 0.1, s.y + 0.85, s.z + 0.1), (-0.1, 1.0, 0.2), Z, 0.7, 0.4, 0.7, grid([["10", "511"]], 0.32, 0.0))
        f = e["fuel_sender"]
        q["c29"] = Plug((f.x, f.y - 0.75, f.z + 0.1), (0.0, -0.9, 0.44), Z, 0.4, 0.34, 0.7, {"29": (0.0, 0.0)})
        # not a plug: the rows of blades on the fuse panel's top and bottom edges
        f, (w, t, depth) = p["fuse_panel"], self.fuse_panel_size
        q["fuses"] = Plug((f.x, f.y, f.z), Z, -Y, w, depth, t, grid([["383", "19", "clock", "54", "40", "140f"], ["19s", "8", "wiper", "137", "297", "37a"]], 0.6, 0.4))
        return q
