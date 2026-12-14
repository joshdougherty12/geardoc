"""Where everything on the 300 six sits: the one place the engine's builder modules share.

Frame (inches): origin on the crankshaft centreline at the rear face of the
block. +X is the engine's left (driver's) side, -Y points to the front of the
truck, +Z is up. The camshaft, pushrods, distributor, fuel pump, oil filter and
spark plugs are on the left; the manifolds, carburetor, alternator and starter
are on the right.

Every figure with a row in docs/VEHICLE_SPEC.md is read from there
(``spec.dim``). Rows rated U in the "Layout the model is built on" table are
estimates. Anything defined here as a plain number is a drawing proportion and
is an estimate too; nothing in this file is a specification.

The engine is drawn with No. 1 at top dead centre on its firing stroke.
"""

import math

from mathutils import Vector

FIRING_ORDER = (1, 5, 3, 6, 2, 4)


def _unit(angle_from_up_deg):
    """Unit vector in the X-Z plane, ``angle`` measured from +Z toward +X."""
    a = math.radians(angle_from_up_deg)
    return (math.sin(a), math.cos(a))


class Layout:
    def __init__(self, spec):
        d = spec.dim
        self.spec = spec

        # ---- published -----------------------------------------------------
        self.bore = d("eng.bore")
        self.stroke = d("eng.stroke")
        self.spacing = d("eng.bore_spacing")
        self.deck = d("eng.deck_height")
        self.rod_len = d("eng.rod_length")
        self.comp_h = d("eng.piston_compression_height")
        self.main_d = d("eng.main_journal")
        self.rodj_d = d("eng.rod_journal")
        self.cam_d = d("eng.cam_journal")
        self.pin_d = d("eng.piston_pin_diameter")
        self.pin_len = d("eng.piston_pin_length")
        self.tappet_d = d("eng.tappet_diameter")
        self.stem_d = d("eng.valve_stem")
        self.int_head_d = d("eng.intake_valve_head")
        self.exh_head_d = d("eng.exhaust_valve_head")
        self.valve_len = d("eng.valve_length")
        self.pushrod_len = d("eng.pushrod_length")
        self.pushrod_d = d("eng.pushrod_diameter")
        self.block_len = d("eng.block_length")
        self.gasket_bore = d("eng.head_gasket_bore")
        self.gasket_t = d("eng.head_gasket_thickness")
        self.ring_gear_od = d("eng.flywheel_ring_gear_od")
        self.ring_teeth = int(d("eng.flywheel_teeth"))
        self.fw_bolt_circle = d("eng.flywheel_bolt_circle")
        self.fw_face_offset = d("eng.flywheel_face_offset")
        self.pp_bolt_circle = d("eng.pressure_plate_bolt_circle")
        self.cam_teeth = int(d("eng.cam_gear_teeth"))
        self.crank_teeth = int(d("eng.crank_gear_teeth"))

        # ---- layout rows (scaled from drawings, or estimated) ----------------
        end = d("eng.layout.end_bore_offset")
        cam_dist = d("eng.layout.cam_centre_distance")
        cam_angle = math.radians(d("eng.layout.cam_angle"))
        self.bolt_row = d("eng.layout.head_bolt_row_spacing") / 2.0
        self.head_left = d("eng.layout.head_width_left")
        self.head_right = -d("eng.layout.head_width_right")
        self.head_h = d("eng.layout.head_height")
        self.valve_x = -d("eng.layout.valve_offset")
        self.valve_pair = d("eng.layout.valve_pair_spacing")
        self.cover_h = d("eng.layout.valve_cover_height")
        self.rail_z = d("eng.layout.pan_rail_height")
        self.sump_depth = d("eng.layout.sump_depth")
        self.pan_front_depth = d("eng.layout.pan_front_depth")
        self.dist_tilt = d("eng.layout.distributor_tilt")
        self.flange_y = d("eng.layout.crank_flange_offset")
        self.pilot_d = d("trans.pilot_diameter")  # the transmission input shaft's pilot, which the pilot bearing has to fit

        # ---- along the engine ------------------------------------------------
        self.rear = 0.0
        self.front = -self.block_len
        self.mid_y = self.front / 2.0
        # cyl_y[1] .. cyl_y[6]; index 0 unused so that cylinder numbers read naturally
        self.cyl_y = [None] + [-(end + (6 - n) * self.spacing) for n in range(1, 7)]
        half = self.spacing / 2.0
        # main_y[1] .. main_y[7]: one at each end and one between each pair of cylinders
        self.main_y = [None, self.cyl_y[1] - half] + [self.cyl_y[n] + half for n in range(1, 7)]
        self.main_w = [None, 1.10, 1.10, 1.10, 1.10, 1.10, 1.10, 1.30]
        self.rod_w = 1.20  # big-end width
        self.rodj_w = 1.24  # journal width between the cheeks

        # ---- crank and pistons -------------------------------------------------
        self.throw = self.stroke / 2.0
        # Crank angle of each throw, measured clockwise from straight up seen
        # from the front (toward +X). No. 1 and No. 6 are up.
        self.throw_deg = [None] + [0.0] * 6
        for position, cylinder in enumerate(FIRING_ORDER):
            self.throw_deg[cylinder] = (-120.0 * position) % 360.0
        # Degrees of crank rotation since each cylinder's own firing TDC.
        self.since_firing = [None] + [0.0] * 6
        for position, cylinder in enumerate(FIRING_ORDER):
            self.since_firing[cylinder] = (-120.0 * position) % 720.0

        # ---- camshaft and valve train -----------------------------------------
        self.cam_x = cam_dist * math.cos(cam_angle)
        self.cam_z = cam_dist * math.sin(cam_angle)
        self.cam_base_r = 0.70  # lobe base circle
        self.cam_lift = 0.25  # lobe lift
        self.cam_half_duration = 65.0  # cam degrees each side of the lobe centre
        self.pushrod_lean = 6.5  # degrees inward from vertical, tappet and pushrod on one axis
        ux, uz = _unit(-self.pushrod_lean)
        self.push_axis = Vector((ux, 0.0, uz))
        self.tappet_len = 2.00
        self.tappet_seat = 1.55  # tappet foot to the pushrod seat inside it
        # Valve positions: exhaust ahead of intake in every cylinder (E-I-E-I ...).
        self.exh_y = [None] + [self.cyl_y[n] - self.valve_pair / 2.0 for n in range(1, 7)]
        self.int_y = [None] + [self.cyl_y[n] + self.valve_pair / 2.0 for n in range(1, 7)]
        # valves 1..12 from the front: (y, kind, cylinder)
        self.valves = [None]
        for n in range(1, 7):
            self.valves.append((self.exh_y[n], "exhaust", n))
            self.valves.append((self.int_y[n], "intake", n))

        # ---- head -----------------------------------------------------------------
        self.head_z0 = self.deck + self.gasket_t
        self.head_top = self.head_z0 + self.head_h  # valve cover rail
        self.head_ledge = self.head_top - 0.72  # manifold-side shoulder the outer bolt row sits on
        self.cover_x0 = -1.66  # valve cover footprint (the manifold-side bolt row is outside it)
        self.cover_x1 = self.head_left - 0.16
        self.chamber_depth = 0.55
        self.valve_seat_z = self.head_z0 + 0.50  # underside of a closed valve
        self.valve_tip_z = self.valve_seat_z + self.valve_len
        self.spring_h = {"intake": 1.64, "exhaust": 1.47}  # installed heights, inside the published ranges
        self.retainer_z = self.valve_tip_z - 0.30  # underside of the retainer
        self.spring_seat_z = self.retainer_z - self.spring_h["intake"]
        self.fulcrum_x = 0.90
        cup = self.pushrod_point(self.cam_base_r + self.tappet_seat + self.pushrod_len, 0.0)
        self.cup_x, self.cup_z = cup.x, cup.z
        self.rocker_ratio = (self.fulcrum_x - self.valve_x) / (self.cup_x - self.fulcrum_x)
        self.fulcrum_z = self.valve_tip_z + 0.42  # pivot axis of the fulcrum
        self.fulcrum_stem = 0.50  # the fulcrum's stem reaches this far below the pivot, onto the guide
        self.guide_t = 0.06
        self.pedestal_top = self.fulcrum_z - self.fulcrum_stem - self.guide_t
        self.valve_arm = self.fulcrum_x - self.valve_x
        self.pushrod_arm = self.cup_x - self.fulcrum_x
        self.port_z = self.head_z0 + 1.80  # port centres on the manifold face
        self.plug_z = self.head_z0 + 1.05  # spark plug seat on the left face
        self.head_bolt_y = [self.main_y[k] for k in range(1, 8)]  # at the cylinder boundaries and the two ends
        # Spark plugs enter from the left face, pointing down into the flat side of each chamber.
        self.chamber_flat_x = 1.25
        plug_in = Vector((self.chamber_flat_x - 0.10 - self.head_left, 0.0, (self.head_z0 + 0.35) - self.plug_z)).normalized()
        self.plug_out = -plug_in  # the way a plug unscrews
        self.plug_seat_depth = 0.30
        self.thermostat = Vector((0.55, self.front, self.head_z0 + 2.30))  # water outlet on the front face of the head
        self.thermostat_bolt_dx = 1.45
        self.oil_cap_y = self.front + 3.6  # 1986 figures put the filler cap toward the front, the PCV valve toward the rear
        self.pcv_y = self.rear - 4.0
        self.lifting_eye_y = [self.front + 4.19, self.front + 22.2]
        self.cam_bearing_y = [self.front + 0.75, self.main_y[3], self.main_y[5], self.rear - 0.85]
        self.cover_y0 = self.front + 0.20  # valve cover footprint along the engine
        self.cover_y1 = self.rear - 0.20
        self.cover_base = self.head_top + 0.06  # top of the valve cover gasket
        self.cover_top = self.cover_base + self.cover_h

        # ---- block cross-section --------------------------------------------------
        self.block_left_top = self.head_left  # deck edge, pushrod side
        self.block_right_top = self.head_right  # deck edge, manifold side
        self.cover_face_x = 4.25  # pushrod cover seat
        self.chamber_z0 = 5.30  # pushrod chamber opening, bottom and top
        self.chamber_z1 = 9.05
        self.chamber_y0 = self.front + 1.15  # clear of the first and last tappets
        self.chamber_y1 = self.rear - 1.15
        self.case_half = 4.55  # pan rail, outer half width
        self.case_inner = 3.85  # crankcase, inner half width
        self.rail_w = self.case_half - self.case_inner

        # ---- along the left side -----------------------------------------------------
        self.fuel_pump_y = self.main_y[2]  # camshaft eccentric between No. 1 and No. 2
        self.mount_y = self.main_y[3]  # front mount pads, both sides
        self.filter_y = self.cyl_y[5]
        self.dipstick_y = self.cyl_y[4] + 1.2

        # ---- distributor, oil pump -------------------------------------------------
        self.dist_y = self.main_y[4]  # between No. 3 and No. 4
        dx, dz = _unit(self.dist_tilt)
        self.dist_axis = Vector((dx, 0.0, dz))
        gear_offset = 1.36  # camshaft centre to distributor axis (the two helical gears in mesh)
        self.dist_on_cam = Vector((self.cam_x + gear_offset * dz, self.dist_y, self.cam_z - gear_offset * dx))
        self.dist_seat = self.dist_on_cam + self.dist_axis * 1.85  # machined boss the housing sits on
        self.dist_clamp_bolt = self.dist_seat + Vector((0.0, 1.02, 0.0))  # hold-down bolt hole, in a lug behind the boss
        self.pump_drive = self.dist_on_cam - self.dist_axis * ((self.dist_on_cam.z + 0.35) / dz)  # on the axis, just under the block
        self.dist_gear_r = 0.50  # distributor gear; with the camshaft's drive gear it makes up gear_offset
        self.cam_drive_gear_r = gear_offset - self.dist_gear_r
        # Oil pump: a foot bolted up against the No. 4 main web beside the cap, a neck down the
        # distributor axis and the pump itself low in the sump, clear of the crank's swing.
        self.pump_neck_r = 0.40
        self.pump_bolt_x, self.pump_bolt_dy = 3.66, 0.82
        self.pump_body_t0, self.pump_body_t1 = 3.75, 5.05  # along the axis below pump_drive
        self.pump_body_r = 1.08
        self.pickup_brace_main = 5  # the inlet tube is braced to this main cap's left bolt

        # ---- front of the engine ------------------------------------------------------
        self.thrust_plate_t = 0.20
        self.gear_y0 = self.front - 0.22  # rear face of the timing gears
        self.gear_w = 0.80
        self.crank_gear_r = cam_dist / 3.0  # pitch radii in the 1:2 ratio
        self.cam_gear_r = cam_dist * 2.0 / 3.0
        self.cover_front = self.front - 1.40  # front wall of the timing cover
        self.cam_gear_hub_r = 1.05
        # Thrust plate screws: reached through the two openings in the camshaft gear.
        self.thrust_screw_r = (self.cam_gear_r - 0.42 + self.cam_gear_hub_r) / 2.0
        self.thrust_screws = [(self.cam_x + self.thrust_screw_r, self.cam_z), (self.cam_x - self.thrust_screw_r, self.cam_z)]
        self.snout_end = self.flange_y - d("eng.crank_length")  # the crankshaft's published overall length
        self.damper_y0 = self.front - 1.67  # rear face of the damper ring
        self.damper_r = 3.20
        self.wp_x, self.wp_z = -0.60, 8.05  # water pump shaft
        self.wp_pad_r = 1.85
        self.wp_bolts = [(1.15, 1.15), (-1.15, 1.15), (-1.15, -1.15), (1.15, -1.15)]  # from the shaft, (x, z)
        self.wp_face_y = self.front - 0.50  # front of the pump's mounting flange
        self.belt_a = self.damper_y0 - 1.40  # alternator and water pump belt, in the damper's own groove
        self.belt_b = self.belt_a - 0.65  # power steering belt, on the add-on pulley
        self.wp_hub_y = self.belt_a + 0.65  # front face of the water pump hub
        self.wp_hub_bc = 1.08  # pulley bolt circle radius
        self.wp_clutch_seat_y = self.wp_hub_y - 0.12  # shoulder the fan clutch nut tightens against
        self.fan_y = self.wp_hub_y - 2.60
        self.fan_r = d("eng.fan_diameter") / 2.0
        self.crank_pulley_r = 3.05
        self.wp_pulley_r = 2.90
        self.alt_x, self.alt_z, self.alt_r = -7.70, 3.10, 2.70  # alternator, low on the right at the front
        self.alt_pulley_r = 1.25
        self.ps_x, self.ps_z = 7.45, 8.20  # power steering pump: left front, outside the timing gear housing, below the spark plugs
        self.ps_pulley_r = 2.80
        # Oil pan: shallow under the front of the engine, sump from the middle back.
        self.pan_wall = 3.92  # outer half width of the pan below the rail
        self.pan_y0 = self.front - 0.28  # outside of the front wall, under the timing cover
        self.pan_y1 = self.rear - 0.47  # outside of the rear wall, under the rear main cap
        # Front of the deep section: just ahead of the oil pump, and a steep wall, because in the truck
        # the right axle arm's pivot bracket stands directly in front of the sump.
        self.sump_y0 = self.mid_y - 1.02
        self.sump_run = 0.7  # how far the front wall leans forward from there up to the shallow section
        self.pan_seal_t = 0.10
        self.pan_arch_deg = (245.0, 270.0, 295.0)  # the three front screws, round the cover's lower arc
        self.pan_arch_y = self.front - 0.56
        self.rear_cap_r = 2.55
        self.drain_plug = (self.pan_wall + 0.02, self.rear - 5.5, -self.sump_depth + 0.95)
        self.pickup_screen = (0.9, self.mid_y + 3.0, -self.sump_depth + 0.70)
        self.pickup_brace_z = -1.62  # top of the brace eye, on the main cap bolt's stud
        self.filter_face = Vector((5.05, self.filter_y, 1.45))
        self.filter_out = (Vector((5.05, 0.0, 1.45)) - Vector((3.6, 0.0, 1.75))).normalized()

        # ---- rear ------------------------------------------------------------------------
        self.plate_t = 0.075
        self.fw_y0 = self.flange_y  # flywheel face against the crankshaft
        self.fw_y1 = self.flange_y + self.fw_face_offset  # friction face
        self.starter_r = self.ring_gear_od / 2.0 + 0.55
        sx, sz = _unit(-112.0)
        self.starter_x, self.starter_z = self.starter_r * sx, self.starter_r * sz
        self.loom = Vector((13.2, -18.6, 11.6))  # on the left of the engine: where the chassis harness takes over the ignition wires

        # ---- manifolds ---------------------------------------------------------------------
        self.manifold_face = self.head_right
        s = self.spacing
        # Manifold-to-head fasteners, positions 1-13 as numbered in the spec's sequence:
        # 1-7 the upper row rear to front, 8-13 the lower row rear to front.
        self.manifold_upper_y = [self.mid_y + off for off in (13.30, 2 * s, s, 0.0, -s, -2 * s, -13.30)]
        self.manifold_lower_y = [self.mid_y + off for off in (2.5 * s, 1.5 * s, 0.5 * s, -0.5 * s, -1.5 * s, -2.5 * s)]
        self.manifold_upper_z = self.port_z + 0.72
        self.manifold_lower_z = self.port_z - 1.10
        self.manifold_nuts = (1, 5, 7)  # nuts on studs, as the 1980 drawing marks them
        self.manifold_pad_t = 0.40  # port flange thickness; the intake's sit on a gasket
        self.manifold_gasket_t = 0.03
        self.manifold_bolt_x = self.head_right - self.manifold_pad_t - self.manifold_gasket_t  # where the washers bear
        self.intake_log = (self.head_right - 2.65, self.port_z + 1.55, 1.00)  # x, z, radius
        self.exhaust_log = (self.head_right - 1.95, self.port_z - 1.95, 1.05)
        self.carb_x, self.carb_y = self.head_right - 3.15, self.mid_y  # carburetor bore axis
        self.carb_flange_z = self.port_z + 2.55  # top of the intake manifold's carburetor pad
        self.carb_stud_dy = 75.0 / 25.4 / 2.0  # half the stud spacing
        self.carb_stack_h = 0.81  # gasket, spacer, gasket
        self.carb_base = (self.carb_x, self.carb_y, self.carb_flange_z + self.carb_stack_h)  # underside of the throttle body
        self.pcv_port = Vector((self.head_right - 1.75, self.mid_y + 3.6, self.port_z + 1.95))  # hose nipple on the intake manifold

    # ------------------------------------------------------------------ helpers

    def throw_xz(self, cylinder):
        sx, sz = _unit(self.throw_deg[cylinder])
        return self.throw * sx, self.throw * sz

    def pin_z(self, cylinder):
        """Height of the piston pin with the crank where the model draws it."""
        tx, tz = self.throw_xz(cylinder)
        return tz + math.sqrt(self.rod_len ** 2 - tx ** 2)

    def rod_angle(self, cylinder):
        """Rod lean in degrees from vertical; positive leans the big end toward +X."""
        tx, _tz = self.throw_xz(cylinder)
        return math.degrees(math.asin(tx / self.rod_len))

    def pushrod_point(self, distance, y):
        """Point on a tappet/pushrod axis, ``distance`` from the camshaft centre."""
        return Vector((self.cam_x, y, self.cam_z)) + self.push_axis * distance

    def plug_seat(self, cylinder):
        """Where a spark plug's seat is: the bottom of its counterbore in the head."""
        mouth = Vector((self.head_left, self.cyl_y[cylinder], self.plug_z))
        return mouth - self.plug_out * self.plug_seat_depth

    def pump_axis(self, t):
        """Point on the distributor / oil pump axis, ``t`` inches below ``pump_drive``."""
        return self.pump_drive - self.dist_axis * t

    def lobe_phase(self, kind, cylinder):
        """Cam degrees still to turn before this valve's lobe centre reaches its tappet."""
        centre = 250.0 if kind == "exhaust" else 470.0  # crank degrees after firing TDC
        delta = (centre - self.since_firing[cylinder]) / 2.0
        while delta > 180.0:
            delta -= 360.0
        while delta < -180.0:
            delta += 360.0
        return delta

    def tappet_lift(self, kind, cylinder):
        phase = abs(self.lobe_phase(kind, cylinder))
        if phase >= self.cam_half_duration:
            return 0.0
        return self.cam_lift * math.cos(math.radians(90.0 * phase / self.cam_half_duration)) ** 2

    def valve_lift(self, kind, cylinder):
        return self.tappet_lift(kind, cylinder) * self.rocker_ratio


# Fasteners whose thread the reference does not publish still have to be drawn
# at some size to be seen and picked. These are the sizes the model draws; the
# app shows "Not published" for them because it reads the reference, not this.
DRAWN = {
    "head_bolt": ("1/2", 3.90),
    "main_bolt": ("1/2", 3.25),
    "rod_nut": "3/8",
    "flywheel_bolt": ("7/16", 1.0),
    "rocker_bolt": ("5/16", 1.75),
    "manifold_stud_nut": "3/8",
    "pickup_nut": "3/8",
    "mount_stud_nut": "7/16",
    "pump_bolt": ("5/16", 1.0),
    "wp_pulley_bolt": ("5/16", 0.625),
    "pushrod_cover_screw": ("1/4", 0.75),
    "plug_hex": 0.8125,
    "throttle_body_screw": "10",
    "dashpot_nut": "3/8",
    "air_cleaner_stud": "1/4",
    "exhaust_flange_stud": "7/16",
}
