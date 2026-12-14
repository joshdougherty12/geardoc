"""Where everything in the 351W sits.

Engine frame, inches: the crankshaft centre at the rear face of the block is the origin; +X is the
car's left, the front is -Y, +Z is up. No. 1 is at top dead centre on its firing stroke.

Bank frame: ``u`` is measured from the crankshaft up along a bore, ``v`` sideways from the bore axis
toward the valley. Parts both banks share are drawn once with x = v, y = along the engine from the
middle of the head, z = u: for the right bank they are leaned 45 degrees, for the left the same thing
is turned end for end as well, which is what the two heads are.
"""

import math
import re

from mathutils import Vector

C45 = math.sqrt(0.5)
SIDES = ("rh", "lh")
FIRING = (1, 3, 7, 2, 6, 5, 4, 8)


def unit(deg):
    """(x, z) of a direction ``deg`` from straight up, toward +X."""
    a = math.radians(deg)
    return math.sin(a), math.cos(a)


class Layout:
    def __init__(self, spec):
        d = spec.dim
        e = lambda key: d(f"eng.{key}")
        lay = lambda key: d(f"eng.layout.{key}")
        self.spec = spec

        # ---- crank, rods, pistons ------------------------------------------------
        self.bore_r = e("bore") / 2.0
        self.throw = e("stroke") / 2.0
        self.spacing = e("bore_spacing")
        self.deck_u = e("deck_height")
        self.rod_len = e("rod_length")
        self.comp_h = e("piston_compression_height")
        self.pin_r = e("piston_pin_diameter") / 2.0
        self.pin_len = e("piston_pin_length")
        self.ring_w, self.oil_ring_w = e("ring_width"), e("oil_ring_width")
        self.main_r = e("main_journal") / 2.0
        self.main_w = e("main_bearing_length")
        self.main_w3 = e("main_bearing_length_3")
        self.rodj_r = e("rod_journal") / 2.0
        self.rod_bearing_w = e("rod_bearing_length")
        self.rod_w = 0.83
        self.crankpin_w = lay("crankpin_width")
        self.cheek_t = lay("crank_cheek")
        self.cw_r = lay("counterweight_radius")
        self.snout_r = lay("crank_snout") / 2.0
        self.flange_y = lay("crank_flange_offset")
        self.snout_end = -24.3
        self.shell_t = 0.09  # main bearing shell
        self.main_bore_r = self.main_r + self.shell_t
        self.rear_bore_r = 2.25  # rear seal bore in block and cap
        self.rear_cap_r = 2.75  # underside of the rear main cap, where the pan's seal wraps it
        self.cap_foot_z = -1.2
        self.cap_bolt_x = 1.88

        self.front = -lay("block_length")
        self.main_y = {k: -lay("main_5_ahead") - self.spacing * (5 - k) for k in range(1, 6)}
        self.throw_y = {k: -lay("throw_4_ahead") - self.spacing * (4 - k) for k in range(1, 5)}
        self.throw_deg = {1: -45.0, 2: 45.0, 3: -135.0, 4: 135.0}
        ahead, behind = lay("right_bore_ahead"), lay("left_bore_behind")
        self.cyl_y = {n: self.throw_y[self.throw_of(n)] + (-ahead if n <= 4 else behind) for n in range(1, 9)}
        self.head_y = {"rh": sum(self.cyl_y[n] for n in (1, 2, 3, 4)) / 4.0, "lh": sum(self.cyl_y[n] for n in (5, 6, 7, 8)) / 4.0}
        # crank degrees each cylinder is past its own firing top centre
        self.since = {n: (-90.0 * k) % 720.0 for k, n in enumerate(FIRING)}
        # bays of the crankcase, between the webs that hold the main bearings
        half = self.main_w / 2.0
        self.bays = [(self.main_y[k] + half, self.main_y[k + 1] - half) for k in range(1, 5)]

        # ---- camshaft and valve train ---------------------------------------------
        self.cam_z = lay("cam_centre_distance")
        self.cam_jr = lay("cam_journal") / 2.0
        self.cam_bore_r = self.cam_jr + 0.08
        self.cam_base = lay("cam_base_radius")
        self.lobe_w = lay("cam_lobe_width")
        self.cam_y = [-20.05] + [self.main_y[k] for k in range(2, 6)]
        self.lobe_lift = {"intake": e("intake_lobe_lift"), "exhaust": e("exhaust_lobe_lift")}
        self.valve_lift_max = {"intake": e("intake_valve_lift"), "exhaust": e("exhaust_valve_lift")}
        self.centre = {"intake": e("intake_lobe_center"), "exhaust": e("exhaust_lobe_center")}
        self.half = {k: (e(f"{k}_closes") - e(f"{k}_opens")) / 4.0 for k in ("intake", "exhaust")}  # cam degrees
        self.tappet_r = e("tappet_diameter") / 2.0
        self.tappet_v = lay("tappet_v")
        self.tappet_len = lay("tappet_length")
        self.tappet_seat = lay("tappet_seat")
        self.tappet_foot_u = self.cam_z * C45 + self.cam_base
        self.cup_u, self.cup_v = lay("pushrod_cup_u"), lay("pushrod_cup_v")
        self.pushrod_r = lay("pushrod_diameter") / 2.0
        seat_u = self.tappet_foot_u + self.tappet_seat
        self.pushrod_seat_u = seat_u
        self.pushrod_len = math.hypot(self.cup_u - seat_u, self.cup_v - self.tappet_v)
        self.pushrod_lean = math.degrees(math.atan2(self.cup_v - self.tappet_v, self.cup_u - seat_u))
        self.pivot_u, self.pivot_v = lay("rocker_pivot_u"), lay("rocker_pivot_v")
        self.valve_arm, self.pushrod_arm = lay("rocker_valve_arm"), lay("rocker_pushrod_arm")
        self.stud_lean = lay("rocker_stud_lean")
        self.stud_seat = 0.10  # nut's face, along the stud from the pivot

        self.gasket_t = e("head_gasket_thickness")
        self.head_u0 = self.deck_u + self.gasket_t
        self.head_u1 = self.head_u0 + lay("head_height")
        self.valve_angle = lay("valve_angle")
        self.valve_v = lay("valve_head_v")
        self.valve_u = self.head_u0 + lay("valve_head_up")
        self.valve_len = e("valve_length")
        self.valve_r = {"intake": e("intake_valve_head") / 2.0, "exhaust": e("exhaust_valve_head") / 2.0}
        self.stem_r = e("valve_stem") / 2.0
        self.spring_h = e("spring_height")
        self.spring_r = lay("spring_od") / 2.0
        self.spring_top = self.valve_len - lay("retainer_drop")  # along the stem from the head's face
        self.spring_seat = self.spring_top - self.spring_h
        self.valve_dy = {"intake": lay("intake_valve_offset"), "exhaust": lay("exhaust_valve_offset")}
        self.stud_dy = {"intake": lay("intake_stud_offset"), "exhaust": lay("exhaust_stud_offset")}
        self.pushrod_dy = {"intake": lay("intake_pushrod_offset"), "exhaust": lay("exhaust_pushrod_offset")}
        self.plug_dy = lay("spark_plug_offset")
        self.plug_lean = lay("spark_plug_angle")
        self.plug_seat_u, self.plug_seat_v = lay("spark_plug_seat_u"), lay("spark_plug_seat_v")
        self.plug_r = e("spark_plug_thread") / 25.4 / 2.0

        # ---- heads and covers -------------------------------------------------------
        self.head_half = lay("head_length") / 2.0
        self.bolt_v = lay("head_bolt_row")
        self.head_out, self.head_in = -lay("head_outer_v"), lay("head_inner_v")
        self.deck_out, self.deck_in = -lay("deck_outer_v"), lay("deck_inner_v")
        self.bolt_col = [self.spacing * k for k in (-2, -1, 0, 1, 2)]  # from the middle of the head
        self.bore_row = [self.spacing * k for k in (-1.5, -0.5, 0.5, 1.5)]
        self.rocker_deck_u = self.head_u1 - 0.535  # floor inside the cover rail, where the long bolts sit
        self.short_bolt_u = 11.0
        self.in_port = (lay("intake_port_width"), lay("intake_port_height"))
        self.in_port_dy, self.in_port_u = lay("intake_port_offset"), lay("intake_port_u")
        self.ex_port = (lay("exhaust_port_width"), lay("exhaust_port_height"))
        self.ex_port_u = lay("exhaust_port_u")
        # where the induction section's manifold bolts go into the heads
        num = lambda key, default: [float(t) for t in re.findall(r"-?\d+(?:\.\d+)?", spec.dims[key]["text"])] if key in spec.dims else default
        self.ex_bolt, self.ex_drop = num("eng.exh.layout.bolts", [1.0, 0.8])[:2]
        row_x, row_z = num("eng.intake.layout.bolt_row", [4.5, 11.5])[:2]
        up_x, up_z, end_x, end_z = num("eng.intake.layout.extra_bolts", [5.4, 12.4, 3.6, 10.5])[:4]
        mid, above, ends = ((x + z) * C45 for x, z in ((row_x, row_z), (up_x, up_z), (end_x, end_z)))
        ys = num("eng.intake.layout.bolts_rh", [-20.23, -18.85, -16.66, -12.98, -11.58, -7.90, -5.71, -1.33])
        # front to rear: an end bolt, one above a port, four between ports, one above a port, an end bolt
        self.intake_bolts_y = ys
        self.intake_bolts_u = [ends, above, mid, mid, mid, mid, above, ends]
        self.intake_bolts = [(y - self.head_y["rh"], u) for y, u in zip(self.intake_bolts_y, self.intake_bolts_u)]
        self.cover_len, self.cover_wid = lay("cover_length"), lay("cover_width")
        self.cover_v = -lay("cover_outer_v") + self.cover_wid / 2.0  # middle of the rail
        self.cover_gasket_t = 0.12
        self.cover_top_u = self.head_u1 + lay("cover_height")
        out_v, in_v = lay("cover_bolt_outer_v"), lay("cover_bolt_inner_v")
        o, i = lay("cover_bolt_outer"), lay("cover_bolt_inner")
        self.cover_bolts = [(out_v, -o), (out_v, 0.0), (out_v, o), (in_v, -i), (in_v, 0.0), (in_v, i)]
        self.cover_hole = (1.9, 6.0, 0.55)  # v, along the head, radius: PCV valve (right, rear) or filler cap (left, front)

        # ---- valley, distributor, oil pump drive ---------------------------------------
        self.valley_rail_z = lay("valley_rail_z")
        self.valley_y = (self.front + 1.05, -1.05)  # between the two end rails
        self.valley_floor = 6.3
        tilt = lay("distributor_tilt")
        self.dist_y = -lay("distributor_ahead")
        self.dist_axis = Vector((-math.sin(math.radians(tilt)), 0.0, math.cos(math.radians(tilt))))
        self.dist_tan = math.tan(math.radians(tilt))
        self.dist_x = lay("distributor_x")
        self.dist_seat = lay("distributor_seat")
        self.dist_gear_r = 0.70  # drive gear on the cam
        # The oil pump hangs outboard of No. 1 main cap. The distributor's own line, carried on down, would run
        # through the cap's bolt, so the pump's shaft leans further out from the distributor's lower end.
        tip = d("eng.ign.layout.shaft_tip") if "eng.ign.layout.shaft_tip" in spec.dims else 4.6
        self.pump_top = self.dist_at(self.dist_seat) - self.dist_axis * tip
        self.pump_foot = Vector((lay("oil_pump_x"), self.dist_y, 0.0))
        self.pump_axis = (self.pump_top - self.pump_foot).normalized()

        # ---- front ----------------------------------------------------------------------
        self.thrust_t = e("thrust_plate_thickness")
        self.chain_y = -lay("chain_plane")
        self.chain_w = e("chain_width")
        self.chain_pitch = e("chain_pitch")
        self.links = round(e("chain_length") / self.chain_pitch)
        self.teeth_crank, self.teeth_cam = int(lay("crank_sprocket_teeth")), int(lay("cam_sprocket_teeth"))
        self.sprocket_crank = self.teeth_crank * self.chain_pitch / math.tau
        self.sprocket_cam = self.teeth_cam * self.chain_pitch / math.tau
        self.ecc_y, self.ecc_throw = -lay("eccentric_ahead"), lay("eccentric_throw")
        self.cover_gasket_y = self.front - 0.03
        self.cover_face = d("eng.cool.layout.pump_face") if "eng.cool.layout.pump_face" in spec.dims else -22.06
        self.cover_front = self.front - lay("timing_cover_depth")  # round the crankshaft seal
        self.cover_half = lay("timing_cover_width") / 2.0
        self.seal_r = 0.95  # damper sleeve
        self.damper_r, self.damper_w = lay("damper_od") / 2.0, lay("damper_width")
        self.damper_y = -lay("damper_rear")
        self.pulley_seat = -25.2
        self.damper_bolt_y = -24.5  # its washer's face, in the bottom of the hub's recess
        self.cover_short = [(-4.45, 0.42), (4.45, 0.42), (-1.35, 8.4), (1.35, 8.4)]
        self.cover_long = [(-2.5, 1.95), (2.5, 1.95)]
        # the water pump's bolts that pass through or into the cover (30-accessories-cooling.md)
        row = "eng.cool.layout.pump_bolts"
        spots = [float(t) for t in re.findall(r"-?\d+(?:\.\d+)?", spec.dims[row]["text"])] if row in spec.dims else [-3.75, 4.95, -3.75, 7.25, 3.75, 7.5, 4.1, 6.35, -2.75, 8.6, 3.0, 8.5, -0.6, 8.9]
        self.pump_bolts = list(zip(spots[0::2], spots[1::2]))  # 1 to 7: all through or into the cover
        self.pump_block_bolts = self.pump_bolts[2:6]  # only 3 to 6 reach the block
        self.pump_bolt_tip = -19.93
        self.cover_lip_y = self.front - 0.35  # front of the cover's flange, under the short bolts' washers
        self.pointer_at = (2.2, 3.0)  # x, z of the timing pointer's screw
        self.pointer_deg = math.degrees(math.atan2(2.2, 3.0))
        self.dipstick_y = -21.4
        self.corner_x, self.corner_y = 4.6, -21.6  # the pan's front end bolts, up into the cover's feet
        self.thrust_bolts = [(-1.25, self.cam_z), (1.25, self.cam_z)]
        self.ecc_half = 0.15
        self.ecc_seat = self.ecc_y + 0.03  # bolt's seat, in a recess in the eccentric
        self.fuel_x, self.fuel_z = lay("fuel_pump_x"), lay("fuel_pump_z")

        # ---- pan, pump, filter ------------------------------------------------------------
        self.rail_z = lay("pan_rail_height")
        self.rail_x = lay("pan_rail_width") / 2.0
        self.pan_gasket = 0.06
        self.pan_seal_t = 0.11
        self.lobe_r = 2.45  # underside of the timing cover, where the pan's front seal wraps it
        self.pan_flange_t = 0.06
        self.pan_bolt_x = 4.70
        self.pan_y0, self.pan_y1 = -22.0, -0.35
        self.sump_depth, self.tray_depth = lay("sump_depth"), lay("pan_rear_depth")
        self.sump_front, self.sump_rear, self.ramp_end = -lay("sump_front"), -lay("sump_rear"), -lay("sump_ramp_end")
        self.sump_half = lay("sump_width") / 2.0
        self.pickup_up = lay("pickup_clearance")
        self.shaft_len, self.shaft_hex = lay("oil_pump_shaft_length"), lay("oil_pump_hex")
        self.filter_at = Vector((lay("oil_filter_x"), -lay("oil_filter_ahead"), lay("oil_filter_z")))
        self.filter_out = Vector((0.90, -0.25, -0.36)).normalized()

        # ---- bellhousing's bolts and dowels in the rear face, and the starter's upper ear (40-transmission.md)
        self.bell_bolts = [(s * x, z) for x, z in ((2.95, 7.85), (7.05, 4.0), (7.8, 0.7)) for s in (-1.0, 1.0)]
        self.dowels = [(-7.5, 2.55), (7.5, 2.55)]
        self.starter = (-6.7, -3.0)
        self.starter_ear = (-7.9, -0.31)

        # ---- mounts, rear ------------------------------------------------------------------
        self.mount = (lay("mount_boss_x"), -lay("mount_boss_ahead"), lay("mount_boss_z"))
        self.mount_pin_x = lay("mount_pin_x")
        self.fly_t = lay("flywheel_thickness")
        self.fly_teeth = int(e("flywheel_teeth"))
        self.ring_r = e("flywheel_ring_gear_od") / 2.0
        self.fly_bc = e("flywheel_bolt_circle") / 2.0
        self.plate_t = d("car.layout.engine_plate")

    # ------------------------------------------------------------------ bank frame

    @staticmethod
    def sign(side):
        return -1.0 if side == "rh" else 1.0

    def p(self, side, u, v, y=0.0):
        s = self.sign(side)
        return Vector((s * (u - v) * C45, y, (u + v) * C45))

    def d(self, side, du, dv=0.0):
        s = self.sign(side)
        return Vector((s * (du - dv) * C45, 0.0, (du + dv) * C45)).normalized()

    @staticmethod
    def rot(side, lean=0.0):
        """Node rotation of a shared bank part; ``lean`` tips it further toward the valley."""
        return (0.0, -45.0 + lean, 0.0 if side == "rh" else 180.0)

    def y(self, side, local_y):
        """Along the engine, from a distance along the head as the shared parts are drawn."""
        return self.head_y[side] + (local_y if side == "rh" else -local_y)

    # ------------------------------------------------------------------ cylinders

    @staticmethod
    def throw_of(n):
        return (n - 1) % 4 + 1

    @staticmethod
    def side_of(n):
        return "rh" if n <= 4 else "lh"

    def crankpin(self, n):
        sx, sz = unit(self.throw_deg[self.throw_of(n)])
        return Vector((self.throw * sx, self.cyl_y[n], self.throw * sz))

    def pin_u(self, n):
        """Piston pin's distance up the bore."""
        a = math.radians(self.throw_deg[self.throw_of(n)] - (-45.0 if n <= 4 else 45.0))
        along, across = self.throw * math.cos(a), self.throw * math.sin(a)
        return along + math.sqrt(self.rod_len ** 2 - across ** 2)

    def wrist(self, n):
        return self.p(self.side_of(n), self.pin_u(n), 0.0, self.cyl_y[n])

    # ------------------------------------------------------------------ valves

    @staticmethod
    def valve(side, index):
        """(kind, cylinder) of a bank's valve, numbered 1 to 8 from the front."""
        kind = "intake" if (index % 2 == 1) == (side == "rh") else "exhaust"
        return kind, (index + 1) // 2 + (0 if side == "rh" else 4)

    def along(self, side, kind, cylinder, offset):
        """Y of something ``offset`` (intake or exhaust) from its bore."""
        toward = -1.0 if (kind == "intake") == (side == "rh") else 1.0
        return self.cyl_y[cylinder] + toward * offset[kind]

    def lift_fraction(self, kind, cylinder):
        phase = (self.centre[kind] - self.since[cylinder]) / 2.0
        phase = abs((phase + 180.0) % 360.0 - 180.0)
        if phase >= self.half[kind]:
            return 0.0
        return 0.5 * (1.0 + math.cos(math.pi * phase / self.half[kind]))

    def tappet_rise(self, kind, cylinder):
        return self.lobe_lift[kind] * self.lift_fraction(kind, cylinder)

    def valve_drop(self, kind, cylinder):
        return self.valve_lift_max[kind] * self.lift_fraction(kind, cylinder)

    def nose_deg(self, side, kind, cylinder):
        """Where a lobe points, from straight up toward +X."""
        return (-45.0 if side == "rh" else 45.0) - (self.centre[kind] - self.since[cylinder]) / 2.0

    def valves(self):
        """(side, index, kind, cylinder) of all sixteen."""
        for side in SIDES:
            for index in range(1, 9):
                kind, cylinder = self.valve(side, index)
                yield side, index, kind, cylinder

    # ------------------------------------------------------------------ distributor and oil pump axes

    def dist_at(self, z):
        """Point on the distributor's axis at a height."""
        return Vector((self.dist_x - (z - self.cam_z) * self.dist_tan, self.dist_y, z))

    def pump_at(self, z):
        """Point on the oil pump's axis, and its shaft's, at a height."""
        return self.pump_foot + self.pump_axis * (z / self.pump_axis.z)


# Fasteners whose size the reference does not publish still have to be drawn at some size. The app
# shows "Not published" for them: it reads the reference, not this.
DRAWN = {
    "cover_bolt": ("1/4", 0.625),
    "head_long": 4.6,
    "head_short": 3.1,
    "damper_bolt": ("5/8", 2.0),
    "pointer_screw": ("1/4", 0.5),
    "eccentric_bolt": ("3/8", 1.75),
    "thrust_bolt": ("1/4", 0.75),
    "pan_bolt": 0.625,
    "corner_bolt": 0.5,
    "main_bolt": ("1/2", 3.0),
    "rod_nut": "3/8",
    "mount_bolt": ("7/16", 1.25),
    "through_bolt": ("1/2", 4.5, 3.86),
    "bracket_bolt": ("7/16", 1.0),
    "hook_bolt": ("3/8", 1.0),
    "pilot_d": 0.67,
}
