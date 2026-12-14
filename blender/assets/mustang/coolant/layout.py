"""Where everything in the cooling and air conditioning model sits: the one place its modules share.

Frame (inches): the car's. X = 0 on the centreline with +X the car's left, Y = 0 at the front wheels
with +Y to the rear, Z = 0 on the ground.

Figures with a row in the reference (``30-accessories-cooling.md``) are read from it, and the hose
runs follow its Hoses table. The plain numbers here are drawing proportions: estimates.
"""

from mathutils import Vector

from ... import vehicle_layout
from ..accessories.layout import Layout as Engine
from ..accessories.layout import numbers

ENGINE = "351w_accessories"
BACK = Vector((0.0, 1.0, 0.0))
AHEAD = Vector((0.0, -1.0, 0.0))


class Layout:
    def __init__(self, spec):
        d = spec.dim
        self.spec = spec
        self.car = vehicle_layout(spec)
        self.engine = Engine(spec)

        def n(dim_id):
            return numbers(spec, dim_id)

        # ---- radiator
        c = "cooling.layout."
        self.core_x = d("cooling.radiator.core_width") / 2.0
        self.core_y1 = d(c + "core_rear")
        self.core_y0 = self.core_y1 - d("cooling.radiator.core_thickness")
        self.core_z0 = d(c + "core_bottom")
        self.core_z1 = self.core_z0 + d("cooling.radiator.core_height")
        self.tank_h = d(c + "tank_height")
        mid, half = (self.core_y0 + self.core_y1) / 2.0, d(c + "tank_depth") / 2.0
        self.tank_y0, self.tank_y1 = mid - half, mid + half
        self.top, self.bottom = self.core_z1 + self.tank_h, self.core_z0 - self.tank_h
        self.strap_x = self.core_x + 0.6  # side straps, outer edge
        self.inlet, self.inlet_r = Vector(n(c + "inlet")), d("cooling.radiator.inlet") / 2.0
        self.outlet, self.outlet_r = Vector(n(c + "outlet")), d("cooling.radiator.outlet") / 2.0
        self.cap, self.drain = Vector(n(c + "cap")), Vector(n(c + "drain"))
        self.support_y = -24.0  # the body's radiator support: its middle
        self.support_top = 31.0  # and its top bar, Z
        self.saddle_x, self.lower_x = 11.0, 5.5  # upper and lower saddles, each side
        self.shroud_d, self.fan_x, self.fan_z = n(c + "shroud_opening")
        self.shroud_y1 = self.core_y1 + d(c + "shroud_depth")

        # ---- heater
        self.tube_feed, self.tube_return = Vector(n(c + "heater_tube_upper")), Vector(n(c + "heater_tube_lower"))
        self.tube_end = 0.9  # the heater core's tubes stand this far out of the firewall
        self.heater_r = self.engine.heater_r
        self.valve = Vector(n(c + "heater_valve"))
        self.valve_half = 1.1  # the valve's middle to each hose end
        self.heater_core = n(c + "heater_core")

        # ---- air conditioning, in front
        a = "ac.layout."
        self.cond_w, self.cond_h, self.cond_t = n(a + "condenser")
        self.cond_y1, self.cond_z0 = n(a + "condenser_rear")
        self.cond_in, self.cond_out = Vector(n(a + "condenser_inlet")), Vector(n(a + "condenser_outlet"))
        self.cond_dir = Vector((1.0, 1.0, 0.0)).normalized()
        self.grommet = Vector(n(a + "grommet"))
        self.drier_d, self.drier_h = n(a + "drier")
        self.drier = Vector(n(a + "drier_position"))
        self.drier_port = self.drier.z + self.drier_h - 0.4

        # ---- air conditioning, at the firewall
        self.firewall = d("body.dash_front")
        self.seal = Vector(n(a + "firewall_seal"))
        self.seal_w, self.seal_h = n(a + "seal_plate")
        self.tail_y = self.firewall - 0.95  # where the evaporator's tubes end, ahead of the firewall
        self.suction_end = Vector((self.seal.x - 0.7, self.tail_y, self.seal.z - 0.05))
        self.liquid_end = Vector((self.seal.x + 0.7, self.tail_y, self.seal.z - 0.4))
        self.case_low, self.case_high = Vector(n(a + "case_low")), Vector(n(a + "case_high"))
        self.case_split = 22.5
        self.case_shallow = 25.0  # rear of the heater core's end of the case
        self.case_step_x = -10.0
        self.evap_w, self.evap_h, self.evap_t = n(a + "evaporator")
        self.blower = Vector(n(a + "blower_motor"))
        self.wheel_d, self.wheel_w = n(a + "blower_wheel")
        self.resistor = Vector(n(a + "blower_resistor"))
        self.washer_r = d(a + "washer") / 2.0
        self.case_studs = [(-6.5, 28.4), (-20.4, 24.6), (-6.5, 22.0)]  # x, z; the first two carry the washers
        self.vac_tank = Vector(n(a + "vacuum_tank"))
        self.vac_tank_r, self.vac_tank_half = 1.75, 1.8

        # ---- hose sizes (outside radius)
        self.upper_r, self.lower_r, self.heat_r = 0.95, 1.1, 0.475
        self.suction_r, self.discharge_r, self.liquid_r, self.tube_r = 0.55, 0.45, 0.3, 0.25
        self.suction_tube, self.discharge_tube, self.liquid_tube = 0.31, 0.26, 0.2

    # ---- the engine's things, in the car

    def eng(self, x, y, z):
        """A point given in the engine's frame."""
        return self.car.place(ENGINE, (x, y, z))

    def port(self, name):
        """(point, direction the neck points, neck radius) of an engine fitting."""
        p, d, r = self.engine.port(name)
        return self.eng(*p), self.car.direction(ENGINE, d).normalized(), r
