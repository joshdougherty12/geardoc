"""Where the induction and ignition sit, in the engine's frame (inches): +X the car's left, front -Y, +Z up.

Bank frame, as in the engine's builder: ``u`` up along a bore from the crankshaft, ``v`` sideways
toward the valley. The heads' ports, plugs and pads are the engine section's rows.
"""

import math

from mathutils import Matrix, Vector

from ..carburetor.layout import Layout as Carburetor
from ..carburetor.layout import numbers

C45 = math.sqrt(0.5)
SIDES = ("rh", "lh")
TOWERS = {1: 72.0, 3: 117.0, 7: 162.0, 2: 207.0, 6: 252.0, 5: 297.0, 4: 342.0, 8: 27.0}


def sign(side):
    return -1.0 if side == "rh" else 1.0


class Layout:
    def __init__(self, spec):
        self.spec = spec
        d = spec.dim
        lay = lambda key: d(f"eng.layout.{key}")
        n = lambda key: numbers(spec, f"eng.{key}")
        self.carb = Carburetor(spec)

        # ---- the heads
        ahead = 3.79 if "eng.layout.throw_4_ahead" not in spec.dims else lay("throw_4_ahead")
        spacing = d("eng.bore_spacing")
        self.bore_y = {}
        for k in range(1, 5):
            y = -ahead - spacing * (4 - k)
            self.bore_y[k] = y - lay("right_bore_ahead")
            self.bore_y[k + 4] = y + lay("left_bore_behind")
        self.head_y = {"rh": sum(self.bore_y[k] for k in (1, 2, 3, 4)) / 4.0, "lh": sum(self.bore_y[k] for k in (5, 6, 7, 8)) / 4.0}
        self.head_half = lay("head_length") / 2.0
        self.head_in, self.head_out = lay("head_inner_v"), -lay("head_outer_v")
        self.head_u0 = d("eng.deck_height") + d("eng.head_gasket_thickness")
        self.head_u1 = self.head_u0 + lay("head_height")
        self.in_w, self.in_h, self.in_u = lay("intake_port_width"), lay("intake_port_height"), lay("intake_port_u")
        self.ex_w, self.ex_h, self.ex_u = lay("exhaust_port_width"), lay("exhaust_port_height"), lay("exhaust_port_u")
        self.in_y = {c: self.bore_y[c] + (-1.0 if c <= 4 else 1.0) * lay("intake_port_offset") * (1.0 if c <= 4 else -1.0) for c in range(1, 9)}
        rows = n("intake.layout.ports")
        self.in_y = dict(zip(range(1, 9), rows))
        self.ex_y = {}
        for c in range(1, 9):
            self.ex_y[c] = self.bore_y[c] + (1.0 if c <= 4 else -1.0) * lay("exhaust_valve_offset")
        self.plug_y = {c: self.bore_y[c] + (-1.0 if c <= 4 else 1.0) * lay("spark_plug_offset") for c in range(1, 9)}
        self.plug_u, self.plug_v, self.plug_lean = lay("spark_plug_seat_u"), lay("spark_plug_seat_v"), lay("spark_plug_angle")

        # ---- intake manifold
        self.gasket_t = 0.06
        self.face_v = self.head_in + self.gasket_t
        self.flange_t = n("intake.layout.flange")[0]
        self.top_v = self.face_v + self.flange_t  # where the bolt heads sit
        self.bolts = {"rh": n("intake.layout.bolts_rh"), "lh": n("intake.layout.bolts_lh")}
        self.bolt_u = [10.0, 12.6, 11.3, 11.3, 11.3, 11.3, 12.6, 10.0]
        if len(self.bolts["lh"]) == 8:
            self.bolt_u_lh = list(self.bolt_u)
            # on the left the second bolt from the front, and the seventh, are the ones above a port
        self.rail_z = lay("valley_rail_z")
        self.notch_r = d("eng.intake.layout.distributor_notch")
        self.water = Vector(n("intake.layout.water_outlet"))
        self.water_tilt = d("eng.cool.layout.thermostat_tilt")
        self.water_normal = Vector((0.0, -math.cos(math.radians(self.water_tilt)), math.sin(math.radians(self.water_tilt))))
        self.water_bolts = d("eng.cool.layout.outlet_bolts")
        self.water_ears = -40.0  # the thermostat housing's two ears, turned this far from level
        self.thermostat_r = d("eng.cool.layout.thermostat_diameter") / 2.0
        self.bypass = Vector(n("cool.layout.bypass_intake"))
        self.bypass_r = d("eng.cool.bypass_hose.bore") / 2.0
        self.heater_root = Vector(n("cool.layout.heater_fitting")) + Vector((0.5, -0.6, -1.25))
        self.sender = Vector(n("intake.layout.temp_sender"))
        self.vacuum_fitting = Vector(n("intake.layout.vacuum_fitting"))
        self.pcv_nipple = Vector(n("intake.layout.pcv_nipple"))
        self.pad_size = n("intake.layout.pad_size")
        self.spacer_t = d("eng.intake.spec.spacer")
        self.carb_gasket = d("eng.intake.layout.gasket")

        # ---- distributor: heights are along its own axis from its seat on the block
        self.tilt = lay("distributor_tilt")
        a = math.radians(self.tilt)
        self.axis = Vector((-math.sin(a), 0.0, math.cos(a)))
        seat_z = lay("distributor_seat")
        self.seat = Vector((lay("distributor_x") - (seat_z - lay("cam_centre_distance")) * math.tan(a), -lay("distributor_ahead"), seat_z))
        g = n("ign.layout.gear")
        self.gear, self.gear_r = (g[0], g[1]), g[2] / 2.0
        self.shaft_tip = d("eng.ign.layout.shaft_tip")
        self.neck_len, neck_d = n("ign.layout.neck")
        self.neck_r = neck_d / 2.0
        b0, b1, bd = n("ign.layout.bowl")
        self.bowl, self.bowl_r = (b0, b1), bd / 2.0
        self.weight_z, self.weight_r = n("ign.layout.weights")
        self.plate_fixed, self.plate_moving = n("ign.layout.plates")
        c0, c1, cd, self.cam_lift = n("ign.layout.cam")
        self.cam, self.cam_r = (c0, c1), cd / 2.0
        self.arm_block, self.arm_contact = n("ign.layout.breaker_arm")
        r0, r1, self.rotor_r = n("ign.layout.rotor")
        self.rotor = (r0, r1)
        self.cap_base, self.cap_crown, self.cap_top, cd = n("ign.layout.cap")
        self.cap_r = cd / 2.0
        self.tower_r = d("eng.ign.layout.towers")
        self.rest = d("eng.ign.layout.no_1")
        self.can_z, self.can_out, cd, self.can_len = n("ign.layout.vacuum_can")
        self.can_r, self.can_deg = cd / 2.0, 280.0
        cx, cy, cz, cd, self.coil_len = n("ign.layout.coil")
        self.coil, self.coil_r = Vector((cx, cy, cz)), cd / 2.0
        self.lead_r = d("eng.ign.layout.lead_diameter") / 2.0
        self.comb = Vector(n("ign.layout.bracket"))

        # ---- exhaust
        self.ex_bolt, self.ex_drop = n("exh.layout.bolts")
        self.ex_flange = d("eng.exh.layout.flange")
        lx, lz, ld = n("exh.layout.log")
        self.log, self.log_r = (lx, lz), ld / 2.0
        self.outlet = {"rh": Vector(n("exh.layout.outlet_rh")), "lh": Vector(n("exh.layout.outlet_lh"))}
        bore, span = n("exh.layout.outlet")
        self.outlet_r, self.outlet_stud = bore / 2.0, span / 2.0
        self.pipe_stud = d("eng.exh.layout.pipe_stud")
        self.shroud = n("exh.layout.shroud")
        self.heat = Vector(n("exh.layout.heat_chamber"))

        # ---- fuel pump
        self.pump_x, self.pump_z = lay("fuel_pump_x"), lay("fuel_pump_z")
        self.pump_y = -lay("eccentric_ahead")
        self.pump_bolt, self.pump_drop = n("fuel_pump.layout.bolts")
        pd, self.pump_len = n("fuel_pump.layout.body")
        self.pump_r = pd / 2.0
        self.arm_pivot = Vector(n("fuel_pump.layout.arm_pivot"))
        self.arm_tip = n("fuel_pump.layout.arm_tip")
        self.inlet = Vector(n("fuel_pump.layout.inlet"))
        self.line_r = d("eng.fuel_pump.layout.line_size") / 2.0
        self.cam_z, self.ecc_throw = lay("cam_centre_distance"), lay("eccentric_throw")

        # ---- air cleaner, in the carburetor's frame about the air horn's seat
        self.air_y = self.carb.seat_y
        self.air_r = d("eng.air.layout.diameter") / 2.0
        self.air_floor = d("eng.air.layout.body_floor")
        od, idia, self.element_h = n("air.layout.element")
        self.element_r = (od / 2.0, idia / 2.0)
        self.lid_z = d("eng.air.layout.lid")
        self.nut_top = d("eng.air.layout.nut_top")
        self.snorkel = n("air.layout.snorkel")
        self.snorkel_deg = d("eng.air.layout.snorkel_angle")

    # ------------------------------------------------------------------ frames

    @staticmethod
    def p(side, u, v, y=0.0):
        s = sign(side)
        return Vector((s * (u - v) * C45, y, (u + v) * C45))

    @staticmethod
    def d(side, du, dv=0.0):
        s = sign(side)
        return Vector((s * (du - dv) * C45, 0.0, (du + dv) * C45)).normalized()

    @staticmethod
    def side_of(cylinder):
        return "rh" if cylinder <= 4 else "lh"

    def face_frame(self, side, outward):
        """Matrix from a sheet drawn flat (x along the engine, y = u, z = v or -v) to a head's face.

        ``outward`` -1 looks out of the valley (the exhaust face). The sheet's x is the engine's Y
        or its negative, whichever keeps it right-handed: ``along`` gives it.
        """
        s = sign(side)
        b, c = Vector((s * C45, 0.0, C45)), Vector((-s * C45, 0.0, C45)) * outward
        a = b.cross(c)
        return Matrix(((a.x, b.x, c.x, 0.0), (a.y, b.y, c.y, 0.0), (a.z, b.z, c.z, 0.0), (0, 0, 0, 1)))

    @staticmethod
    def along(side, outward, y):
        """A sheet's x for a point at engine ``y``: see ``face_frame``."""
        s = sign(side)
        b, c = Vector((s * C45, 0.0, C45)), Vector((-s * C45, 0.0, C45)) * outward
        return y * b.cross(c).y

    def at(self, height):
        """A point on the distributor's axis."""
        return self.seat + self.axis * height

    def dist(self, x, y, z):
        """A point in the distributor's own frame, in the engine's."""
        a = math.radians(self.tilt)
        return self.seat + Vector((x * math.cos(a) - z * math.sin(a), y, x * math.sin(a) + z * math.cos(a)))

    def dist_d(self, x, y, z):
        return self.dist(x, y, z) - self.seat

    def dist_put(self, solid):
        return solid.rot("y", -self.tilt).move(*self.seat)

    @property
    def dist_rot(self):
        return (0.0, -self.tilt, 0.0)


def build_dist(b, L, node_id, solid, height=0.0, **kw):
    """A part drawn in the distributor's frame, its node's origin on the axis at ``height``."""
    return b.part(node_id, L.dist_put(solid), origin=tuple(L.at(height)), **kw)


def build_carb(b, L, node_id, solid, **kw):
    """A part drawn in the carburetor's frame."""
    return b.part(node_id, L.carb.put(solid), **kw)
