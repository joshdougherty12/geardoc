"""Where everything from the clutch disc to the pinion flange sits.

Frame (inches): the input shaft's centre line at the bellhousing's engine face is the origin; +X is
the car's left, -Y the front, +Z up, square to the gearbox (the car tips the whole powertrain down
at the rear). Drawn in neutral, clutch engaged.

Every figure with a row in the reference is read from there (``spec.dim``). Anything defined here as
a plain number is a drawing proportion, an estimate, and nothing in this file is a specification.
"""

import math

from mathutils import Matrix, Vector

from assets import vehicle_layout

TAU = math.tau


class Gear:
    """One gear's section: teeth, pitch, tip and root radii, helix in degrees (positive right-hand)."""

    def __init__(self, teeth, pitch_d, helix=0.0, add=0.10, ded=0.125):
        self.teeth, self.pitch_r, self.helix = int(teeth), pitch_d / 2.0, helix
        self.tip_r, self.root_r = self.pitch_r + add, self.pitch_r - ded


class Layout:
    def __init__(self, spec):
        d = spec.dim
        self.spec = spec

        def lay(name):
            return d(f"trans.layout.{name}")

        # ---- the back of the engine -----------------------------------------------------------
        self.fw_face = lay("flywheel_face")
        # The block's and the rear plate's flange (the engine's model): an arc of 8.15 about Z 0.7.
        self.flange_r, self.flange_cz = 8.15, 0.7
        self.bell_in_r = 7.25  # clear of the flywheel's ring gear
        self.engine_bolts = [(2.95, 7.85), (-2.95, 7.85), (7.05, 4.0), (-7.05, 4.0), (7.8, 0.7), (-7.8, 0.7)]
        self.dowels = [(7.5, 2.55), (-7.5, 2.55)]
        self.bolt_boss = 1.30  # the four long bolts' bosses
        self.bell_flange_t = 0.55
        self.starter = (-6.7, -3.0)  # eng.acc.layout.starter_axis
        self.starter_hole_r = d("eng.acc.layout.starter_register") / 2.0
        to_crank = math.atan2(-self.starter[1], -self.starter[0])
        self.starter_ears = [(self.starter[0] + 2.95 * math.cos(to_crank + s * math.pi / 2.0), self.starter[1] + 2.95 * math.sin(to_crank + s * math.pi / 2.0)) for s in (1.0, -1.0)]

        # ---- clutch ---------------------------------------------------------------------------
        self.disc_r = d("trans.clutch.disc_diameter") / 2.0
        self.disc_in_r = d("trans.clutch.disc_inside_diameter") / 2.0
        self.disc_y = (self.fw_face, self.fw_face + lay("disc_thickness"))
        self.hub_y = (self.fw_face - 0.12, self.fw_face + 1.0)
        self.ring_y = (self.disc_y[1], lay("pressure_ring_rear"))
        self.cover_rear = lay("cover_rear")
        self.cover_bolt_r = lay("cover_bolt_circle") / 2.0
        self.finger_tip = (1.1, lay("finger_tip_y"))  # (radius, y)
        self.finger_pivot = (4.0, 2.75)
        self.finger_angles = [90.0, 210.0, 330.0]  # in the X-Z plane, from +X toward +Z
        self.bearing_face = lay("bearing_face_y")
        self.bearing_len = 1.3
        self.fork_pivot = (lay("fork_pivot_x"), lay("fork_pivot_y"))
        self.fork_tip = (lay("fork_tip_x"), 4.4)
        self.window_y = lay("fork_window_y")
        self.window = (1.1, 1.0)  # half-size along Y and Z
        self.window_x = 6.6

        # ---- case -----------------------------------------------------------------------------
        self.c0, self.c1 = lay("case_front"), lay("case_rear")
        self.top, self.bottom = lay("case_top"), lay("case_bottom")
        self.left, self.right = lay("case_left"), lay("case_right")
        self.wall = lay("case_wall")
        self.front_wall, self.rear_wall = self.c0 + 0.35, self.c1 - 0.63  # inner faces (Y)
        self.flange_t = lay("flange_thickness")
        self.flange_top, self.flange_waist, self.flange_bottom = lay("flange_top"), lay("flange_waist"), lay("flange_bottom")
        bx = lay("bell_bolt_x")
        self.bell_bolts = [(bx, lay("bell_bolt_z_upper")), (-bx, lay("bell_bolt_z_upper")), (bx, lay("bell_bolt_z_lower")), (-bx, lay("bell_bolt_z_lower"))]
        self.index_r = d("trans.retainer_index_diameter") / 2.0
        rr = lay("retainer_bolt_circle") / 2.0
        self.retainer_bolts = [(sx * rr * math.sqrt(0.5), sz * rr * math.sqrt(0.5)) for sx, sz in ((1, 1), (-1, 1), (-1, -1), (1, -1))]
        self.retainer_front, self.retainer_rear = self.c0 - 0.45, self.c0 - 0.03
        self.retainer_tip, self.retainer_r = lay("retainer_tip"), lay("retainer_tube") / 2.0
        self.cover_bolts = [(-2.3, 9.43), (-2.3, 11.93), (-2.3, 14.38), (2.9, 9.34), (2.9, 12.31), (2.9, 14.83), (-1.04, 15.97), (1.49, 15.97), (-1.41, 7.50), (1.71, 7.50)]
        self.cover_outline = [(-2.78, 8.55), (-1.80, 7.06), (2.10, 7.06), (3.32, 8.55), (3.32, 15.80), (2.75, 16.22), (-2.25, 16.22), (-2.78, 15.80)]
        self.cover_opening = [(-1.95, 8.85), (-1.10, 7.95), (1.40, 7.95), (2.50, 8.95), (2.50, 15.2), (2.2, 15.5), (-1.65, 15.5), (-1.95, 15.2)]
        self.gasket_t = 0.03
        self.cover_t = 0.09
        # tailhousing
        self.tail_end = lay("tail_end")
        self.tail_bolts = [(2.08, 1.73), (-1.92, 1.55), (2.68, -2.13), (-1.92, -1.78), (0.11, -4.2)]
        self.tail_flange_t = 0.50
        self.collar_r = lay("tail_collar") / 2.0
        self.mount_y, self.pad_z = lay("mount_y"), lay("mount_pad_z")
        self.boss_x = 2.15
        self.bosses = [(lay("shifter_boss_front"), 1.05), (lay("shifter_boss_rear"), 1.05), (lay("shifter_boss_rear"), -1.1)]  # (y, z)
        self.speedo = (17.65, -1.35)  # driven gear's axis, along X: (y, z)

        # ---- shafts and gears -------------------------------------------------------------------
        self.counter = (-0.78, -2.93)
        self.idler = (1.38, -3.27)
        self.shaft_r = lay("shaft_diameter") / 2.0
        left, right = -25.0, 25.0
        self.g_input = Gear(d("trans.input_teeth"), lay("input_gear_pd"), left)
        self.g_drive = Gear(d("trans.cluster_teeth_drive"), lay("cluster_drive_pd"), right)
        self.g_third = Gear(d("trans.third_teeth"), lay("third_pd"), left)
        self.g_c3 = Gear(d("trans.cluster_teeth_third"), lay("cluster_third_pd"), right)
        self.g_second = Gear(d("trans.second_teeth"), lay("second_pd"), left)
        self.g_c2 = Gear(d("trans.cluster_teeth_second"), lay("cluster_second_pd"), right)
        self.g_first = Gear(d("trans.first_teeth"), lay("first_pd"), left)
        self.g_c1 = Gear(d("trans.cluster_teeth_first"), lay("cluster_first_pd"), right)
        self.g_idler = Gear(d("trans.idler_teeth"), lay("idler_pd"), left)
        self.g_slider = Gear(d("trans.reverse_slider_teeth"), lay("slider_pd"))
        self.g_sleeve = Gear(d("trans.sleeve_reverse_teeth"), lay("sleeve_reverse_pd"))
        # stations along Y
        self.y_input, self.y_drive = (6.90, 7.67), (6.87, 7.70)
        self.y_third, self.y_second, self.y_first = (9.80, 10.83), (10.91, 12.01), (14.35, 15.40)
        self.y_cluster = (6.67, 15.55)
        self.y_idler, self.y_nose = (14.35, 15.40), (11.75, 14.35)
        self.y_slider, self.y_slider_groove = (13.71, 14.31), (13.25, 13.64)
        self.y_hub34, self.y_sleeve34, self.y_groove34 = (8.30, 9.30), (8.23, 9.37), (8.60, 9.10)
        self.y_hub12, self.y_sleeve12, self.y_groove12 = (12.62, 13.60), (12.42, 13.87), (13.35, 13.75)
        self.y_reverse_teeth = (12.55, 13.20)
        self.y_blocker = {4: (7.97, 8.27), 3: (9.33, 9.63), 2: (12.22, 12.52), 1: (13.65, 13.95)}
        self.in_brg = {"bore": 1.50, "od": 3.15, "y": (6.10, 6.85)}
        self.out_brg = {"bore": 1.50, "od": 3.15, "y": (15.50, 16.33)}
        self.sleeve34_r = lay("sleeve_34_od") / 2.0
        self.dog = {"34": (36, 1.50, 1.42), "12": (42, 1.71, 1.63)}  # synchronizer teeth: number, tip, root
        self.cone = {"34": 1.20, "12": 1.40}  # cone radius under the blocker ring, at its small end
        self.input_tip = lay("input_tip")
        self.pilot_r = lay("pilot_diameter") / 2.0
        self.spline_start = lay("input_spline_start")
        self.spline_r = d("trans.input_spline_diameter") / 2.0
        self.input_splines = int(d("trans.input_splines"))
        self.nose_r, self.pilot_roller_r = 0.375, 0.093  # output shaft's nose, and the rollers round it
        self.out_end = 30.4
        self.out_spline = (25.6, 0.59)  # from, tip radius
        self.output_splines = int(d("trans.output_splines"))
        self.speedo_drive_y = (17.0, 17.9)

        # ---- rails, forks, levers ---------------------------------------------------------------
        self.rail_r, self.rail_x = lay("rail_diameter") / 2.0, lay("rail_x")
        self.rails = {"12": (lay("rail_12_z"), 9.65, 16.65), "34": (lay("rail_34_z"), 6.75, 11.35), "rev": (lay("rail_rev_z"), 9.95, 16.22)}
        self.detent_y, self.detent_bolt_z = lay("detent_y"), lay("detent_bolt_z")
        self.cam_arm = lay("cam_arm")
        self.lever_z = -0.95
        self.lever_x = lay("lever_x")
        self.lever_y = {"34": lay("lever_34_y"), "rev": lay("lever_rev_y"), "12": lay("lever_12_y")}
        self.lever_len = {"34": lay("lever_length"), "12": lay("lever_length"), "rev": lay("lever_rev_length")}
        # angle of each lever from straight up, leaning back positive
        self.lever_lean = {"34": lay("lever_34_lean"), "12": lay("lever_12_lean"), "rev": 180.0 - lay("lever_rev_lean")}
        self.lever_pin = {k: (self.lever_y[k] + self.lever_len[k] * math.sin(math.radians(a)), self.lever_z + self.lever_len[k] * math.cos(math.radians(a))) for k, a in self.lever_lean.items()}
        # the reverse shaft's inside arm hangs as far behind its shaft in neutral as it stands ahead of it in reverse
        self.cam_lean = {"34": 0.0, "12": 0.0, "rev": 180.0 - math.degrees(math.asin(lay("slider_travel") / 2.0 / self.cam_arm))}

        # ---- shifter ----------------------------------------------------------------------------
        self.pivot = (lay("shifter_pivot_y"), lay("shifter_pivot_z"))  # cross-shaft (y, z)
        arm, rev = lay("selector_arm"), lay("selector_rev_arm")
        ten = math.radians(10.0)
        self.stud = {"34": (self.pivot[0], self.pivot[1] - arm), "12": (self.pivot[0], self.pivot[1] - arm), "rev": (self.pivot[0] + rev * math.sin(ten), self.pivot[1] - rev * math.cos(ten))}
        self.rod_r = lay("rod_diameter") / 2.0
        self.rod_front_x = {"34": lay("rod_plane_34"), "12": 5.0, "rev": 5.0}
        self.rod_rear_x = {"34": 4.37, "12": 3.62, "rev": 2.82}
        self.selector_x = {"rev": (2.55, 2.69), "plate": (2.80, 2.88), "12": (2.98, 3.12), "34": (3.23, 3.37)}
        self.handle_x = 1.75
        # the handle leans back off the cross-shaft; its bolts are so far up it
        self.handle_lean = math.radians(12.0)
        upper = (lay("handle_bolt_z") - self.pivot[1]) / math.cos(self.handle_lean)
        self.handle_bolts = [upper - 2.0, upper]
        self.knob = (0.7, lay("knob_y"), lay("knob_z"))

        # ---- mount and driveshaft ----------------------------------------------------------------
        self.ins_bottom, self.xm_bottom = lay("insulator_bottom"), lay("crossmember_bottom")
        self.xm_half, self.xm_bolt_x, self.xm_bolt_z = lay("crossmember_span") / 2.0, lay("crossmember_bolt_x"), -5.9
        self.front_joint = Vector((0.0, lay("slip_joint_y"), 0.0))
        car = vehicle_layout(spec)
        joint = (-d("raxle.layout.pinion_x"), car.wheelbase - d("raxle.layout.pinion_joint_y"), car.spindle_z - d("raxle.hypoid_offset"))
        self.rear_joint = car.local("ford_toploader_4spd", joint)
        # the pinion's own line, level in the car, in this frame
        turn = car.matrix("ford_toploader_4spd").to_3x3().inverted()
        self.pinion_dir = turn @ Vector((0.0, 1.0, 0.0))
        self.tube_r = d("driveline.layout.tube_diameter") / 2.0
        self.cap_d, self.cap_big, self.cap_span = d("driveline.cap_small"), d("driveline.cap_large"), d("driveline.cap_span")
        self.u_spacing = d("driveline.u_bolt_spacing")
        self.slip_r, self.slip_len = d("driveline.slip_yoke_barrel") / 2.0, d("driveline.slip_yoke_length")

    def up_handle(self, along, back=0.0):
        """(y, z) of the point so far up the handle's line from the cross-shaft, and so far behind it."""
        c, s = math.cos(self.handle_lean), math.sin(self.handle_lean)
        return (self.pivot[0] + along * s + back * c, self.pivot[1] + along * c - back * s)


# Sizes the sources do not print, drawn like this.
DRAWN = {
    "cover_bolt": ("5/16", 0.75),
    "cover_bolt_long": ("5/16", 1.25),
    "retainer_bolt": ("5/16", 1.0),
    "tail_bolt": ("7/16", 1.25),
    "bell_bolt": ("1/2", 1.5),
    "lever_nut": "3/8",
    "bracket_bolt": ("3/8", 0.9),
    "selector_bolt": ("1/4", 0.9),
    "handle_bolt": ("5/16", 0.40),
    "rod_nut": "5/16",
    "mount_bolt": ("3/8", 0.9),
    "mount_nut": "3/8",
    "crossmember_bolt": "7/16",
    "set_screw": 0.31,  # across its square head
}
