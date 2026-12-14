"""Where everything on the rear axle sits: the one place its builder modules share.

Frame (inches): origin on the axle shaft centreline, midway between the two
axle shaft flange faces. +X is the truck's left, -Y points to the front of the
truck, +Z is up. The axle is drawn at ride height.

Every figure with a row in docs/VEHICLE_SPEC.md is read from there
(``spec.dim``). Rows rated U in the "Layout the model is built on" table are
estimates. Anything defined here as a plain number is a drawing proportion and
is an estimate too; nothing in this file is a specification.
"""

import math

from ..common.kit import Side
from ..common.truck import Truck, Wheels


class Layout:
    def __init__(self, spec):
        d = spec.dim
        self.spec = spec
        self.wheels = Wheels(spec)

        # ---- published -----------------------------------------------------
        self.shaft_len = {"lh": d("raxle.shaft_length_lh"), "rh": d("raxle.shaft_length_rh")}
        self.ring_od = d("raxle.ring_gear_diameter")
        self.drum_id = d("raxle.drum_diameter")
        self.shoe_w = d("raxle.shoe_width")
        self.spring_w = d("raxle.spring_width")
        self.splines = int(d("raxle.shaft_splines"))
        self.pin_d = d("raxle.cross_shaft_diameter")
        self.tube_d = d("raxle.tube_diameter")
        self.spring_front = d("raxle.spring_front")
        self.spring_rear = d("raxle.spring_rear")
        self.leaf_t = d("raxle.leaf_thickness")
        self.stage2_t = d("raxle.second_stage_thickness")
        self.ubolt_d = d("raxle.u_bolt_diameter")
        self.shock_range = (d("raxle.shock_compressed"), d("raxle.shock_extended"))
        self.drum_od = d("raxle.drum_outside_diameter")
        self.drum_h = d("raxle.drum_height")
        self.drum_surface_w = d("raxle.drum_surface_width")
        self.drum_hole_r = d("raxle.drum_centre_hole") / 2.0

        # ---- layout rows -----------------------------------------------------
        self.hypoid = d("raxle.layout.pinion_offset")
        self.ring_teeth = int(d("raxle.layout.ring_teeth"))
        self.pinion_teeth = int(d("raxle.layout.pinion_teeth"))
        self.brake_offset = d("raxle.layout.brake_offset")
        self.spring_x = d("raxle.layout.spring_centres") / 2.0
        self.block_h = d("raxle.layout.spacer_block_height")
        self._truck = Truck(spec)
        self.frame_z = self._truck.rail_over_axle("ford_88_rear", 0.0)  # underside of the frame rails over the axle
        self.rail_x_local = self._truck.rear_half - self.spring_x  # a rail's outer face, in a spring's own frame
        self.rail_w = self._truck.rail_w
        self.rail_t = self._truck.rail_t

        # ---- across the axle -------------------------------------------------
        # The shafts butt against the differential pinion shaft, so the two
        # catalog lengths and that shaft's diameter give the width over the flanges.
        self.flange_x = (self.shaft_len["lh"] + self.shaft_len["rh"] + self.pin_d) / 2.0
        self.diff_x = (self.shaft_len["rh"] - self.shaft_len["lh"]) / 2.0  # the case centre is right of the middle
        self.hf_x = self.flange_x - self.brake_offset  # housing end flange, outboard face
        self.tube_r = self.tube_d / 2.0
        self.tube_bore = 2.70

        # ---- centre section (x relative to diff_x) ----------------------------
        self.pinion_z = -self.hypoid
        self.face_y = 2.6  # the cover's sealing face
        self.cavity_r = 5.15
        self.body_r = 5.5
        self.ring_r = self.ring_od / 2.0
        self.ring_inner_r = 3.05
        self.ring_root_x = 1.70  # tooth roots at the outer edge
        self.ring_back_x = 2.70  # the face that bolts to the case flange
        self.ring_tooth_h = 0.40
        self.ring_bolt_circle = 6.50
        self.case_r = 2.6
        self.case_x = (-2.55, 2.70)  # barrel of the case
        self.case_flange_r = 3.70
        self.case_flange_t = 0.50
        self.side_bearing = {"bore": d("raxle.side_bearing_bore"), "od": d("raxle.side_bearing_od"), "w": d("raxle.side_bearing_width")}
        half = self.side_bearing["w"] / 2.0
        self.side_bearing_x = {"lh": self.ring_back_x + self.case_flange_t + 0.22 + half, "rh": -(2.55 + 0.30 + half)}
        self.cap_w = 1.15
        self.cap_bolt_z = 1.98
        self.cap_bolt_y = 1.20  # where the bolt heads sit, behind the axle centre line
        self.shim_t = 0.25
        self.case_cavity_r = 2.15
        self.side_gear_back = 1.75  # thrust face of a side gear, from the case centre
        self.side_gear_r = 1.72
        self.spider_z = (0.90, 1.65)  # small and large end of a differential pinion gear
        self.spider_r = (0.72, 1.20)
        self.lock_bolt_z = 2.38
        self.lock_bolt_seat_y = 0.95

        # ---- drive pinion (y stations, front is negative) ---------------------
        self.pinion_head = (-4.19, -2.76)
        self.pinion_head_r = (1.70, 1.11)
        self.rear_bearing = {"bore": d("raxle.pinion_rear_bearing_bore"), "od": d("raxle.pinion_rear_bearing_od"), "w": d("raxle.pinion_rear_bearing_width"), "y": -4.86}
        self.front_bearing = {"bore": d("raxle.pinion_front_bearing_bore"), "od": d("raxle.pinion_front_bearing_od"), "w": d("raxle.pinion_front_bearing_width"), "y": -8.05}
        self.nose_front_y = -8.95
        self.seal_y = -8.75
        self.flange_hub_y = -8.56  # rear end of the pinion flange's hub
        self.joint_y = -11.76  # centre of the rear U-joint, in the pinion flange's saddles
        self.joint_span = d("driveline.joint_span")
        self.joint_cap_d = d("driveline.joint_cap_diameter_large")  # the two caps that sit in the flange's saddles

        # ---- wheel ends (local frame of a Side: origin on the axle at the flange face, +X outboard)
        self.flange_r = d("raxle.layout.flange_diameter") / 2.0
        self.flange_t = 0.42
        self.pilot_r = d("raxle.shaft_pilot_diameter") / 2.0
        self.stud_len = d("raxle.wheel_stud_length") - self.flange_t  # how far a stud stands out of the flange face
        self.drum_face_t = 0.20
        self.drum_r = self.drum_id / 2.0
        self.drum_lip_r = self.drum_od / 2.0  # the rib round the open edge is the drum's largest diameter
        self.drum_outer_r = self.drum_r + 0.45
        self.drum_open_x = self.drum_face_t - self.drum_h  # the drum's open edge
        self.drum_lip = 0.08
        # the braking surface ends at the open edge; the shoes run in the middle of it
        self.web_x = self.drum_open_x + self.drum_lip + self.drum_surface_w / 2.0
        self.bp_x = -self.brake_offset  # backing plate's mounting plane
        self.bp_t = 0.10
        self.bp_r = self.drum_lip_r + 0.14
        # how far the plate's outer part sits inboard of its mounting face: it has to reach the drum's open edge
        self.bp_dish = -(self.drum_open_x - 0.08 - self.bp_t) - self.brake_offset
        self.bp_bolt = (1.40, 1.70)  # half spacing of the four studs: along Y, along Z
        self.wheel_bearing = {"bore": d("raxle.shaft_bearing_diameter"), "od": d("raxle.wheel_bearing_od"), "w": d("raxle.wheel_bearing_width")}
        self.axle_seal = {"od": d("raxle.axle_seal_od"), "w": d("raxle.axle_seal_width")}
        self.shaft_r = d("raxle.shaft_spline_diameter") / 2.0
        self.anchor_z = 4.55
        self.wc_z = 3.62
        self.adjuster_z = -4.42

        # ---- springs ----------------------------------------------------------
        self.perch_top = self.tube_r + 0.35
        self.leaf_count = 3  # first-stage leaves; one thicker second-stage leaf lies under them
        self.pack_t = self.leaf_count * self.leaf_t + self.stage2_t
        self.leaf_radius = 300.0
        self.aux_spacer_h = 0.55
        self.aux_t = 0.50
        self.plate_t = 0.45
        self.ubolt_x = self.spring_w / 2.0 + self.ubolt_d / 2.0 + 0.10
        self.eye_r = 0.70
        self.shackle_len = 3.6

    def frame_at(self, y):
        """Underside of the frame rails at station ``y``: they are still rising at the springs' front hangers."""
        return self._truck.rail_over_axle("ford_88_rear", y)

    def side(self, name):
        """Wheel-end frame of one side: origin on the axle at the axle shaft flange face, +X outboard."""
        return Side(name, self.flange_x)

    def spring_side(self, name):
        """Spring frame of one side: origin on the axle centreline at the spring's centre, +X outboard."""
        return Side(name, self.spring_x)

    @property
    def main_top(self):
        """Top of the main leaf at the centre bolt."""
        return self.perch_top + self.block_h + self.pack_t
