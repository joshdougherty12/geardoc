"""Where everything on the Mustang's rear axle sits: the one place its builder modules share.

Frame (inches): origin on the axle shafts' center line, midway between the two wheel mounting faces,
at ride height. +X is the car's left, -Y points to the front, +Z is up.

Every figure with a row in docs/vehicles/1969_ford_mustang_gt/50-rear-axle.md is read from there
(``spec.dim``); rows rated U are estimates. Anything defined here as a plain number is a drawing
proportion and an estimate too; nothing in this file is a specification.
"""

import math

from ...common.kit import Side
from ..car import Car
from ..wheel import RoadWheel
from .hypoid import HypoidSet

TAU = math.tau


class Layout:
    def __init__(self, spec):
        def d(name):
            return spec.dim(f"raxle.{name}")

        def q(name):
            return spec.dim(f"raxle.layout.{name}")

        self.spec = spec
        self.wheel = RoadWheel(spec)
        self.car = Car(spec)

        # ---- across the axle (X, either side) ------------------------------------
        self.flange_x = q("flange_face_x")
        self.wheel_x = q("wheel_face_x")
        self.hf_x = q("housing_end_x")
        self.spring_x = d("spring_centers") / 2.0

        # ---- housing ---------------------------------------------------------------
        self.tube_r = q("tube_diameter") / 2.0
        self.tube_end_r = q("tube_end_diameter") / 2.0
        self.tube_inner_x = q("tube_inner_x")
        self.face_y = -q("housing_front_y")
        self.rear_y = q("housing_rear_y")
        self.body_r = q("housing_od") / 2.0
        self.bore_r = q("housing_bore") / 2.0
        self.stud_r = q("stud_circle") / 2.0
        self.stud_len = q("stud_length")
        self.wall = 0.20
        self.gasket_t = 0.03
        self.perch_z = -q("perch_z")
        self.perch_len = q("perch_length")
        self.perch_half = 1.25  # half the pad's width: the U-bolts pass either side of it

        # ---- carrier ----------------------------------------------------------------
        self.carrier_back = self.face_y - self.gasket_t
        self.carrier_front = self.carrier_back - q("carrier_flange_thickness")
        self.washer_t = 0.06
        self.nut_seat_y = self.carrier_front - self.washer_t
        self.px, self.pz = -q("pinion_x"), -d("hypoid_offset")
        self.nose_y = -q("retainer_face_y")
        self.plug = (-3.75, -0.95)  # filler plug, (x, z)
        self.plug_y = -3.75

        # ---- pinion -------------------------------------------------------------------
        self.head = (-q("pinion_head_rear_y"), -q("pinion_head_front_y"))
        self.pilot = {"y": -q("pilot_bearing_y"), "od": q("pilot_bearing_od"), "bore": q("pilot_bearing_bore"), "w": q("pilot_bearing_width")}
        self.rear_brg = {"y": -q("pinion_rear_bearing_y"), "od": q("pinion_rear_bearing_od"), "bore": q("pinion_rear_bearing_bore"), "w": q("pinion_rear_bearing_width")}
        self.front_brg = {"y": -q("pinion_front_bearing_y"), "od": q("pinion_front_bearing_od"), "bore": q("pinion_front_bearing_bore"), "w": q("pinion_front_bearing_width")}
        self.shim_t = 0.03  # drawn thicker than the real 0.015 so that it shows
        self.ret_od = q("retainer_flange_od")
        self.ret_bolt_r = q("retainer_bolt_circle") / 2.0
        self.ret_t = q("retainer_flange_thickness")
        self.ret_barrel_r = q("retainer_pilot_od") / 2.0
        self.ret_nose_y = -q("retainer_nose_y")
        self.ret_nose_r = q("retainer_nose_od") / 2.0
        self.seal_y = -q("pinion_seal_y")
        self.seal_od = q("pinion_seal_od")
        self.hub_y = -q("flange_hub_rear_y")
        self.hub_r = q("flange_hub_od") / 2.0
        self.nut_y = -q("pinion_nut_y")
        self.joint_y = -q("pinion_joint_y")
        self.nut_seat = self.nut_y + 0.58  # where the pinion nut bears on the flange
        # the rear universal joint's caps that lie in the flange's saddles (estimates)
        # the driveshaft's rear joint (40-transmission.md)
        self.joint_span = spec.dim("driveline.cap_span")
        self.joint_cap_d = spec.dim("driveline.cap_large")
        self.joint_u = spec.dim("driveline.u_bolt_spacing") / 2.0

        # ---- ring gear and differential --------------------------------------------------
        self.ring_teeth = int(d("ring_teeth_325"))
        self.pinion_teeth = int(d("pinion_teeth_325"))
        self.ring_r = d("ring_gear_diameter") / 2.0
        self.ring_back = q("ring_back_x")
        self.ring_bore_r = q("ring_inner_diameter") / 2.0
        self.ring_bolt_r = q("ring_bolt_circle") / 2.0
        outer = self.ring_r - 0.06
        self.hypoid = HypoidSet(
            self.ring_teeth,
            self.pinion_teeth,
            self.px,
            self.pz,
            self.head,
            (q("pinion_small_radius_325"), q("pinion_big_radius_325")),
            (outer - q("ring_face_width"), outer),
            0.42,
        )
        self.case_x = q("case_center_x")
        self.case_flange_r = q("case_flange_od") / 2.0
        self.case_flange_t = q("case_flange_thickness")
        self.case_r = q("case_radius")
        self.split_x = self.ring_back + self.case_flange_t  # where the case's two halves meet
        self.cover_x = self.split_x + self.case_flange_t  # outer face of the cover's flange: the ring gear bolts' heads
        self.side_brg = {"od": d("side_bearing_od"), "bore": q("side_bearing_bore"), "w": q("side_bearing_width")}
        self.side_brg_x = {"lh": q("side_bearing_lh_x"), "rh": -q("side_bearing_rh_x")}
        self.adj_od = q("adjuster_od")
        self.adj_t = q("adjuster_thickness")
        self.cap_w = q("cap_width")
        self.cap_bolt_z = q("cap_bolt_z")
        # a cap takes in the outer part of its bearing and the start of the adjusting nut
        self.cap_x = {"lh": self.side_brg_x["lh"] + 0.15, "rh": self.side_brg_x["rh"] - 0.15}
        self.cap_ear_y = 1.05
        self.side_teeth = int(q("side_gear_teeth"))
        self.spider_teeth = int(q("spider_teeth"))
        self.side_gear_r = q("side_gear_radius")
        self.side_gear_back = q("side_gear_back")
        self.spider_r = q("spider_radius")
        self.spider_back = q("spider_back")
        self.cross_d = q("cross_shaft_diameter")
        self.cross_len = q("cross_shaft_length")
        self.thrust_t = 0.032

        # ---- axle shafts, bearings (X either side) ----------------------------------------
        self.shaft_len = {"lh": q("shaft_length_lh"), "rh": q("shaft_length_rh")}
        self.splines = int(d("shaft_splines"))
        self.spline_r = q("shaft_spline_diameter") / 2.0
        self.spline_len = q("shaft_spline_length")
        self.shaft_r = q("shaft_body_diameter") / 2.0
        self.flange_r = q("axle_flange_diameter") / 2.0
        self.flange_t = q("axle_flange_thickness")
        self.pilot_r = q("axle_pilot_diameter") / 2.0
        self.pilot_h = q("axle_pilot_height")
        self.access_d = q("axle_access_hole")
        self.stud_show = q("wheel_stud_length")
        self.brg_x = q("bearing_x")
        self.brg = {"od": d("wheel_bearing_od"), "bore": d("wheel_bearing_bore"), "w": q("bearing_width")}
        self.ring_x, self.ring_od = q("bearing_ring_x"), q("bearing_ring_od")
        self.seal_x, self.axle_seal_od = q("axle_seal_x"), q("axle_seal_od")
        self.bolt_y, self.bolt_z = q("backing_bolt_y"), q("backing_bolt_z")
        self.plate_x = q("backing_plate_x")  # inner face of the backing plate's flat middle
        self.plate_t = 0.09
        self.plate_bore_r = q("backing_plate_bore") / 2.0
        self.plate_r = d("backing_plate_diameter") / 2.0
        self.plate_out_x = 26.97  # outboard face of the plate's outer part, behind the shoes
        self.ret_plate_t = q("retainer_plate_thickness")
        self.ret_plate_x = self.plate_x + self.plate_t  # inner face of the bearing retainer plate

        # ---- brake ------------------------------------------------------------------------
        self.shoe_x = q("shoe_x")
        self.shoe_w = d("shoe_width")
        self.drum_r = d("drum_diameter") / 2.0
        self.drum_out_r = q("drum_outside") / 2.0
        self.drum_lip_r = q("drum_lip_diameter") / 2.0
        self.drum_lip_x = q("drum_lip_x")
        self.drum_web = q("drum_web")
        self.surface_w = d("drum_surface_width")
        self.anchor_z = q("anchor_pin_z")
        self.cyl_z = q("wheel_cylinder_z")
        self.strut_z = q("parking_strut_z")
        self.hold = (q("hold_down_y"), -q("hold_down_z"))
        self.adj_z = -q("adjuster_z")
        self.entry_z = -q("parking_entry_z")
        self.lining = {"primary": d("lining_primary"), "secondary": d("lining_secondary")}

        # ---- springs and shocks ----------------------------------------------------------------
        self.leaf_w = q("spring_width")
        self.leaf_t = q("leaf_thickness")
        self.front_eye = (-q("spring_front_eye_y"), -q("spring_front_eye_z"))
        self.rear_eye = (q("spring_rear_eye_y"), q("spring_rear_eye_z"))
        self.eye_r = q("spring_eye_bore") / 2.0
        self.leaf_lengths = [q("leaf_lengths_second"), q("leaf_lengths_third"), q("leaf_lengths_fourth")]
        self.shackle_top = (q("shackle_top_y"), q("shackle_top_z"))
        self.shackle_t = q("shackle_plate_thickness")
        self.shackle_pin_r = d("shackle_shaft_diameter") / 2.0
        self.ubolt_d = q("u_bolt_diameter")
        self.ubolt_x = q("u_bolt_x")
        self.ubolt_y = q("u_bolt_y")
        self.splate_z = -q("spring_plate_z")
        self.splate_t = q("spring_plate_thickness")
        self.shock_low = (q("shock_lower_x"), q("shock_lower_y"), -q("shock_lower_z"))
        self.shock_high = {"lh": (q("shock_upper_x"), q("shock_upper_lh_y"), q("shock_upper_z")), "rh": (q("shock_upper_x"), q("shock_upper_rh_y"), q("shock_upper_z"))}
        self.shock_d = q("shock_body_diameter")
        self.rail_z = q("rail_z")
        self.bumper_h = q("bumper_height")

        # ---- plumbing -----------------------------------------------------------------------------
        self.block_x = q("hose_block_x")
        self.vent_x = q("vent_x")
        self.line_r = q("brake_tube_diameter") / 2.0
        self.hose_end = self.local((10.0, 100.0, 21.0))
        # the parking cables, left side (80-chassis.md, brakes.layout.park_*): where the housing ends at
        # the floor, where the bare cable turns (the equalizer; the link's hook on the right), where the two meet
        self.park_bracket = self.local((14.0, 84.0, 8.4))
        self.park_turn = self.local((9.6, 41.0, 8.0))
        self.park_link = self.local((9.4, 41.5, 8.0))
        self.park_meet = self.local((0.0, 41.2, 8.0))

    def local(self, point):
        """A point in the car, in this model's frame."""
        return tuple(self.car.local("ford_9in_rear", point))

    def tube_at(self, x):
        """Axle tube's outside radius at ``x``."""
        t = (abs(x) - self.tube_inner_x) / (self.hf_x - self.tube_inner_x)
        return self.tube_r + (self.tube_end_r - self.tube_r) * max(0.0, min(1.0, t))

    def stud_points(self):
        """The ten carrier studs, (x, z), numbered clockwise from the top seen from in front (+X is to the right there)."""
        return [(self.stud_r * math.sin(TAU * k / 10), self.stud_r * math.cos(TAU * k / 10)) for k in range(10)]

    def half_height(self, x):
        """Half height of the housing at ``x``: round in the middle, drawn out into the tubes."""
        a = abs(x)
        r = self.body_r - 0.08
        join, end = 4.2, self.tube_inner_x + 0.6
        if a >= end:
            return self.tube_at(x)
        if a <= join:
            return math.sqrt(r * r - a * a)
        h0 = math.sqrt(r * r - join * join)
        t = (a - join) / (end - join)
        m0 = -join / h0 * (end - join)
        h00, h10, h01 = 2 * t**3 - 3 * t**2 + 1, t**3 - 2 * t**2 + t, -2 * t**3 + 3 * t**2
        return h00 * h0 + h10 * m0 + h01 * self.tube_at(end)

    @staticmethod
    def side(name):
        """One side of the car, with X measured out from the middle."""
        return Side(name)

    def spring_side(self, name):
        """One spring's frame: X measured out from the spring's center line."""
        return Side(name, self.spring_x)
