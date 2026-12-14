"""Where everything in the clutch, transmission, transfer case and driveshafts sits.

Frame (inches): origin on the crankshaft and input shaft centreline where it
crosses the clutch housing's engine face. +X is the truck's left, -Y points to
the front of the truck, +Z is up. The unit is drawn level and in neutral, with
the transfer case in 2H.

Every figure with a row in docs/VEHICLE_SPEC.md is read from there
(``spec.dim``). Rows rated U in the "Layout the model is built on" table are
estimates. Anything defined here as a plain number is a drawing proportion and
is an estimate too; nothing in this file is a specification.
"""

import math

from mathutils import Vector

from ..common.truck import Truck

TAU = math.tau


class Gear:
    """One gear's section: tooth count and pitch, tip and root radii."""

    def __init__(self, teeth, pitch_r, tip_r, root_r, helix=0.0):
        self.teeth, self.pitch_r, self.tip_r, self.root_r, self.helix = teeth, pitch_r, tip_r, root_r, helix


class Layout:
    def __init__(self, spec):
        d = spec.dim
        self.spec = spec

        # ---- the back of the engine, from the engine model ----------------------
        self.plate_t = d("trans.layout.engine_plate_thickness")
        self.fw_face = d("eng.layout.crank_flange_offset") + d("eng.flywheel_face_offset") - self.plate_t  # friction face
        self.ring_gear_r = d("eng.flywheel_ring_gear_od") / 2.0
        self.starter_xz = (-7.11, -2.88)  # where the engine model puts the starter's nose
        self.block_flange = [(3.55, 6.50), (-3.55, 6.50), (6.95, 1.30), (-6.95, 1.30)]  # the engine model's rear flange

        # ---- clutch ----------------------------------------------------------------
        self.disc_r = d("trans.clutch.disc_diameter") / 2.0
        self.disc_inner_r = d("trans.clutch.disc_inside_diameter") / 2.0
        self.facing_t = d("trans.clutch.facing_thickness")
        self.release_bore = d("trans.clutch.release_bearing_bore")
        self.disc_t = 2.0 * self.facing_t + 0.06
        self.disc_y = (self.fw_face, self.fw_face + self.disc_t)
        self.hub_y = (self.fw_face - 0.32, self.fw_face + 0.46)  # the disc hub, on the input splines
        self.pp_ring_y = (self.disc_y[1], self.disc_y[1] + 0.55)
        self.pp_cover_y = self.fw_face + 2.0  # rear of the pressure plate cover
        self.finger_y = self.fw_face + 1.70  # where the release bearing meets the spring fingers
        self.bell_depth = d("trans.housing_depth")
        self.bell_wall = 0.5  # the housing's rear wall, which the transmission bolts to
        self.lever_y = self.finger_y + 1.15
        self.pivot_x = 3.1
        self.slave_x = 8.75  # the slave cylinder lies along the left side of the housing
        self.lever_end = (self.slave_x, self.lever_y)  # outer end of the release lever, (x, y)
        truck = Truck(spec)
        # The clutch master cylinder stands on the dash panel, which belongs to the truck: its place there, seen from this unit.
        master = truck.local("np435_4spd", truck.clutch_master)
        self.dash_y = master.y
        self.master_xz = (master.x, master.z)
        # The dash panel stands square to the truck, not to this tilted unit: parts that mount on it are turned back
        # by the unit's tilt about their own mounting point.
        self.dash_tilt = truck.placements["np435_4spd"][1]

        # ---- transmission, along the shafts -----------------------------------------
        c0 = self.bell_depth
        self.c0 = c0  # front face of the case
        self.case_len = d("trans.case_length")
        self.c1 = c0 + self.case_len  # rear face of the case
        self.cd = d("trans.centre_distance")
        self.counter = (0.0, -self.cd)  # countershaft axis (x, z)
        self.case_top = d("trans.layout.case_top_height")
        self.case_bottom = -d("trans.layout.case_bottom_depth")
        self.case_w = d("trans.top_gasket_width")
        self.wall = 0.36
        self.front_wall = 0.55
        self.rear_wall = 0.65
        self.pattern = (d("trans.front_pattern_width") / 2.0, d("trans.front_pattern_height") / 2.0)
        self.pto_x = -d("trans.pto_pad_offset")
        self.pto_cover = (d("trans.pto_cover_length"), d("trans.pto_cover_height"))
        self.pto_y = c0 + self.case_len / 2.0

        self.index_r = d("trans.retainer_index_diameter") / 2.0
        self.retainer_len = d("trans.retainer_length")
        self.retainer_spigot = 0.12  # how far the retainer enters the case
        self.retainer_tip = c0 + self.retainer_spigot - self.retainer_len
        self.retainer_flange_t = 0.45
        self.tube_r = d("trans.retainer_tube_diameter") / 2.0

        self.input_tip = c0 - d("trans.input_stickout")
        self.input_end = self.input_tip + d("trans.input_shaft_length")
        self.spline_r = d("trans.input_spline_diameter") / 2.0
        self.input_splines = int(d("trans.input_splines"))
        self.pilot_r = d("trans.pilot_diameter") / 2.0
        self.pilot_len = d("trans.pilot_length")
        self.input_bearing = {"bore": d("trans.input_bearing_bore"), "od": d("trans.input_bearing_od"), "w": d("trans.input_bearing_width")}
        self.input_bearing_y = c0 + self.retainer_spigot + self.input_bearing["w"] / 2.0

        # Gear sections. Pitch radii split the centre distance by tooth count; tips follow Ford's
        # printed outside diameters where there is one, otherwise ordinary proportions.
        cd = self.cd
        helix = 33.5  # Ford prints 33 deg 30 min for the countershaft third-speed gear

        def pair(n_main, n_counter):
            return cd * n_main / (n_main + n_counter), cd * n_counter / (n_main + n_counter)

        n_in, n_drive = int(d("trans.input_teeth")), int(d("trans.cluster_teeth_drive"))
        n_3, n_c3 = int(d("trans.third_teeth")), int(d("trans.cluster_teeth_third"))
        n_2, n_c2 = int(d("trans.second_teeth")), int(d("trans.cluster_teeth_second"))
        n_1, n_c1 = int(d("trans.first_teeth")), int(d("trans.cluster_teeth_first"))
        p_in, p_drive = pair(n_in, n_drive)
        p_3, p_c3 = pair(n_3, n_c3)
        p_2, p_c2 = pair(n_2, n_c2)
        p_1, p_c1 = pair(n_1, n_c1)
        depth = 0.27
        self.g_input = Gear(n_in, p_in, p_in + 0.13, p_in + 0.13 - depth, helix)
        self.g_drive = Gear(n_drive, p_drive, p_drive + 0.12, p_drive + 0.12 - depth, -helix)
        tip3 = d("trans.third_od") / 2.0
        self.g_third = Gear(n_3, p_3, tip3, tip3 - depth - 0.03, helix)
        self.g_c_third = Gear(n_c3, p_c3, cd - (tip3 - depth - 0.03) - 0.04, cd - tip3 - 0.04, -helix)
        tip2 = d("trans.second_od") / 2.0
        self.g_second = Gear(n_2, p_2, tip2, tip2 - depth, helix)
        self.g_c_second = Gear(n_c2, p_c2, cd - (tip2 - depth) - 0.04, cd - tip2 - 0.04, -helix)
        tip1 = d("trans.first_od") / 2.0
        spur_depth = 0.36
        self.g_first = Gear(n_1, p_1, tip1, tip1 - spur_depth)
        self.g_c_first = Gear(n_c1, p_c1, p_c1 + 0.17, p_c1 + 0.17 - spur_depth)
        spur_pitch = (n_1 + n_c1) / (2.0 * cd)  # diametral pitch of the spur train
        n_i1 = int(d("trans.idler_teeth"))
        n_i2 = int(d("trans.layout.idler_small_teeth"))
        p_i1, p_i2 = n_i1 / (2.0 * spur_pitch), n_i2 / (2.0 * spur_pitch)
        self.g_idler_big = Gear(n_i1, p_i1, p_i1 + 0.15, p_i1 + 0.15 - spur_depth)
        self.g_idler_small = Gear(n_i2, p_i2, p_i2 + 0.14, p_i2 + 0.14 - spur_depth)
        # The idler sits where its large gear meets the countershaft and its small gear meets the sliding gear.
        r_counter = p_i1 + p_c1
        r_main = p_i2 + p_1
        t = (r_main**2 - r_counter**2 + cd**2) / (2.0 * cd)
        self.idler = (math.sqrt(max(r_main**2 - t**2, 0.0)), -t)  # (x, z): on the left, beside the countershaft
        self.clutch_teeth_in = int(d("trans.input_clutch_teeth"))
        self.clutch_teeth_2 = int(d("trans.second_clutch_teeth"))
        self.sync_teeth = int(d("trans.sync_teeth"))

        # Stations along the mainshaft, measured from the front face of the case.
        self.y_input_gear = (c0 + 1.18, c0 + 2.05)
        self.y_input_clutch = (c0 + 2.05, c0 + 2.45)
        self.y_thrust = (self.input_end, self.input_end + 0.156)
        self.y_sync34 = (c0 + 2.68, c0 + 3.84)
        self.sync_sleeve_r = d("trans.sync_sleeve_diameter") / 2.0
        self.sync_ring_r = d("trans.sync_ring_od") / 2.0
        self.sync_stop_w = d("trans.sync_stop_ring_width")
        self.y_third = (c0 + 3.95, c0 + 3.95 + d("trans.third_width"))
        self.y_third_teeth = (c0 + 4.50, c0 + 5.55)
        self.y_second = (c0 + 5.70, c0 + 7.00)
        self.y_second_teeth = (c0 + 5.72, c0 + 6.65)
        self.second_bore_r = d("trans.second_bore") / 2.0
        self.y_sync2 = (c0 + 6.76, c0 + 7.00)
        self.y_slide_hub = (c0 + 7.06, c0 + 7.45)
        self.y_slide = (c0 + 7.45, c0 + 8.35)  # the sliding gear's teeth, in neutral
        self.slide_travel = 1.0  # rearward for first
        self.y_c_first = (c0 + 8.40, c0 + 9.40)
        self.spacer_r = (d("trans.output_spacer_bore") / 2.0, 1.125)
        self.rear_bearing = {"bore": 1.575, "od": 3.543, "w": 0.906}  # a No. 308 bearing, drawn at the usual 308 size
        self.rear_bearing_y = self.c1 - 0.204  # its snap ring sits against the rear face of the case
        front = self.rear_bearing_y - self.rear_bearing["w"] / 2.0
        self.y_spacer = (front - 0.344, front)
        self.out_tip = self.input_end - 0.75  # the output shaft's pilot sits this far inside the input shaft
        self.out_end = self.out_tip + d("trans.output_shaft_length")
        self.out_splines = int(d("trans.output_splines"))
        self.out_spline_r = 0.6875
        self.roller_r = d("trans.pilot_roller_diameter") / 2.0
        self.roller_circle = 14 * 2.0 * self.roller_r / math.pi / 2.0 * 1.02  # pitch radius of the 14 rollers
        self.roller_len = 0.6875

        # Countershaft cluster.
        self.cluster_y = (c0 + 0.16, c0 + 0.16 + d("trans.cluster_length"))
        self.cf_bearing = {"bore": d("trans.counter_front_bearing_bore"), "od": d("trans.counter_front_bearing_od"), "w": 1.0}
        self.cr_bearing = {"bore": d("trans.counter_rear_bearing_bore"), "od": d("trans.counter_rear_bearing_od"), "w": 1.0}
        self.cf_bearing_y = c0 + 0.64
        self.cr_bearing_y = c0 + 10.62
        self.y_drive = (c0 + 1.22, c0 + 2.05)
        self.cap_floor = self.cluster_y[1] + 0.12  # inside face of the rear bearing cap
        self.cap_rear = self.cap_floor + 0.30

        # Reverse idler: drawn out of mesh, slid to the rear.
        self.idler_shaft_r = d("trans.idler_shaft_diameter") / 2.0
        self.idler_shaft_y = (self.c1 + 0.15 - d("trans.idler_shaft_length"), self.c1 + 0.15)
        self.idler_bore_r = d("trans.idler_bushing_od") / 2.0
        self.idler_travel = 0.95
        s = c0 + self.idler_travel
        self.y_idler_hub = (s + 6.95, s + 7.47)
        self.y_idler_small = (s + 7.47, s + 8.32)
        self.y_idler_big = (s + 8.52, s + 9.04)
        self.idler_boss_y = (c0 + 5.70, c0 + 6.88)  # the web inside the case that carries the shaft's front end
        self.bulge_r = self.g_idler_big.tip_r + 0.22 + self.wall  # the swelling in the left side of the case round the idler
        self.bulge_y0 = c0 + 5.10

        # ---- gearshift housing ---------------------------------------------------------
        self.gasket_t = 0.03
        self.retainer_gasket_t = 0.02
        self.cover_len = d("trans.top_gasket_length")
        self.cover_y = (c0 + (self.case_len - self.cover_len) / 2.0, c0 + (self.case_len + self.cover_len) / 2.0)
        self.cover_flange_t = 0.42
        self.cover_top = self.case_top + 2.25
        self.rail_r = d("trans.rail_diameter") / 2.0
        self.rail_z = self.case_top + 0.90
        self.rail_x = {"rev": 1.25, "34": 0.0, "12": -1.25}  # the lever's lower end moves opposite to the knob
        self.rail_y = {
            "34": (c0 + 0.75, c0 + 0.75 + d("trans.rail_34_length")),
            "12": (c0 + 0.90, c0 + 0.90 + d("trans.rail_12_length")),
            "rev": (c0 + 0.90, c0 + 9.60),
        }
        self.cover_cavity_y = (c0 + 2.05, c0 + 8.55)  # the rails run in solid metal ahead of and behind this
        self.tower_y = c0 + 4.70
        self.tower_top = self.case_top + d("trans.layout.tower_height")
        self.pivot_z = self.tower_top - 1.0
        self.lever_tip_z = self.rail_z + 0.50
        self.lever_h = d("trans.layout.lever_height")
        self.fork34_y = (self.y_sync34[0] + self.y_sync34[1]) / 2.0
        self.fork12_y = (self.y_slide_hub[0] + self.y_slide_hub[1]) / 2.0
        self.arm_y = (self.y_idler_hub[0] + self.y_idler_hub[1]) / 2.0
        self.detent_y = c0 + 1.20
        self.interlock_y = c0 + 1.62

        # ---- adapter and transfer case -----------------------------------------------------
        self.adapter_len = d("trans.layout.adapter_length")
        self.t0 = self.c1 + self.adapter_len  # the transfer case's front (adapter) face
        self.adapter_bolt_r = d("tcase.layout.adapter_bolt_circle") / 2.0
        self.adapter_flange_t = 0.50
        self.adapter_flange_r = self.adapter_bolt_r + 0.62
        t0 = self.t0
        self.lower = (d("tcase.layout.shaft_offset"), -d("tcase.layout.shaft_drop"))  # front output axis (x, z)
        self.centres = math.hypot(*self.lower)
        self.ts = t0 + d("tcase.layout.case_depth")  # joint between the case halves
        self.cover_rear = self.ts + d("tcase.layout.cover_depth")
        self.upper_r = 4.6  # outside radius of the case round the upper shaft
        self.lower_r = 3.5
        self.tc_wall = 0.30
        self.tc_flange_w = 0.62  # how far the bolting flange stands out
        self.tc_flange_t = 0.40
        self.lower_front = t0 + 3.3  # front wall of the part that hangs down to the front output
        self.lower_rear = self.ts + 1.5  # rear wall of the cover away from the rear output
        self.tc_splines = int(d("tcase.input_splines"))
        self.sprocket_teeth = int(d("tcase.layout.sprocket_teeth"))
        self.chain_w = d("tcase.chain_width")
        self.chain_pitches = 84  # from the seller's listing that gives the width; see the spec row
        self.chain_pitch = 2.0 * self.centres / (self.chain_pitches - self.sprocket_teeth)
        self.sprocket_r = self.sprocket_teeth * self.chain_pitch / TAU  # pitch radius
        self.chain_t = 0.50
        self.chain_y = t0 + 5.95
        self.sun_teeth = int(d("tcase.layout.sun_teeth"))
        self.ring_teeth = int(d("tcase.layout.ring_teeth"))
        self.planet_teeth = (self.ring_teeth - self.sun_teeth) // 2
        self.ring_pitch_r = 2.75
        self.sun_r = self.ring_pitch_r * self.sun_teeth / self.ring_teeth
        self.planet_r = self.ring_pitch_r * self.planet_teeth / self.ring_teeth
        self.planet_y = (t0 + 1.25, t0 + 2.35)
        self.tc_rail = (4.9, -0.2)  # lockup rail axis (x, z)
        self.tc_rail_y = (t0 + 3.45, t0 + 7.75)
        self.red_fork_y = t0 + 3.90  # groove of the reduction sleeve
        self.lock_fork_y = t0 + 7.32  # groove of the lockup collar, in two-wheel drive
        self.cam_y, self.cam_z = t0 + 5.0, 0.6  # cross shaft of the shift cam
        self.cam_pin = (5.6, t0 + 5.0, 3.0)  # where the shift link meets the lever on the cam's shaft
        self.speedo_bore_r = d("tcase.speedometer_bore") / 2.0
        self.speedo_y = t0 + 8.85
        self.speedo_z = -1.35
        self.tc_rear_bearing = {"bore": 1.70, "od": 3.20, "w": 0.70}
        self.tc_rear_bearing_y = t0 + 9.85
        self.tc_front_bearing = {"bore": 1.70, "od": 3.00, "w": 0.70}
        self.tc_front_bearing_y = t0 + 4.02
        self.tc_needle_y = t0 + 7.35  # the front output shaft's rear bearing, in the cover

        # ---- joints and driveshafts -----------------------------------------------------------
        self.joint_span = d("driveline.joint_span")
        self.cap_d = d("driveline.joint_cap_diameter")
        self.cap_d_large = d("driveline.joint_cap_diameter_large")
        self.yoke_depth = 2.1  # joint centre to the yoke's hub
        self.yoke_base = 0.55
        self.yoke_hub = 1.25
        self.yoke_hub_r = 1.0
        self.rear_joint = Vector((0.0, self.cover_rear + 0.25 + self.yoke_depth, 0.0))
        self.front_joint = Vector((self.lower[0], t0 + 0.2, self.lower[1]))
        # Each shaft ends at its axle's pinion yoke, where the axle model stands in the truck.
        self.rear_axle_joint = truck.local("np435_4spd", truck.rear_pinion_joint())
        self.front_axle_joint = truck.local("np435_4spd", truck.front_pinion_joint())
        self.front_tube_r = d("driveline.front_shaft_tube") / 2.0
        self.rear_tube_r = d("driveline.rear_shaft_tube") / 2.0

        # ---- rear support ---------------------------------------------------------------------
        self.support_y = self.c1 + 3.4  # the mount sits under the adapter housing
        self.pad_z = -2.75  # underside of the adapter's mounting pad
        self.xmember_h = 1.5
        # The crossmember's ends tuck into the frame rails, which open toward the middle of the truck.
        station = truck.place("np435_4spd", (0.0, self.support_y, -3.0)).y
        web = truck.rail_outer(station) - truck.rail_t  # inner face of a rail's web, from the truck's centreline
        # this unit stands to one side of the truck's centreline, so the two rails are not equally far from it
        self.frame_x = (truck.local("np435_4spd", (web, station, 0.0)).x, truck.local("np435_4spd", (-web, station, 0.0)).x)  # left, right
        self.frame_rail_t = truck.rail_t
        self.frame_rail_z = tuple(truck.local("np435_4spd", (web, station, z)).z for z in (truck.rail_bottom(station), truck.rail_top(station)))
        self.xmember_end_z = self.frame_rail_z[0] + self.frame_rail_t + self.xmember_h  # the ends rest on the rails' lower flanges
