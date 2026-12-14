"""Where everything on the front of the 351W sits: the one place these modules share.

Frame (inches): the engine's own. Origin on the crankshaft centreline at the rear face of the block,
+X the car's left, -Y the front, +Z up.

Figures with a row in the reference (``30-accessories-cooling.md``) are read from it. The plain
numbers here are drawing proportions: estimates, not specifications.
"""

import math
import re

from mathutils import Vector

NUMBER = re.compile(r"-?\d+(?:\.\d+)?")


def numbers(spec, dim_id):
    """Every number in a row's value cell, for rows that give a position or two sizes at once."""
    return [float(n) for n in NUMBER.findall(spec.dims[dim_id]["text"])]


class Layout:
    def __init__(self, spec):
        d = spec.dim
        self.spec = spec

        def n(dim_id):
            return numbers(spec, dim_id)

        # ---- neighbours: the engine's own rows
        self.block_front = -d("eng.layout.block_length")
        self.deck = d("eng.deck_height") + d("eng.head_gasket_thickness")
        head_half = d("eng.layout.head_length") / 2.0
        # the heads' middles, from the bore spacing and the bank offset (10-engine.md, "Along the engine")
        self.head_front_rh = -10.78 - head_half
        self.head_front_lh = -9.94 - head_half
        self.damper_seat = -25.2  # crankshaft pulley seat on the damper (10-engine.md)
        self.ring_gear_r = d("eng.flywheel_ring_gear_od") / 2.0

        # ---- water pump, fan, thermostat
        c = "eng.cool.layout."
        self.pump_face = d(c + "pump_face")
        self.hub_face = d(c + "hub_face")
        self.pump_x, self.pump_z = n(c + "pump_shaft")
        self.hub_r = d(c + "hub_diameter") / 2.0
        self.hub_bc = d(c + "hub_circle") / 2.0
        self.hub_pilot_r = d("eng.cool.water_pump.pilot") / 2.0
        self.gasket = 0.03
        self.pump_inlet = Vector(n(c + "pump_inlet"))
        self.pump_inlet_dir = Vector((-0.28, -0.04, -0.96)).normalized()
        self.pump_inlet_r = d("cooling.radiator.outlet") / 2.0
        self.pump_heater = Vector(n(c + "pump_heater_nipple"))
        self.pump_heater_dir = Vector((-0.95, -0.02, 0.31)).normalized()
        self.heater_r = 0.3125
        self.bypass_pump = Vector(n(c + "bypass_pump"))
        self.bypass_intake = Vector(n(c + "bypass_intake"))
        self.bypass_bore = d("eng.cool.bypass_hose.bore")
        # the thermostat housing stands on the manifold's pad, which looks up and forward
        self.outlet_face = Vector(n("eng.intake.layout.water_outlet"))
        self.outlet_lean = d(c + "thermostat_tilt")
        lean = math.radians(self.outlet_lean)
        self.outlet_normal = Vector((0.0, -math.cos(lean), math.sin(lean)))
        self.outlet_neck = Vector(n(c + "outlet_neck"))
        self.outlet_dir = Vector((-0.55, -0.8, 0.22)).normalized()
        self.outlet_r = d("cooling.radiator.inlet") / 2.0
        self.outlet_bolts = d(c + "outlet_bolts")
        self.outlet_tilt = -40.0  # the two ears, turned this far from level: the left one low, clear of the distributor
        self.vacuum_boss = (-2.6, -20.5, 13.3)  # the distributor vacuum valve screws in here (20-induction-ignition.md)
        self.thermostat_r = d(c + "thermostat_diameter") / 2.0
        self.heater_fitting = Vector(n(c + "heater_fitting"))
        self.heater_fitting_root = self.heater_fitting + Vector((0.5, -0.6, -1.25))
        self.heater_fitting_dir = Vector((-0.5, 0.85, 0.12)).normalized()  # back along the manifold, under the air cleaner
        self.fan_r = d(c + "fan_diameter") / 2.0
        self.fan_width = d(c + "fan_blades")
        self.fan_y = self.hub_face - d("eng.cool.fan_clutch.offset")
        self.fan_bc = d("eng.cool.fan_clutch.pattern") / 2.0
        self.clutch_r = d(c + "clutch_diameter") / 2.0
        self.clutch_front = self.hub_face - d("eng.cool.fan_clutch.height")
        self.pulley_web = 0.1
        # pump bolts (x, z, length, seat y). The four long ones go through the timing cover into the block, the
        # rest into the cover only; the seats follow from that, so the long ones stand on tall bosses
        self.pump_flange = 0.42
        into_block, into_cover = self.block_front + 0.77, self.block_front - 0.06
        row = c + "pump_bolts"
        spots = n(row) if row in spec.dims else [-3.75, 4.95, -3.75, 7.25, 3.75, 7.5, 4.1, 6.35, -2.75, 8.6, 3.0, 8.5, -0.6, 8.9]
        lengths = [1.75, 1.75, 4.0, 5.0, 4.0, 4.0, 2.75]
        self.pump_bolts = [(x, z, l, (into_block if l >= 4.0 else into_cover) - l) for x, z, l in zip(spots[0::2], spots[1::2], lengths)]
        self.arm_boss = tuple(n("eng.acc.layout.alternator_arm")[0:2])
        self.idler_bosses = [(0.35, 9.0), (1.95, 8.8)]
        self.idler_boss_y = self.pump_face - 1.9  # ahead of the distributor's vacuum can

        # ---- belt drive
        a = "eng.acc.layout."
        self.line_alt = d(a + "line_alternator")
        self.line_ps = d(a + "line_ps")
        self.line_ac = d(a + "line_ac")
        self.groove_half_angle = math.radians(d(a + "groove_angle") / 2.0)
        self.crank = tuple(n(a + "crank_center"))
        self.crank_r = d("eng.acc.crank_pulley.diameter") / 2.0
        self.pump_r = d(a + "water_pump_pulley") / 2.0
        self.alt = tuple(n(a + "alternator_center"))
        self.alt_pulley_r = d(a + "alternator_pulley") / 2.0
        self.ps = tuple(n(a + "ps_center"))
        self.ps_pulley_r = d("eng.acc.ps_pulley.diameter") / 2.0
        self.comp = tuple(n(a + "compressor_center"))
        self.clutch_pulley_r = d("eng.acc.clutch_pulley.diameter") / 2.0
        self.idler = tuple(n(a + "idler_center"))
        self.idler_r = d(a + "idler_diameter") / 2.0
        self.idler_travel = d(a + "idler_travel")
        self.crank_pulley_bc = 1.5

        # ---- alternator
        dia, length = n(a + "alternator_case")
        self.alt_case_r = dia / 2.0
        self.alt_front = self.line_alt + 1.0
        self.alt_rear = self.alt_front + length
        self.alt_pivot = tuple(n(a + "alternator_pivot"))
        arm = n(a + "alternator_arm")
        self.alt_ear = (arm[2], arm[3])
        self.arm_y = self.pump_face - self.gasket - self.pump_flange  # rear face of the adjusting arm
        self.arm_t = 0.16

        # ---- power steering pump
        dia, length = n(a + "ps_body")
        self.ps_body_r = dia / 2.0 - 0.3
        self.ps_front = self.line_ps + 0.95
        self.ps_rear = self.ps_front + length
        self.ps_plate = 0.16
        self.ps_hanger_x = (8.2, 9.7, 11.2)  # where the pump's plate bolts to the lip of the compressor's bracket

        # ---- compressor (York): its own rows give sizes from the base and the middle of the mounting holes
        self.comp_mid = d(a + "compressor_mid")
        self.comp_base = self.comp[1] - d(a + "compressor_shaft_height")
        self.comp_h = d(a + "compressor_height")
        self.comp_w = d(a + "compressor_width")
        self.comp_tip = -d(a + "compressor_shaft_tip")  # from the middle of the holes, forward
        self.comp_rear = self.comp_tip + d(a + "compressor_length")
        self.comp_shaft_h = d(a + "compressor_shaft_height")
        holes = n(a + "compressor_holes")
        self.comp_hole_y, self.comp_hole_x = holes[0] / 2.0, holes[1] / 2.0
        self.comp_side_low = self.comp_shaft_h - d(a + "compressor_side_low")
        self.comp_side_up = n(a + "compressor_side_holes")[1]
        self.comp_port_x = d(a + "compressor_ports")
        coil = n(a + "coil_holes")
        self.coil_x, self.coil_z = coil[0] / 2.0, coil[1] / 2.0
        self.coil_face = -2.667  # 1.463 in behind the shaft's tip
        self.comp_bore = d("eng.acc.compressor.bore")
        self.comp_throw = d("eng.acc.compressor.stroke_210") / 2.0
        self.comp_rod = d(a + "compressor_rod")
        self.comp_cyl = d(a + "compressor_bores") / 2.0
        self.clutch_front_y = self.comp_mid + self.coil_face - d(a + "clutch_length")
        self.clutch_gap = d(a + "clutch_gap")
        # service valves: which way each hose neck points (toward the hose)
        self.valve_h = 9.46
        self.valve_reach = 1.5
        self.valve_suction_dir = Vector((0.5, 0.82, -0.28)).normalized()  # both a little down, clear of the hood
        self.valve_discharge_dir = Vector((0.6, -0.72, -0.34)).normalized()

        # ---- compressor bracket, on the front of the left head
        self.bracket_top = d(a + "bracket_plate")
        self.bracket_t = 0.5
        self.bracket_studs = [(9.2, 5.9), (5.3, 9.0), (5.4, 11.3)]
        self.bracket_flange = 0.46
        self.dipstick = (7.5, self.block_front + 0.1)  # the engine's dipstick tube comes up through the shelf here: x, y
        self.brace_x = self.comp[0] + self.comp_w / 2.0
        self.brace_t = 0.16

        # ---- idler bracket
        self.idler_plate = self.line_ac + 0.72  # front face of the fixed plate
        self.idler_arm_t = 0.14

        # ---- starter
        self.starter = tuple(n(a + "starter_axis"))
        dia, length = n(a + "starter_body")
        self.starter_r = dia / 2.0
        self.starter_len = length
        self.starter_register_r = d(a + "starter_register") / 2.0 - 0.02

    # ---- the compressor's own frame (x from the shaft, y from the middle of the holes, z from the base)

    def on_comp(self, x=0.0, y=0.0, z=0.0):
        return Vector((self.comp[0] + x, self.comp_mid + y, self.comp_base + z))

    # ---- where other models' hoses meet these parts: (point, direction the neck points, neck radius)

    def port(self, name):
        if name == "pump_inlet":
            return self.pump_inlet, self.pump_inlet_dir, self.pump_inlet_r
        if name == "pump_heater":
            return self.pump_heater, self.pump_heater_dir, self.heater_r
        if name == "outlet":
            return self.outlet_neck, self.outlet_dir, self.outlet_r
        if name == "heater_fitting":
            return self.heater_fitting, self.heater_fitting_dir, self.heater_r
        side, aim = {"suction": (-1.0, self.valve_suction_dir), "discharge": (1.0, self.valve_discharge_dir)}[name]
        return self.on_comp(side * self.comp_port_x, 0.0, self.valve_h) + aim * self.valve_reach, aim, 0.3
