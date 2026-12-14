"""Where everything on the front axle sits: the one place its builder modules share.

Frame (inches): origin on the wheel spindle axis at ride height, midway between
the two wheel mounting faces, wheels straight ahead. +X is the truck's left,
-Y points to the front of the truck, +Z is up. The axle shafts are drawn in one
straight line along X.

Every figure with a row in docs/VEHICLE_SPEC.md is read from there
(``spec.dim``). Rows rated U in the "Layout the model is built on" table are
estimates. Anything defined here as a plain number is a drawing proportion and
is an estimate too; nothing in this file is a specification.
"""

import math

from f150.solid import rrect

from ..common.kit import Side
from ..common.truck import Truck, Wheels


class Layout:
    def __init__(self, spec):
        d = spec.dim
        self.spec = spec
        self.wheels = Wheels(spec)

        # ---- published -----------------------------------------------------
        self.half = d("faxle.width") / 2.0
        self.kp = math.radians(d("faxle.kingpin_angle"))
        self.ring_od = d("faxle.ring_gear_diameter")
        self.pinion_shaft_d = d("faxle.pinion_shaft_diameter")
        self.pinion_splines = int(d("faxle.pinion_splines"))
        self.yoke_hub_len = d("faxle.pinion_yoke_hub_length")
        self.yoke_hub_d = d("faxle.pinion_yoke_hub_diameter")
        self.pinion_cap_d = d("faxle.pinion_joint_cap_diameter")
        self.inner_splines = int(d("faxle.side_gear_splines"))
        self.inner_d = d("faxle.inner_shaft_diameter")
        self.neck_d = d("faxle.shaft_neck_diameter")
        self.outer_splines = int(d("faxle.outer_shaft_splines"))
        self.outer_d = d("faxle.outer_shaft_diameter")
        self.outer_len = d("faxle.outer_shaft_length")
        self.inner_len = {"lh": d("faxle.left_inner_shaft_length"), "rh": d("faxle.right_inner_shaft_length")}
        self.slip_yoke_len = d("faxle.slip_yoke_length")
        self.stub_len = d("faxle.stub_and_yoke_length") - self.slip_yoke_len
        self.slip_splines = int(d("faxle.slip_splines"))
        self.slip_d = d("faxle.slip_spline_diameter")
        self.joint_span = d("faxle.joint_span")
        self.joint_cap_d = d("faxle.joint_cap_diameter")
        self.side_bearing = {"bore": d("faxle.side_bearing_bore"), "od": d("faxle.side_bearing_od"), "w": d("faxle.side_bearing_width")}
        self.stub_bearing = {"bore": d("faxle.stub_bearing_bore"), "od": d("faxle.stub_bearing_od"), "w": d("faxle.stub_bearing_width")}
        self.rotor_r = d("faxle.rotor_diameter") / 2.0
        self.rotor_t = d("faxle.rotor_thickness")
        self.rotor_h = d("faxle.rotor_height")
        self.rotor_hole_r = d("faxle.rotor_centre_hole") / 2.0
        self.hat_ro = d("faxle.rotor_hat_outside_diameter") / 2.0
        self.hat_ri = d("faxle.rotor_hat_inside_diameter") / 2.0
        self.hub_rotor_h = d("faxle.hub_rotor_height")
        self.outer_bearing = {"bore": d("faxle.outer_bearing_bore"), "od": d("faxle.outer_bearing_od"), "w": d("faxle.outer_bearing_width")}
        self.inner_bearing = {"bore": d("faxle.inner_bearing_bore"), "od": d("faxle.inner_bearing_od"), "w": d("faxle.inner_bearing_width")}
        self.hub_seal = {"od": d("faxle.hub_seal_od"), "bore": d("faxle.hub_seal_shaft"), "w": d("faxle.hub_seal_width")}
        self.spindle_bearing = {"bore": d("faxle.spindle_bearing_bore"), "od": d("faxle.spindle_bearing_od"), "w": d("faxle.spindle_bearing_width")}
        self.spindle_thread_r = d("faxle.spindle_thread_diameter") / 2.0
        self.nut_hex = d("faxle.bearing_nut_hex")
        self.nut_h = d("faxle.bearing_nut_height")
        self.spindle_stud_r = d("faxle.spindle_stud_diameter") / 2.0
        self.spindle_stud_len = d("faxle.spindle_stud_length")
        self.wheel_stud_len = d("faxle.wheel_stud_length")
        self.piston_r = d("faxle.caliper_piston_diameter") / 2.0
        self.pad_inner = {"w": d("faxle.pad_inner_width"), "t": d("faxle.pad_inner_thickness")}
        self.pad_outer = {"w": d("faxle.pad_outer_width"), "t": d("faxle.pad_outer_thickness")}
        self.spring_ro = d("faxle.spring_outside_diameter") / 2.0
        self.spring_wire_r = d("faxle.spring_wire_diameter") / 2.0
        self.spring_h = d("faxle.spring_installed_height")
        self.pivot_bushing_r = d("faxle.pivot_bushing_diameter") / 2.0
        self.drag_link_len = d("faxle.drag_link_length")
        self.tie_rod_len = d("faxle.tie_rod_length")
        self.rod_end_len = d("faxle.rod_end_length")

        # ---- layout rows -----------------------------------------------------
        self.j = d("faxle.layout.joint_offset")
        self.ring_teeth = int(d("faxle.layout.ring_teeth"))
        self.pinion_teeth = int(d("faxle.layout.pinion_teeth"))
        self.pinion_z = d("faxle.layout.pinion_offset")  # above the axle: a reverse-cut, high-pinion carrier
        self.pinion_joint_span = d("faxle.layout.pinion_joint_span")
        self.tube_r = d("faxle.layout.tube_diameter") / 2.0
        self.spring_x = d("faxle.layout.spring_centres") / 2.0
        self.radius_arm_len = d("faxle.layout.radius_arm_length")
        self.shock_len = d("faxle.layout.shock_length")
        self.frame_x = d("truck.layout.front_frame_width") / 2.0  # outer face of a frame rail
        self.frame_z = d("truck.layout.front_frame_height")  # underside of the rail

        # ---- across the truck ------------------------------------------------
        # Shaft lengths run from a shaft's end to the centre of its joint, so the
        # positions of the differential and the centre joint follow from them.
        self.xj = self.half - self.j  # outer U-joint centres, where the king pin axes cross the shafts
        self.left_end_gap = 0.60  # left shaft's end, from the differential centre
        self.stub_end_gap = 0.45  # the stub shaft's end, the other side of the centre
        self.diff_x = self.xj - self.inner_len["lh"] - self.left_end_gap
        self.centre_joint_x = self.diff_x - self.stub_end_gap - self.stub_len
        self.slip_end_x = -self.xj + self.inner_len["rh"]  # inboard end of the right shaft
        self.barrel_end_x = self.centre_joint_x - self.slip_yoke_len

        # ---- wheel ends (local frame of a Side: origin on the spindle axis at the wheel mounting face, +X outboard)
        self.flange_t = 0.50  # hub flange
        self.hub_flange_r = 3.45
        self.hat_t = 0.31  # rotor hat face, clamped behind the hub flange by the wheel studs
        self.rotor_in = -self.flange_t - self.rotor_h  # inboard braking face
        self.rotor_out = self.rotor_in + self.rotor_t
        self.hub_in = self.rotor_in
        self.hub_out = self.hub_in + self.hub_rotor_h  # outer end of the hub barrel
        self.barrel_r = 1.80
        self.barrel_bore = 1.50
        self.seal_x = self.hub_in + self.hub_seal["w"] / 2.0
        self.inner_brg_x = self.hub_in + self.hub_seal["w"] + 0.04 + self.inner_bearing["w"] / 2.0
        self.outer_brg_x = 0.40
        self.nut_x = self.outer_brg_x + self.outer_bearing["w"] / 2.0 + 0.02  # the adjusting nut's bearing face
        self.spindle_tip = self.nut_x + self.nut_h + 0.14
        self.spindle_bore = 0.70
        self.spindle_face = -3.40  # outboard face of the spindle flange, where its nuts sit
        self.spindle_flange_t = 0.42
        self.spindle_flange_r = 2.85
        self.shield_t = 0.06
        self.knuckle_face = self.spindle_face - self.spindle_flange_t - self.shield_t
        self.knuckle_flange_t = 0.50
        self.knuckle_flange_r = 2.95
        self.knuckle_bore = 1.98
        self.stud_circle_r = 2.35  # spindle studs
        self.stud_count = 6
        self.stud_first = 30.0  # degrees from the top: no stud on the vertical centre line, where the knuckle's webs are
        self.body_x = (1.95, 3.55)  # locking hub body
        self.lock_ring_x = 3.61
        self.cap_screw_r = 1.30
        self.shaft_tip = -self.j + self.outer_len
        self.yoke_depth = 1.35  # joint centre to a yoke's base
        self.yoke_swing = 1.45  # radius the outer yokes sweep

        # king pin axis stations (distance from the joint centre, + up)
        self.arm_upper = (3.6, 4.7)
        self.knuckle_upper = (2.3, 3.5)
        self.arm_lower = (-4.6, -3.6)
        self.knuckle_lower = (-5.9, -4.75)
        self.camber_flange = 0.10  # the camber adjuster's flange on top of the arm's upper ear
        self.steer_stud = (-5.4, -6.6)  # tie rod stud in the knuckle's steering arm
        self.steer_boss_z = (0.05, 0.85)

        # brake (same local frame; the caliper sits at the rear of the rotor)
        self.pad_ri, self.pad_ro = self.hat_ro + 0.07, self.rotor_r - 0.02
        self.pad_plate = (0.22, 0.17)  # backing plate thickness, inner pad and outer pad
        self.caliper_y = 4.75
        self.caliper_r = 1.70
        self.caliper_x = (-6.0, -3.95)  # the piston housing
        self.rail_z = 3.20  # where the caliper's ends meet the knuckle's supports
        self.rail_x = (-4.70, -3.45)
        self.rail_y = (3.0, 5.9)
        self.pin_y = 4.90
        self.pin_r = 0.20
        self.bridge_r = (self.rotor_r + 0.09, 6.28)
        self.bridge_deg = 29.5
        self.finger_x = (-1.46, -0.95)  # outer legs, outboard of the outer pad
        self.hose_end = (self.frame_x - self.half, 7.2, 8.6)  # where the brake hose meets the frame rail

        # ---- differential (x relative to diff_x) -------------------------------
        self.face_y = -2.5  # the carrier's sealing face; the left arm's pocket bolts on in front of it
        self.flange_plate_t = 0.5
        self.ring_r = self.ring_od / 2.0
        self.ring_inner_r = 2.95
        self.ring_back_x = -2.56  # the face that bolts to the case flange; teeth toward the truck's left
        self.ring_root_x = -1.66
        self.ring_tooth_h = 0.38
        self.ring_bolt_r = 3.05
        self.case_r = 2.5
        self.case_x = (-2.56, 2.45)
        self.case_flange_r = 3.55
        self.case_flange_t = 0.60
        self.shim_t = 0.06
        w = self.side_bearing["w"]
        self.side_bearing_x = {"rh": self.ring_back_x - self.case_flange_t - 0.30 - self.shim_t - w / 2.0, "lh": self.case_x[1] + 0.24 + self.shim_t + w / 2.0}
        self.cap_w = 1.0
        self.cap_bolt_z = 2.05
        self.cap_seat_y = -1.45  # where the cap bolts' heads sit
        self.case_cavity_r = 2.10
        self.side_gear_back = 1.70
        self.side_gear_r = 1.68
        self.cross_shaft_r = 0.375
        self.spider_z = (0.85, 1.70)  # differential pinion gears: small end, large end
        self.spider_r = (0.60, 1.10)
        self.cavity_r = 4.65
        self.body_r = 5.25
        # (radius, x) of the carrier body and of the space inside it, lathed about the axle shafts
        self.body_profile = [(1.9, -5.7), (2.35, -5.0), (4.5, -4.4), (self.body_r, -3.4), (self.body_r, -0.7), (4.9, 1.0), (4.1, 2.9), (2.6, 4.05), (1.75, 4.55)]
        self.cavity_profile = [(0.0, -3.47), (3.75, -3.47), (self.cavity_r, -2.9), (self.cavity_r, -0.7), (4.3, 1.0), (3.5, 2.62), (0.0, 2.62)]
        self.left_neck_x = self.diff_x + 4.55  # where the carrier ends on the left and the left arm's tube begins
        self.cover_centre = (self.diff_x - 0.3, 0.0)
        self.cover_size = (11.4, 11.4, 4.0)
        self.cover_bolt_inset = 0.42
        self.carrier_bolts = 10
        self.fill_plug = (self.diff_x + 1.3, -0.35)  # x and z of the filler plug in the pocket's front face

        # drive pinion (y stations, rear is positive)
        self.pinion_head = (2.65, 4.00)  # small end, large end
        self.pinion_head_r = (1.15, 1.62)
        wi, wo = d("faxle.pinion_inner_bearing_width"), d("faxle.pinion_outer_bearing_width")
        self.pinion_inner = {"bore": self.pinion_shaft_d, "od": d("faxle.pinion_inner_bearing_od"), "w": wi, "y": self.pinion_head[1] + 0.10 + wi / 2.0}
        self.pinion_outer = {"bore": d("faxle.pinion_outer_bearing_bore"), "od": 2.875, "w": wo, "y": 7.35}
        self.nose_y = 8.25
        self.pinion_spline_d = self.pinion_outer["bore"] - 0.015  # the splines have to pass through the outer bearing
        self.pinion_seal_y = 8.05
        self.yoke_hub_y = self.pinion_outer["y"] + wo / 2.0 + 0.02  # front end of the pinion flange's hub
        self.pinion_joint_y = self.yoke_hub_y + self.yoke_hub_len
        self.pinion_yoke_depth = 1.90
        self.pinion_yoke_base = 0.40

        # right side of the carrier: the tube the stub shaft runs in
        self.stub_tube_end = self.centre_joint_x + 3.05
        self.stub_tube_r = 1.45
        self.boot_x = (self.barrel_end_x - 3.0, self.barrel_end_x + 0.9)  # slip joint boot: small end, large end
        self.right_tube_end = self.boot_x[0] - 0.45  # inboard end of the right arm's tube

        # ---- pivots --------------------------------------------------------------
        self.pivot_lh = (-d("faxle.layout.left_pivot_offset"), -3.4, 0.0)  # left arm's eye, in front of the shafts
        self.pivot_rh = (self.centre_joint_x, 3.6, 0.0)  # right arm's eye, behind the centre joint and on its axis
        self.eye_r = 1.30
        self.eye_half = 1.20
        self.bracket_wall = 0.25
        self.beam_y = (-4.3, -2.5)  # the left arm's beam, where it passes in front of the stub shaft

        # ---- springs, shocks, radius arms (frame of a spring Side: origin on the axle under the spring, +X outboard)
        self.pad_z = self.tube_r + 0.25  # radius arm seats on the axle arm, above and below the tube
        self.jaw_t = 0.70
        self.jaw_y = (-1.5, 1.6)
        self.seat_plate_z = self.pad_z + self.jaw_t  # top of the radius arm's upper jaw
        self.seat_top = self.seat_plate_z + 0.16  # where the coil stands
        self.spring_top = self.seat_top + self.spring_h
        self.tower_t = 0.12
        self.rail_x_local = self.frame_x - self.spring_x  # frame rail's outer face
        truck = Truck(spec)
        self.rail_w = truck.rail_w
        self.rail_h = truck.rail_h
        self.shock_xy = (0.0, 4.4)
        self.shock_upper_z = self.spring_top + self.tower_t / 2.0
        self.shock_lower_z = self.shock_upper_z - self.shock_len
        self.bumper_xy = (self.rail_x_local - self.rail_w / 2.0, 0.0)  # under the frame rail, over the axle arm
        self.arm_p0 = (0.0, 2.6, 0.0)  # radius arm: behind the axle tube ...
        # ... to its frame bracket, which hangs under the rail where the rail has come down and spread
        self.arm_rail_x = truck.rail_outer(self.radius_arm_len) - self.spring_x  # the rail's outer face there
        self.arm_frame_z = truck.rail_over_axle("dana44_ttb", self.radius_arm_len)  # and its underside
        self.arm_p1 = (self.arm_rail_x - self.rail_w / 2.0, self.radius_arm_len, self.arm_frame_z - 3.0)

        # ---- steering linkage (asset frame) ----------------------------------------
        self.rod_z = 1.75  # ball centres of the rod ends at the knuckles, above the steering arms
        self.pitman_stud = (13.2, -8.0, 2.75)  # drag link's ball stud at the Pitman arm (the arm itself is not in this model)
        self.tie_rod_stud_x = 3.0  # where the tie rod's inner stud enters the drag link

    # ---- frames ------------------------------------------------------------------

    def side(self, name):
        """Wheel-end frame of one side: origin on the spindle axis at the wheel mounting face, +X outboard."""
        return Side(name, self.half)

    def spring_side(self, name):
        """Spring frame of one side: origin on the axle centreline under the coil spring, +X outboard."""
        return Side(name, self.spring_x)

    # ---- king pin -----------------------------------------------------------------

    @property
    def kp_dir(self):
        """King pin axis in the wheel-end frame: up, leaning inboard."""
        return (-math.sin(self.kp), 0.0, math.cos(self.kp))

    def kp_point(self, t):
        """Point on the king pin axis ``t`` inches above the joint centre (wheel-end frame)."""
        return (-self.j - t * math.sin(self.kp), 0.0, t * math.cos(self.kp))

    # ---- shared outlines ------------------------------------------------------------

    def cover_outline(self, inset=0.0):
        """Outline in (X, Z) of the joint between the carrier and the left arm's cover, shrunk by ``inset``."""
        w, h, r = self.cover_size
        return rrect(w - 2.0 * inset, h - 2.0 * inset, max(r - inset, 0.4), 6, self.cover_centre)

    def cover_bolt_points(self):
        """(x, z) of the carrier bolts, equally spaced round the joint, the first at the top centre, clockwise seen from the rear."""
        w, h, r = self.cover_size
        inset = self.cover_bolt_inset
        w, h, r = w / 2.0 - inset, h / 2.0 - inset, r - inset
        cx, cz = self.cover_centre
        path = [(0.0, h)]

        def corner(px, pz, a0):
            for k in range(17):
                a = math.radians(a0 + 90.0 * k / 16)
                path.append((px + r * math.cos(a), pz + r * math.sin(a)))

        # Seen from the rear, +X is to the left: clockwise from the top starts toward -X.
        corner(-(w - r), h - r, 90.0)
        corner(-(w - r), -(h - r), 180.0)
        corner(w - r, -(h - r), 270.0)
        corner(w - r, h - r, 0.0)
        path.append((0.0, h))
        lengths = [0.0]
        for a, b in zip(path, path[1:]):
            lengths.append(lengths[-1] + math.dist(a, b))
        points = []
        for i in range(self.carrier_bolts):
            target = lengths[-1] * i / self.carrier_bolts
            for k in range(1, len(path)):
                if lengths[k] >= target:
                    t = (target - lengths[k - 1]) / max(lengths[k] - lengths[k - 1], 1e-9)
                    points.append((cx + path[k - 1][0] + (path[k][0] - path[k - 1][0]) * t, cz + path[k - 1][1] + (path[k][1] - path[k - 1][1]) * t))
                    break
        return points

    @property
    def arm_axis(self):
        """Unit vector along a radius arm, front to rear (spring frame)."""
        v = [b - a for a, b in zip(self.arm_p0, self.arm_p1)]
        n = math.sqrt(sum(c * c for c in v))
        return tuple(c / n for c in v)

    @property
    def arm_length(self):
        return math.dist(self.arm_p0, self.arm_p1)

    def arm_point(self, s):
        """Point ``s`` inches along a radius arm from its front (spring frame)."""
        a = self.arm_axis
        return tuple(p + c * s for p, c in zip(self.arm_p0, a))
