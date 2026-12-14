"""Where everything on the Mustang's front end sits: the one place its builder modules share.

Frame (inches): origin in the middle of the line joining the two front wheel mounting faces, at ride
height, steering straight, brakes off. +X is the car's left, -Y points to the front, +Z is up.
Everything is given for the **left** side; the right is its mirror image.

Every figure with a row in docs/vehicles/1969_ford_mustang_gt/60-front-end.md is read from there
(``spec.dim``); rows rated U are estimates. Anything defined here as a plain number is a drawing
proportion and an estimate too; nothing in this file is a specification.
"""

import math

from mathutils import Matrix, Vector

from ...common.kit import Side
from ..car import Car
from ..wheel import RoadWheel

TAU = math.tau


def frame(origin, z, x=(0.0, 0.0, 1.0)):
    """A frame with its Z along ``z`` and its X as near ``x`` as that allows."""
    o, z, x = Vector(origin), Vector(z).normalized(), Vector(x)
    x = (x - z * x.dot(z)).normalized()
    y = z.cross(x)
    return Matrix(((x.x, y.x, z.x, o.x), (x.y, y.y, z.y, o.y), (x.z, y.z, z.z, o.z), (0.0, 0.0, 0.0, 1.0)))


class Layout:
    sides = (("lh", "Left"), ("rh", "Right"))

    def __init__(self, spec):
        def f(name):
            return spec.dim(f"faxle.{name}")

        def q(name):
            return spec.dim(f"faxle.layout.{name}")

        def s(name):
            return spec.dim(f"steering.layout.{name}")

        self.spec = spec
        self.wheel = RoadWheel(spec)
        self.car = Car(spec)

        # ---- hub, rotor, spindle (X, left) ------------------------------------------
        self.wheel_x = q("wheel_face_x")
        self.flange_r, self.flange_t = q("hub_flange_diameter") / 2.0, q("hub_flange_thickness")
        self.barrel_r = q("hub_barrel_od") / 2.0
        self.hub_out, self.hub_in = q("hub_outer_x"), q("hub_inner_x")
        self.hub_in_r = q("hub_inner_od") / 2.0
        self.stud_show = q("stud_length")
        self.rotor_r = f("rotor_diameter") / 2.0
        self.rotor_ri = f("rotor_inner_diameter") / 2.0
        self.rotor_out, self.rotor_in = q("rotor_outer_x"), q("rotor_inner_x")
        self.rotor_plate = (f("rotor_thickness") - q("rotor_slot")) / 2.0
        self.outer_brg = {"x": q("outer_bearing_x"), "bore": f("bearing_outer_bore"), "od": f("bearing_outer_od"), "w": q("outer_bearing_width")}
        self.inner_brg = {"x": q("inner_bearing_x"), "bore": f("bearing_inner_bore"), "od": f("bearing_inner_od"), "w": f("bearing_inner_width")}
        self.seal_od, self.seal_w = q("seal_od"), 0.24
        self.seal_land_r = 0.92
        self.shoulder_x, self.tip_x = q("spindle_shoulder_x"), q("spindle_tip_x")
        self.nut_x, self.nut_hex = q("spindle_nut_x"), q("spindle_nut_hex")
        self.cap_r, self.cap_x = q("grease_cap_diameter") / 2.0, q("grease_cap_x")
        self.shield_x, self.shield_r = q("shield_x"), q("shield_diameter") / 2.0
        self.shield_bolt_r = q("shield_bolt_radius")
        self.spindle_face = 26.0  # the flange the splash shield bolts to
        self.gasket_t = 0.03
        self.shield_t = 0.07

        # ---- brake ------------------------------------------------------------------
        self.cal_deg = q("caliper_angle")
        self.cal_r = q("caliper_radius")
        self.piston_yz = (q("piston_y"), q("piston_z"))
        self.piston_r = f("caliper_bore") / 2.0 - 0.005
        self.piston_len = q("piston_length")
        self.cal_in, self.cal_out = q("caliper_inner_x"), q("caliper_outer_x")
        self.bridge_r = q("caliper_bridge_radius")
        self.cal_half = q("caliper_length") / 2.0
        self.pad_plate = q("pad_plate")
        self.pad_o = {"len": f("lining_outer_length"), "h": f("lining_outer_height"), "t": f("lining_outer_thickness")}
        self.pad_i = {"len": f("lining_inner_length"), "h": f("lining_inner_height"), "t": f("lining_inner_thickness")}
        self.pad_gap = 0.06  # how far the linings stand off with the brake released, larger than life so it shows
        self.plate_x, self.plate_t = q("anchor_plate_x"), q("anchor_plate_thickness")
        self.pins_yz = ((q("pin_upper_y"), q("pin_upper_z")), (q("pin_lower_y"), q("pin_lower_z")))
        self.up_bolt = (q("upper_bolt_x"), q("upper_bolt_z"))
        self.low_bolt_y = q("lower_bolt_y")
        self.hose_block = (q("hose_block_x"), q("hose_block_y"), q("hose_block_z"))

        # ---- steering axis ----------------------------------------------------------
        self.ball_lo = Vector((q("lower_ball_x"), 0.0, q("lower_ball_z")))
        self.ball_up = Vector((q("upper_ball_x"), q("upper_ball_y"), q("upper_ball_z")))
        self.kingpin = (self.ball_up - self.ball_lo).normalized()
        self.eye_up = (3.85, 4.65)  # Z of the spindle's upper eye, bottom and top
        self.eye_lo = (-3.95, -3.15)

        # ---- lower arm --------------------------------------------------------------
        self.low_pivot = (q("lower_pivot_x"), q("lower_pivot_z"))
        self.low_half = q("lower_arm_width") / 2.0
        self.cam_r = q("cam_diameter") / 2.0
        self.low_bracket = 1.5  # crossmember's ears, Y either side: the pivot bolt's head and nut sit on them

        # ---- upper arm --------------------------------------------------------------
        self.up_pivot = (q("upper_pivot_x"), q("upper_pivot_z"))
        self.up_tilt = math.radians(q("upper_shaft_tilt"))
        self.up_shaft_half = q("upper_shaft_length") / 2.0
        self.up_spread = f("upper_arm_spread") / 2.0
        self.up_bolt_half = q("shaft_bolt_spacing") / 2.0
        self.wall_x, self.wall_t = q("tower_wall_x"), 0.12
        self.up_top, self.up_t = 6.10, 0.14  # the upper arm's top face and its sheet

        # ---- spring, shock ------------------------------------------------------------
        self.seat = (q("spring_seat_x"), q("spring_seat_z"))
        self.seat_bolt_half = q("spring_seat_bolt_spacing") / 2.0
        self.spring_lo = Vector((q("spring_bottom_x"), 0.0, q("spring_bottom_z")))
        self.spring_hi = Vector((q("spring_top_x"), 0.0, q("spring_top_z")))
        self.spring_wire = q("spring_wire") / 2.0
        self.spring_r = f("spring_inner_diameter") / 2.0 + self.spring_wire
        self.spring_turns = 7.8
        self.insulator_t = q("insulator_thickness")
        self.tower_z = q("tower_cap_z")
        self.shock_z, self.crown_z, self.shock_top = q("shock_lower_z"), q("shock_crown_z"), q("shock_top_z")
        self.shock_stud_half = q("shock_stud_spacing") / 2.0
        self.shock_r = q("shock_diameter") / 2.0
        self.bracket_r = q("bracket_bolt_radius")
        self.bumper = (q("bumper_x"), q("bumper_z"))
        self.bumper_h = 1.4

        # ---- strut rod, sway bar --------------------------------------------------------
        self.strut_f = Vector((q("strut_front_x"), q("strut_front_y"), q("strut_front_z")))
        z = q("strut_bolt_z")
        self.strut_bolts = (Vector((q("strut_bolt_front_x"), q("strut_bolt_front_y"), z)), Vector((q("strut_bolt_rear_x"), q("strut_bolt_rear_y"), z)))
        self.strut_dir = (self.strut_bolts[1] - self.strut_f).normalized()
        self.strut_r = f("strut_diameter") / 2.0
        self.strut_flat_t = 0.30
        self.strut_plate = 0.125  # half the thickness of the body's bracket
        self.strut_rubber = (q("strut_bushing_diameter") / 2.0, 1.0)
        self.bar_r = f("sway_bar_diameter") / 2.0
        self.bar_yz = (q("bar_y"), q("bar_z"))
        self.bar_bracket_x, self.bar_bend_x = q("bar_bracket_x"), q("bar_bend_x")
        self.bar_eye = Vector((q("bar_eye_x"), q("bar_eye_y"), q("bar_eye_z")))
        self.link_len = q("link_length")
        # along the lower arm: X, front edge, rear edge, top face, bottom edge
        h = self.low_half
        top = z - self.strut_flat_t / 2.0
        self.low_arm = [
            (10.05, -1.15, 1.15, -2.95, -4.0),
            (10.9, -1.5, 1.5, -2.95, -4.15),
            (12.0, -h, h, -3.0, -4.3),
            (17.5, -1.75, 1.75, top + 0.31, -4.72),
            (20.0, -1.6, 1.6, top + 0.12, -4.92),
            (22.4, -1.45, 1.45, top - 0.04, -4.95),
            (23.3, -1.32, 1.32, -4.10, -4.85),
            (24.3, -1.30, 1.30, -4.12, -4.65),
        ]

        # ---- steering gear and linkage ------------------------------------------------------
        self.slope = math.radians(s("slope"))
        self.up_col = Vector((0.0, math.cos(self.slope), math.sin(self.slope)))  # along the worm, up to the driver
        self.up_sec = Vector((0.0, -math.sin(self.slope), math.cos(self.slope)))  # up the sector shaft
        self.valve_ball = Vector((s("ball_x"), s("ball_y"), s("ball_z")))
        self.worm = Vector((s("worm_x"), s("worm_y"), s("worm_z")))
        self.sector_at = Vector((s("ball_x"), s("worm_y"), s("worm_z")))  # on the sector shaft, abeam of the worm
        self.gear = Matrix(((1.0, 0.0, 0.0, self.sector_at.x), (0.0, self.up_col.y, self.up_sec.y, self.sector_at.y), (0.0, self.up_col.z, self.up_sec.z, self.sector_at.z), (0.0, 0.0, 0.0, 1.0)))
        self.worm_a = self.worm.x - self.sector_at.x  # worm's axis in the gear's own frame
        self.arm_len = spec.dim("steering.pitman_arm_length")
        self.ball_c = (Vector((s("ball_x"), s("sector_y"), s("sector_z"))) - self.sector_at).dot(self.up_sec)
        self.arm_c = self.ball_c + s("pitman_rise")  # middle of the Pitman arm, down the sector shaft
        self.cover_c = (Vector((s("ball_x"), s("gear_cover_y"), s("gear_cover_z"))) - self.sector_at).dot(self.up_sec)
        self.barrel_r, self.barrel_half = s("worm_barrel_diameter") / 2.0, s("worm_barrel_length") / 2.0
        self.sector_r, self.sector_shaft_r = s("sector_radius"), s("sector_shaft_diameter") / 2.0
        self.worm_lead = s("worm_lead")
        self.input_b = (Vector((s("worm_x"), s("input_tip_y"), s("input_tip_z"))) - self.worm).dot(self.up_col)
        self.coupling_b = (Vector((s("worm_x"), s("coupling_y"), s("coupling_z"))) - self.worm).dot(self.up_col)
        self.column_b = (Vector((s("worm_x"), s("column_y"), s("column_z"))) - self.worm).dot(self.up_col)
        self.coupling_r = s("coupling_diameter") / 2.0
        self.gear_face = s("gear_face_x")
        self.rail_out = 16.7  # the rail's wheel side: where the gear bolts' heads sit
        self.gear_bolts = [(s(f"gear_bolt_{n}_y"), s(f"gear_bolt_{n}_z")) for n in (1, 2, 3)]
        self.idler_x = s("idler_x")
        self.idler = self.gear.copy()
        self.idler[0][3] = self.idler_x
        self.link_yz, self.link_r = (s("link_y"), s("link_z")), s("link_diameter") / 2.0
        self.tie_in = Vector((s("tie_inner_x"), s("tie_inner_y"), s("tie_inner_z")))
        self.tie_out = Vector((s("stud_x"), s("stud_y"), s("stud_z")))
        self.sleeve_r, self.sleeve_len = s("sleeve_diameter") / 2.0, 5.5
        self.valve_x = (s("valve_inner_x"), s("valve_joint_x"), s("valve_cap_x"), s("valve_outer_x"))
        self.valve_sleeve_r, self.valve_half = s("valve_sleeve_diameter") / 2.0, s("valve_housing_diameter") / 2.0
        self.cyl_ball = Vector((s("cylinder_stud_x"), s("cylinder_stud_y"), s("cylinder_stud_z")))
        self.rod_end = Vector((s("rod_end_x"), s("rod_end_y"), s("rod_end_z")))
        self.cyl_len = (self.rod_end - self.cyl_ball).length
        self.cyl = frame(self.cyl_ball, self.rod_end - self.cyl_ball)  # its +Z runs to the rod's end, its +X is up
        self.cyl_r, self.cyl_body = s("cylinder_diameter") / 2.0, s("cylinder_body_length")
        self.rod_r = s("rod_diameter") / 2.0
        self.hose_r, self.short_hose_r = s("hose_diameter") / 2.0, 0.25
        # where the two pump hoses end, at the back of the power steering pump (accessories builder's ports)
        pump_x, pump_z = 11.6, 3.8
        rear = spec.dim("eng.acc.layout.line_ps") + 0.95 + 5.0

        def at_pump(x, y, z_):
            return self.car.local("mustang_front_end", self.car.place("351w_accessories", (x, y, z_)))

        self.pump_press = (at_pump(pump_x - 0.55, rear + 0.35, pump_z + 0.45), at_pump(pump_x - 0.55, rear + 1.35, pump_z + 0.45))
        self.pump_return = (at_pump(pump_x + 0.75, rear + 0.10, pump_z - 0.6), at_pump(pump_x + 0.75, rear + 1.2, pump_z - 0.6))

    # ---- helpers -----------------------------------------------------------------------

    def side(self, name):
        return Side(name)

    def kp(self, z):
        """The point of the steering axis at height ``z``."""
        return self.ball_lo + self.kingpin * ((z - self.ball_lo.z) / self.kingpin.z)

    def up_shaft(self, y):
        """The point of the upper arm's shaft ``y`` behind its middle."""
        return Vector((self.up_pivot[0], y * math.cos(self.up_tilt), self.up_pivot[1] - y * math.sin(self.up_tilt)))

    def arm_top(self, x):
        """Height of the lower arm's top face at X."""
        rows = self.low_arm
        for a, b in zip(rows, rows[1:]):
            if a[0] <= x <= b[0]:
                return a[3] + (b[3] - a[3]) * (x - a[0]) / (b[0] - a[0])
        return rows[-1][3]

    def yz(self, t, r):
        """Caliper's own frame to Y, Z: ``r`` out from the wheel's center through the piston, ``t`` up along the rotor's edge."""
        c, s = math.cos(math.radians(self.cal_deg)), math.sin(math.radians(self.cal_deg))
        return (r * c - t * s, r * s + t * c)

    def in_gear(self, a, b, c):
        """The gear's own frame (X from the sector shaft, along the worm, up the sector shaft) to the asset's."""
        return self.gear @ Vector((a, b, c))

    def shock_point(self, z):
        """The shock's center line at height ``z``."""
        t = (z - self.shock_z) / (self.crown_z - self.shock_z)
        return Vector((self.seat[0] + (self.spring_hi.x - self.seat[0]) * t, 0.0, z))
